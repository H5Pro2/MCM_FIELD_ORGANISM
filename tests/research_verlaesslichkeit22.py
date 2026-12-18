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
OUT=Path('docs/verlaesslichkeit22')
LIMIT=7596


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+2097152<=16777216 and shutil.disk_usage(OUT).free>n+2097152)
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







RULES=('A','M','L','E','K3','K5','Z')
CUT={'2':98,'3':218,'4':218,'5':222}
EXPECTED=[[89,88,88,85,88,88,88],[89,91,91,82,89,91,91],[88,89,87,84,89,89,89],[87,88,86,83,88,88,88],[88,87,87,84,87,87,87]]
def matrix():
    m={}
    for k in '12345':
        word={'2':'000000110000000000','3':'000000101000000110'}.get(k,'000000101000000111')
        seq=[event(t,1,2 if t%4==1 else 0) for t in range(223)]
        seq[6]=event(6,1,1)
        j=1
        for i,z in enumerate(word):
            if z=='1':j=4-j
            for t in (14+i*12,18+i*12):
                if t!={'4':218,'5':222}.get(k):seq[t]=event(t,j,1)
        m[k]=seq
    return m

def initial(rule):
    return (),(),0,0,0,((0,0) if rule=='A' else () if rule.startswith('K') else 0),None

def direction(rule,h):
    if rule=='A':return h[0]
    return int((sum(h) if rule.startswith('K') else h)>0)

def learn(rule,h,pred,result):
    if rule=='A':
        d,w=h
        if pred==result:return d,0
        return (1-d,0) if w else (d,1)
    if rule=='M':return h+result
    if rule=='L':return result
    if rule=='E':return int(h or result>0)
    if rule=='Z':return .75*h+result
    return (*h,result)[-int(rule[1]):]

def update(mem,j,y,search,rule):
    w,ids,v,ready,p,h,q=mem
    write=forecast=result=correct=None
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
                h=learn(rule,h,q,result)
                p,q=0,None
            ids=(w[1],)
            v=2-j
            write=(w,v)
        elif ready and v:
            if p:p=-p
            else:
                q=forecast=2*direction(rule,h)-1
                p=-q
        ready=0
    post=w,ids,v,ready,p,h,q
    if search or not y:c.check(post[1:3]==mem[1:3] and h==mem[5])
    c.check(bool(p)==(q is not None) and (not p or v))
    return post,dict(write=write,forecast=forecast,result=result,original=mem[-1],correct=correct)

def offer(mem):
    w,ids,v,r,p,h,q=mem
    s=(v or 1)*(p or 1)
    return ('pending' if p else 'direct' if v else 'default'),[1e-5*max(0,k*s) for k in (1,-1)]

def edit(u,kind,donor):
    d,w=u[5]
    c.check(donor==0 and ((d,w)==(1,0) if kind=='late' else (d,w)==(0,1)))
    a=(*u[:5],(0,w) if kind=='late' else (d,donor),u[-1])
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


def summary(rows,rule):
    blocks=[]
    hist=''
    turns=[]
    errors=[]
    openCases=[]
    immediate=late=direct=correct=0
    for i,t in enumerate(range(10,223,12),1):
        a,b,d=rows[t],rows[t+4],rows[t+8]
        f=a['raw']['forecast']
        z=b['raw']['result'] or d['raw']['result']
        h=a['mem'][5]
        kind='start' if i==1 else 'fallback' if (rule in ('M','Z') and h==0 or rule.startswith('K') and sum(h)==0) else 'prediction'
        if z is None:openCases.append(i)
        else:
            hist+=str(int(z>0))
            if f!=z:errors.append(i)
            else:correct+=1
        immediate+=int(b['raw']['result'] is not None)
        late+=int(d['raw']['result'] is not None)
        direct+=int(d['hit'] and not d['mem'][4])
        if direction(rule,h)!=direction(rule,d['post'][5]):turns.append(i)
        blocks.append([kind,f,z,b['site'],b['hit'],d['site'],d['hit'],a['mem'][5],d['post'][5]])
    return dict(blocks=blocks,errors=errors,turns=turns,open=openCases,range18=[correct,correct+len(openCases)],
        immediate=immediate,late=late,direct=direct,search=sum(r['hit'] for r in rows if r['phase']%2),
        first=rows[6]['hit'],acquire=sum(r['hit'] for r in rows[7:190] if r['phase']%2==0),
        final=sum(r['hit'] for r in rows[190:] if r['phase']%2==0),total=sum(r['hit'] for r in rows))

