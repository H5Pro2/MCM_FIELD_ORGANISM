from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/schluss26')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
M=J('matrix.json')
stats=defaultdict(Counter)
groups=defaultdict(lambda:defaultdict(Counter))
diff=Counter()
records={}
for line,h in zip(gzip.open(d/'rows.gz'),J('blocks.json'),strict=True):
 assert sha(line[:-1])==h
 a=json.loads(line)
 if len(a)==4:
  j,seal,seq,rows=a
  print(j,rows[-1][8])
  continue
 i,(v,m,n,arm),ref,_,field,tail,log,p,ends=a
 assert i==j and ref==seal
 w=(1+2*m)*(1+2*n)/32
 x,y=[r for t,r in zip(tail,log) if t[2][0]]
 C=stats[str(j)+arm]
 for k,q in dict(first=bool(x[6]),second=bool(y[6]),repeat=bool(x[6]*y[6]),new=bool(y[6] and not x[6]),switch=x[5]!=y[5],missXY=int(x[2]!=j)+int(y[2]!=j)).items():C[k]+=w*q
 for u,r in zip((-1,1),ends,strict=True):
  for k,q in dict(hit=bool(r[6]),fixed=bool(r[4] and r[6]),fallback=bool(not r[4] and r[6]),abstain=not r[4],wrong=bool(r[4] and r[4]!=u*p),missYZ=r[2]!=j).items():C[k]+=w*q/2
 records[j,v,m,n,arm]=(field,ends[0][10],ends[0][2],x[6],y[6])
for j in (1,3):
 for arm in ('AA','AB','L'):
  C=stats[str(j)+arm]
  C['total']=C['first']+C['second']+C['hit']
 for k in C:stats[str(j)+'I'][k]=(3*stats[str(j)+'AA'][k]+5*stats[str(j)+'AB'][k])/8
 for v in range(2):
  for m in range(2):
   for n in range(2):
    aa,ab,l=[records[j,v,m,n,a] for a in ('AA','AB','L')]
    for a,b,name in ((aa,ab,'AA-AB'),(aa,l,'AA-L'),(ab,l,'AB-L')):
     for k,label in enumerate(['field','scores','site','first','second']):diff[str(j)+name+label]+=a[k]!=b[k]
print(dict(stats),diff,J('complete.json'))
result=dict(stats=stats,diff=diff)
assert J('analysis.json')==result
