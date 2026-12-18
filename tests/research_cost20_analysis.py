"""Read-only inputs from completed cost study. No sampling."""
import hashlib
import json
import math
from pathlib import Path
from statistics import variance

P = Path('docs/cost20')


def verify(path,h):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=h:
        raise ValueError(path)


def describe(rows,window,cells):
    data = [r for r in rows if r['key'][1] in cells]
    a = [r[window] for r in data]
    n = sum(x['n'] for x in a)
    out = dict(n=n,peak=max(x['peak'] for x in a))
    for m in ('fair','both'):
        v = {k:sum(x[m][k] for x in a) for k in ('hits','run','control','integrations')}
        v.update(rate=v['hits']/v['run'],ms=v['run']*1000/n)
        out[m]=v
    b,f = out['both'],out['fair']
    ratio = b['hits']/f['hits']
    cost = b['run']/f['run']
    eff = ratio/cost
    influence = {}
    for r,x in zip(data,a):
        z = sum(sign*x[m][k]/out[m][k] for m,k,sign in
                [('both','hits',1),('fair','hits',-1),('both','run',-1),('fair','run',1)])
        influence.setdefault((r['key'][1],r['mirror']),[]).append(z*len(data))
    se = math.sqrt(sum(variance(g)/16 for g in influence.values()))/len(influence)
    factor = math.exp(2.13145*se)
    out.update(efficiency=eff,low=eff/factor,high=eff*factor,log_se=se,
               extra=cost-1,allowed=ratio-1,
               with_control=ratio*(f['run']+f['control'])/(b['run']+b['control']),
               crossing_ms=(b['ms']-ratio*f['ms'])/(ratio-1) if ratio!=1 else None)
    if window=='main':
        old = sum([38654,28393,45084,33557][j] for j in cells)/sum(
                  [37399,27368,42831,31603][j] for j in cells)
        out.update(projected=old/cost,historical_allowed=old-1,
                   projected_crossing_ms=(b['ms']-old*f['ms'])/(old-1))
    return out


if __name__=='__main__':
    if (P/'failed.txt').exists():
        raise ValueError('Blocked')
    complete=json.loads((P/'complete.json').read_text())
    for name,h in complete['hashes'].items():
        verify(P/name,h)
    manifest=json.loads((P/'manifest.json').read_text())
    for name,h in manifest['hashes'].items():
        verify(Path(name),h)
    rows=list(map(json.loads,(P/'rows.jsonl').read_text().splitlines()))
    if [r['key'] for r in rows]!=manifest['keys'] or len(set(r['raw'] for r in rows))!=128:
        raise ValueError('Series')
    out={w:[describe(rows,w,g) for g in ([0],[1],[2],[3],range(4))] for w in ('early','main')}
    with (P/'analysis.json').open('x') as log:
        json.dump(out,log,allow_nan=False,indent=2)
    for w,groups in out.items():
        for v in groups:
            print(w,*(round(v[k]*100,3) for k in ('extra','allowed','efficiency','low','high','with_control')),
                  round(v['crossing_ms'],4),round(v.get('projected',0)*100,3),round(v.get('projected_crossing_ms',0),4))
        print(groups[-1])
    print(complete)
