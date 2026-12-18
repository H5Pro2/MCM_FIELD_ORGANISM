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
OUT=Path('docs/verlaesslichkeit29')
LIMIT=1533


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+1048576<=4194304 and shutil.disk_usage(OUT).free>n+1048576)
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









FIX={k:('11001101010','001100111111','13311131133'+('1' if k=='W' else '3'),
        '31113113311',(54,53) if k=='W' else (53,54),
        {'W':(2,5),'4':(2,4),'V':(1,2)}[k]) for k in 'W4V'}
def matrix():
    m={}
    for k,bit in product('W4V','01'):
        seq=[event(t,1,2 if t%4==1 else 0) for t in range(151)]
        j=1
        seq[6]=event(6,1,1)
        for i,z in enumerate(FIX[k][0]+bit):
            if z=='1':j=4-j
            for t in (14+i*12,18+i*12):seq[t]=event(t,j,1)
        m[k+bit]=seq
    return m


def initial():return (),(),0,0,0,(0,0,0,0,0,()),None

def learn(rule,h,q,result):
    d,b,r,n,flag,window=h
    c.check(q==2*d-1)
    entry=None
    if b:
        y=int(q==result)
        chosen=-q if 2*r<n else q
        good=int(chosen==result)
        r+=y
        n+=1
        entry=dict(Y=y,first=chosen,good=good,added=(r,n-r),half=False)
        if rule=='4':
            window=(*window,y)[-4:]
            r,n=sum(window),len(window)
        elif rule=='V':
            if flag and not good:
                entry['half']=True
                r,n,flag=r//2,r//2+(n-r)//2,0
            else:flag=1-good
        entry['retained']=(r,n-r)
    if q==result:b=0
    elif b:d,b=1-d,0
    else:b=1
    c.check(0<=r<=n<=6)
    return (d,b,r,n,flag,window),entry

def update(mem,j,y,search,rule):
    w,ids,v,ready,p,h,q=mem
    write=forecast=result=correct=entry=None
    if search:
        if y:
            w=(*w,int(abs(y)))[-2:]
            ready=1
    elif len(w)==2:
        c.check(w==(2,2))
        if y:
            if p:
                c.check(v!=0 and q in (-1,1))
                result=1 if v!=2-j else -1
                correct=q==result
                h,entry=learn(rule,h,q,result)
                p,q=0,None
            ids=(w[1],)
            v=2-j
            write=(w,v)
        elif ready and v:
            if p:p=-p
            else:
                q=forecast=2*h[0]-1
                p=q if h[1] and 2*h[2]<h[3] else -q
        ready=0
    post=w,ids,v,ready,p,h,q
    if search or not y:c.check(post[1:3]==mem[1:3] and h==mem[5])
    c.check(bool(p)==(q is not None) and (not p or v))
    return post,dict(entry=entry,estimate=(h[2]+1)/(h[3]+2) if forecast and h[1] else None,write=write,forecast=forecast,result=result,original=mem[-1],correct=correct)

def offer(mem):
    w,ids,v,r,p,h,q=mem
    s=(v or 1)*(p or 1)
    return ('pending' if p else 'direct' if v else 'default'),[1e-5*max(0,k*s) for k in (1,-1)]



def edit(u,kind):
    d,b,r,n,flag,window=u[5]
    c.check((d,b,u[3],u[-1])==(1,1,1,1))
    c.check((r,n,flag,u[2],u[4])==((1,2,0,1,-1) if kind=='late' else (1,4,1,-1,-1)))
    a=(*u[:5],(d,b,r,n,1-flag,window),u[-1])
    c.check(a!=u and offer(a)==offer(u))
    if kind=='back':
        a=(*a[:5],u[5],a[-1])
        c.check(a==u)
    return a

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


def flow(snap,field,*args,prior=None,trace=None,extra=None):
    state,ph,L=snap
    end,u,g,errors,f=joint(state,L,field,*args) if prior is None else coupled(extra,prior,trace,state,L,field,*args)
    for error in errors:c.near(error)
    local={i:(p+n,0.,r) for i,(p,n,r) in u.items()}
    for i,v in free(end,local).items():c.near(v-f[i])
    return end,ph,local


