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
OUT=Path('docs/verlaesslichkeit20')
LIMIT=9735


def guard():
    c.check(c.count<=LIMIT and clock()-start<25 and c.peak_working_set()<256*1024**2)
def space(n):
    c.check(sum(p.stat().st_size for p in OUT.iterdir())+n+3145728<=25165824 and shutil.disk_usage(OUT).free>n+3145728)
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






from fractions import Fraction as Q
WORDS=[format(i,'06b') for i in range(64)]
def matrix():
    m={}
    for word in WORDS:
        j=1
        seq=[event(t,1,2 if t%4==1 else 0) for t in range(79)]
        seq[6]=event(6,1,1)
        for i,k in enumerate(word):
            if k=='1':j=4-j
            for t in (14+i*12,18+i*12):seq[t]=event(t,j,1)
        for i in range(7):
            key=word[:i]
            part=seq[0 if not i else 2+12*i:14+12*i]
            c.check(m.setdefault(key,part)==part)
    return m

def initial():return (),(),0,0,0,0

def update(mem,j,y,search,rule):
    w,ids,v,ready,p,C=mem
    write=forecast=result=None
    if search:
        if y:
            w=(*w,int(abs(y)))[-2:]
            ready=1
    elif len(w)==2:
        c.check(w==(2,2))
        if y:
            if p:
                c.check(v!=0)
                result=1 if v!=2-j else -1
                C=C+result if rule=='M' else int(C>0 or result>0) if rule=='E' else result
                p=0
            ids=(w[1],)
            v=2-j
            write=(w,v)
        elif ready and v:
            if p:p=-p
            else:
                forecast=(-1 if rule=='E' and not C else (C>0)-(C<0))
                p=-1 if C>0 else 1
        ready=0
    post=w,ids,v,ready,p,C
    if search or not y:c.check(post[1:3]==mem[1:3] and C==mem[-1])
    c.check(abs(C)<=6 and (not p or v))
    return post,dict(write=write,forecast=forecast,result=result)

def offer(mem):
    w,ids,v,r,p,C=mem
    direction=(v or 1)*(p or 1)
    return ('pending' if p else 'direct' if v else 'default'),[1e-5*max(0,k*direction) for k in (1,-1)]

def swap(u,other,back=False):
    a=(*u[:-1],other)
    c.check(a[:-1]==u[:-1] and a!=u)
    if back:
        a=(*a[:-1],u[-1])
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





def weights(word):
    k=word[:5].count('1')
    out={'F':Q(1,64),'P':0,'G':0,'U':0,'W':0}
    for p in (Q(1,5),Q(4,5)):
        for mode,q in zip('PGUW',(p,1-p,Q(1,2),Q(1,5))):
            out[mode]+=p**k*(1-p)**(5-k)*(q if word[-1]=='1' else 1-q)/2
    return out

def reference():
    lines=Path('docs/VERLAESSLICHKEIT19.txt').read_text(encoding='utf-8-sig').splitlines()
    table={r[0]:r[1:] for line in lines if len(r:=line.split())==8 and len(r[0])==5 and set(r[0])<=set('01')}
    c.check(len(table)==32)
    return table

def expected(table,rule,w):
    i='MEL'.index(rule)
    z=table[w[:5]]
    return [int(z[i]),1+int(z[-1][i]==w[-1])]

def models(data):
    out={}
    for rule in 'MEL':
        sums={k:[Q(),Q(),Q()] for k in 'FPGUW'}
        for w in WORDS:
            a,b=data[rule+w]['parts']
            for k,v in weights(w).items():
                for i,x in enumerate((a,b,21+a+b)):sums[k][i]+=v*x
        out[rule]={k:[str(x) for x in v] for k,v in sums.items()}
    return out

def fork(pair):
    a,b=clone(pair),clone(pair)
    c.check(a==b==pair and a[0][0] is not b[0][0] and a[0][2] is not b[0][2] and a[2] is not b[2])
    return a,b

