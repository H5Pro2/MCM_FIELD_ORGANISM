from time import perf_counter
start=perf_counter()
import math,json,hashlib,gzip,ctypes
from ctypes import wintypes
from pathlib import Path
from collections import Counter,defaultdict

def peak():
    v=(ctypes.c_size_t*12)()
    v[0]=ctypes.sizeof(v)
    assert ctypes.windll.psapi.GetProcessMemoryInfo(wintypes.HANDLE(-1),ctypes.byref(v),ctypes.sizeof(v))
    return v[1]

def guard():
    assert perf_counter()-start<175 and peak()<256*1024**2

P=Path(__file__).resolve().parent
S=P.parent/'merkmal10'
B=math.exp(-.15)
A=-math.expm1(-.2)
C=math.exp(-.1)
def sign(x):return int(x>0)-int(x<0)
def band(x):return int(x>=A/4)+int(x>=A)
def gap(k,i):return 'first' if i is None else str(2*(k-i)) if k-i<=4 else 'long'
def js(v):return json.dumps(v,separators=(',',':'),allow_nan=False)
def read(n):return json.loads((S/(n+'.json')).read_text())
err=0.
def near(a,b):
    global err
    err=max(err,abs(a-b))
    assert abs(a-b)<1e-12,(a,b)

def history(rows,j,arm):
    l=r=q=u=d=e=0.
    last=None
    for k,v in enumerate(rows):
        l,r,q,u=B*l,C*r+(1-B)*l,B*q,C*u+(1-B)*q
        d*=B
        p,n,t=v['before']
        if v['choice']==j:
            near(l,p+n);near(r,t);near(d,p-n)
        a=sign(v['x'])
        assert v['p']==a*sign(p-n if arm=='field' else e)
        rel=sign(v['x']*v['y'])
        g=v['g']
        near(g,A*(1-l-r-q-u)*abs(rel))
        v.update(age=gap(k,last),loads=[l,r,q,u],D=d,E=e,rel=rel)
        d=B*d+rel*g
        e=B*B*e+rel
        if rel:last=k
        l,r,u=B*l+g,C*r+(1-B)*l,C*u+(1-B)*q
        q=1-v['free']['organism.mcm_field.auditory.n'+str(j)]-l-r-u
        assert q>=-1e-12
        if v['choice']==j:near(d,v['L'][0]-v['L'][1])

def explain(f,k):
    terms=[]
    for i,v in enumerate(f[:k]):
        if not v['rel']:continue
        w=v['rel']*B**(2*(k-i)-1)
        terms.append([i,w,v['g'],*v['loads'],v['q0']])
    raw=math.fsum(t[1]*t[2] for t in terms)
    fixed=A*math.fsum(t[1] for t in terms)
    parts=[-A*math.fsum(t[1]*t[h] for t in terms) for h in range(3,7)]
    near(raw,f[k]['D']);near(fixed,A*B*f[k]['E']);near(raw,fixed+sum(parts))
    assert sign(fixed)==sign(f[k]['E']) and sign(raw)==sign(f[k]['D'])
    return [raw,fixed,parts,terms]

def analyze():
    sec=read('secondary')
    rates={tuple(k):v for k,v in read('rates')}
    primary=read('primary')
    hashes=read('complete')['hashes']
    for name in ['rates','primary','secondary','manifest']:
        assert hashlib.sha256((S/(name+'.json')).read_bytes()).hexdigest()==hashes[name+'.json']
    digest=hashlib.sha256()
    counts=defaultdict(Counter)
    risks=defaultdict(Counter)
    with (S/'rows.jsonl').open('rb') as src,(P/'paths.jsonl').open('x') as out,(P/'conflicts.jsonl.gz').open('xb') as z,gzip.open(z,'wt') as details,(P/'addresses.jsonl').open('x') as log:
        def line():
            b=next(src);digest.update(b);return json.loads(b)
        for key,arms in read('manifest')['schedule']:
            guard()
            cell,j,s,n=key
            head=line()
            assert head['key']==key
            ev=head['events']
            pair={}
            for arm in arms:
                if arm in ('field','exp'):
                    rows=[line()|line() for _ in range(320)]
                    history(rows,j,arm)
                    pair[arm]=rows
                    near(sum(bool(v['y']) for v in rows[64:])/256,rates[tuple(key)][arm])
                else:
                    for _ in range(640):digest.update(next(src))
                assert line()['arm']==arm
            f,e=pair['field'],pair['exp']
            first={}
            last=None
            c=counts[cell]
            distinct=0
            c['runs']+=1
            for k,(v,w) in enumerate(zip(f,e)):
                x,y,truth,flip,odd,lost=ev[k]
                if flip:last=k
                direct='obs' not in first
                if direct:
                    assert v['choice']==w['choice'] and v['before']==w['before']
                    near(v['E'],w['E'])
                diff=(v['choice'],v['d'])!=(w['choice'],w['d'])
                changes=dict(pred=v['p']!=w['p'],addr=diff,obs=(v['x'],v['y'])!=(w['x'],w['y']))
                new=[a for a in changes if changes[a] and a not in first]
                for a in new:
                    first[a]=k
                    c[a+('Early' if k<64 else 'Late')]+=1
                if new and direct:
                    raw,fixed,parts,terms=explain(f,k)
                    assert sign(fixed)!=sign(raw)
                    print(js([key,k,new,raw,fixed,parts,terms]),file=details)
                    if 'pred' in new:
                        c['latestField' if sign(raw)==sign(terms[-1][1]) else 'latestExp']+=1
                        c['dominant'+str(max(range(4),key=lambda i:abs(parts[i])))]+=1
                        c['matchesTruth']+=int(sign(raw)==truth)
                if k<64:continue
                if v['x'] and y and v['p']:
                    p,b,_=v['before']
                    tag='/'.join(map(str,[cell,band(abs(p-b)),band(p+b),int(4*min(p,b)>=p+b),v['age']]))
                    risks[tag].update(n=1,error=int(v['p']!=y))
                if diff:
                    distinct+=1
                    result='F' if v['y'] and not w['y'] else 'E' if w['y'] and not v['y'] else '='
                    c[result]+=1
                    c[('same' if direct else 'later')+result]+=1
                    print(js([key,k,flip,odd,lost,None if last is None else k-last,v['age'],w['age'],direct,result,v['choice'],v['d'],w['choice'],w['d']]),file=log)
            c['affected']+=int(distinct>0)
            print(js([key,first,distinct]),file=out)
        assert not src.read(1) and digest.hexdigest()==hashes['rows.jsonl']
    for cell,c in counts.items():
        v=sec[cell+'/late/exp']
        assert (c['F'],c['E'],c['F']+c['E']+c['='])==(v['fieldOnly'],v['armOnly'],v['differentAddress'])
    guard()
    result=dict(counts=counts,risks=risks,peak=peak(),seconds=perf_counter()-start,maxerr=err)
    with (P/'summary.json').open('x') as out:out.write(js(result))
    guard()
    print(js(counts),err,peak(),perf_counter()-start)

if __name__=='__main__':analyze()
