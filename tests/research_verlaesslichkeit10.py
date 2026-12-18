"""Isolated numeric focus comparison."""
from time import perf_counter as clock
start=clock()
import gzip,json,shutil,traceback,math,hashlib
from itertools import product
from pathlib import Path
from collections import Counter
from tests import research_merkmal20 as base
from tests.research_merkmal20 import c,B
from tests.research_merkmal08 import sensor
OUT=Path('docs/verlaesslichkeit10')
LIMIT=4353


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=12582912 and shutil.disk_usage(OUT).free>n+2097152)
def pack(x):return json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def save(name,obj):
    data=pack(obj)
    space(len(data))
    with (OUT/name).open('xb') as f:c.check(f.write(data)==len(data))
    c.check((OUT/name).read_bytes()==data)

from dataclasses import replace
from mcm_field_organism.research_merkmal02 import joint,free,A,R
import copy,pickle
from mcm_field_organism.research_merkmal02 import sign
def coupled(extra,prior,trace,state,local,field,delta=None,site=None,values=()):
    f=free(state,local)
    z={i:abs(delta[i]) if delta is not None else 0. for i in f}
    nbr={i:[] for i in f}
    for e in state.edges:
        nbr[e.first].append(e.second)
        nbr[e.second].append(e.first)
    mean={j:math.fsum(z[i] for i in ns)/len(ns) for j,ns in nbr.items()}
    avg={j:math.fsum(prior[i] for i in ns)/len(ns) for j,ns in nbr.items()}
    contrast=abs(sum(values))
    relation=sign(values[0])*sign(values[1]) if len(values)==2 else 0
    pair={i:A*f[i]*abs(relation) if i==site else 0. for i in f}
    demand=pair.copy()
    offers=[]
    for e in state.edges:
        i,j=e.first,e.second
        w=max(0.,z[i]-mean[j])*contrast if j==site else 0.
        v=max(0.,z[j]-mean[i])*contrast if i==site else 0.
        dw=.5*max(0.,prior[i]-avg[j])*contrast if j==site and relation else 0.
        dv=.5*max(0.,prior[j]-avg[i])*contrast if i==site and relation else 0.
        trace.append([w,v,dw,dv])
        w+=dw
        v+=dv
        offer=A*(w+v)*min(f[i],f[j])
        if extra:
            w=A*w*min(f[i],f[j])+extra.get((i,j),0.)
            v=A*v*min(f[i],f[j])+extra.get((j,i),0.)
            offer=w+v
        offers.append((e,w,v,offer))
        demand[i]+=offer/2
        demand[j]+=offer/2
    admit={i:min(1.,f[i]/v) if v else 1. for i,v in demand.items()}
    trace.append(admit)
    load={i:pair[i]*admit[i] for i in f}
    gain=sum(load.values())
    updated={}
    for i,(p,n,r) in local.items():
        updated[i]=(B*p+load[i]*(relation>0),B*n+load[i]*(relation<0),
                    (1-R)*r+(1-B)*(p+n))
        load[i]-=R*r
    edges=[]
    for e,w,v,offer in offers:
        i,j=e.first,e.second
        g=offer*min(admit[i],admit[j])
        scale=g/(w+v) if w+v else 0.
        edges.append(replace(e,forward=B*e.forward+scale*w,reverse=B*e.reverse+scale*v,
                            refractory=(1-R)*e.refractory+(1-B)*(e.forward+e.reverse)))
        for key in (i,j):
            load[key]+=(g-R*e.refractory)/2
    end=replace(state,field=field,edges=tuple(edges))
    after=free(end,updated)
    errors=[after[i]-f[i]+load[i] for i in f]
    return end,updated,gain,errors+[math.fsum(errors)],after




def event(t,j,m):
    y=(2-j)*(-1 if t%4<2 else 1)*m
    return [0,.1,j,[-y,y]]



def matrix():
    m={}
    for name in ('BD','BS','XD','XS'):
        seq=[event(t,1,0) for t in range(351)]
        for k,key in enumerate('aa ba ca da ea fa ga ha ab bb bb cb cb db db db eb fb gb hb hb hb'.split()):
            for u,ch in zip((1,5),key):
                t=k*16+u
                seq[t]=event(t,1,ord(ch)-95)
            for t in (k*16+14,k*16+16):
                if t>=351 or t in (160,224,320,336):continue
                one=k<8 or k in (9,13) or k==14 and name[0]=='B' or k>=19 and name[1]=='D'
                seq[t]=event(t,1 if one else 3,1)
        m[name]=seq
    return m

