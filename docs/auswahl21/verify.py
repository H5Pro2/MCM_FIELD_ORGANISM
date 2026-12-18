from pathlib import Path
import json,hashlib
root=Path(__file__).parent
def read(p):return json.loads(p.read_bytes())
def check(ok):
    if not ok:raise ValueError('integrity')
result={}
matrix=read(root/'matrix.json')['plan']
for name,h in read(root/'measured.json')['files'].items():
    p=root/name
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
    rows=read(p)
    copy=name.startswith('copy')
    new=not name.startswith('entries')
    offset=(149 if name[4] in '12' else 158) if copy else 0
    seq=matrix['X5' if copy else name[-7:-5]]
    out=dict(n=len(rows),hits=sum(r['hit'] for r in rows),exact=[],near=[],changes=[],offers=[])
    for k,r in enumerate(rows):
        t=k+offset
        _,l,j,v=seq[t]
        if copy and name[4] in '45' and t==158:v=[0,0]
        if copy and t==162:j,v=seq[158][2:]
        check(r['phase']==t%4 and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
        if k:check(r['before']==rows[k-1]['after'] and r['mem']==rows[k-1]['post'])
        if r['tie']!='clear':out[r['tie']].append(t)
        if new:
            a,b,z,q=r['mem']
            m=abs(r['y'])
            if m>=2:
                if m in (2,3):a=2*m-5
                if m in (4,5):b=2*m-9
                q=0
            elif m==1:
                if a*b==-1:z=[a,b].index(2-r['site'])+1
                q=0
            elif t%2==0 and a*b==-1:q=1-q
            check([a,b,z,q]==r['raw'])
            if name=='copy1.json' and t==149:b=-b
            check([a,b,z,q]==r['post'])
            if z!=r['mem'][2]:out['changes'].append([t,z])
        if not t%2 and v[1]:out['offers'].append([t,r['site'],int(r['hit'])])
    out.update(search=sum(r['hit'] for r in rows if r['phase']%2),minG=min(min(r['grad']) for r in rows),
        spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in rows),
        admit=min(min(r['offers'][-1].values()) for r in rows),gap=rows[-1]['gap'])
    result[name]=out
