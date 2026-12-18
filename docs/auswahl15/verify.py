from pathlib import Path
import math,json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
main,tail=read(root/'matrix.json')['plan']
prefix=[]
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
    rows,child=read(p)
    check(len(rows)==17 and len(child)==3)
    prefix.append([[r[k] for k in ('level','phase','site','d','x','y')] for r in rows[:6]])
    out={}
    for mode,path,events in [('main',rows,main),('control',rows[:14]+child,main[:14]+tail)]:
        splits={}
        for t,(r,(_,l,j,v)) in enumerate(zip(path,events,strict=True)):
            check(r['phase']==t%4 and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
            if t:check(r['before']==path[t-1]['after'] and r['mem']==path[t-1]['post'])
            trail,w=r['mem']
            new,q=r['post']
            check(new==([1 if l>.15 else -1]+trail)[:2])
            expect=w.copy()
            if r['hit'] and len(trail)==2:
                z=48*(r['site']-2)
                if name=='new.json':
                    i=int(trail[0]!=trail[1])
                    expect[i]=round((w[i]+z*trail[0])/4)
                else:expect=[round((a+z*x)/4) for a,x in zip(w,trail)]
            check(expect==q)
            if t in (6,16):
                def diff(row):
                    a,b=row['before']['edges'][:2]
                    check(a[:2]==[0,1] and b[:2]==[0,3])
                    return (b[2]-a[2])*1e5
                prev=path[t-1]
                old=math.exp(-.3)*diff(prev)
                fresh=(prev['gain'][1][0]-prev['gain'][0][0])*1e5
                check(abs(diff(r)-old-fresh)<1e-12)
                splits[str(t)]=[old,fresh,diff(r),r['gap'],r['site'],r['hit']]
        out[mode]=dict(hits=sum(r['hit'] for r in path),suffix=sum(r['hit'] for r in path[14:]),splits=splits,
            ties=[i for i,r in enumerate(path) if r['tie']!='clear'],min_grad=min(min(r['grad']) for r in path),
            spread=max(max(r['grad'])/min(r['grad'])-1 for r in path),
            admit=min(min(r['offers'][-1].values()) for r in path))
    result[name]=out
result['same']=prefix[0]==prefix[1]
