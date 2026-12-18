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
    arm='copy' if name.startswith('copy') else 'entries' if name.startswith('entries') else 'protected'
    seq=matrix['B24_1_-1' if arm=='copy' else name[len(arm):-5]]
    offset=len(seq)-len(rows)
    check(offset==(24 if name=='copy3.json' else 19 if arm=='copy' else 0))
    for k,r in enumerate(rows):
        t=k+offset
        _,l,j,v=seq[t]
        check(r['phase']==t%4 and [r['x'],r['y']]==(v if j==r['site'] else [0,0]))
        if k:check(r['before']==rows[k-1]['after'] and r['mem']==rows[k-1]['post'])
        if arm!='protected':
            slots={i:[x,q] for i,x,q in r['mem']}
            if r['hit']:
                if t%2:slots[r['site']]=[1 if abs(r['y'])==2 else -1,slots.get(r['site'],[0,0])[1]]
                else:
                    for i,(x,q) in slots.items():
                        z=x*(r['site']-2)
                        slots[i][1]=z if q==0 or q==z else 2
            if name=='copy1.json' and t==19:slots[3][0]*=-1
            check(slots=={i:[x,q] for i,x,q in r['post']})
    G=[x for r in rows for x in r['grad']]
    end=rows[-1]
    result[name]=dict(n=len(rows),hits=sum(r['hit'] for r in rows),site=end['site'],hit=end['hit'],gap=end['gap'],
        first=next((k+offset for k,r in enumerate(rows) if any(r['extra'])),None),
        exact=[k+offset for k,r in enumerate(rows) if r['tie']=='exact'],
        near=[k+offset for k,r in enumerate(rows) if r['tie']=='near'],
        minG=min(G),spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in rows),
        admit=min(min(r['offers'][-1].values()) for r in rows))
