"""DEC-MECHANISCHERNACHWEIS-03, synthetic 0.5 s contacts only."""

import unittest

import numpy as np

from mcm_field_organism import NeutralLocalFieldSubstrateConfig
from mcm_field_organism.research_directed_detail import acquire_details
from mcm_field_organism.research_directed_flow import advance_directed
from tests import test_research_directed_detail as fixture
from tests.test_neutral_local_field_substrate import activation, distribution, step_time


class FlowTests(unittest.TestCase):
    setUp = fixture.DirectedDetailTests.setUp

    def contact(self, state, tick, cue=None, detail=None, sign=1):
        values = tuple(sign*.1 if k == cue else 0. for k in range(4))
        samples = {} if detail is None else {self.ids[detail]: sign*fixture.D}
        args = (state, distribution(tick, tick+5, f"frame{tick}", values),
                step_time(tick, tick+5), NeutralLocalFieldSubstrateConfig(1), samples)
        off = acquire_details(*args)
        r = advance_directed(*args)
        fine = advance_directed(*args, steps=1024)
        self.assertEqual(r.state.edges, off.edges)
        z = activation(r.state.field)
        delta = z - activation(off.field)
        error = max(max(abs(z-activation(fine.state.field))),
                    max(abs(r.integrated_net-fine.integrated_net)),
                    max(abs(r.net-fine.net)))
        self.assertLess(error, 1e-10)
        self.assertLess(max(r.local_error, r.global_error, abs(sum(r.net)),
                            abs(sum(r.integrated_net))), 1e-12)
        ledger = r.state.anatomy().local_ledgers()
        self.assertTrue(all(abs(row.residual)<1e-12 and row.free>=0 for row in ledger))
        if not any(e.forward or e.reverse for e in state.edges):
            self.assertLess(max(abs(delta)), 1e-12)
        if tick >= 10:
            print(cue, sign, z.tolist(), delta.tolist(), r.positive_in, r.net,
                  r.integrated_net, error, r.local_error, r.global_error,
                  [(e.forward+e.reverse,e.refractory) for e in r.state.edges
                   if e.forward or e.reverse], [row.free for row in ledger])
        return r, z, delta

    def learn(self, i, j, sign=1):
        first = self.contact(self.start, 0, i, sign=sign)[0]
        return self.contact(first.state, 5, detail=j, sign=sign)[0].state

    def test_spatial_and_sign_symmetry(self):
        for i,j in ((0,1),(0,3),(2,1)):
            pre = self.learn(i,j)
            r,z,delta = self.contact(pre,10,i)
            index = {n.neuron_id:k for k,n in enumerate(pre.field.layer.neurons)}
            source, target = index[self.ids[i]], index[self.ids[j]]
            flux = fixture.Q*(z[i]-z[j])
            self.assertGreater(flux, 1e-8)
            self.assertAlmostEqual(r.positive_in[target], flux, delta=1e-12)
            self.assertAlmostEqual(r.net[source], -flux, delta=1e-12)
            self.assertAlmostEqual(r.net[target], flux, delta=1e-12)
            self.assertGreater(r.integrated_net[target], 0)
            self.assertGreater(delta[j]-delta[4-j], 1e-9)
            ordered = np.roll(z,-i)[::1]
            if j == 3 or i == 2:
                np.testing.assert_allclose(ordered[[0,3,2,1]], reference, atol=1e-12, rtol=0)
            else:
                reference = ordered
        neg,nz,_ = self.contact(self.learn(2,1,-1),10,2,sign=-1)
        np.testing.assert_allclose(nz,-z,atol=1e-12,rtol=0)
        np.testing.assert_allclose(neg.net,-r.net,atol=1e-12,rtol=0)
        self.assertEqual(max(neg.positive_in),0)

    def test_controls_crossing_and_decay(self):
        empty = self.learn(0,None)
        self.assertEqual(max(self.contact(empty,10,0)[0].positive_in),0)
        pre = self.learn(0,1)
        before = activation(pre.field)
        self.assertGreater(before[0],before[1])
        for cue in (2,1):
            r,z,_ = self.contact(pre,10,cue)
            self.assertLess(z[0],z[1])
            self.assertEqual(max(r.positive_in),0)
            self.assertGreater(max(r.integrated_net),0)
        for tick in (10,15):
            r,z,_ = self.contact(pre,tick)
            self.assertLess(np.linalg.norm(z),np.linalg.norm(activation(pre.field)))
            q = sum(e.forward+e.reverse for e in r.state.edges)
            self.assertAlmostEqual(q,fixture.Q*fixture.BETA**(tick//5-1),delta=1e-12)
            pre = r.state
