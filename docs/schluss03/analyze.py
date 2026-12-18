import gzip,hashlib,json,shutil
from collections import defaultdict,Counter
from pathlib import Path
P=Path(__file__).parent
def get(s):return json.loads((P/(s+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
assert get('complete')['count']==115200
for k,v in get('complete')['hashes'].items():assert sha((P/k).read_bytes())==v
for k,v in get('consumed')['hashes'].items():assert sha(Path(k).read_bytes())==v
A=['link','last','major','rate','search']
C=defaultdict(Counter)
def cal(h,label,z,y):
    i=label+str(min(4,int(z*5)))
    h[i+'n']+=1;h[i+'sum']+=z;h[i+'yes']+=y
    h[label+'sse']+=(z-y)**2
    h[label+'n']+=1
def audit(key,seq,arm,rows):
    w,j,a,b=key
    for k,(event,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),ab,(I,J),sw=event
        i,x,p,d,y,g,pre,post,L,f,scores,stats,commit=row
        R=a*b*(-1 if I!=J else 1)
        last,major,n,h,m,l,s=stats
        assert not sw and ab==[a,b]
        if 'X' not in path and u*v:assert u*v==R
        for label,(pred,slot) in zip(A if arm=='link' else [arm],commit,strict=True):
            hit=int(bool(i==j and v and slot==(2-i)*v))
            if label==arm:assert hit==bool(y)
            name=w+'/'+(label if label==arm else 'passive-'+label)
            for part in ('all','early' if k<64 else 'late','site'+str(j),path,'searchPhase' if k%2 else 'focus'):
                t=C[name+'/'+part]
                t['all']+=1;t['hits']+=hit
                t['differentSlot']+=slot!=d;t['differentPred']+=p!=pred
                if 'X' in path:
                    t['direct']+=hit
                    continue
                t['offers']+=1;t['indirect']+=hit
                if not x:continue
                t['visible']+=1
                t['abstain']+=not pred
                t['wrong']+=bool(pred and x*pred!=R)
                t['loss2']+=1 if not pred else 2*int(pred*x!=R)
                q=x*(2-i)*slot
                tag='plus' if q==1 else 'minus'
                t[tag+'N']+=1;t[tag+'H']+=hit
                if label!=arm:continue
                target=int(R==1)
                ok=bool(n*m and h+l)
                z=h*m/(h*m+l*n) if ok else .5
                t['empty']+=not ok
                cal(t,'norm',z,target)
                if ok:cal(t,'supported',z,target)
                cal(t,'raw',h/(h+l) if h+l else .5,target)
                t['rawEmpty']+=not (h+l)
                N,H=(n,h) if q==1 else (m,l)
                if N:cal(t,'slot',H/N,hit)
                else:t['slotEmpty']+=1
with gzip.open(P/'rows.gz','rb') as f:
    it=iter(get('blocks'))
    def read():
        b=next(f)
        assert sha(b[:-1])==next(it)
        return json.loads(b)
    for key in get('matrix'):
        lab,digest,seq=read()
        assert key==lab and len(seq)==320
        for arm in A:
            lab,name,rows=read()
            assert lab==key and name==arm
            audit(key,seq,arm,rows)
    assert next(f,None) is None and next(it,None) is None
for name,t in C.items():
    for a,b in [('indirect','offers'),('loss2','visible'),('plusH','plusN'),('minusH','minusN')]+[(s+'sse',s+'n') for s in ('norm','raw','supported','slot')]:
        if t[b]:t[a+'Rate']=t[a]/t[b]/(2 if a=='loss2' else 1)
    if name.endswith('/all'):
        assert t['all']==2560
        print(name,*[t[x] for x in 'hits indirect offers visible wrong abstain loss2Rate plusN plusH minusN minusH empty normsseRate rawsseRate slotsseRate differentSlot'.split()])
data=json.dumps(C,separators=(',',':'),allow_nan=False).encode()
assert shutil.disk_usage(P).free>len(data)+2**20 and sum(p.stat().st_size for p in P.iterdir())+len(data)<15*2**20
with (P/'analysis.json').open('xb') as f:assert f.write(data)==len(data)
assert (P/'analysis.json').read_bytes()==data
