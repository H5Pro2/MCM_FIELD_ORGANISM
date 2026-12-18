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
        if area<(1-.05/6)/2:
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




P=Path('docs/shift22')
def analyze(records):
    rates=[]
    counts=defaultdict(Counter)
    for record in records:
        age=None
        corrected=set()
        ctot=Counter()
        for n,r in enumerate(record['rows']):
            i,pref,flip,target,phase,*rest=r
            choices=rest[:3]
            q1,q3,s1,s3=rest[3:]
            if flip:
                counts['episodes']['changes']+=1
                if age is not None:
                    counts['episodes']['closed']+=1
                    for j in range(3):
                        counts['episodes'][str(j)]+=int(j not in corrected)
                age=0
                corrected.clear()
            if i==2 and age is not None:
                age+=1
            if i==2 and phase%2==0 and age is not None:
                for j,v in enumerate(choices):
                    if v==pref and (j or s1!=s3):
                        corrected.add(j)
            if n<64:
                continue
            tags=['all','C' if i else 'A','search' if phase%2 else 'focus']
            if i:
                tags+=['Csearch' if phase%2 else 'Cfocus',
                       'age'+('none' if age is None else str(min(age,9))),
                       ('switch' if flip else 'noSwitch')+('Exception' if target!=pref else 'Regular')]
                if age and age<=4:
                    tags+=['adapt']
                ctot['n']+=1
                for j,v in enumerate(choices):
                    ctot[j]+=int(v==target)
            for tag in tags:
                g=counts[tag]
                g['n']+=1
                for j,v in enumerate(choices):
                    g[str(j)]+=int(v==target)
                if i:
                    sign=1 if pref==1 else -1
                    g['q']+=sign*(q1-q3)
                    g['margin']+=sign*(s1-s3)
                    g['gap']+=abs(s1-s3)
        rates.append(dict(mirror=record['mirror'],rates=[ctot[j]/ctot['n'] for j in range(3)],
            diff={str(j):(ctot[0]-ctot[j])/ctot['n'] for j in (1,2)}))
    return dict(primary=[paired(rates,str(j)) for j in (1,2)],
                means=[st.mean(r['rates'][j] for r in rates) for j in range(3)],counts=counts,rates=rates)


if __name__=='__main__':
    assert not (P/'failed.txt').exists()
    for name,h in json.loads((P/'complete.json').read_text())['hashes'].items():
        assert hashlib.sha256((P/name).read_bytes()).hexdigest()==h
    manifest=json.loads((P/'manifest.json').read_text())
    for name,h in manifest['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h
    with (P/'rows.jsonl').open() as f:
        out=[]
        seen=set()
        for j in range(3):
            block=[]
            for k in range(128):
                r=json.loads(next(f))
                assert r['key']==[22,j,k] and r['raw'] not in seen and len(r['rows'])==320
                seen.add(r['raw'])
                block.append(r)
            out.append(analyze(block))
            del block
        assert not f.read()
    with (P/'analysis.json').open('x') as log:
        json.dump(out,log,allow_nan=False)
