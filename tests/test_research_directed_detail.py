"""DEC-MECHANISCHERNACHWEIS-02. Fixed 0.5 s, unit capacities, abs tol 1e-12."""

import math
import unittest

import numpy as np

from mcm_field_organism import (
    NeutralLocalFieldSubstrateConfig, ReceptorDockAnatomy, build_shared_mcm_field,
)
from mcm_field_organism.research_detail_contact import advance_with_details
from mcm_field_organism.research_directed_detail import DetailState, acquire_details
from tests.test_neutral_local_field_substrate import (
    activation, distribution, receptor_frame, step_time,
)

TOL = 1e-12
D = 2/255
ALPHA, BETA, GAMMA = 1-math.exp(-.2), math.exp(-.15), math.exp(-.1)
X = .1*(1-math.exp(-1.5))/3
Q = ALPHA * X/2 * D
ZERO = (0.,)*4


class DirectedDetailTests(unittest.TestCase):
    def setUp(self):
        field = build_shared_mcm_field(
            (receptor_frame("ref", ZERO),),
            {"auditory": ReceptorDockAnatomy(
                "auditory", "dock.auditory", ((0,), (1,), (2,), (3,))
            )},
            sample_offsets=((-3,), (-1,), (1,), (3,)),
        )
        self.start = DetailState.empty(field)
        self.ids = {n.position[0]: n.neuron_id for n in field.layer.neurons}
        self.indices = {v: k for k, v in self.ids.items()}
        self.assertEqual(len(self.start.edges), 4)

    def check(self, state, tick, base, detail, expected, refractory=None):
        measured = {self.ids[i]: d for i, d in detail.items()}
        args = (distribution(tick, tick+5, f"frame{tick}", base),
                step_time(tick, tick+5), NeutralLocalFieldSubstrateConfig(1), measured)
        reference = advance_with_details(state.field, *args)
        result = acquire_details(state, *args)
        np.testing.assert_array_equal(activation(result.field), activation(reference))
        q, u = {}, {}
        free = [1.]*4
        for edge in result.edges:
            i, j = self.indices[edge.first], self.indices[edge.second]
            q[i,j], q[j,i] = edge.forward, edge.reverse
            u[min(i,j), max(i,j)] = edge.refractory
        for pair, value in q.items():
            self.assertAlmostEqual(value, expected.get(pair, 0), delta=TOL)
        for pair, value in u.items():
            self.assertAlmostEqual(value, (refractory or {}).get(pair, 0), delta=TOL)
        for (i,j), value in [*expected.items(), *(refractory or {}).items()]:
            free[i] -= value/2
            free[j] -= value/2
        anatomy = result.anatomy()
        for row in anatomy.local_ledgers():
            self.assertAlmostEqual(row.free, free[self.indices[row.node_id]], delta=TOL)
            self.assertLessEqual(abs(row.residual), TOL)
        residual = abs(sum(row.free for row in anatomy.local_ledgers())
                       + sum(q.values()) + sum(u.values()) - 4)
        self.assertLessEqual(residual, TOL)
        if detail or any(q.values()):
            print(tick, detail, {k:v for k,v in q.items() if v>TOL},
                  sum(u.values()), [r.free for r in anatomy.local_ledgers()], residual)
        return result

    def test_selectivity(self):
        for i,j in ((0,1), (0,3), (2,1)):
            cue = tuple(.1 if k==i else 0. for k in range(4))
            pre = self.check(self.start, 0, cue, {}, {})
            self.check(pre, 5, ZERO, {j:D}, {(i,j):Q})
        missing = self.check(pre, 5, ZERO, {}, {})
        neutral = self.check(pre, 5, ZERO, {1:0.}, {})
        self.assertGreater(activation(missing.field)[1], activation(neutral.field)[1])
        equal = self.check(self.start, 0, (.1,0.,.1,0.), {}, {})
        self.check(equal, 5, ZERO, {1:D}, {})

    def test_confirm_and_decay(self):
        cue = (.1,0.,0.,0.)
        pre = self.check(self.start, 0, cue, {}, {})
        first = self.check(pre, 5, ZERO, {1:D}, {(0,1):Q})
        again = self.check(first, 10, cue, {}, {(0,1):BETA*Q}, {(0,1):(1-BETA)*Q})
        z = activation(again.field)
        added = ALPHA*(z[0]-z[2])/2*D*(1-Q/2)
        self.assertGreater(added, 0)
        q = BETA**2*Q + added
        u = (GAMMA+BETA)*(1-BETA)*Q
        final = self.check(again, 15, ZERO, {1:D}, {(0,1):q}, {(0,1):u})
        self.assertGreater(max(activation(final.field)), 0)
        self.check(final, 20, ZERO, {}, {(0,1):BETA*q}, {(0,1):GAMMA*u+(1-BETA)*q})

    def test_shared_edge_and_endpoints(self):
        pre = self.check(self.start, 0, (.1,.1,0.,0.), {}, {})
        self.check(pre, 5, ZERO, {0:D,1:D,3:D}, {(0,1):Q,(1,0):Q,(0,3):Q})
