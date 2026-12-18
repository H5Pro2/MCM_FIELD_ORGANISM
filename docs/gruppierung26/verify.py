from pathlib import Path
import gzip,json,hashlib
from collections import Counter,defaultdict
d=Path('docs/gruppierung26')
J=lambda n:json.loads((d/n).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for name,h in J('complete.json')['hashes'].items():assert sha((d/name).read_bytes())==h
for name,h in J('consumed.json')['hashes'].items():assert sha(Path(name).read_bytes())==h
M=J('matrix.json')
import runpy
globals().update({k:v for k,v in runpy.run_path(str(d/'reference.py')).items() if not k.startswith('_')})
def single(s):return next(iter(s)) if len(s)==1 else None
def norm(a):return json.loads(json.dumps(a))
def check(seq,rows,j,c):
 for (_,path,vals),r in zip(seq,rows,strict=True):
  assert path==r[1] and 0<=r[8]<1<<60
  if vals[0]:
   assert r[2]==j and r[3]==vals[0]
   assert r[6]==(vals[1] if (2-j)*vals[1]==r[5] else 0)
   c['search']+=1
   c['hits']+=int(bool(r[6]))
stats=defaultdict(Counter)
audit=[]
idx=iter(J('blocks.json'))
with gzip.open(d/'rows.gz') as f:
 for site,nodes,plan in zip(M['keys'],M['streams'],M['expected'],strict=True):
  c=stats[str(site)]
  states={'':(None,{},[],None)}
  assert norm(preflight(nodes))==plan
  for name,parent,j,seq,tail,law in nodes:
   line=next(f)
   assert sha(line[:-1])==next(idx)
   K,N,par,seal,before,after,rows,extra,probes,dforms=json.loads(line)
   prev,words,hist,reset=states[parent]
   assert (K,N,before)==(site,name,words) and prev in (None,par)
   assert before.get(str(4-j))==after.get(str(4-j))
   check(seq,rows,j,c)
   check(tail,extra,j,c)
   if not tail:hist,reset=[],None
   hist=hist[:]
   buf=[]
   src={'XY':[],'YX':[],'XZ':[]}
   options=set(ALL) if not tail else {tuple(plan[parent]['ref'])}
   held=single(options)
   alt=None
   actual=[]
   trace=[]
   costs=Counter()
   fresh=[]
   for r in rows:
    if not r[3]:continue
    t=r[3]*r[6]
    if r[1] in src:
     src[r[1]].append(t)
     continue
    x=tuple(v for a in src.values() for v in a[-2:])
    actual.append((x,t))
    pos=len(actual)
    pre,post=r[-1][-2:]
    assert norm(sorted(options))==pre[-1]
    y=r[-1][2]
    assert y==val(single(options),x)
    truth=val(law,x)
    if name.endswith('E') and pos==1:truth=-truth
    if name.endswith('L') and pos==1:truth=None
    costs['full']+=int(bool(t))
    costs['open']+=int(not y)
    costs['wrongVisible']+=int(bool(t and y and y!=t))
    costs['wrongHidden']+=int(bool(not t and truth and y and y!=truth))
    if t:
     hist.append((x,t))
     if reset:
      if val(reset,x)!=t:reset=None;buf=[]
     else:
      buf.append((x,t))
      reset=single(fits(buf))
     ref=single(options)
     if ref:
      if val(ref,x)!=t:
       alt=ref
       fresh=[(x,t)]
       options=fits(fresh)|{alt}
     else:
      fresh=(fresh+[(x,t)])[-5:]
      if alt and val(alt,x)!=t:alt=None
      options=fits(fresh)|({alt} if alt else set())
    else:assert pre==post
    assert norm(sorted(options))==post[-1]
    trace.append([pos,y,t,pre[:4],post[:4],len(options),single(fits(hist[-16:])),reset])
   assert actual==observed(seq)
   assert norm(single(options))==plan[name]['ref']
   states[name]=(seal,after,hist,reset)
   audit.append([site,name,costs,trace])
   if not tail:continue
   c['protected']+=int(after[str(4-j)]==states['root'][1][str(4-j)])
   assert len(probes)==2 and len(dforms)==5
   c['links']+=int(norm(single(options))==law)
   for x,item in zip(D,dforms,strict=True):
    c['forms']+=int(item[0][0]==val(law,x))
   p=val(law,D[1])
   for x,(r,arms) in zip(M['tests'],probes,strict=True):
    assert r[2]==site and r[3]==x and r[-1][:2]==arms[0]
    assert bool(r[6])==(r[5]==(2-site)*x*p)
    c['fixed']+=int(bool(r[6] and r[4]))
    c['blockedOpen']+=int(not arms[1][0][0])
    c['blockedFallback']+=int(arms[1][0][1]==(2-site)*x*p)
    c['restoreF']+=int(arms[2][0][0]*x==p)
    for arm,ref in [('hold',held),('reset',reset),('library',single(options)),('rule24',single(fits(hist[-16:])))]:
     v=val(ref,D[1])
     c[arm+('Right' if v==p else 'Wrong' if v else 'Open')]+=1
 assert next(f,None) is None and next(idx,None) is None
assert norm(mixed())==M['mixed']
result=dict(stats=stats,audit=audit,mixed=mixed())
if __name__=='__main__':
 assert norm(result)==J('analysis.json')
 print(dict(stats))
 for site,name,c,t in audit:
  if site==1:print(name,dict(c),t[-1][-2:])
