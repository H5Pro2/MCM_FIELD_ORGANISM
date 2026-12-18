"""One fixed technical check, 32 opportunities per method."""

import ctypes
import time
import unittest
from ctypes import wintypes

from tests.research_comparison import MODES,compare_one
from tests import test_research_directed_detail as fixture


def peak_working_set():
    class Counters(ctypes.Structure):
        _fields_ = [('size',wintypes.DWORD),('faults',wintypes.DWORD),
                    ('peak',ctypes.c_size_t),('rest',ctypes.c_size_t*7)]
    counters = Counters()
    counters.size = ctypes.sizeof(counters)
    process = ctypes.windll.kernel32.GetCurrentProcess
    process.restype = wintypes.HANDLE
    if not ctypes.windll.psapi.GetProcessMemoryInfo(
            wintypes.HANDLE(process()),ctypes.byref(counters),counters.size):
        raise ctypes.WinError()
    return counters.peak


class TechnicalCheck(unittest.TestCase):
    setUp = fixture.DirectedDetailTests.setUp

    def test_fixed(self):
        print("initial peak",peak_working_set())
        times = dict.fromkeys(MODES,0.)
        for absent in (False,True):
            events = tuple((0 if x=='A' else 2,
                            None if absent and n in (0,5,9,14) else (1 if y=='B' else 3),
                            n%2) for n,(x,y) in enumerate(zip(
                                'AACACCACCAACACCA','BDDDBBBDBDDBDDBB',strict=True)))
            self.assertEqual(len(events),16)
            results = {}
            for mode in MODES:
                start = time.perf_counter()
                rows = tuple(compare_one(self.start,mode,events,absence_possible=absent))
                times[mode] += time.perf_counter()-start
                results[mode] = rows
                self.assertEqual(sum(r.present for r in rows),12 if absent else 16)
                counts = [0]*4
                for r in rows:
                    self.assertEqual(r.phase,counts[r.source]%4)
                    counts[r.source]+=1
                    if r.phase%2:
                        self.assertEqual(r.choice,r.phase)
                    elif mode=='balanced':
                        self.assertEqual(r.choice,1+r.phase)
                    elif mode=='cut' or counts[r.source]==1:
                        self.assertEqual(r.choice,1)
                print(absent,mode,''.join(str(r.choice) for r in rows),sum(r.hit for r in rows))
            if absent:
                self.assertEqual(results['positive'],results['infer'])
            else:
                self.assertIsNone(results['positive'][2].remembered)
                self.assertEqual(results['infer'][2].remembered,3)
        print("seconds per opportunity",{k:v/32 for k,v in times.items()})
        print("peak bytes",peak_working_set())
