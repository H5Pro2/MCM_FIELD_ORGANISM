from pathlib import Path
import math,json,hashlib
d=Path('docs/auswahl04')
def read(name):return json.loads((d/name).read_bytes())
def check(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
for p,h in read('consumed.json')['hashes'].items():check(p,h)
if __name__=='__main__':
 for p,h in read('complete.json')['hashes'].items():check(d/p,h)
m=read('measured.json')
assert m['count']==684 and len(m['files'])==20
for p,h in m['files'].items():check(d/p,h)
result={}
for arm in ('field','fixed','alternate','echo','split'):
 hits=empty=search=0
 ends=[]
 for w,s,seq in read('matrix.json')['plan']:
  rows,arms=read(f'{arm}_{w}{s}.json')
  assert len(rows)==11
  for n,(r,(src,j,v)) in enumerate(zip(rows,seq,strict=True)):
   assert r['src']==src and r['phase']==[0,0,1,1,2,2,3,3,0,1,2-s][n]
   assert [r['x'],r['y']]==(v if j==r['site'] else [0,0])
   if n:assert rows[n-1]['after']==r['before']
   if r['phase']%2:search+=int(bool(r['y']))
   if not any(v):empty+=1
   hits+=int(bool(r['y']))
  if arm=='field':
   assert arms[1]==rows[-1]
   a,b=[r['before'] for r in arms]
   assert all(a[k]==b[k] for k in a if k!='edges')
   for p,q in zip(a['edges'],b['edges'],strict=True):
    assert p==(q[:2]+q[2:4][::-1]+q[4:] if 0 in q[:2] else q)
  ends.append([w,s,[[r['site'],r['gap'],int(bool(r['y']))] for r in [rows[-1]]+arms]])
 result[arm]=dict(hits=hits,search=search,empty=empty,ends=ends)
if __name__=='__main__':
 assert result==read('analysis.json')
 print(result)
