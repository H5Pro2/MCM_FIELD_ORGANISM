from pathlib import Path
import collections,json,hashlib,shutil,gzip,math
P=Path('docs/merkmal18')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
z=json.loads((P/'complete.json').read_text())
assert z['count']==191232 and sha(P/'rows.jsonl.gz')==z['sha'] and sha(P/'consumed.json')==z['consumption']
for p,h in json.loads((P/'consumed.json').read_text())['hashes'].items():assert sha(p)==h
C=collections.Counter
stats=collections.defaultdict(C); results=[];data={};bounds=collections.defaultdict(list);counts=C()
matrix=json.loads((P/'matrix.json').read_text())
rows=iter(map(json.loads,gzip.open(P/'rows.jsonl.gz','rt')))
for n,entry in enumerate(matrix):
 h=next(rows)
 assert h['n']==n and h['key']==entry['key']
 arm,j,e,s,t,r,m,l=entry['key'];site='organism.mcm_field.auditory.n'+str(j)
 def step(k,tag):
  q=next(rows)
  ctl=next(rows) if k==9 else None
  a=next(rows);v=next(rows)
  assert all(x['tag']==tag and x['k']==k for x in [q,a,v])
  assert q['kind']=='cue' and a['kind']=='commit' and v['kind']=='detail'
  assert a['i']==q['choice'] and a['x']==v['values'][0]
  x,y=v['world'];hit=int(bool(v['values'][1]));ind='X' not in a['path']
  assert hit==int(a['i']==j and y!=0 and (2-j)*y==a['d'])
  assert bool(v['g'])==(not ind and hit and bool(x))
  counts['steps']+=1
  if k>=9:
   H=stats[arm,tag[0]]
   H['ind' if ind else 'direct']+=hit
   H['search']+=q['phase']%2
   H['searchhit']+=hit*(q['phase']%2)
   if not hit:H['place' if a['i']!=j else 'absence' if not y else 'address']+=1
  if k==9:
   H=stats[arm,j,s*t,tag[0]]
   H['n']+=1;H['hit']+=hit;H['abstain']+=a['p']==0
   for name in ('fourth','inverse','normal','aligned'):
    H[name]+=ctl[name]==y
    H[name+'Match']+=ctl[name]==a['p']
   assert ctl['cuts']==[0,0] and ctl['normal']==ctl['aligned']
   if arm=='link':
    D=q['local'][site]
    for name,val in dict(E=abs(D[1+e]),F=abs(D[2-e]),product=abs(D[1]*D[2]),T=D[0],U=D[3],free=q['free'][site],gap=q['gap']).items():bounds[name].append(val)
    counts['expected']+=a['p']==s*m*r
    counts['matched']+=a['p']==ctl['normal']==ctl['fourth']==ctl['inverse']
    assert ctl['hist']==[u[1] for u in obs if u[0]!=7]
    data[j,e,t,r,m,l,*tag,s]=(obs,a['p'],ctl['fast'],D,q['gap'])
  return hit,v['targetmem'][e],v['targetmem'][1-e]*r,int(v['g']>0),tuple(v['values']),q['gap']
 pref={i:step(i,[0,0]) for i in range(-4-j,9)}
 obs=[(i,int(x[4][0]*x[4][1]*65536),x[4]) for i,x in pref.items() if x[3]]
 ok=[o[:2] for o in obs]==[(-4,-s),(0,s),(4,t),(5,t),(7,r),(8,-t)]
 counts[arm]+=ok
 if arm=='link':
  for k in (5,7):bounds['gap'+str(k)].append(pref[k][5])
 for tag in entry['seq']:
  w,missing=tag
  d={**pref,**{k:step(k,tag) for k in range(9,26)}}
  def first(ks,test):return next((i for i in ks if test(i)),None)
  ans=[n,w,missing,ok,d[9][0],sum(v[0] for v in d.values()),first(range(8,17),lambda i:d[i][1]*t*w>0),d[11][1]*t*w>0,first((11,12,16),lambda i:d[i][3]),all(d[i][2]>0 for i in range(8,26)),first(range(16,26),lambda i:d[i][1]*t>0),first((19,20,23,24),lambda i:d[i][3])]
  results.append(ans)
  for col in (6,7,8,9,10,11):stats[arm,'time',col][str(ans[col])]+=1
  stats[arm,'missing',missing][str(ans[6])]+=1
assert next(rows,None)==None and len(results)==3072 and counts['steps']==63744
for k in data:
 if k[-1]==1:
  u,p,f,D,g=data[k];v,h,b,L,o=data[k[:-1]+(-1,)]
  counts['paired']+=u[2:]==v[2:] and sorted(u0[2] for u0 in u)==sorted(v0[2] for v0 in v) and p*h==-1
  for name,val in dict(fastDiff=max(abs(x-y) for x,y in zip(f,b)),loadDiff=abs(D[0]-L[0])+abs(D[3]-L[3]),gapDiff=abs(g-o)).items():bounds[name].append(val)
B={k:[min(v),max(v)] for k,v in bounds.items()}
print(counts,B)
for arm in ('link','gap','exp','last','majority','separate'):
 print(arm,[[stats[arm,j,i,w]['hit'] for j in (1,3)] for i in (1,-1) for w in (1,-1)],*[dict(stats[arm,w]) for w in (1,-1)])
 print([dict(stats[arm,'time',k]) for k in (6,7,8,9,10,11)],dict(stats[arm,'missing',1]))
out=json.dumps(dict(counts=counts,bounds=B,stats={str(k):v for k,v in stats.items()},columns='n w missing completePrefix hit9 total firstCorrect correct11 confirm retained back reconfirm',rows=results),allow_nan=False).encode()
assert out==(P/'analysis.json').read_bytes()
