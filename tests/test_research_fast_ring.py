"""Round 08. Exactly two continuous histories of 56 opportunities per path."""

import time
import unittest

import numpy as np

from mcm_field_organism import research_detail_loop as ref
from mcm_field_organism.research_fast_ring import fast_loop
from tests import test_research_directed_detail as fixture
from tests.test_research_comparison import peak_working_set
from tests.test_research_detail_loop import contact


class RingComparison(unittest.TestCase):
    def test_equivalence(self):
        t = time.perf_counter()
        fixture.DirectedDetailTests.setUp(self)
        setup = time.perf_counter()-t
        t = time.perf_counter()
        fast = fast_loop()
        print("setup, load, peak",setup,time.perf_counter()-t,peak_working_set())
        times = [0.,0.]
        maximum = {}
        margins = []
        switches = 0

        def compare(name,x,y):
            error = float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
            self.assertLessEqual(error,1e-12,name)
            maximum[name] = max(error,maximum.get(name,0.))

        def run(api,snapshot):
            prepare,receive = api
            state,phases = snapshot
            plan = prepare(state,phases,*contact(n*10,source))
            reads = []
            def read(address,s):
                reads.append((address,s))
                return fixture.D if address==target and s==n%2 else 0.
            response,values = receive(plan,*contact(n*10+5),read)
            return plan,response,values,reads

        for mirror in (False,True):
            paths = [(self.start,(0,)*4)]*2
            for n,x in enumerate("CCCC"+"A"*44+"CACCAACA"):
                source = 2 if x=="C" else 0
                location = 1 if n<2 or 4<=n<48 or n%2==1 and n>=48 else 3
                target = None if n in (6,13,26,41,51) else self.ids[4-location if mirror else location]
                pair = [None,None]
                for j in (n%2,1-n%2):
                    api = fast if j else (ref.prepare,ref.receive)
                    t = time.perf_counter()
                    pair[j] = run(api,paths[j])
                    times[j] += time.perf_counter()-t
                    p,r,v,reads = pair[j]
                    paths[j] = r.state,p.phases
                    self.assertEqual(reads,[(p.selected,0),(p.selected,1)])
                    self.assertEqual(any(v),p.selected==target)
                (a,b,v,_),(c,d,w,_) = pair
                self.assertEqual((a.phase,a.phases,a.selected,v),(c.phase,c.phases,c.selected,w))
                if a.phase%2==0:
                    gap = a.inflow[0]-a.inflow[1]
                    other = c.inflow[0]-c.inflow[1]
                    self.assertEqual(np.sign(gap),np.sign(other))
                    if gap:
                        margins.append(abs(gap))
                    if n==48:
                        print("late",mirror,a.inflow,c.inflow)
                for left,right in ((a.cue,c.cue),(b,d)):
                    for attr in ('positive_in','net','integrated_net'):
                        compare(attr,getattr(left,attr),getattr(right,attr))
                    for l,r in zip(left.state.field.layer.neurons,right.state.field.layer.neurons,strict=True):
                        self.assertEqual(l.neuron_id,r.neuron_id)
                        compare('activation',l.activation,r.activation)
                    for l,r in zip(left.state.edges,right.state.edges,strict=True):
                        self.assertEqual((l.first,l.second),(r.first,r.second))
                        compare('directed',(l.forward,l.reverse),(r.forward,r.reverse))
                        compare('refractory',l.refractory,r.refractory)
                    ledgers = [s.state.anatomy().local_ledgers() for s in (left,right)]
                    for l,r in zip(*ledgers,strict=True):
                        self.assertEqual(l.node_id,r.node_id)
                        compare('free',l.free,r.free)
                        self.assertGreaterEqual(min(l.free,r.free),0)
                        compare('balance',[l.residual,r.residual],0)
                    for s in (left,right):
                        compare('balance',[s.local_error,s.global_error,sum(s.net)],0)
                if any(a.cue.positive_in) and not any(b.positive_in):
                    switches += 1
                if n==3 and not mirror:
                    self.assertEqual(sum(e.forward+e.reverse>0 for e in b.state.edges),2)
        print("seconds, ratio, peak",times,times[0]/times[1],peak_working_set())
        print(maximum,"min nonzero focus",min(margins),"inflow to zero",switches)
        self.assertLess(min(margins),1e-12)
