from pathlib import Path
import math,json,hashlib
d=Path('docs/auswahl06')
def read(name):return json.loads((d/name).read_bytes())
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
for p,h in read('consumed.json')['hashes'].items():check(p,h)
if __name__=='__main__':
 for p,h in read('complete.json')['hashes'].items():check(d/p,h)
m=read('measured.json')
assert m['count']==318 and len(m['files'])==8
for p,h in m['files'].items():check(d/p,h)
result={}
def at(d,i):return d[next(k for k in d if k.endswith('.n'+str(i)))]
def edge(state,i):
 for a,b,x,y,r in state['edges']:
  if (a,b)==(0,i):return x
  if (b,a)==(0,i):return y
 raise AssertionError
def audit(rows,seq):
 start=9-len(rows)
 for n,r in enumerate(rows,start):
  h,j,v=seq[n]
  assert r['phase']==n%4 and r['level']==h and r['src']==0
  assert [r['x'],r['y']]==(v if j==r['site'] else [0,0])
  if n>start:assert rows[n-start-1]['after']==r['before']
  for state in (r['before'],r['half'],r['after']):
   for i in range(4):
    total=sum(at(state['local'],i))+at(state['free'],i)+sum((x+y+z)/2 for a,b,x,y,z in state['edges'] if i in (a,b))
    assert abs(total-1)<=1e-12
 g=[]
 for n,i in ((5,1),(7,3)):
  if n<start:continue
  r=rows[n-start]
  u,v=[at(r['half']['free'],k) for k in (0,i)]
  grow=edge(r['after'],i)-math.exp(-.15)*edge(r['half'],i)
  g.append([u,v,at(r['delta'],0)-at(r['delta'],2),grow])
 r=rows[-1]
 return dict(g=g,edges=[edge(r['before'],i) for i in (1,3)],scores=r['scores'],gap=r['gap'],site=r['site'],end=int(bool(r['y'])),hits=sum(bool(x['y']) for x in rows))
for arm in ('field','split','full','local'):
 for w,seq in read('matrix.json')['plan']:
  rows,arms=read(f'{arm}_{w}.json')
  assert len(rows)==9 and len(arms)==(5 if arm=='field' else 0)
  a=audit(rows,seq)
  a['branches']={k:audit(v,seq) for k,v in arms.items()}
  if arm=='field':
   r=rows[1 if w=='P' else 3]
   a['early']=[at(r['after']['local'],r['site']),r['after']['edges']]
   if w=='Q':assert arms['r']==rows[4:]
   contrasts=[[z['site'],abs(z['x']+z['y'])] for z in rows[:-1]]
   if w=='P':first=contrasts
   else:a['equal']=first==contrasts
  result[arm+w]=a
if __name__=='__main__':
 assert result==read('analysis.json')
 for k,v in result.items():
  print(k,v['hits'],v['site'],v['gap'])
  if k.startswith('field'):
   print(v['early'],v['g'],v['edges'],v['scores'],v.get('equal'))
   for tag,r in v['branches'].items():print(tag,r['site'],r['gap'],r['hits'])
