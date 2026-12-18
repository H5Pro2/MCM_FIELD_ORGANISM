"""DEC-MECHANISCHERNACHWEIS-09. Exclusive pilot, never pool with main data."""
import time
start = time.perf_counter()
import hashlib
import json
import math
import os
from pathlib import Path
import statistics
import sys
import traceback
from types import FunctionType
import unittest

import numpy as np
from mcm_field_organism.research_fast_ring import fast_loop
from tests.research_comparison import compare_one, MODES
from tests.test_research_comparison import peak_working_set
from tests.test_research_directed_detail import DirectedDetailTests

ID = "2becea2d-d560-4994-b64f-80a191eee0d6"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"docs"/"pilot09"
DLL = ROOT/"data/generated/ring08/ring.dll"
EXPECTED = "c667edaebccbe273f95f7e238a80b67c67d486a11b337dd42ba2e40d9b25ae9d"
SEED = int(ID.replace("-",""),16)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name,obj):
    with (OUT/name).open("x",encoding="utf8") as f:
        json.dump(obj,f,allow_nan=False,indent=1)


def check(ok):
    if not ok:
        raise RuntimeError("Pilot invariant failed")


def guard():
    peak = peak_working_set()
    elapsed = time.perf_counter()-start
    if peak>=256*1024**2 or elapsed>=298:
        raise RuntimeError((peak,elapsed))
    return elapsed,peak


def series():
    prepare,receive = fast_loop()
    fixture = DirectedDetailTests()
    fixture.setUp()
    initial = fixture.start
    children = np.random.SeedSequence(SEED,spawn_key=(9,)).spawn(32)
    seen = set()
    diffs = []
    totals = {m:[0]*4 for m in MODES}
    for r,child in enumerate(children):
        guard()
        check(child.spawn_key==(9,r))
        raw = np.random.Generator(np.random.PCG64(child)).random((320,4))
        checksum = hashlib.sha256(raw.tobytes()).hexdigest()
        check(checksum not in seen and np.isfinite(raw).all())
        seen.add(checksum)
        events = []
        for x,y,z,w in raw:
            i = 0 if x<.5 else 2
            preferred = 1 if (i==0)==(r<16) else 3
            target = None if z<.25 else preferred if y<.75 else 4-preferred
            events.append((i,target,int(w>=.5)))
        events = tuple(events)
        scores = {}
        record = dict(index=r,mirror=r>=16,raw_sha256=checksum)
        for mode in MODES:
            errors,free,gaps = [],[],[]

            def observed(plan,*args):
                result,values = receive(plan,*args)
                if plan.phase%2==0:
                    gaps.append(abs(plan.inflow[0]-plan.inflow[1]))
                for step in (plan.cue,result):
                    errors.extend((step.local_error,step.global_error,abs(sum(step.net))))
                    for row in step.state.anatomy().local_ledgers():
                        errors.append(abs(row.residual))
                        free.append(row.free)
                    check(all(math.isfinite(v) for e in step.state.edges
                              for v in (e.forward,e.reverse,e.refractory)))
                    check(abs(sum(step.net))<=1e-12)
                return result,values

            run = FunctionType(compare_one.__code__,
                               dict(compare_one.__globals__,prepare=prepare,receive=observed))
            rows = []
            counts = [0]*4
            for n,row in enumerate(run(initial,mode,events,absence_possible=True)):
                guard()
                i,j,_ = events[n]
                check(row.source==i and row.phase==counts[i]%4 and row.hit==(row.choice==j)
                      and row.present==(j is not None))
                counts[i]+=1
                if row.phase%2:
                    check(row.choice==row.phase)
                if mode=="infer":
                    check(row==scores["positive"][n])
                rows.append(row)
            check(len(rows)==320)
            scores[mode]=rows
            def stats(part):
                present = sum(s.present for s in part)
                hits = sum(s.hit for s in part)
                focus = [s for s in part if s.phase%2==0]
                fh = sum(s.hit for s in focus)
                return dict(present=present,hits=hits,total=hits/len(part),
                            conditional=hits/present if present else None,
                            focuses=len(focus),focus_hits=fh,search_hits=hits-fh)
            main = stats(rows[64:])
            record[mode] = dict(early=stats(rows[:64]),main=main,all=stats(rows),
                                max_error=max(errors,default=None),min_free=min(free,default=None),
                                min_gap=min((g for g in gaps if g>0),default=None),
                                ties=gaps.count(0.) if gaps else None)
            for k,key in enumerate(("present","hits","focus_hits","search_hits")):
                totals[mode][k]+=main[key]
        diff = {m:record["flow"]["main"]["total"]-record[m]["main"]["total"]
                for m in ("positive","infer")}
        diffs.append(diff["positive"])
        record.update(diff=diff,resources=guard())
        with (OUT/"rows.jsonl").open("a",encoding="utf8") as f:
            print(json.dumps(record,allow_nan=False),file=f)
        if (r+1)%8==0:
            print(r+1,guard(),flush=True)
    result = dict(totals=totals,resources=guard(),rows_sha256=digest(OUT/"rows.jsonl"))
    for key,part in zip(("all","direct","mirror"),(diffs,diffs[:16],diffs[16:])):
        result[key] = [statistics.mean(part),statistics.stdev(part)]
    save("result.json",result)
    print(result)


if __name__=="__main__":
    check(Path.cwd()==ROOT and digest(DLL)==EXPECTED and not OUT.exists())
    check(all(os.environ[k]=="1" for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS")))
    guard()
    OUT.mkdir(exist_ok=False)
    try:
        files = {Path(m.__file__).resolve() for m in tuple(sys.modules.values())
                 if getattr(m,"__file__",None) and m.__name__.startswith(("tests.","mcm_field_organism"))}
        files.update((DLL,Path(__file__).resolve(),ROOT/"mcm_field_organism/research_ring.c"))
        save("consumed.json",dict(order=ID,decision="DEC-MECHANISCHERNACHWEIS-09",
             python=sys.version,numpy=np.__version__,root_hex=hex(SEED),key="(9,r), r=0..31",
             head=os.environ["PILOT_HEAD"],sha256={str(p.relative_to(ROOT)):digest(p) for p in files}))
        series()
    except BaseException:
        save("failed.json",dict(error=traceback.format_exc(),peak=peak_working_set(),
                                elapsed=time.perf_counter()-start))
        raise
