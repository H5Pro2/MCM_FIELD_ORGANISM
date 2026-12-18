import json,hashlib
from pathlib import Path
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
total=0
m=read(root/'matrix.json')['plan']
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
    rows,arms=read(p)
    seq=m[p.stem[2:]]
    total+=len(rows)+sum(map(len,arms.values()))
    for t,(r,(_,l,j,v)) in enumerate(zip(rows,seq,strict=True)):
        check(r['phase']==t%4 and r['hit']==bool(r['y']) and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
        if t:check(rows[t-1]['after']==r['before'] and rows[t-1]['post']==r['mem'])
        if arms:
            old,q=r['mem']
            new,w=r['post']
            check(new==([1 if l>.15 else -1]+old)[:2])
            check(w==([round((a+48*(r['site']-2)*x)/4) for a,x in zip(q,old)] if len(old)==2 and r['hit'] else q))
        if t%2==0:check(r['site']==(3 if r['gap']>0 else 1))
    if arms:check(arms['back']==rows[37:39])
    def hits(ts):return sum(rows[t]['hit'] for t in ts)
    def brief(r):return [r['site'],r['hit'],r['gap']]
    ext=[]
    for eq in (True,False):
        ts=[t for t in range(50,62) if (seq[t-1][1]==seq[t-2][1])==eq]
        ext.append([len(ts),hits(ts),hits([t for t in ts if t%2==0])])
    result[p.stem]=dict(total=hits(range(50)),search=hits(range(1,50,2)),
        first=[next((t for t in range(i,i+16) if rows[t]['hit']),None) for i in (2,18,34)],
        primary=[brief(rows[t]) for t in (16,32,48)],tail=ext,
        branches={k:[brief(r) for r in v] for k,v in arms.items()})
check(total==532)
