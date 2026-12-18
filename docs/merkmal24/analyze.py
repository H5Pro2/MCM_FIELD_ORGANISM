"""Read-only analysis of historical link arms. Run from workspace."""
from pathlib import Path
import math,statistics,hashlib,gzip,json,time
from collections import defaultdict,Counter
start=time.perf_counter()
P=Path('docs/merkmal21')
O=Path(__file__).parent
def sha(data):return hashlib.sha256(data).hexdigest()
for line in (P/'SHA256.txt').read_text().splitlines():
    h,name=line.split()
    with (P/name).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
def get(path):return json.loads(Path(path).read_bytes())
assert len(get(P/'primary.json'))==8
sec=get(P/'secondary.json')
assert len(get(P.parent/'merkmal23/analysis.json'))==384
groups=defaultdict(list)
records=[]
with (P/'blocks.gz').open('rb') as f:
    for line in (P/'index.jsonl').read_text().splitlines():
        key,pos,size,h,z=json.loads(line)
        if len(key)==7 and key[-1]!='link':continue
        f.seek(pos)
        blob=f.read(size)
        assert sha(blob)==z
        data=gzip.decompress(blob)[:-1]
        assert sha(data)==h
        if len(key)==6:
            current=key
            seq=json.loads(data)
            continue
        assert key[:-1]==current
        cell,j,a,b,E,n=current
        rows,report=json.loads(data)
        assert len(rows)==len(seq)==320
        levels=Counter();last={};amount=Counter();eligible=[];first=None;marks=0
        for k,((path,(u,v),ab,noise,sw),(i,x,p,d,y,g,pre,post,*_)) in enumerate(zip(seq,rows)):
            if 'X' not in path:
                assert not g
                continue
            e=int('Z' in path)
            idx=i,e
            check=bool(k%2==0 and x and p)
            trigger=check and levels[idx]==2
            if check:
                assert idx in last and i==j and x==u and p*x*pre[e]>0 and d==(2-i)*p
                assert y==(v if p==v else 0)
                lag=k-last[idx];cnt=amount[idx]
                band=1+(cnt>=2)+(cnt>=5)+(cnt>=10)
                exact=(k%4,band,lag)
                broad=(k%4,band,1+(lag>8)+(lag>16)+(lag>32))
                gain=0 if not v else -1 if y else 1
                wrong=int(p*x!=ab[e])
                eligible.append((exact,broad,gain,wrong))
                if trigger:
                    marks+=1
                    if first is None:
                        first=len(eligible)-1
                        role='N' if cell=='N' else 'E' if path in (E,E[::-1]) else 'F'
                        changes=sum(evt[4] for evt in seq[last[idx]+1:k+1]) if role=='E' else 0
                        q=next((t for t in range(k+1,320) if rows[t][5] and int('Z' in seq[t][0])==e),320)
                        later=next((t for t in range(k+1,q) if t%2==0 and 'X' not in seq[t][0] and rows[t][0]==i and all(seq[t][1])),None)
                        records.append(dict(key=current,k=k,order=first+1,path=path,role=role,lag=lag,count=cnt,
                            wrong=wrong,gain=gain,switch=bool(sw),changes=changes,noise=noise[e],otherNoise=noise[1-e],
                            nextPair=q if q<320 else None,later=later,laterHit=None if later is None else bool(rows[later][4]),
                            otherKnown=bool(pre[1-e]),D=abs(pre[e])))
            if trigger or x*y:levels[idx]=0
            elif check and not y:levels[idx]+=1
            if x*y:
                assert g>0
                last[idx]=k;amount[idx]+=1
        groups[cell].append((eligible,first,marks))
assert len(groups)==3
def interval(mu,se):
    return [round(x,6) for x in (mu,mu-1.96*se,mu+1.96*se)]
def paired(v):
    return interval(statistics.mean(v),statistics.stdev(v)/math.sqrt(len(v)))
def contrast(group,outcome):
    pool=defaultdict(Counter)
    for i,(cand,first,_) in enumerate(group):
        for v in cand:
            pool[v[0]][i,0]+=1
            pool[v[0]][i,1]+=v[outcome]
    total={k:(sum(y for (_,a),y in c.items() if a==0),sum(y for (_,a),y in c.items() if a==1)) for k,c in pool.items()}
    w=[];aa=[];bb=[];cc=[];multi=[];supported=[]
    for i,(cand,first,_) in enumerate(group):
        if first is None:continue
        event=cand[first]
        w.append(event[outcome])
        aa.append(statistics.mean(v[outcome] for v in cand[:16]))
        matches=[v[outcome] for v in cand if v[1]==event[1]]
        bb.append(statistics.mean(matches))
        if len(matches)>1:multi.append(event[outcome]-bb[-1])
        k=event[0];n,t=total[k]
        if n>pool[k][i,0]:
            supported.append((i,k,event[outcome]))
            cc.append(event[outcome]-t/n)
    def loo(drop):
        values=[]
        for i,k,x in supported:
            if i==drop:continue
            n,t=total[k]
            values.append(x-(t-pool[k][drop,1])/(n-pool[k][drop,0]))
        return statistics.mean(values)
    jack=[loo(i) for i in range(len(group))]
    return dict(mean=statistics.mean(w),A=statistics.mean(aa),B=statistics.mean(bb),
                diffA=paired([x-y for x,y in zip(w,aa)]),diffB=paired([x-y for x,y in zip(w,bb)]),
                multi=len(multi),diffMulti=paired(multi) if len(multi)>1 else None,
                support=len(cc),diffC=interval(statistics.mean(cc),statistics.pstdev(jack)*math.sqrt(len(jack)-1)))
results={}
for cell,G in groups.items():
    assert len(G)==sec[cell+'_link']['summary']['runs']
    V=[v for v in records if v['key'][0]==cell]
    res=results[cell]=dict(n=len(G),trigger=len(V),eligible=sum(len(g) for g,_,_ in G),marks=sum(t for _,_,t in G),
        costA=sum(min(16,len(g))/16 for g,_,_ in G),net=contrast(G,2),risk=contrast(G,3),median=statistics.median(v['k'] for v in V))
    res['Acounts']=[sum(sum(v[2]==x for v in g[:16])/16 for g,_,_ in G) for x in (1,-1,0)]
    res['AallNet']=sum(sum(v[2] for v in g[:16])/16 for g,_,_ in G)
    for role in sorted({v['role'] for v in V}|{'all'}):
        R=[v for v in V if role=='all' or v['role']==role]
        res[role]=dict(n=len(R),wrong=sum(v['wrong'] for v in R),gain=Counter(v['gain'] for v in R),
            changes=Counter(v['changes'] for v in R),atSwitch=sum(v['switch'] for v in R),noise=sum(v['noise'] for v in R),
            later=Counter((str(v['gain'])+'/'+str(v['laterHit'])) for v in R),
            joint=Counter(str((bool(v['changes']),v['noise'],v['wrong'],v['gain'])) for v in R))
    print(cell,{k:v for k,v in res.items() if k not in ('all','E','F','N')})
    for k in ('all','E','F'):
        if k in res:print(k,{x:y for x,y in res[k].items() if x!='joint'})
for name,obj in [('first.json',records),('summary.json',results)]:
    with (O/name).open('x') as out:json.dump(obj,out,separators=(',',':'),allow_nan=False)
print(time.perf_counter()-start)
