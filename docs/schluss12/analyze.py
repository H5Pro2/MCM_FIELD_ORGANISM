"""External verification only, from workspace without -O."""
import gzip,hashlib,json,shutil,math
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).parent
def get(n):return json.loads((P/(n+'.json')).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
assert get('complete')['count']==331776
for name,h in get('complete')['hashes'].items():assert sha((P/name).read_bytes())==h
for name,h in get('consumed')['hashes'].items():assert sha(Path(name).read_bytes())==h
matrix=get('matrix')
arms=matrix['arms']
C=defaultdict(Counter)
diag={}
it=iter(get('blocks'))
def read():
 b=next(f)
 assert sha(b[:-1])==next(it)
 return json.loads(b)
def truth(key,w):
 j,s,a,b=key
 return (-1)**(a+b+bool(w&1)+bool(w&2)+bool(w&16)+bool(w&4 and w&(2 if s=='U' else 8)))
def cat(n,w):return ('certain' if w==21 else 'open') if n==14 else 'new' if w.bit_count()>=3 else 'known'
def counts(t,i,j,p,d,y,v):
 t['n']+=1;t['place']+=i==j;t['hit']+=bool(y)
 t['correct']+=p==v;t['empty']+=bool(i==j and not p)
 t['wrong']+=bool(p and p!=v);t['fallbackHit']+=bool(not p and y)
 t['inferredHit']+=bool(p and y)
allrows=defaultdict(dict)
with gzip.open(P/'rows.gz','rb') as f:
 for arm in arms:
  for key in matrix['keys']:
   j,s,a,b=key;token=f'{j}{s}{a}{b}'
   acquired=[{},{}]
   for n in (14,15,16):
    ref,seq,rows,D=read()
    assert ref[:3]==[arm,key,n]
    for row in rows:
     _,path,i,x,p,d,y,g,trace,*_=row
     if x*y:
      w=trace[1]
      assert i==j and w.bit_count()<=2 and path in ('XY','XZ')
      acquired[int(path=='XZ')][w]=x*y
    assert list(map(len,acquired))==D[:2]
    want=[]
    for w in matrix['new']:
     vals=[]
     for H in acquired:
      # finite differences of order <=2
      if any(m not in H for m in matrix['training'][0] if m&w==m):vals.append(0);continue
      z=H[0]
      for m in matrix['training'][0][1:]:
       if m&w==m:z*=math.prod(v for k,v in H.items() if k&m==k)
      vals.append(z)
     want.append(math.prod(vals))
    assert want==D[2] and all(not z or truth(key,w)==z for w,z in zip(matrix['new'],want))
    diag[arm+token+str(n)]=D[:2]+[sum(map(bool,want)),len(D[3])]
    for test in matrix['tests'][str(n)]:
     ptr,lab,env,log=read()
     assert ptr==ref and lab==test
     w,u,path=test
     val,route,i,x,p,d,y,g,t,local,scores,L,free,choices=log[10]
     v=u*truth(key,w)
     assert t[1]==w and route==path and env[10][2]==[u,v] and len(choices)==191
     assert [p,d]==choices[arms.index(arm)] and not g and x==(u if i==j else 0)
     assert y==(v if i==j and d==(2-j)*v else 0)
     stage=cat(n,w)
     for label in ('all',str(j)+s,token):
      counts(C['/'.join((arm,label,stage))],i,j,p,d,y,v)
     idx=tuple(key)+tuple(test)+(n,)
     allrows[idx][arm]=(i,p,d,y)
     if arm=='table':
      for m,(pr,slot) in enumerate(choices):
       counts(C[f'passive/{m}/{stage}'],i,j,pr,slot,v if i==j and slot==(2-j)*v else 0,v)
 assert next(f,None) is None and next(it,None) is None
assert len(allrows)==1280
for (j,s,a,b,w,u,path,n),h in allrows.items():
 assert len(h)==4
 if cat(n,w)!='new':continue
 if all(r[0]==j for r in h.values()):
  for arm,(i,p,d,y) in h.items():
   counts(C[f'common/{j}{s}/{arm}'],i,j,p,d,y,u*truth([j,s,a,b],w))
for label in ('1U','1V','3U','3V'):
 print(label,[(C[f'{arm}/{label}/new']['hit'],C[f'common/{label}/{arm}']['place'],C[f'common/{label}/{arm}']['hit']) for arm in arms])
for arm in arms:
 print(arm,[(C[f'{arm}/all/{k}']['hit'],C[f'{arm}/all/{k}']['correct'],C[f'{arm}/all/{k}']['empty']) for k in ('known','certain','open','new')])
print('diag',Counter(tuple(t) for t in diag.values()))
print('early narrow',C['passive/6/certain'],C['passive/6/open'])
for group in [range(4,5),range(5,6),range(6,7),range(7,127),range(127,191)]:
 q=[C[f'passive/{m}/new']['hit'] for m in group]
 print(group,min(q),max(q))
checks=[]
for key in matrix['keys']:
 token=''.join(map(str,key))
 checks.append([token,*[C[f'{a}/{token}/known']['hit']==8 and C[f'{a}/{token}/known']['correct']==8 for a in ('table','quad')],
 C[f'quad/{token}/open']['empty']==4,C[f'quad/{token}/certain']['correct']==4,
 [diag['quad'+token+str(n)][2] for n in (14,15,16)]==[6,9,16]])
print('prefix',sum(all(t[1:]) for t in checks))
b=json.dumps(dict(results=C,diagnostics=diag,checks=checks),separators=(',',':')).encode()
assert shutil.disk_usage(P).free>len(b)+2**21 and sum(p.stat().st_size for p in P.iterdir())+len(b)<30<<20
with (P/'analysis.json').open('xb') as out:assert out.write(b)==len(b)
