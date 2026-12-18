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
    if name.startswith('both'):check(all(r['equal'] for r in rows))
check(count==4492 and len(files)==94)
for key,seq in matrix.items():
    paths={}
    out={}
    for arm in ('local','single','fixed'):
        tree='single' if arm=='single' else 'both'
        names=[tree+'_'+key[:n]+'.json' for n in range(5)]
        if tree=='both':names.append(arm+'_'+key+'.json')
        rows=[]
        for name in names:
            check(name in files)
            rows.extend(read(root/name))
        paths[arm]=rows
        stats=dict(parts=names,hits=sum(r['hit'] for r in rows),exact=[],near=[],primary=[],second=[],blocked=[],reads=[],passive=0)
        w=[]
        ids=[]
        cells=[[0]*6 for _ in range(2)]
        p=0
        for t,(r,(_,l,j,v)) in enumerate(zip(rows,seq,strict=True)):
            check(r['phase']==t%4 and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
            if t:check(r['before']==rows[t-1]['after'] and r['mem']==rows[t-1]['post'])
            if r['tie']!='clear':stats[r['tie']].append(t)
            if t in (158,174,190):
                check(cells[1][w[0]-2]==0 and w[1]==ids[1])
                stats['reads'].append([t,rows[t-1]['raw']['source'],r['site'],r['gap']])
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
            groups=[[z for x,z in zip(*cells) if x==sign and z] for sign in (-1,1)]
            pool=[] if arm=='single' else [2 if arm!='fixed' and len(set(vals))>1 else (vals or [0])[0] for vals in groups]
            check(r['post']==[w,ids,cells,pool,p])
            if 2 in pool and not stats['blocked']:stats['blocked'].append(t)
            if arm=='local':
                value=1
                if len(w)==2 and w[1] in ids:
                    i=w[0]-2
                    col=ids.index(w[1])
                    own=cells[col][i]
                    if own:value=own
                    elif col and cells[0][i]:
                        z={b for a,b in zip(*cells) if a==cells[0][i] and b}
                        if len(z)==1:value=z.pop()
                check(r['raw']['value']==value and r['extra']==([1e-5,0.] if value*(-1)**p==1 else [0.,1e-5]))
                stats['passive']+=1
            if v[1] and not t%2:stats['primary' if t%16==14 else 'second'].append(int(r['hit']))
        stats.update(search=sum(r['hit'] for r in rows if r['phase']%2),minG=min(min(r['grad']) for r in rows),
            spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in rows),
            admit=min(min(r['offers'][-1].values()) for r in rows),
            cumulative=[sum(r['hit'] for r in rows[:t+1]) for t in (144,160,176,192)])
        out[arm]=stats
    out['exclusive']={arm:[t for t,r in enumerate(paths[arm]) if r['hit'] and not paths[other][t]['hit']] for arm,other in [('local','single'),('single','local')]}
    result[key]=out
