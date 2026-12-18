"""DEC-MECHANISCHERNACHWEIS-01. Absolute error <= 1e-12, no relative slack."""

import math
import unittest

import numpy as np

from mcm_field_organism import (
    NeutralLocalFieldSubstrateConfig, ReceptorDockAnatomy,
    advance_neutral_shared_field, build_shared_mcm_field,
)
from mcm_field_organism.research_detail_contact import advance_with_details
from tests.test_neutral_local_field_substrate import (
    activation, distribution, receptor_frame, step_time,
)

TOL = 1e-12


def oracle(site, detail):
    # Independent Taylor expansion of the four local ODEs and total influx.
    z = np.full(4, 0.4 * (1 - math.exp(-1)))
    term = z.copy()
    total = sum(z)
    for k in range(1, 41):
        source = -term.copy()
        if k == 1:
            source += 0.1
        if detail is not None:
            source[site] += (detail if k == 1 else 0) - term[site]
        total += sum(source) * 0.5 / k
        term = (source + np.roll(term, 1) + np.roll(term, -1) - 2*term) * (0.5/k)
        z += term
    return z, total


class DetailContactTests(unittest.TestCase):
    def test_ring(self):
        config = NeutralLocalFieldSubstrateConfig(1)
        field = build_shared_mcm_field(
            (receptor_frame("ref", (0.0,)*4),),
            {"auditory": ReceptorDockAnatomy(
                "auditory", "dock.auditory", ((0,), (1,), (2,), (3,))
            )},
            sample_offsets=((-3,), (-1,), (1,), (3,)),
        )
        seed = advance_neutral_shared_field(
            field, distribution(0, 10, "seed", (0.4,)*4), step_time(0, 10), config
        )
        before = activation(seed)
        base = distribution(10, 15, "base", (0.1,)*4)
        args = seed, base, step_time(10, 15), config
        ids = {n.position[0]: n.neuron_id for n in seed.layer.neurons}
        ref = activation(advance_neutral_shared_field(*args))
        results = {}
        for site, detail in ((1, None), (1, 0.), (1, 2/255), (3, 0.), (3, 2/255)):
            measurement = {} if detail is None else {ids[site]: detail}
            actual = activation(advance_with_details(*args, measurement))
            expected, total = oracle(site, detail)
            error = max(abs(actual - expected))
            residual = abs(sum(actual) - total)
            print(site, detail, actual.tolist(), "error", error, "balance", residual)
            self.assertLessEqual(error, TOL)
            self.assertLessEqual(residual, TOL)
            if detail is None:
                np.testing.assert_array_equal(actual, ref)
            if site == 3:
                np.testing.assert_allclose(actual, results[1, detail][[0,3,2,1]],
                                           atol=TOL, rtol=0)
            results[site, detail] = actual
        self.assertLess(results[1, 0.][1], results[1, 2/255][1])
        self.assertLess(results[1, 2/255][1], ref[1])
        np.testing.assert_array_equal(before, activation(seed))
        for invalid in ({"unknown": 0.}, {ids[1]: math.nan}, {ids[1]: 1.01}):
            with self.assertRaises(ValueError):
                advance_with_details(*args, invalid)
