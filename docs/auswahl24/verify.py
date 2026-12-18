from pathlib import Path
import json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
matrix=read(root/'matrix.json')['plan']
for name,h in read(root/'measured.json')['files'].items():
    path=root/name
    check(hashlib.sha256(path.read_bytes()).hexdigest()==h)
    rows=read(path)
    group=name.startswith('group')
    copy=int(name[-6]) if 'copy' in name else 0
    offset=[0,157,157,158,158][copy]
    seq=matrix['IU' if copy else path.stem[5 if group else 6:]]
    out=dict(n=len(rows),hits=sum(r['hit'] for r in rows),exact=[],near=[],writes=[],offers=[],blocked=[])
    for k,r in enumerate(rows):
        t=k+offset
        _,l,j,v=seq[t]
        if copy==4 and t!=159:j,v=1,([-1,1] if t==158 else [1,-1])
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
                out['writes'].append([t,i,col,2-r['site']])
        elif not t%2:p=1-p
        if group:
            for n,key in enumerate((-1,1)):
                vals={z for x,z in zip(*cells) if x==key and z}
                pool[n]=2 if len(vals)==2 else sum(vals)
                if pool[n]==2:out['blocked'].append([t,key])
        check(r['post']==[w,ids,cells,pool,p])
        if not t%2 and v[1]:out['offers'].append([t,r['site'],int(r['hit']),r['gap']])
    out.update(search=sum(r['hit'] for r in rows if r['phase']%2),minG=min(min(r['grad']) for r in rows),
        spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in rows),
        admit=min(min(r['offers'][-1].values()) for r in rows),partial=sum(r['hit'] for r in rows[:159]))
    result[name]=out