def preflight(m):
    c.check(m==matrix() and json.loads(pack(m))==m)
    for k,t in CUT.items():c.check(m[k][:t]==m['1'][:t] and m[k][t]!=m['1'][t])
    for k,seq in m.items():
        c.check(len(seq)==223)
        changes={'2':(7,8),'3':(7,9,16,17)}.get(k,(7,9,16,17,18))
        for t,(src,l,j,v) in enumerate(seq):
            side=1
            amount=2 if t%4==1 else int(t==6)
            if t>=14 and (t-14)%12 in (0,4) and (k,t) not in [('4',218),('5',222)]:
                amount=1
                side=1+2*(sum(i<=1+(t-14)//12 for i in changes)%2)
            c.check(src==0 and l==.1 and j==side and sum(v)==0 and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
    for rule in RULES:
        fork((blank(),initial(rule),dict(t=0,hits=0)))
        u=((2,2),(2,),1,1,0,initial(rule)[5],None)
        for j in (3,1):
            b,r=update(u,1,0,False,rule)
            c.check(r['forecast'] is not None and update(b,1,0,False,rule)[0]==b)
            b=update(b,1,-2,True,rule)[0]
            y,r=update(b,1,0,False,rule)
            c.check(y[-1]==b[-1] and y[4]==-b[4])
            if rule=='A' and j==1:
                c.check(edit(y,'back',0)==y and update(edit(y,'early',0),1,1,False,rule)[0][5]==(0,1))
            u,r=update(y,j,2-j,False,rule)
            c.check(r['result']==1 and u[4]==0)
            u=update(u,1,-2,True,rule)[0]
        if rule=='A':
            b=edit(update(u,1,0,False,rule)[0],'late',0)
            c.check(b[-1]==1 and update(b,3,-1,False,rule)[1]['correct'])
        dummy=[dict(hit=False,phase=i%4,mem=u,post=u,site=1,raw=dict(forecast=-1,result=None)) for i in range(223)]
        c.check(len(json.loads(pack(summary(dummy,rule)))['open'])==18)
    c.check(c.count==0)
    space(12000000)

def execute(m):
    files={}
    for rule in RULES:
        tree={}
        frozen={}
        ref={}
        log=[]
        def segment(label,pair,seq):
            snap,u,audit=pair
            rows=[]
            tree[label]=rows
            for ev in seq:
                t=audit['t']
                if label=='1':
                    for child,startAt in CUT.items():
                        if t==startAt:
                            pair0=(snap,u,audit)
                            left,right=fork(pair0)
                            frozen[child]=right
                            log.append([child,t,hashlib.sha256(pickle.dumps(pair0)).hexdigest(),audit.copy(),u])
                            snap,u,audit=left
                    if rule=='A' and t in (210,218):frozen[t]=clone((snap,u,audit))
                def hook(data):
                    if label=='1':ref[210]=data
                    c.check(ref[210]==data)
                    if label=='1':return u
                    log.append([label,u,edit(u,'early',ref['donor'])])
                    return edit(u,label,ref['donor'])
                snap,u,r=contact(snap,u,t,ev,rule,hook if rule=='A' and t==210 and label in ('1','early','back') else None)
                rows.append(r)
                if label=='1' and rule=='A' and t==186:ref['donor']=u[5][1]
                audit['t']+=1
                audit['hits']+=r['hit']
                if ev[3][1] and t%2==0:audit['last']=ev[2]
            guard()
        try:
            segment('1',(blank(),initial(rule),dict(t=0,hits=0,last=1)),m['1'])
            orig=tree['1']
            for k,t in CUT.items():
                snap,u,audit=frozen[k]
                c.check(ledger(snap)==orig[t]['before'] and u==orig[t]['mem'] and audit['t']==t and audit['hits']==sum(r['hit'] for r in orig[:t]))
                segment(k,clone(frozen[k]),m[k][t:])
                c.check(tree[k][0]['scores']==orig[t]['scores'])
            c.check(sum(map(len,tree.values()))==359)
            if rule=='A':
                c.check(ref['donor']==0 and orig[210]['hit'] and orig[210]['raw']['result']==1 and orig[218]['mem'][-1]==1)
                for k in ('early','back','late'):
                    t=218 if k=='late' else 210
                    snap,u,audit=clone(frozen[t])
                    if k=='late':
                        log.append([k,u,edit(u,k,0)])
                        u=edit(u,k,0)
                    segment(k,(snap,u,audit),m['1'][t:219])
                    if k=='back':c.check(tree[k]==orig[210:219])
                    if k=='late':c.check(tree[k][0]['scores']==orig[218]['scores'] and tree[k][0]['raw']['original']==1)
            save(rule+'_copies.json',log)
            name=rule+'.json'
            save(name,tree)
            files[name]=c.digest(OUT/name)
            guard()
        except BaseException:
            if not (OUT/(rule+'.json')).exists():save(rule+'_partial.json',tree)
            raise
    c.check(c.count==LIMIT)
    return files

def analyse(files):
    paths={}
    deviations=[]
    controls={}
    limits={}
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        tree=json.loads(path.read_bytes())
        rule=name[:-5]
        flat=[r for rows in tree.values() for r in rows]
        limits[rule]=dict(minG=min(min(r['grad']) for r in flat),
            spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in flat),
            margin=min(abs(r['gap']) for r in flat if r['t']>=6 and r['phase']%2==0),
            admit=min(min(r['offers'][-1].values()) for r in flat))
        if rule=='A':
            for key in ('early','back','late'):
                r=tree[key][-1]
                controls[key]=[r['site'],r['hit'],r['gap'],r['xUnits'],r['raw']['original'],r['raw']['correct']]
        for k in '12345':
            rows=tree['1'][:CUT.get(k,0)]+tree[k]
            c.check([r['t'] for r in rows]==list(range(223)))
            if rule=='A':
                hist=''
                for r in rows:
                    z=r['raw']['result']
                    if z:hist+=str(int(z>0))
                    if r['post'][5][0]!=int(hist.rfind('11')>hist.rfind('00')):deviations.append([rule,k,r['t']])
            x=summary(rows,rule)
            x['expected']=EXPECTED[int(k)-1][RULES.index(rule)]
            paths[rule+'/'+k]=x
            if x['total']!=x['expected'] or x['search']!=56 or not x['first'] or x['total']!=57+x['acquire']+x['final']:deviations.append([rule,k])
            guard()
    return dict(paths=paths,limits=limits,controls=controls,deviations=deviations)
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT22_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT21.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-22-EINMAL',task='248cd270-c312-4ca0-9732-5a3363bcd469',hashes=hashes))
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