def preflight(m):
    c.check(m==matrix() and len(m)==127 and sum(map(len,m.values()))==1078 and json.loads(pack(m))==m)
    table=reference()
    test={}
    for w in WORDS:
        seq=sum((m[w[:i]] for i in range(7)),[])
        c.check(len(seq)==79)
        for t,(src,l,j,v) in enumerate(seq):
            side=1
            amount=2 if t%4==1 else int(t==6)
            if t>=14 and (t-14)%12 in (0,4):
                amount=1
                side=1+2*(w[:1+(t-14)//12].count('1')%2)
            c.check(src==0 and l==.1 and j==side and sum(v)==0 and v[1]==amount*(2-j)*(-1,-1,1,1)[t%4])
            for i in (1,3):
                get,_=sensor(j,v)
                c.check([256*get(i,0),256*get(i,(-1,-1,1,1)[t%4])]==(v if i==j else [0,0]))
        for rule in 'MEL':
            u=((2,2),(2,),1,1,0,0)
            hits=[]
            for i,z in enumerate(w):
                b,r=update(u,1,0,False,rule)
                c.check(r['forecast'] is not None and update(b,1,0,False,rule)[0]==b)
                b=update(b,1,-2,True,rule)[0]
                hits.append(1+int((b[4]<0)==(z=='1')))
                j=2-u[2]*(1-2*int(z))
                u,r=update(b,j,2-j,False,rule)
                c.check(r['result']==2*int(z)-1)
                u=update(u,1,-2,True,rule)[0]
            parts=[sum(hits[:5]),hits[5]]
            c.check(parts==expected(table,rule,w))
            test[rule+w]=dict(parts=parts)
    for k in 'FPGUW':c.check(sum(weights(w)[k] for w in WORDS)==1)
    summary=models(test)
    for rule,value in zip('MEL',('31.100448','30.731808','30.9')):
        c.check(Q(summary[rule]['P'][2])==Q(value) and Q(summary[rule]['F'][2])==30)
    u=((2,2),(2,),1,1,0,3)
    fork((blank(),u,dict(t=70,last=1,hits=0)))
    c.check(swap(u,-1,True)==u and update(swap(u,-1),1,0,False,'M')[0][4]==1)
    b=update(u,1,0,False,'M')[0]
    c.check(b[4]==-1 and offer(b)==offer(swap(b,-1)))
    pack(summary)
    c.check(c.count==0)
    space(16000000)

def execute(m):
    files={}
    frozen={}
    ref={}
    edits=[]
    def segment(key,pair,seq):
        snap,u,audit=pair
        rule=key[0]
        rows=[]
        tree[key]=rows
        for ev in seq:
            t=audit['t']
            if key in ('M11110','M111101') and t in (70,74):frozen[t]=clone((snap,u,audit))
            if key=='M00110' and t==70:ref['donor']=u[-1]
            def hook(data):
                if key=='M11110':ref[70]=data
                c.check(ref[70]==data)
                if key=='M11110':return u
                edits.append((key,u,swap(u,ref['donor'])))
                return swap(u,ref['donor'],key=='Mback')
            snap,u,r=contact(snap,u,t,ev,rule,hook if t==70 and key in ('M11110','Mearly','Mback') else None)
            rows.append(r)
            audit['t']+=1
            audit['hits']+=r['hit']
            if ev[3][1] and t%2==0:audit['last']=ev[2]
        guard()
        return snap,u,audit
    def visit(rule,h,pair):
        state=segment(rule+h,pair,m[h])
        if len(h)==6:
            c.check(state[2]['t']==79)
            return
        c.check(state[2]['t']==14+12*len(h) and state[2]['last']==1+2*(h.count('1')%2))
        left,right=fork(state)
        chain.append([rule+h,state[2].copy(),state[1],hashlib.sha256(pickle.dumps(state)).hexdigest()])
        visit(rule,h+'0',left)
        c.check(right==state)
        visit(rule,h+'1',right)
        guard()
    for rule in 'MEL':
        tree={}
        chain=[]
        try:
            visit(rule,'',(blank(),initial(),dict(t=0,hits=0,last=1)))
            c.check(len(chain)==63 and sum(map(len,tree.values()))==1078)
            if rule=='M':
                c.check(ref['donor']==-1 and frozen[70][1][2:]==(1,1,0,3) and frozen[74][1][2:]==(1,1,-1,3))
                original=tree['M11110'][-4:]+tree['M111101'][:1]
                for label in ('Mearly','Mback','Mlate'):
                    t=74 if label=='Mlate' else 70
                    snap,u,audit=clone(frozen[t])
                    if t==74:
                        edits.append((label,u,swap(u,-1)))
                        u=swap(u,-1)
                    segment(label,(snap,u,audit),([] if t==74 else m['11110'][-4:])+m['111101'][:1])
                    if label=='Mback':c.check(tree[label]==original)
                    if label=='Mlate':c.check(tree[label][0]['scores']==original[-1]['scores'])
                save('edits.json',edits)
            save(rule+'_forks.json',chain)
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
    table=reference()
    paths={}
    deviations=[]
    controls={}
    limits={}
    for name,h in files.items():
        path=OUT/name
        c.check(c.digest(path)==h)
        tree=json.loads(path.read_bytes())
        rule=name[0]
        flat=[r for rows in tree.values() for r in rows]
        limits[rule]=dict(minG=min(min(r['grad']) for r in flat),
            spread=max((max(r['grad'])-min(r['grad']))/max(min(r['grad']),1e-30) for r in flat),
            margin=min(abs(r['gap']) for r in flat if r['t']>=6 and r['phase']%2==0),
            admit=min(min(r['offers'][-1].values()) for r in flat))
        if rule=='M':
            for key in ('Mearly','Mback','Mlate'):
                r=tree[key][-1]
                controls[key]=[r['site'],r['hit'],r['gap'],r['xUnits']]
        for w in WORDS:
            keys=[rule+w[:i] for i in range(7)]
            rows=sum((tree[k] for k in keys),[])
            c.check([r['t'] for r in rows]==list(range(79)))
            score=0
            for r in rows:
                score+=r['raw']['result'] or 0
                if rule=='M':c.check(score==r['post'][-1])
            blocks=[]
            for t in range(10,71,12):
                r,x,y=rows[t],rows[t+4],rows[t+8]
                f=r['raw']['forecast']
                z=x['raw']['result'] or y['raw']['result']
                blocks.append([f,z,x['site'],int(x['hit']),y['site'],int(y['hit']),int(y['hit'] and y['mem'][4]==0)])
            parts=[sum(r['hit'] for r in rows[7:70] if r['phase']%2==0),sum(r['hit'] for r in rows[70:] if r['phase']%2==0)]
            search=sum(r['hit'] for r in rows if r['phase']%2)
            total=sum(r['hit'] for r in rows)
            paths[rule+w]=dict(keys=keys,search=search,first=rows[6]['hit'],blocks=blocks,parts=parts,total=total)
            if parts!=expected(table,rule,w) or total!=21+sum(parts) or search!=20 or not rows[6]['hit'] or any(b[1]!=int(z)*2-1 or b[3]!=b[6] or not b[5] for b,z in zip(blocks,w)):
                deviations.append(rule+w)
            guard()
    return dict(paths=paths,models=models(paths),limits=limits,controls=controls,deviations=deviations)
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
    paths=[Path(__file__),OUT/'matrix.json',OUT/'PLAN.txt',Path('docs/VERLAESSLICHKEIT20_ENTSCHEIDUNG.txt'),Path('docs/VERLAESSLICHKEIT19.txt'),Path('docs/VERLAESSLICHKEIT02.txt')]
    paths.extend(Path(p) for p in json.loads(Path('docs/gruppierung30/consumed.json').read_bytes())['hashes'] if 'docs' not in Path(p).parts)
    paths.extend(Path('mcm_field_organism')/p for p in ('research_change.py','research_shared19.py','research_merkmal02.py','research_detail_loop.py'))
    paths.extend([Path('docs/AUSWAHL07.txt'),Path('tests/research_merkmal20.py'),Path('tests/research_merkmal08.py')])
    paths.extend([Path('tests/research_auswahl27.py'),Path('tests/research_compare16.py'),Path('tests/test_research_detail_loop.py')])
    hashes={str(p):c.digest(p) for p in paths}
    guard()
    save('consumed.json',dict(id='DEC-VERLAESSLICHKEIT-20-EINMAL',task='f7d2443f-19a3-4778-87d3-a3b25cd3e932',hashes=hashes))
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