def contact(snap,mem,n,event,rule,hook=None):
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
    prior_choice=offer(mem),j
    step,values=receive(plan,*c.contact(n*10+5),read)
    c.inspect(step)
    c.check(used==[(j,0),(j,d)])
    x,y=[z*256 for z in values]
    c.check([x,y]==(vals if target==j else [0,0]))

    c.check(phase==n%4 and (not phase%2 or j==phase))
    if not phase%2:c.check(j==(3 if scores[1]>scores[0] else 1))
    trace=[]
    effective=hook((snap,mem,mid,step.state,values,delta,scores,j)) if hook else mem
    post,raw=update(effective,j,y,phase%2,rule)
    raw['source'],offers=offer(post)
    raw['effective']=effective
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
    q=[next(e.forward for e in state.edges if (e.first,e.second)==(plan.source,c.f.ids[k])) for k in (1,3)]
    record['products']=[x*g for x,g in zip(q,gradients)]
    record['xUnits']=(q[0]-q[1])*1e5
    for v,z in zip(scores,record['products']):c.near(v-z)
    pack(record)
    guard()
    return end,post,record




def clone(pair):
    child=pickle.loads(pickle.dumps(pair))
    c.check(child==pair and child[0][0] is not pair[0][0] and child[0][2] is not pair[0][2])
    return child





def fork(pair):
    a,b=clone(pair),clone(pair)
    c.check(a==b==pair and a[0][0] is not b[0][0] and a[0][2] is not b[0][2] and a[2] is not b[2])
    return a,b



def summary(rows,key):
    k,bit=key
    word,fore,first,targets,totals,pair=FIX[k]
    targets+='13'[int(bit)]
    blocks=[]
    errors=[]
    losses=[]
    for i,t in enumerate(range(10,151,12)):
        a,b,d=rows[t],rows[t+4],rows[t+8]
        f=a['raw']['forecast']
        z=b['raw']['result'] or d['raw']['result']
        est=a['raw']['estimate']
        if est is not None and z is not None:losses.append((est-int(f==z))**2)
        if (f,b['site'],d['site'],z,b['hit'],d['hit'])!=(2*int(fore[i])-1,int(first[i]),int(targets[i]),2*int((word+bit)[i])-1,first[i]==targets[i],True):errors.append(i+1)
        entry=b['raw']['entry'] or d['raw']['entry']
        if (i%2==1)!=(entry is not None):errors.append(['warning',i+1])
        if entry and (entry['Y']!=int(f==z) or entry['good']!=int(b['hit'])):errors.append(['book',i+1])
        blocks.append([f,est,z,b['site'],b['hit'],d['site'],d['hit'],bool(d['hit'] and not d['mem'][4])])
    total=sum(x['hit'] for x in rows)
    return dict(blocks=blocks,errors=errors,expected=totals[int(bit)],total=total,
        search=sum(x['hit'] for x in rows if x['phase']%2),first=rows[6]['hit'],
        acquisition=sum(x['hit'] for x in rows[7:142] if x['phase']%2==0),
        final=sum(x['hit'] for x in rows[142:] if x['phase']%2==0),
        closed=sum(b[2]!=None for b in blocks),losses=losses,brier=sum(losses)/len(losses) if losses else None)

