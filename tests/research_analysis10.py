"""Read completed paired rows. No sampling."""
import json
import math
import statistics as st

from tests.research_comparison import MODES


def critical(df):
    # Integrate the symmetric Student density from 0 to t by Simpson quadrature.
    scale = math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    lo,hi = 0.,6.
    for _ in range(48):
        x = (lo+hi)/2
        h = x/512
        area = scale*h/3*math.fsum((1 if i in (0,512) else 2+2*(i%2))*
                                  (1+(i*h)**2/df)**(-(df+1)/2) for i in range(513))
        if area<.99375/2:
            lo=x
        else:
            hi=x
    return (lo+hi)/2


def paired(rows,mode):
    groups = [[100*r['diff'][mode] for r in rows if r['mirror']==flag]
              for flag in (False,True)]
    mean = sum(map(st.mean,groups))/2
    v = [st.variance(g)/len(g) for g in groups]
    se = math.sqrt(sum(v))/2
    result = dict(mean=mean,sd=st.stdev(sum(groups,[])),stratum_sd=list(map(st.stdev,groups)),
                  se=se,decision='open',equivalent=False)
    if se:
        df = sum(v)**2/sum(a*a/(len(g)-1) for a,g in zip(v,groups))
        t = critical(df)
        low,high = mean-t*se,mean+t*se
        result.update(df=df,t=t,low=low,high=high,equivalent=low>-.5 and high<.5,
                      decision='better' if low>0 else 'worse' if high<0 else 'open')
    return result


def describe(rows,window):
    out = {}
    for mode in MODES:
        counts = {key:sum(r[mode][window][key] for r in rows)
                  for key in ('present','hits','focuses','focus_hits','search_hits')}
        n = len(rows)*(64 if window=='early' else 256)
        counts.update(n=n,total=counts['hits']/n,
                      conditional=counts['hits']/counts['present'] if counts['present'] else None)
        out[mode]=counts
    return out


def summarize(path,mapping):
    with path.open() as f:
        data = [json.loads(line) for line in f]
    if [(r['cell'],r['index'],r['mirror']) for r in data]!=mapping:
        raise ValueError("Invalid run manifest")
    out = []
    for c in range(6):
        rows = [r for r in data if r['cell']==c]
        result = {k:{w:describe(group,w) for w in ('early','main')}
                  for k,group in [('both',rows),('direct',[r for r in rows if not r['mirror']]),
                                  ('mirror',[r for r in rows if r['mirror']])]}
        if c<4:
            result['primary']={m:paired(rows,m) for m in ('positive','infer')}
        result['technical']={}
        for m in ('flow','balanced','cut'):
            result['technical'][m]=dict(max_error=max(r[m]['max_error'] for r in rows),
                min_free=min(r[m]['min_free'] for r in rows),
                min_gap=min((r[m]['min_gap'] for r in rows if r[m]['min_gap']),default=None),
                ties=sum(r[m]['ties'] for r in rows))
        out.append(result)
    return out
