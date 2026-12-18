from pathlib import Path
import json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('audit')
plans=read(root/'matrix.json')['plan']
result={}
total=0
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
    rows,copies=read(p)
    seq=plans[p.stem[-1]]
    total+=len(rows)+len(copies)
    free=[]
    for t,(r,(j,v)) in enumerate(zip(rows,seq,strict=True)):
        check(r['hit']==bool(r['y']) and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
        if t:check(r['before']==rows[t-1]['after'])
        if t%2==0 and any(v):free.append(t)
        if r['mem'] is not None:
            trail,s,d,u,b=r['mem']
            if t:check(rows[t-1]['post']==r['mem'])
            post=r['mem'].copy()
            if t%2:
                if r['hit']:post[0]=(trail+[r['x']])[-2:]
            elif len(trail)==2:
                i=1 if trail[0]==trail[1] else 2
                if r['hit']:
                    post[i]=trail[1]*(r['site']-2)
                    post[i+2]=0
                elif post[i]:post[i+2]=1-post[i+2]
            check(post==r['post'])
    if copies:check(copies['back']==rows[18])
    result[p.stem]=dict(total=sum(r['hit'] for r in rows),search=sum(r['hit'] for r in rows[1::2]),
        blocks=[sum(rows[t]['hit'] for t in free[k:k+4]) for k in range(0,16,4)],
        misses=[t for t in free if not rows[t]['hit']],choices=''.join(str(rows[t]['site']) for t in free),
        copies={k:[r['site'],r['hit']] for k,r in copies.items()})
check(total==238)
