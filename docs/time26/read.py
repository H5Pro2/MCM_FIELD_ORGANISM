"""Read-only input from turn25. No field imports."""
import gzip,json,time,hashlib
from collections import Counter,defaultdict
from pathlib import Path
start=time.perf_counter()
out=Path(__file__).parent
src=out.parent/'turn25'
load=lambda f:json.loads((src/f).read_text())
for name,h in load('complete.json')['hashes'].items():
    with (src/name).open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==h
order=load('manifest.json')['order']
reference=load('result.json')
arms=['base','Z','G','last','infer']
def choices(r):
    return [r['fields'][m]['choice'] for m in arms[:3]]+r['memories']
def hits(r):
    return [int(bool(r['event'][4]) and x==r['event'][2]) for x in choices(r)]
def compare(v,r):
    b,z=hits(r)[:2]
    v.update(N=1,win=int(z>b),loss=int(z<b),different=int(choices(r)[0]!=choices(r)[1]))
def episode(seq,end):
    for j,m in enumerate(arms):
        v=d['episode '+m]
        v.update(N=1,length=len(seq))
        f=[(n+1,choices(r)[j]==r['truth'][0]) for n,r in enumerate(seq) if r['phase']%2==0]
        if not f:v['noFocus']+=1
        for kind,num in [('first',1),('stable',2)]:
            t=next((a for l,(a,b) in enumerate(f) if b and (num==1 or l and f[l-1][1])),None)
            if t:
                v[kind]+=1
                v[kind+'At'+str(t)]+=1
                later=[b for a,b in f if a>t]
                v[kind+'follow']+=bool(later)
                v[kind+'lost']+=False in later
                v[kind+'wrong']=v[kind+'wrong']+later.count(False)
                v[kind+'exposure']+=len(later)
            else:v[kind+end]+=1
            for h in (4,8,16):
                if len(seq)>=h:
                    v[kind+'N'+str(h)]+=1
                    v[kind+'by'+str(h)]+=int(t is not None and t<=h)
def run(rows):
    active=False
    seq=[]
    before=Counter()
    diverged=False
    for r in rows:
        i,h,target,slot,val=r['event']
        pref,flip=r['truth']
        focus=r['phase']%2==0
        if flip:
            if seq:episode(seq,'switch')
            seq=[]
            first=set()
            stable=set()
            prev=set()
            active=True
        if i and active:seq.append(r)
        age=len(seq)
        tag='A' if not i else 'pre' if not age else '1' if age==1 else '2-4' if age<=4 else '5-8' if age<=8 else '9+'
        ch=choices(r)
        if not diverged:
            if ch[0]!=ch[1]:
                v=d['split']
                compare(v,r)
                v['at'+str(r['n']+1)]+=1
                v.update(before)
                v['priorAbs']+=bool(before['abs'])
                v['sameSourceAbs']+=bool(before['abs'+str(i)])
                v['priorX']+=bool(before['books'])
                v['C']+=bool(i)
                diverged=True
            else:
                x=r['fields']['Z']['x']
                if x:
                    before['books']+=1
                    before['amount']+=sum(x.values())
                    if not val:
                        before['abs']+=1
                        before['abs'+str(i)]+=1
        if r['n']>=64:
            if i and age:
                stage='stable' if {0,1}<=stable else 'first' if {0,1}<=first else 'other'
                compare(d['stage '+stage],r)
                compare(d['stage '+tag+' '+stage],r)
            for j,m in enumerate(arms):
                v=d[tag+' '+m]
                hit=hits(r)[j]
                diff=hit-hits(r)[0]
                v.update(N=1,absent=int(not val),F=int(focus),Fpresent=int(focus and val!=0),
                         Fhit=hit*focus,hit=hit,win=int(diff>0),loss=int(diff<0),
                         right=int(focus and ch[j]==pref))
                if j<3:
                    a=r['fields'][m]
                    q=a['q']
                    v['q']+=q[order.index([i,pref])]-q[order.index([i,4-pref])]
                    if focus:
                        gap=(a['scores'][0]-a['scores'][1])*(2-pref)
                        v['score']+=gap
                        v['absolute']+=abs(gap)
        if i and age and focus:
            now={j for j,x in enumerate(ch) if x==pref}
            stable.update(prev&now)
            first.update(now)
            prev=now
    if seq:episode(seq,'end')
    if not diverged:
        d['same']['N']+=1
        d['same'].update(before)
    for i in [0,2]:
        own=[r for r in rows if r['event'][0]==i]
        for k,r in enumerate(own):
            if r['n']<64 or r['event'][4] or not r['fields']['Z']['x']:continue
            series=any(0<=l<len(own) and not own[l]['event'][4] for l in [k-1,k+1])
            v=d['absence '+('series' if series else 'single')]
            v['books']+=1
            v['X']+=sum(r['fields']['Z']['x'].values())
            for l in range(k+1,len(own)):
                z=own[l]
                if z['phase']%2:continue
                flip=any(t['truth'][1] for t in own[k+1:l+1])
                for w in [v,d['next '+str(int(series))+' '+str(int(flip))]]:
                    compare(w,z)
                    w['lag'+str(l-k)]+=1
                    w['outer']+=z['n']-r['n']
                    w['out']+=not z['event'][4]
                    w['flip']+=flip
                    for j,m in enumerate(arms[:2]):
                        w[m+'right']+=choices(z)[j]==z['truth'][0]
                break
            else:v['end']+=1

result=[]
with gzip.open(src/'rows.jsonl.gz','rt') as f:
    for cell in range(4):
        d=defaultdict(Counter)
        for k in range(128):
            rows=[json.loads(next(f)) for n in range(320)]
            assert all(r['key']==[25,cell,k] and r['n']==n for n,r in enumerate(rows))
            run(rows)
        for m in arms:
            ref=reference[cell]['totals'][m]
            for t,labels in [('A',['A']),('C',['pre','1','2-4','5-8','9+'])]:
                assert sum(d[l+' '+m]['hit'] for l in labels)==ref[t+'hit']
        assert sum(d['absence '+a]['books'] for a in ('single','series'))==[0,6010,0,6005][cell]
        result.append(d)
    assert not f.readline()
with (out/'tables.json').open('x') as f:json.dump(result,f,allow_nan=False)
print(time.perf_counter()-start)
