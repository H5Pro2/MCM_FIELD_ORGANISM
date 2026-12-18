from pathlib import Path
import json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
paths={}
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
    rows=read(p)
    paths[p.stem]=rows
    for i,r in enumerate(rows):
        if i:check(rows[i-1]['after']==r['before'] and rows[i-1]['post']==r['mem'])
        if not r['hit']:check(r['post'][1]==r['mem'][1])
        if r['phase']%2==0:check(r['site']==(3 if r['gap']>0 else 1))
    result[p.stem]=dict(hits=sum(r['hit'] for r in rows),sites=[r['site'] for r in rows],
        gaps=[r['gap'] for r in rows],minG=min(min(r['grad']) for r in rows),
        spread=max(max(r['grad'])/min(r['grad'])-1 for r in rows),
        maxQ=max(sum(e[2] for e in r['before']['edges'][:2])*1e5 for r in rows),
        admit=min(min(r['offers'][-1].values()) for r in rows))
check([len(paths[k]) for k in ('common','old','new','loss','cut')]==[7,6,6,4,2])
for a,b,i in [('common','old',-1),('common','new',-1),('new','loss',1),('new','cut',3)]:
    check(paths[a][i]['after']==paths[b][0]['before'] and paths[a][i]['post']==paths[b][0]['mem'])
