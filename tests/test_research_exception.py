"""DEC-MECHANISCHERNACHWEIS-06. Share only identical prefixes within a policy."""

import unittest

from mcm_field_organism.research_detail_loop import prepare, receive
from tests.test_research_detail_loop import contact
from tests.test_research_relearning import Relearning as _Base
from tests.test_neutral_local_field_substrate import activation
from tests.test_research_directed_detail import D


class ExceptionComparison(unittest.TestCase):
    setUp = _Base.setUp
    weights = _Base.weights

    def test_branches(self):
        for a,start in ((1,9),(3,11)):
            for mode in ('field','positive','infer'):
                cache = {}
                histories = []
                for length in (0,1,2,8):
                    state, phases = self.start,(0,)*4
                    memory = (None,)*4
                    prefix = ()
                    rows = []
                    for n in range(start+8):
                        k = n-start+1
                        for i in (0,2):
                            # The cache identifies an external prefix only after reading.
                            tick = 20*n+5*i
                            key = (prefix,i)
                            if key not in cache:
                                if mode == 'field':
                                    plan = prepare(state,phases,*contact(tick,i))
                                    selected = self.indices[plan.selected]
                                    phase = plan.phase
                                else:
                                    phase = phases[i]
                                    selected = (memory[i] or 1) if phase%2==0 else phase
                                    plan = None
                                cache[key] = selected,phase,plan
                            selected,phase,plan = cache[key]
                            self.assertEqual(phase,n%4)
                            target = a if i==0 or 1<=k<=length else 4-a
                            prefix += (target,)
                            if prefix not in cache:
                                calls = []

                                def read(address,slot):
                                    calls.append((address,slot))
                                    return D if (address,slot)==(self.ids[target],n%2) else 0.

                                diagnostic = ()
                                if plan is not None:
                                    outcome,values = receive(plan,*contact(tick+5),read)
                                    phases = plan.phases
                                    q = self.weights(state)
                                    state = outcome.state
                                    for step in (plan.cue,outcome):
                                        self.assertLess(max(step.local_error,step.global_error),1e-12)
                                        for row in step.state.anatomy().local_ledgers():
                                            self.assertTrue(row.free>=0 and abs(row.residual)<1e-12)
                                    if i==2 and k>0:
                                        z = activation(plan.cue.state.field)
                                        sites = (4-a,a)
                                        gaps = tuple(max(0,z[i]-z[j]) for j in sites)
                                        flows = tuple(plan.inflow[(j-1)//2] for j in sites)
                                        for j,g,f in zip(sites,gaps,flows):
                                            self.assertAlmostEqual(q[i,j]*g,f,delta=1e-12)
                                        after = self.weights(state)
                                        diagnostic = (tuple(q[i,j] for j in sites),
                                                      tuple(map(float,gaps)),flows,
                                                      tuple(after[i,j] for j in sites))
                                        self.assertGreater(after[0,a],0)
                                        self.assertEqual(after[0,4-a],0)
                                else:
                                    values = tuple(read(self.ids[selected],s) for s in (0,1))
                                    m,p = list(memory),list(phases)
                                    if any(values):
                                        m[i] = selected
                                    elif mode=='infer':
                                        m[i] = 4-selected
                                    p[i] = (phase+1)%4
                                    memory,phases = tuple(m),tuple(p)
                                self.assertEqual(calls,[(self.ids[selected],0),(self.ids[selected],1)])
                                cache[prefix] = state,phases,memory,any(values),diagnostic
                            state,phases,memory,hit,diag = cache[prefix]
                            if k>0 and i==0 and phase%2==0:
                                self.assertTrue(hit)
                            if k>0 and i==2:
                                rows.append((selected,hit,diag))
                    histories.append(rows)
                    if length:
                        self.assertTrue(rows[0][1])
                    focuses = rows[1::2]
                    stable = next((2*j+2 for j in range(4) if
                                   (length==8 or 2*j+2>length) and
                                   all(r[1] for r in focuses[j:])),None)
                    print(a,mode,length,''.join(str(r[0]) for r in rows),
                          sum(r[1] for r in focuses),sum(r[1] for r in rows),stable)
                    if mode=='field' and length==8:
                        for t in (2,4,6):
                            print(t,rows[t-1][2])
                unchanged,one,two,change = histories
                self.assertEqual(unchanged[0][0],one[0][0])
                self.assertEqual(one[0],change[0])
                self.assertEqual(one[1][0],change[1][0])
                self.assertEqual(two[:2],change[:2])
                self.assertEqual(two[2][0],change[2][0])


del _Base  # Do not discover the historical round-05 test in this module.
