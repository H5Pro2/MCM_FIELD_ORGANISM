import gzip,hashlib,json,shutil
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).parent
def get(n):return json.loads((P/(n+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
assert get('complete')['count']==129024
for name,h in get('complete')['hashes'].items():assert sha((P/name).read_bytes())==h
for name,h in get('consumed')['hashes'].items():assert sha(Path(name).read_bytes())==h
arms=['link','fresh','last','trace','lag','direct']
labels=arms+['split','coef','product','fixed-','fixed+','phase']
C=defaultdict(Counter)
it=iter(get('blocks'))
common={}
def read():
 b=next(f)
 assert sha(b[:-1])==next(it)
 return json.loads(b)
with gzip.open(P/'rows.gz','rb') as f:
 for arm in arms:
  for _ in range(8):
   ref,pre,log=read()
   _,j,a,b,*rest=ref
   assert ref[0]==arm and len(log)==128
   learned=set()
   for k,row in enumerate(log):
    value,path,i,x,p,d,y,g,trace,*_=row
    if x*y:
     learned.add((path,tuple(trace[1])))
     assert k%4==j and y==-1
   t=C[f'{arm}/{j}/train']
   t['prefix']+=1;t['complete']+=len(learned)==8;t['pairs']+=len(learned)
   for key in get('matrix'):
    if key[:3]!=ref[1:4]:continue
    for mode in ('normal','false','change'):
     ptr,label,branch,seq,rows=read()
     assert ptr==ref and label==key and branch==mode
     for z,k in enumerate(range(4,len(rows),8)):
      level,path,i,x,p,d,y,g,trace,local,scores,L,free,choices=rows[k]
      u,v=seq[k][2]
      assert g==0 and [p,d]==choices[arms.index(arm)]
      assert x==(u if i==j else 0) and y==(v if i==j and d==(2-i)*v else 0)
      tag=('first' if z==0 else 'later') if mode=='normal' else mode
      for suffix in [tag,tag+'/'+path,tag+'/rot'+str(key[3])]:
       t=C[f'{arm}/{j}/{suffix}']
       t['n']+=1;t['place']+=i==j;t['hit']+=bool(y);t['empty']+=bool(x and not p)
       t['correct']+=p==v;t['error']+=bool(p and p!=v)
       t['wrongSlot']+=bool(x and not y)
      if arm=='link':
       common[tuple(key),mode,z]=(i,x,choices,local,scores)
       for name,(_,slot) in zip(labels,choices+[[0,-1],[0,1],[0,-1]],strict=True):
        t=C[f'passive/{j}/{tag}']
        t[name]+=i==j and slot==(2-j)*v
      ii,xx,cs,ll,ss=common[tuple(key),mode,z]
      t=C[f'{arm}/{j}/{tag}']
      t['otherPlace']+=ii!=i;t['otherSlot']+=cs[0][1]!=d
      t['passiveDiff']+=cs[arms.index(arm)][1]!=d
      if not z:assert (i,x,choices,local,scores)==(ii,xx,cs,ll,ss)
 assert next(f,None) is None and next(it,None) is None
for j in (1,3):
 for arm in arms:
  q=[C[f'{arm}/{j}/{s}'] for s in ('train','first','later','false','change')]
  assert q[1]['n']==q[3]['n']==q[4]['n']==64 and q[2]['n']==192
  print(j,arm,q[0]['complete'],[[z[k] for k in ('place','hit','empty','otherPlace')] for z in q[1:]])
 for tag in ('first','later','false','change'):print(j,tag,dict(C[f'passive/{j}/{tag}']))
b=json.dumps(C,separators=(',',':')).encode()
assert shutil.disk_usage(P).free>len(b)+2**21 and sum(p.stat().st_size for p in P.iterdir())+len(b)<30<<20
with (P/'analysis.json').open('xb') as out:assert out.write(b)==len(b)