def initialmem(warn):
    return (),(),((0,)*8,)*2,(0,0),0,((None,0),)*2,0,0,(0,0) if warn else ()

def predict(l,r):
    return int(l if r>0 else 1-l) if r else None

def update(mem,j,y,search,swap=0,back=False):
    w,ids,cells,pool,p,lr,pending,z,flags=mem
    a,b=map(list,cells)
    log=dict(write=None,closed=None,discard=bool(search and y and pending),opened=False)
    if search and y:
        if flags and pending and z==3:
            g=int(a[w[0]-2]>0)
            flags=tuple(1 if h==g else old for h,old in enumerate(flags))
        z=0
        w=(*w,int(abs(y)))[-2:]
        p=pending=0
    elif not search and not y:
        p=1-p
        if flags and pending:z=min(3,z+1)
    elif not search and y:
        p=z=0
        if len(w)==2:
            i=w[0]-2
            if w[1] not in ids:ids=(*ids,w[1])
            c.check(len(ids)<=2)
            col=ids.index(w[1])
            if pending:
                g=int(a[i]>0)
                c.check(col and not b[i] and a[i] and pending==pool[g])
                l,r=lr[g]
                bit=int(pending==2-j)
                r=max(-3,min(3,r+(0 if l is None else 1 if l==bit else -1)))
                lr=tuple((bit,r) if h==g else v for h,v in enumerate(lr))
                log['closed']=[g,bit]
                pending=0
            if not col and a[i] and a[i]!=2-j:b[i]=0
            (a,b)[col][i]=2-j
            log['write']=[i,col,2-j]
            new=[]
            for key in (-1,1):
                vals={v for u,v in zip(a,b) if u==key and v}
                new.append(2 if len(vals)>1 else next(iter(vals),0))
            pool=tuple(new)
    source='default'
    value=1
    if len(w)==2 and w[1] in ids:
        i=w[0]-2
        col=ids.index(w[1])
        direct=(a,b)[col][i]
        if direct:
            source='direct'
            value=direct
        elif col and a[i]:
            g=int(a[i]>0)
            shared=pool[g]
            if abs(shared)==1:
                if search and y:
                    pending=shared
                    log['opened']=True
                c.check(pending==shared)
                value=1 if predict(*lr[g])==0 or (flags and flags[g] and lr[g][1]) else shared
                source='shared'
    post=w,ids,(tuple(a),tuple(b)),pool,p,lr,pending,z,flags
    if not y or search:c.check(post[1:4]==mem[1:4])
    if log['closed'] is None:c.check(lr==mem[5])
    log.update(source=source,value=value)
    score=-value if p else value
    return post,log,[1e-5*max(0,z*score) for z in (1,-1)]


def initial():
    return (*initialmem(True),(0,0),None,False)

def forecast(mem):
    w,ids,cells,pool,p,lr,q,z,flags,Q,mark,ready=mem
    if not q:return None
    g=int(cells[0][w[0]-2]>0)
    l,r=lr[g]
    h=predict(l,r)
    test=bool(abs(r)==1 and (Q[g]==1 or not Q[g] and flags[g]))
    val=q if h!=0 else 1
    return dict(base=q,L=l,R=r,judgment=h,fallback=h is None,preferred=2-(-val if test else val),probe=p,test=test,group=g)

def learn(mem,j,y,search,swap=0,back=False):
    w,ids,(a,b),pool,p,lr,q,z,flags,Q,mark,ready=mem
    f=forecast(mem)
    core,log,offers=update(mem[:9],j,y,search)
    log.update(compare=None,intervention=None)
    if search and y and mark is not None:ready=True
    if log['write']:
        i,col,value=log['write']
        if mark==i and not col and core[2][1][i]==0:mark,ready=None,False
        if mark==i and col and ready:
            c.check(b[i] and a[i] and not q and y and not search)
            g=int(a[i]>0)
            vote=1 if value==b[i] else -1
            log['compare']=[i,b[i],value,vote]
            Q=tuple(vote if k==g else old for k,old in enumerate(Q))
            mark,ready=None,False
        if log['closed'] and f['test'] and not p and j==f['preferred'] and f['judgment']!=log['closed'][1] and mark is None:
            mark,ready=i,False
    if f and f['test'] and (log['discard'] or log['closed']):
        core=(*core[:8],tuple(0 if k==f['group'] else v for k,v in enumerate(core[8])))
    if swap:
        c.check(search and y and Q==(0,1) and swap==-1 and core[6])
        old=Q
        Q=(Q[0],swap)
        log['intervention']=[old,Q]
        if back:Q=old
    if not swap and not log['compare']:c.check(Q==mem[9])
    if mark is not None:c.check(core[2][1][mark])
    post=(*core,Q,mark,ready)
    new=forecast(post)
    if new:
        val=2-new['preferred']
        log.update(value=val,source='counter' if new['test'] else 'shared')
        score=-val if core[4] else val
        offers=[1e-5*max(0,k*score) for k in (1,-1)]
    return post,log,offers

