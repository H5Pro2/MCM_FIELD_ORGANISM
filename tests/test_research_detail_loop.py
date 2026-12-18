"""DEC-MECHANISCHERNACHWEIS-04. Fixed alternating histories and paired fork."""

import unittest

from mcm_field_organism import NeutralLocalFieldSubstrateConfig
from mcm_field_organism.research_detail_loop import prepare, receive
from mcm_field_organism.research_directed_detail import DetailState
from tests import test_research_directed_detail as fixture
from tests.test_neutral_local_field_substrate import distribution, step_time


def contact(t, source=None):
    values = tuple(.1 if i == source else 0. for i in range(4))
    return (distribution(t,t+5,f"frame{t}",values), step_time(t,t+5),
            NeutralLocalFieldSubstrateConfig(1))


class LoopTests(unittest.TestCase):
    setUp = fixture.DirectedDetailTests.setUp

    def history(self, mirror, mode):
        state, phases = self.start, (0,)*4
        trace = []
        targets = {0:3,2:1} if mirror else {0:1,2:3}
        for n in range(32):
            i = 2*(n%2)
            # Cold control retains the fast field and clock, no binding memory.
            if mode == "cold":
                state = DetailState.empty(state.field)
            plan = prepare(state, phases, *contact(10*n,i),
                           policy="flow" if mode == "cold" else mode)
            phases = plan.phases
            self.assertEqual(plan.source,self.ids[i])
            self.assertEqual(plan.phase,(n//2)%4)
            reads = []

            def read(key, slot):
                reads.append((key,slot))
                return fixture.D if (key,slot)==(self.ids[targets[i]],(n//2)%2) else 0.

            result, values = receive(plan,*contact(10*n+5),read)
            self.assertEqual(reads,[(plan.selected,0),(plan.selected,1)])
            state = result.state
            errors = []
            for step in (plan.cue,result):
                ledger = step.state.anatomy().local_ledgers()
                self.assertTrue(all(row.free >= 0 for row in ledger))
                errors.extend([step.local_error,step.global_error,
                               *(abs(row.residual) for row in ledger)])
            self.assertLess(max(errors),1e-12)
            q = {}
            for edge in state.edges:
                a,b = self.indices[edge.first],self.indices[edge.second]
                q[a,b],q[b,a] = edge.forward,edge.reverse
            if mode == "flow" and n >= 7:
                self.assertTrue(all(q[k,v]>0 for k,v in targets.items()))
                self.assertTrue(all(pair in targets.items() or v==0 for pair,v in q.items()))
                if plan.phase%2 == 0:
                    self.assertGreater(abs(plan.inflow[0]-plan.inflow[1]),1e-12)
                    self.assertEqual(plan.selected,self.ids[targets[i]])
            trace.append((i,plan.phase,plan.inflow,self.indices[plan.selected],
                          values,q,max(errors)))
        return trace

    def test_histories(self):
        for mirror in (False,True):
            for mode in ("flow","balanced","cold","cut"):
                rows = self.history(mirror,mode)
                hits = [int(any(row[4])) for row in rows]
                cycles = [sum(hits[k:k+8]) for k in range(0,32,8)]
                focus = sum(hits[::4])+sum(hits[1::4])
                print(mirror,mode,cycles,focus,max(r[-1] for r in rows),
                      rows[28][2],rows[29][2],rows[-1][5])
                self.assertEqual(sum(hits)-focus,8)
                if mode == "flow":
                    for offset in (0,1):
                        for k in (8,16,24):
                            self.assertEqual(sum(hits[k+offset:k+8:2]),3)
                    self.assertGreater(sum(hits),16)
                else:
                    self.assertEqual(cycles,[4]*4)

    def test_hidden_fork(self):
        rows = self.start
        phases = (0,)*4
        for n in range(4):
            plan = prepare(rows,phases,*contact(n*10,2*(n%2)))
            phases = plan.phases
            rows = receive(plan,*contact(n*10+5),
                           lambda key,s: fixture.D if s==0 else 0.)[0].state
        branches = []
        for hidden in (0.,fixture.D):
            plan = prepare(rows,phases,*contact(40,0))
            other, = set(plan.neighbors)-{plan.selected}
            result, samples = receive(plan,*contact(45),
                                      lambda key,s: hidden if key==other and s==0 else 0.)
            later = prepare(result.state,plan.phases,*contact(50,2))
            branches.append((plan.selected,plan.inflow,samples,result.state,
                             later.selected,later.inflow,later.cue.state))
        self.assertEqual(branches[0],branches[1])
