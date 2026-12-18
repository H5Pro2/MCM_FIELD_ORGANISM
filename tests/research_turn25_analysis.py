import hashlib,json,math,statistics as st
from collections import Counter,defaultdict
from pathlib import Path
def critical(df):
    # Integrate the symmetric Student density from 0 to t by Simpson quadrature.
    scale = math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    lo,hi = 0.,6.
    for _ in range(48):
        x = (lo+hi)/2
        h = x/512
        area = scale*h/3*math.fsum((1 if i in (0,512) else 2+2*(i%2))*
                                  (1+(i*h)**2/df)**(-(df+1)/2) for i in range(513))
        if area<(1-.05/8)/2:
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



import gzip


def analyze(out,manifest,guard):
    arms=('base','Z','G','last','infer')
    results=[]
    order=manifest['order']
    with gzip.open(out/'rows.jsonl.gz','rt') as log:
        for j in range(4):
            totals={m:Counter() for m in arms}
            runs=[]
            for k in range(128):
                age=None
                counts={m:Counter() for m in arms}
                for n in range(320):
                    row=json.loads(next(log))
                    if row['key']!=[25,j,k] or row['n']!=n:
                        raise ValueError('ordering')
                    i,h,target,slot,d=row['event']
                    pref,flip=row['truth']
                    if flip:
                        age=0
                    if i and age is not None:
                        age+=1
                    if n<64:
                        continue
                    group='A' if not i else 'C'
                    when='before' if age is None else 'early' if age<=4 else 'late'
                    for m,choice in zip(arms,[row['fields'][m]['choice'] for m in arms[:3]]+row['memories'],strict=True):
                        v=counts[m]
                        hit=int(choice==target and d!=0)
                        tags=[group,'search' if row['phase']%2 else 'focus']
                        if i:
                            tags.append(when)
                        if flip: tags.append('flip')
                        if target!=pref: tags.append('deviation')
                        if not d: tags.append('absence')
                        tags.append('joint'+str(int(flip))+str(int(target!=pref))+str(int(not d)))
                        for tag in tags:
                            v[tag]+=1
                            v[tag+'hit']+=hit
                            v[tag+'present']+=int(d!=0)
                        if m in arms[:3]:
                            f=row['fields'][m]
                            x=sum(f['x'].values())
                            for tag in tags:
                                v[tag+'X']+=x
                                v[tag+'books']+=int(x>0)
                            v['R']+=sum(f['R'])
                            v['free']+=sum(f['free'])/4
                            if i:
                                v['reserve']+=f['q'][order.index([2,pref])]-f['q'][order.index([2,4-pref])]
                                v['gap']+=abs(f['scores'][0]-f['scores'][1])
                rates={m:v['Chit']/v['C'] for m,v in counts.items()}
                runs.append(dict(k=k,mirror=k>=64,rates=rates,diff={m:rates[m]-rates['base'] for m in arms[1:]}))
                for m in arms:
                    totals[m].update(counts[m])
                guard()
            tests={m:paired(runs,m) for m in ('Z','G')}
            for r in tests.values():
                r['pass']=r.get('low',-1)>(0 if j>=2 else -.5)
            results.append(dict(cell=j,tests=tests,totals=totals,runs=runs))
        if log.readline():
            raise ValueError('excess data')
    return results