def remove(mem):
    w,ids,(a,b),pool,p,lr,q,z,flags,Q,mark,ready=mem
    c.check(w==(3,9) and b[7]==1 and mark==7 and ready and not q)
    b=b[:7]+(0,)
    c.check(a==(1,)*8 and b[:7]==(-1,)*7 and pool==(0,2))
    return w,ids,(a,b),(0,b[0]),p,lr,q,z,flags,Q,None,False

def blank():
    return copy.deepcopy(c.f.start),(0,)*4,{i:(0.,0.,0.) for i in c.f.indices}
def ledger(snap):
    state,ph,L=snap
    f=free(state,L)
    for r in state.anatomy().local_ledgers():
        c.near(r.residual)
        c.near(r.free-sum(L[r.node_id])-f[r.node_id])
    c.check(min(f.values())>=0 and all(min(q)>=0 for q in L.values()))
    c.minimum=min(c.minimum,min(f.values()))
    return dict(free=f,local=L,edges=[[c.f.indices[e.first],c.f.indices[e.second],e.forward,e.reverse,e.refractory] for e in state.edges],
        phases=ph,activation=[v.activation for v in state.field.layer.neurons])


def turn(snap):
    state,ph,L=snap
    root=c.f.ids[0]
    edges=tuple(replace(e,forward=e.reverse,reverse=e.forward) if root in (e.first,e.second) else e for e in state.edges)
    after=replace(state,edges=edges)
    c.check(after.anatomy()==state.anatomy() and after.field is state.field and free(state,L)==free(after,L))
    return after,ph,L
def branch(snap,n):
    child=pickle.loads(pickle.dumps(snap))
    c.check(child==snap and child[0] is not snap[0] and child[2] is not snap[2])
    for _ in range(n):child=turn(child)
    if n==2:c.check(child==snap)
    return child
