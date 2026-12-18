import json,hashlib
from pathlib import Path
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def summary(rows):
    r=rows[-1]
    return [len(rows),sum(bool(v['y']) for v in rows),r['site'],r['gap'],r['y']]
result={}
total=0
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError(name)
    log,arms=read(p)
    key=p.stem[2:]
    out={'main':summary(log)}
    total+=len(log)
    for k,v in arms.items():
        total+=len(v)
        out[k]=summary(v)
    if arms:
        if arms['back']!=log[2:]:raise ValueError('copy')
    else:
        out['old']=summary(read(root.parent/('auswahl'+key[:2])/('field_'+key[2:]+'.json'))[0])
    result[p.stem]=out
if total!=254:raise ValueError(total)
