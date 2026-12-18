import gzip,json,hashlib,shutil
from pathlib import Path
from collections import Counter,defaultdict
d=Path('docs/schluss14')
J=lambda p:json.loads((d/p).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for p,h in J('complete.json')['hashes'].items():assert sha((d/p).read_bytes())==h
M=J('matrix.json')
f=gzip.open(d/'rows.gz','rb')
it=iter(J('blocks.json'))
def read():
 b=next(f)
 assert sha(b[:-1])==next(it)
 return json.loads(b)
stats=defaultdict(Counter)
time=Counter()
stages=defaultdict(Counter)
for key in M['keys']:
 j=key[0]
 k,seal,seq,rows,init=read()
 assert k==key and [len(a) for a in init[4]]==[16,16]
 for e,a in M['cases']:
  k,b,z,h,t,seq,logs,end=read()
  assert (k,b,z,h)==(key,e,a,seal)
  change=isinstance(a,int)
  kind='change' if change else a
  C=stats[f'{j}-{e}-{kind}']
  C['cases']+=1
  C['other_changed']+=end[4][1-e]!=init[4][1-e]
  C['switched']+=end[4][e]!=init[4][e]
  C['correct_term']+=change and end[1]==[a] and end[2]
  C['open']+=bool(end[1] and not end[2])
  full=0
  first=None
  for l,(s,log) in enumerate(logs):
   r=log[8+j]
   assert r[8][1]==[15,14,14,13,13,11,11][l]
   D=stages[f'{kind}-{l}']
   D['protected_ok']+=s[3][-1][0]==init[3][-1][0]
   D['possible_'+str(len(s[1]) if s[1] else 0)]+=1
   for (w,u),v,old in zip(M['tests'][::2],s[3],init[3]):
    true=old[0]*(-1 if change and w&a==a else 1)
    D['abstain' if not v[0] else 'right' if v[0]==true else 'wrong']+=1
   C['diagnostic_hit']+=bool(r[6])
   if not l:
    C['first_full']+=bool(r[3]*r[6])
    C['opposite_available']+=bool(seq[8+j][2][1]==-1)
   full+=bool(r[3]*r[6])
   after=logs[l+1][0] if l<6 else end
   if not r[3]*r[6]:assert s==after
   if after[2] and first is None:
    first=l
    time[f'{kind}:extraPairs={full-1},contacts={l*12}']+=1
  for w,u in M['tests']:
   k,b,z,h,m,v,seq,log=read()
   assert (k,b,z,h,m,v)==(key,e,a,t,w,u)
   r=log[10]
   y=seq[10][2][1]
   C['offers']+=1
   C['wrong_site']+=r[2]!=j
   C['actual']+=bool(r[6])
   C['preserved']+=bool(change and w!=a+16 and r[6])
   for arm,(p,slot) in zip(M['arms'],r[-1],strict=True):
    hit=r[2]==j and slot==(2-j)*y
    C[arm+'_hit']+=hit
    C[arm+'_fallback']+=not p and hit
    C[arm+'_abstain']+=not p
    C[arm+'_wrong']+=bool(p and p!=y)
   assert r[-1][0]==r[-1][-1]
assert next(f,None)==next(it,None)==None
out=dict(groups=stats,diagnosis=time,before=stages)
data=json.dumps(out,sort_keys=True).encode()
assert sum(p.stat().st_size for p in d.iterdir())+len(data)<22*2**20 and shutil.disk_usage(d).free>24*2**20
assert J('analysis.json')==out
print(time)
for k,c in stats.items():print(k,*[c[a+'_hit'] for a in M['arms']],c['actual'],c['preserved'],c['correct_term'],c['switched'],c['other_changed'],c['open'])
for a in ('change','error','gap'):print(stats['1-0-'+a])
for k,c in stages.items():print(k,dict(c))
