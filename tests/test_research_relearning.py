"""DEC-MECHANISCHERNACHWEIS-05. Time is counted in own opportunities."""

import unittest

from mcm_field_organism.research_detail_loop import prepare, receive
from mcm_field_organism.research_directed_detail import _with_resources
from tests import test_research_directed_detail as fixture
from tests.test_research_detail_loop import contact


class Relearning(unittest.TestCase):
    setUp = fixture.DirectedDetailTests.setUp

    def weights(self, state):
        q = {}
        for edge in state.edges:
            i,j = self.indices[edge.first], self.indices[edge.second]
            q[i,j],q[j,i] = edge.forward,edge.reverse
        return q

    def pair(self, snapshot, n, a, c, block=False):
        state, phases = snapshot
        for i,target in ((0,a),(2,c)):
            tick = 20*n + 5*i
            plan = prepare(state,phases,*contact(tick,i))
            phases = plan.phases
            self.assertEqual(plan.phase,n%4)
            calls = []

            def read(address, slot):
                calls.append((address,slot))
                return fixture.D if (address,slot)==(self.ids[target],n%2) else 0.

            args = contact(tick+5)
            response, samples = receive(plan,*args,read)
            self.assertEqual(calls,[(plan.selected,0),(plan.selected,1)])
            state = response.state
            pre = plan.cue.state
            if block and i == 2:
                # Preserve the measured field response, omit only C-detail engagement.
                state = _with_resources(pre,args[1],{},state.field)
            for step in (plan.cue,response):
                self.error = max(self.error,step.local_error,step.global_error)
            for s in (pre,state):
                for row in s.anatomy().local_ledgers():
                    self.error = max(self.error,abs(row.residual))
                    self.free = min(self.free,row.free)
            self.assertLess(self.error,1e-12)
            self.assertGreaterEqual(self.free,0)
            q = self.weights(state)
            old = self.weights(pre)
            for edge,v in q.items():
                gain = v-fixture.BETA*old[edge]
                if edge == (i,target) and any(samples) and not (block and i==2):
                    self.assertGreater(gain,1e-12)
                else:
                    self.assertLess(abs(gain),1e-12)
            margin = plan.inflow[0]-plan.inflow[1]
            if target == 3:
                margin = -margin
            if n >= 4 and i == 0:
                self.assertGreater(q[0,a],0)
                self.assertEqual(q[0,4-a],0)
                if n%2 == 0:
                    self.assertGreater(margin,1e-12)
                    self.assertTrue(any(samples))
        return (state,phases), (bool(any(samples)),margin,q[2,4-c],q[2,c],q[0,a])

    def test_change_and_return(self):
        self.error,self.free = 0.,1.
        for a in (1,3):
            original = 4-a
            baseline = [(self.start,(0,)*4)]
            for n in range(35):
                snap,row = self.pair(baseline[-1],n,a,original)
                baseline.append(snap)
                if n >= 4 and n%2 == 0:
                    self.assertGreater(row[1],1e-12)
                    self.assertEqual(row[2],0)
            for start in range(8,12):
                snap = baseline[start]
                for t,target in ((start,a),(start+12,original)):
                    records = []
                    for n in range(t,t+12):
                        snap,row = self.pair(snap,n,a,target)
                        records.append(row)
                        ref = self.weights(baseline[n+1][0])[0,a]
                        self.deviation = max(getattr(self,'deviation',0.),abs(row[4]-ref))
                    first = next(k for k,r in enumerate(records,1) if r[0])
                    focuses = [k for k in range(1,13) if (t+k-1)%2==0]
                    correct = [k for k in focuses if records[k-1][1]>1e-12]
                    stable = next(k for k in correct if all(
                        j in correct for j in focuses if j>=k))
                    print(a,t%4,target,first,correct[0],stable,
                          'old,new x1e6 at entry,hit,stable,end; margin x1e9',
                          [(round(records[k-1][2]*1e6,4),round(records[k-1][3]*1e6,4))
                           for k in (1,first,stable,12)],round(records[stable-1][1]*1e9,4))
                    self.assertLessEqual(first,4)
                    self.assertEqual((t+first-1)%2,1)
                    self.assertGreater(correct[0],first)
                    self.assertLessEqual(stable,focuses[-2])
                    self.assertTrue(all(records[k-1][0] for k in correct))
            snap = baseline[8]
            hits = 0
            for n in range(8,20):
                snap,row = self.pair(snap,n,a,a,block=True)
                hits += row[0]
                self.assertEqual(row[3],0)
                if n%2==0:
                    self.assertLess(row[1],-1e-12)
            self.assertEqual(hits,3)
            print('blocked',a,hits,row)
        print('max residual, min free, max A difference',self.error,self.free,self.deviation)
