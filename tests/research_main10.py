"""DEC-MECHANISCHERNACHWEIS-10. One confirmatory run only."""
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
from tests.research_analysis10 import summarize

import numpy as np
from mcm_field_organism.research_fast_ring import fast_loop
from tests.research_comparison import compare_one, MODES
from tests.test_research_comparison import peak_working_set
from tests.test_research_directed_detail import DirectedDetailTests

ID = "bb01fbc7-2148-4564-87ce-d256968e1122"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"docs"/"main10"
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
        raise RuntimeError("Main invariant failed")


def guard():
    peak = peak_working_set()
    elapsed = time.perf_counter()-start
    if peak>=256*1024**2 or elapsed>=4490:
        raise RuntimeError((peak,elapsed))
    return elapsed,peak


def series(mapping, pilot):
    prepare,receive = fast_loop()
    fixture = DirectedDetailTests()
    fixture.setUp()
    initial = fixture.start
    seen = set(pilot)
    for count,(cell,r,mirror) in enumerate(mapping,1):
        guard()
        p,e,size = CELLS[cell]
        check(mirror==(r>=size//2))
        child = np.random.SeedSequence(SEED,spawn_key=(10,cell,r))
        raw = np.random.Generator(np.random.PCG64(child)).random((320,4))
        checksum = hashlib.sha256(raw.tobytes()).hexdigest()
        check(checksum not in seen and np.isfinite(raw).all())
        seen.add(checksum)
        events = []
        for x,y,z,w in raw:
            i = 0 if x<.5 else 2
            preferred = 1 if (i==0)!=mirror else 3
            target = None if z<e else preferred if y<p else 4-preferred
            events.append((i,target,int(w>=.5)))
        events = tuple(events)
        scores = {}
        record = dict(cell=cell,index=r,mirror=mirror,raw_sha256=checksum)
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
            for n,row in enumerate(run(initial,mode,events,absence_possible=e>0)):
                guard()
                i,j,_ = events[n]
                check(row.source==i and row.phase==counts[i]%4 and row.hit==(row.choice==j)
                      and row.present==(j is not None))
                counts[i]+=1
                if row.phase%2:
                    check(row.choice==row.phase)
                if mode=="infer" and e>0:
                    check(row==scores["positive"][n])
                elif mode=="balanced" and row.phase%2==0:
                    check(row.choice==1+row.phase)
                elif mode=="cut" and row.phase%2==0:
                    check(row.choice==1)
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
        diff = {m:record["flow"]["main"]["total"]-record[m]["main"]["total"]
                for m in ("positive","infer")}
        check(len({record[m]["main"]["search_hits"] for m in MODES})==1)
        record.update(diff=diff,resources=guard())
        with (OUT/"rows.jsonl").open("a",encoding="utf8") as f:
            print(json.dumps(record,allow_nan=False),file=f)
        if count%64==0:
            print(count,guard(),flush=True)
    check(len(seen)==1120)


CELLS = ((.75,0,256),(.75,.25,256),(.90,0,256),(.90,.25,256),(.50,0,32),(1,0,32))
if __name__=="__main__":
    check(Path.cwd()==ROOT and digest(DLL)==EXPECTED and not OUT.exists())
    check(all(os.environ[k]=="1" for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS")))
    prior = ROOT/"docs/pilot09"
    prior_rows = prior/"rows.jsonl"
    check(digest(prior_rows)=="ea83be35988bbfb90ad7d060877281fa0a9a5e0db55b690da76d053818c931ff")
    pilot = {json.loads(line)["raw_sha256"] for line in prior_rows.read_text().splitlines()}
    check(len(pilot)==32)
    previous = json.loads((prior/"consumed.json").read_text())
    check(all(digest(ROOT/k)==v for k,v in previous["sha256"].items()))
    files = {ROOT/k for k in previous["sha256"]}
    files.update((Path(__file__).resolve(),ROOT/"tests/research_analysis10.py",
                  ROOT/"docs/MCMKI_MECHANISCHER_NACHWEIS_07_PLAN.txt",prior_rows,prior/"consumed.json"))
    hashes = {str(f.relative_to(ROOT)):digest(f) for f in files}
    mapping = [(c,r,r>=n//2) for c,(_,_,n) in enumerate(CELLS) for r in range(n)]
    check(len(mapping)==1088 and SEED!=int(previous["root_hex"],16))
    guard()
    OUT.mkdir(exist_ok=False)
    try:
        save("consumed.json",dict(order=ID,decision="DEC-MECHANISCHERNACHWEIS-10",
             python=sys.version,numpy=np.__version__,root_hex=hex(SEED),key="(10,cell,r)",
             cells=CELLS,mapping=mapping,head=os.environ["MAIN_HEAD"],sha256=hashes))
        series(mapping,pilot)
        check(all(digest(ROOT/k)==v for k,v in hashes.items()))
        path = OUT/"rows.jsonl"
        summary = summarize(path,mapping)
        guard()
        save("analysis.json",summary)
        save("complete.json",dict(status="complete",resources=guard(),count=1088,
             hashes={f:digest(OUT/f) for f in ("consumed.json","rows.jsonl","analysis.json")}))
        print("complete",guard())
    except BaseException:
        save("failed.json",dict(error=traceback.format_exc(),peak=peak_working_set(),
                                elapsed=time.perf_counter()-start))
        raise