def preflight(m):
    c.check(m==matrix() and json.loads(pack(m))==m)
    for key,seq in m.items():
        k,bit=key
        word,fore,first,targets,totals,pair=FIX[k]
        targets+='13'[int(bit)]
        c.check(seq[:146]==m[k+'0'][:146] and len(seq)==151)
        for t,(src,l,j,v) in enumerate(seq):
            side=1
            amount=2 if t%4==1 else int(t==6)
            if t>=14 and (t-14)%12 in (0,4):
                amount=1
                side=int(targets[(t-14)//12])
            c.check(src==0 and l==.1 and j==side and sum(v)==0 and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
        fork((blank(),initial(),dict(t=0,hits=0)))
        u=initial()
        dummy=[]
        for t,(_,_,j,v) in enumerate(seq):
            site=1 if t%2 else 2-(u[2] or 1)*(u[4] or 1)
            if t==142:
                c.check(u[5][2:4]==pair)
            if t==146 and k=='V':c.check(edit(u,'late')[-1]==1)
            y=v[1] if site==j else 0
            post,raw=update(u,site,y,t%2,k)
            if t==126 and k=='V':
                c.check(edit(u,'back')==u and post[5][2:5]==(1,2,0))
                c.check(update(edit(u,'early'),site,y,0,k)[0][5][2:5]==(2,5,1))
            dummy.append(dict(mem=u,site=site,phase=t%4,hit=bool(y),raw=raw))
            u=post
        x=json.loads(pack(summary(dummy,key)))
        c.check(not x['errors'] and x['total']==x['expected'] and x['search']==38 and x['closed']==12)
    c.check(c.count==0)
    space(2400000)

def execute(m):
    tree={}
    frozen={}
    ref={}
    edits=[]
    def segment(k,label,pair,seq):
        snap,u,audit=pair
        rows=[]
        tree[k+label]=rows
        for ev in seq:
            t=audit['t']
            if label=='prefix' and t==126:frozen[k,126]=clone((snap,u,audit))
            def hook(data):
                if label=='prefix':ref[k]=data
                c.check(ref[k]==data)
                if label=='prefix':return u
                edits.append([k,label,u,edit(u,'early')])
                return edit(u,label)
            snap,u,r=contact(snap,u,t,ev,k,hook if t==126 else None)
            rows.append(r)
            audit['t']+=1
            audit['hits']+=r['hit']
            if ev[3][1] and t%2==0:audit['last']=ev[2]
        guard()
        return snap,u,audit
    try:
        for k in 'W4V':
            pre=segment(k,'prefix',(blank(),initial(),dict(t=0,hits=0,last=1)),m[k+'0'][:146])
            left,right=fork(pre)
            frozen[k,146]=clone(pre)
            edits.append([k,'fork',pre[1],pre[2].copy(),hashlib.sha256(pickle.dumps(pre)).hexdigest()])
            segment(k,'0',left,m[k+'0'][146:])
            c.check(pre==right==frozen[k,146])
            segment(k,'1',right,m[k+'1'][146:])
            c.check(tree[k+'0'][0]['scores']==tree[k+'1'][0]['scores'])
        for k in 'V':
            c.check(tree['Vprefix'][126]['raw']['entry']['half'])
            original=tree[k+'prefix'][126:]+tree[k+'0'][:1]
            for label in ('early','back','late'):
                t=146 if label=='late' else 126
                snap,u,audit=clone(frozen[k,t])
                c.check(ledger(snap)==original[t-126]['before'] and u==original[t-126]['mem'])
                if t==146:
                    edits.append([k,label,u,edit(u,label)])
                    u=edit(u,label)
                segment(k,label,(snap,u,audit),m[k+'0'][t:147])
                if label=='back':c.check(tree[k+label]==original)
                if label=='late':c.check(tree[k+label][0]['scores']==original[-1]['scores'])
        c.check(c.count==LIMIT and sum(map(len,tree.values()))==511)
        save('copies.json',edits)
        save('paths.json',tree)
        return {p:c.digest(OUT/p) for p in ('paths.json','copies.json')}
    except BaseException:
        if not (OUT/'paths.json').exists():save('partial.json',tree)
        raise

def analyse(files):
    for name,h in files.items():c.check(c.digest(OUT/name)==h)
    tree=json.loads((OUT/'paths.json').read_bytes())
    flat=sum(tree.values(),[])
    limits=dict(minG=min(min(r['grad']) for r in flat),
        spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in flat),
        margin=min(abs(r['gap']) for r in flat if r['t']>=6 and r['phase']%2==0),
        admit=min(min(r['offers'][-1].values()) for r in flat))
    paths={}
    controls={}
    for k in 'W4V':
        for b in '01':
            rows=tree[k+'prefix']+tree[k+b]
            c.check([r['t'] for r in rows]==list(range(151)))
            paths[k+b]=summary(rows,k+b)
        if k!='V':continue
        for label in ('early','back','late'):
            r=tree[k+label][-1]
            controls[k+label]=[r['site'],r['hit'],r['gap'],r['xUnits'],r['raw']['original']]
    guard()
    return dict(paths=paths,controls=controls,limits=limits)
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT29_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT28.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-29-EINMAL',task='3a6b612a-1e0c-495f-86b8-8fe3811b170a',hashes=hashes))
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
