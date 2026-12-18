from pathlib import Path
import json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
matrix=read(root/'matrix.json')['plan']
files=read(root/'measured.json')['files']
count=0
for name,h in files.items():
    path=root/name
    check(hashlib.sha256(path.read_bytes()).hexdigest()==h)
    rows=read(path)
    count+=len(rows)
    copy=name.startswith('copy')
    if not copy and len(rows)==129:continue
    if copy:
        arm='local'
        seq=matrix['ppde']
        offset=int(name[4:7])+1-len(rows)
    else:
        arm=path.stem[:-4]
        seq=matrix[path.stem[-4:]]
        prefix=path.stem[:-2]+'.json'
        check(prefix in files and len(rows)==32)
        rows=read(root/prefix)+rows
        check(len(rows)==161)
        offset=0
    out=dict(n=len(rows),hits=sum(r['hit'] for r in rows),exact=[],near=[],test={},reads={})
    for k,r in enumerate(rows):
        t=k+offset
        _,l,j,v=seq[t]
        check(r['phase']==t%4 and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
        if k:check(r['before']==rows[k-1]['after'] and r['mem']==rows[k-1]['post'])
        if r['tie']!='clear':out[r['tie']].append(t)
        w,ids,cells,pool,p=json.loads(json.dumps(r['mem']))
        if r['hit']:
            p=0
            if t%2:w=(w+[int(abs(r['y']))])[-2:]
            else:
                i=w[0]-2
                if w[1] not in ids:ids.append(w[1])
                col=ids.index(w[1])
                cells[col][i]=2-r['site']
                check(r['raw']['write']==[i,col,2-r['site']])
        elif not t%2:p=1-p
        if arm!='single':
            for n,key in enumerate((-1,1)):
                vals=[z for x,z in zip(*cells) if x==key and z]
                pool[n]=2 if arm!='fixed' and len(set(vals))>1 else (vals or [0])[0]
        check(r['post']==[w,ids,cells,pool,p])
        if t in (126,128,142,144,158,160):out['test'][t]=[r['site'],int(r['hit']),r['gap'],pool]
        if t in (125,141,157):out['reads'][t]=[r['raw']['source'],r['raw']['value'],w,p,cells[1][w[0]-2]]
    out.update(search=sum(r['hit'] for r in rows if r['phase']%2),minG=min(min(r['grad']) for r in rows),
        spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in rows),
        admit=min(min(r['offers'][-1].values()) for r in rows))
    result[name]=out
check(count==3098 and len(files)==54 and len(result)==38)