def flow(snap,field,*args,prior=None,trace=None,extra=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(extra,prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,mem,n,event,rule,turns=0,late=0):
    src,level,target,vals=event
    state,ph,L=snap
    prior={v.neuron_id:v.activation for v in state.field.layer.neurons}
    pulse,dt,cfg=c.contact(n*10,src)
    if level!=.1:pulse=c.distribution(n*10,n*10+5,f'frame{n*10}',(level,0.,0.,0.))
    plan=prepare(state,ph,pulse,dt,cfg)
    c.inspect(plan.cue)
    delta,old,err,total=passive(state,plan)
    c.count+=1
    guard()
    c.near(err)
    c.near(total)
    plan,scores=c.focus(state,plan,delta,c.contact(n*10,src)[2])
    source=c.f.indices[plan.source]
    phase=plan.phase
    c.check(source==src and all(math.isfinite(z) for z in (*scores,*delta.values(),*old.values())))
    j=c.f.indices[plan.selected]
    if phase%2:c.check(j==phase)
    d=(-1,-1,1,1)[phase]
    get,used=sensor(target,vals)
    def read(site,slot):
        c.check(site==plan.selected and len(used)==slot and slot in (0,1))
        return get(j,d if slot else 0)
    cue=plan.cue.state
    temp=flow(snap,cue.field)
    for e,b in zip(temp[0].edges,cue.edges,strict=True):
        for k in ('forward','reverse','refractory'):c.near(getattr(e,k)-getattr(b,k))
    mid=cue,plan.phases,temp[2]
    half=ledger(mid)
    prior_choice=forecast(mem),j
    step,values=receive(plan,*c.contact(n*10+5),read)
    c.inspect(step)
    c.check(used==[(j,0),(j,d)])
    x,y=[z*256 for z in values]
    c.check([x,y]==(vals if target==j else [0,0]))

    c.check(phase==n%4 and (not phase%2 or j==phase))
    if not phase%2:c.check(j==(3 if scores[1]>scores[0] else 1))
    trace=[]
    post=raw=extra=None
    offers=[0.,0.]
    post,raw,offers=rule(mem,j,y,phase%2,turns,late)
    extra={(plan.source,c.f.ids[i]):g for i,g in zip((1,3),offers)}
    end=flow(mid,step.state.field,delta,plan.selected,values,prior=prior,trace=trace,extra=extra)
    gradients=[]
    for i in (1,3):
        gradients.append(sum(max(0.,max(s*delta[plan.source],0.)-max(s*delta[c.f.ids[i]],0.)) for s in (1,-1))/cfg.response_time_seconds)
    before,after=ledger(snap),ledger(end)
    gain=[]
    for e,b in zip(end[0].edges,cue.edges,strict=True):
        u,v=e.forward-B*b.forward,e.reverse-B*b.reverse
        gain.append([u,v])
        for i,k,g in ((e.first,e.second,u),(e.second,e.first,v)):
            c.near(g-(extra or {}).get((i,k),0.)*min(trace[-1][i],trace[-1][k]))
    gap=scores[1]-scores[0]
    record=dict(t=n,pre=prior_choice,mem=mem,raw=raw,post=post,extra=offers,grad=gradients,gain=gain,hit=bool(y),
        level=level,src=source,phase=phase,site=j,d=d,x=x,y=y,scores=scores,gap=gap,
        tie='exact' if gap==0 else 'near' if abs(gap)<=1e-12 else 'clear',
        delta=delta,before=before,half=half,after=after,offers=trace)
    pack(record)
    guard()
    return end,post,record




def clone(pair):
    child=pickle.loads(pickle.dumps(pair))
    c.check(child==pair and child[0][0] is not pair[0][0] and child[0][2] is not pair[0][2])
    return child


def preflight(m):
    c.check(m==matrix() and len(m)==4 and json.loads(pack(m))==m)
    for name,seq in m.items():
        mem=initial()
        c.check(len(seq)==351)
        for t,(src,l,j,v) in enumerate(seq):
            k,u=divmod(t-1,16)
            magnitude=0
            target=1
            if t and u==0:magnitude=k+2 if k<8 else [2,3,3,4,4,5,5,5,6,7,8,9,9,9][k-8]
            if t and u==4:magnitude=2+(k>=8)
            if t and u in (13,15) and t not in (160,224,320,336):
                magnitude=1
                if t>=318:target=1 if name.endswith('D') else 3
                elif t in (238,240):target=1 if name.startswith('B') else 3
                elif t>=142 and t not in (158,222):target=3
            c.check(src==0 and l==.1 and j==target and sum(v)==0 and v[1]==magnitude*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
            chosen={142:1,158:3,238:1,254:1 if name[0]=='B' else 3,286:1}.get(t,j)
            if t in (318,334,350):chosen=1 if name[0]=='B' else 3
            y=v[1] if chosen==j else 0
            old=mem
            mem,log,_=learn(old,chosen,y,t%2)
            if t==222:
                c.check(mem[10:]==(3,False))
                c.check(learn(mem,1,1,0)[0][9:]==mem[9:])
            if t==238 and name[0]=='X':c.check(mem[9]==(0,0))
            if t==240:c.check(mem[9]==(0,1 if name[0]=='B' else -1))
            if t==309:
                c.check(forecast(mem)['preferred']==(1 if name[0]=='B' else 3))
                clone((blank(),mem))
                if name=='BD':
                    c.check(learn(old,chosen,y,1,-1,True)[0]==mem and learn(old,chosen,y,1,-1)[2]==[0.,1e-5])
            if t==321 and name=='BD':c.check(remove(mem)[10] is None)
    c.check(c.count==0)

def execute(m):
    files={}
    frozen={}
    original=[]
    donor=None
    def segment(label,pair,lo,hi,seq,swap=0,back=False):
        snap,u=pair
        rows=[]
        try:
            for t in range(lo,hi+1):
                if label=='BD' and t in (309,318,322):frozen[t]=clone((snap,u))
                snap,u,row=contact(snap,u,t,seq[t],learn,swap if t==309 else 0,back)
                rows.append(row)
                if row['raw']['closed']:c.check(row['hit'] and not t%2 and row['pre'][0])
                if not row['hit']:c.check(u[5]==row['mem'][5] and u[9]==row['mem'][9])
                pack(row)
        except BaseException:
            save(label+'_partial.json',rows)
            raise
        file=label+'.json'
        save(file,rows)
        files[file]=c.digest(OUT/file)
        guard()
        return rows
    for name,seq in m.items():
        rows=segment(name,(blank(),initial()),0,350,seq)
        if name=='BD':original=rows
        if name=='XD':donor=rows[309]['post'][9][1]
    actions=[]
    for label,lo,hi in [('early',309,318),('back',309,318),('late',318,318),('withdraw',322,334),('restore',322,334)]:
        snap,u=clone(frozen[lo])
        c.check(ledger(snap)==original[lo]['before'] and u==original[lo]['mem'])
        old=u
        if lo<=318:
            if donor!=-1 or u[9]!=(0,1) or not original[309]['post'][6]:continue
            if lo==318:u=(*u[:9],(u[9][0],donor),*u[10:])
        else:
            if u[10:]!=(7,True) or u[2][1][7]!=1:continue
            u=remove(u)
            actions.append([label,old,u])
            if label=='restore':u=old
        if lo==318:actions.append([label,old,u])
        rows=segment(label,(snap,u),lo,hi,m['BD'],donor if lo==309 else 0,label=='back')
        if label in ('back','restore'):
            rows[0]['raw']['intervention']=None
            c.check(rows==original[lo:hi+1])
        if lo==318:c.check(rows[0]['scores']==original[318]['scores'])
        c.check(frozen[lo]==(snap,old))
    save('changes.json',actions)
    c.check(c.count==3*sum(len(json.loads((OUT/p).read_bytes())) for p in files))
    return files

def analyse(files):
    out={}
    ref=None
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        rows=json.loads(path.read_bytes())
        v=dict(hits=sum(x['hit'] for x in rows),choices=[[x['t'],x['site'],x['hit'],x['gap']] for x in rows if x['t'] in (318,334,350)],
            ties=[x['t'] for x in rows if not x['phase']%2 and x['tie']!='clear'],
            minG=min(min(x['grad']) for x in rows),spread=max((max(x['grad'])-min(x['grad']))/max(min(x['grad']),1e-30) for x in rows),
            admit=min(min(x['offers'][-1].values()) for x in rows))
        out[name]=v
        if len(rows)==351:
            prefix=pack([rows[:318],{k:rows[318][k] for k in ('pre','mem','before','half','scores','delta','phase','site')}])
            if name[1]=='D':ref=prefix
            v.update(equal=ref==prefix,prior=rows[318]['mem'],base=sum(x['hit'] for x in rows[:318]),
                search=sum(x['hit'] for x in rows if x['phase']%2),
                closed=[[x['t'],x['raw']['closed']] for x in rows if x['raw']['closed']],
                opened=[x['t'] for x in rows if x['raw']['opened']],discard=[x['t'] for x in rows if x['raw']['discard']],
                compare=[[x['t'],x['raw']['compare']] for x in rows if x['raw']['compare']])
        guard()
    return out
if __name__=='__main__':
    c.check({p.name for p in OUT.iterdir()}=={'PLAN.txt'})
    from runpy import run_path
    c.start=base.start=start
    base.guard=guard
    base.LIMIT=LIMIT
    c.setup(LIMIT,25)
    prepare,receive,passive,_=base.measured_loop(Counter(),True,True)
    m=matrix()
    preflight(m)
    if '--check' in __import__('sys').argv:
        print('preflight OK',c.count)
        raise SystemExit
    save('matrix.json',m)
    data=json.loads((OUT/'matrix.json').read_bytes())
    preflight(data)
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT10_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT09.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-10-EINMAL',task='d04d609f-0888-4641-b6f1-72271ae04a94',hashes=hashes))
    try:
        files=execute(data)
        guard()
        save('measured.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,files=files))
        guard()
        from runpy import run_path
        save('analysis.json',analyse(files))
        guard()
        c.check(all(c.digest(Path(p))==h for p,h in hashes.items()))
        files={p.name:c.digest(p) for p in OUT.iterdir()}
        guard()
        save('complete.json',dict(count=c.count,elapsed=clock()-start,peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum,hashes=files))
        guard()
        print(c.count,clock()-start,c.peak_working_set())
    except BaseException:
        if (OUT/'complete.json').exists():(OUT/'complete.json').rename(OUT/'invalid.json')
        save('failed.json',[c.count,traceback.format_exc()])
        raise
