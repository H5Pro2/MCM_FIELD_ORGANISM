"""One-shot execution of the full MV19 design only."""
from time import perf_counter as clock
start=clock()
import gzip,json,hashlib,shutil,traceback,os,statistics
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
from tests import research_merkmal20 as m
c=m.c
check=c.check
D=Path('docs/merkmal21')
DOMAIN='MV19-12bc5cc8-v1'
LIMIT=3225600
MAIN=('link','last','fourth','exp','majority')
ALL=MAIN+('separate','gap')
STRATA=list(product((1,3),(-1,1),(-1,1),('XY','XZ')))
def design():
    for cell in 'SWN':
        for s in STRATA:
            for n in range(2 if cell=='N' else 18):
                yield (cell,*s,n),ALL if n<4 else MAIN

def guard():
    check(c.count<=LIMIT and clock()-start<4190 and c.peak_working_set()<256*1024**2)

def space(size,reserve=16<<20):
    guard()
    check(sum(p.stat().st_size for p in D.iterdir())+size+reserve<=384<<20)
    check(shutil.disk_usage(D).free>size+reserve)

def encode(x):
    return json.dumps(x,allow_nan=False,separators=(',',':')).encode()
def sha(blob):
    return hashlib.sha256(blob).hexdigest()
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(name,obj):
    data=encode(obj)
    space(len(data))
    with (D/name).open('xb') as f:check(f.write(data)==len(data))
    check(digest(D/name)==sha(data))

def block(f,index,key,obj):
    data=encode(obj)
    blob=gzip.compress(data+b'\n',compresslevel=2,mtime=0)
    pos=f.tell()
    line=encode([key,pos,len(blob),sha(data),sha(blob)])+b'\n'
    space(len(blob)+len(line))
    check(f.write(blob)==len(blob))
    f.seek(pos)
    check(f.read(len(blob))==blob and gzip.decompress(blob)==data+b'\n')
    check(index.write(line)==len(line))
    guard()

def replay(f,index,key):
    label,pos,size,h,z=json.loads(index.readline())
    check(label==list(key) and pos==f.tell())
    blob=f.read(size)
    check(sha(blob)==z)
    data=gzip.decompress(blob)
    check(data[-1:]==b'\n' and sha(data[:-1])==h)
    return json.loads(data)

def execute(matrix):
    seen=set()
    with (D/'blocks.gz').open('x+b',buffering=0) as f,(D/'index.jsonl').open('xb',buffering=0) as idx:
        for i,(key,arms) in enumerate(matrix):
            cell,j,a,b,E,n=key
            e=int(E=='XZ')
            seq=tuple(m.generate(DOMAIN,key,320))
            h=sha(encode(seq))
            check(len(seq)==320 and h not in seen)
            seen.add(h)
            block(f,idx,key,seq)
            for arm in arms:
                count=c.count
                rows=m.armrun(arm,j,seq)
                guard()
                check(len(rows)==320 and c.count-count==960 and sha(encode(seq))==h)
                report=m.evaluate(j,e,seq,rows)
                block(f,idx,(*key,arm),(rows,report))
                guard()
            if (i+1)%32==0:print(i+1,c.count,round(clock()-start,2),c.peak_working_set(),f.tell(),flush=True)
    check(len(seen)==608 and c.count==LIMIT)

def collect(acc,report,rows,seq,j,e,cell):
    acc['summary']['runs']+=1
    for name,h in report['counts'].items():acc[name].update(h)
    first=report['first']
    for name,x in [('E',first[e]),('F',first[1-e]),('both',max(first) if None not in first else None)]:
        acc['first'+name][str(x)]+=1
    acc['summary']['zeroI']+=not report['counts']['evalI']['n']
    for k,(evt,row) in enumerate(zip(seq,rows,strict=True)):
        path,(u,v),ab,noise,sw=evt
        i,x,p,d,y,g,pre,post,*_=row
        check(i==(k%4 if k%2 else 1+2*int(row[-1][1]>row[-1][0])))
        check(d==((-1,-1,1,1)[k%4] if k%2 or not p else (2-i)*p))
        check(x==(u if i==j else 0) and y==(v if i==j and d==(2-i)*v else 0))
        check(bool(g)==bool('X' in path and x*y))
        stage='eval' if k>=64 else 'learn'
        acc[stage+'Mask'][str((int(i==j),int(bool(u)),int(bool(v))))]+=1
        if cell!='N' and k>=64:
            for label,idx in [('E',e),('F',1-e)]:
                acc['relation'+label][str((m.sign(pre[idx])*ab[idx],m.sign(post[idx])*ab[idx]))]+=1
    if cell=='N':return
    for k,kind,n,hits in report['exceptions']:
        acc['exception'+kind].update(events=1,offers=n,hits=hits,short=int(n<4))
    for ep in report['episodes']:
        k=ep['k']
        prior=rows[k][6][e]*seq[k][2][e]>0
        check(prior==ep['pre'])
        for label in ('all','already' if prior else 'notYet','return' if ep['returned'] else 'initial'):
            z=acc['episode_'+label]
            z.update(n=1,held=int(ep['held']),loss=int(ep['held'] and ep['lost'] is not None),
                     recovered=int(ep['held'] and ep['recovered'] is not None))
            for idx,t in enumerate(ep['times']):
                acc['time_'+label+str(idx)][str(t)]+=1
                acc['offer_'+label+str(idx)][str((t is None,ep['offers'][idx]))]+=1
                for d,status in zip((1,4,8,16),ep['horizon'][idx]):z[f'{idx}/{d}/{status}']+=1

def audit(matrix,hashes):
    stats=defaultdict(lambda:defaultdict(Counter))
    rates={cell:[[] for _ in STRATA] for cell in 'SW'}
    values=[]
    total=0
    with (D/'blocks.gz').open('rb') as f,(D/'index.jsonl').open('rb') as idx:
        for key,arms in matrix:
            cell,j,a,b,E,n=key
            e=int(E=='XZ')
            seq=replay(f,idx,key)
            check(len(seq)==320)
            record={}
            for arm in arms:
                rows,report=replay(f,idx,(*key,arm))
                check(len(rows)==320 and report==m.evaluate(j,e,seq,rows))
                h=report['counts']['evalI']
                check(report['rate']==h['hit']/max(1,h['n']))
                record[arm]=report['rate']
                collect(stats[cell+'_'+arm],report,rows,seq,j,e,cell)
                if cell!='N' and arm in MAIN and n<4:
                    collect(stats[cell+'_subset_'+arm],report,rows,seq,j,e,cell)
                total+=len(rows)
                guard()
            check(tuple(record)==arms)
            values.append((key,record))
            if cell!='N':rates[cell][STRATA.index(key[1:5])].append(record)
        check(not f.read(1) and not idx.read(1))
    check(total==1075200 and len(values)==608 and c.count==LIMIT)
    check(all(digest(p)==h for p,h in hashes.items()))
    check(json.loads((D/'matrix.json').read_bytes())==json.loads(encode(matrix)))
    guard()
    decisions=m.eight(rates)
    check(len(decisions)==8)
    for name,v in list(decisions.items()):
        cell,arm=name.split('_')
        groups=rates[cell]
        means={a:statistics.mean(row[a] for g in groups for row in g) for a in ('link',arm)}
        sd=[statistics.stdev(100*(r['link']-r[arm]) for r in g) for g in groups]
        check(abs(v[0]-100*(means['link']-means[arm]))<1e-10)
        check(abs(v[1]-(sum(x*x for x in sd)/18)**.5/16)<1e-10)
        decisions[name]=dict(means=means,sd=sd,result=v)
    save('rates.json',values)
    save('secondary.json',stats)
    save('primary.json',decisions)

def main():
    matrix=list(design())
    check(len(matrix)==len(dict(matrix))==608 and set(ALL)==set(m.METHODS))
    check(Counter(a for k,arms in matrix for a in arms)==Counter({a:608 if a in MAIN else 160 for a in ALL}))
    check(sum(len(a) for k,a in matrix)*960==LIMIT)
    check(shutil.disk_usage(D).free>384<<20)
    save('matrix.json',matrix)
    files=[Path(__file__),D/'matrix.json',D/'PLAN.txt',Path('docs/MERKMAL19_PLAN.txt'),
           Path('docs/MERKMAL21_ENTSCHEIDUNG.txt'),Path('docs/merkmal20/complete.json'),c.DLL]
    files+=list(Path('tests').glob('research_*.py'))+list(Path('mcm_field_organism').glob('*.py'))
    files+=list(Path('tests').glob('test_research*.py'))
    hashes={str(p):digest(p) for p in files}
    for p,h in json.loads(Path('docs/merkmal20/consumed.json').read_bytes())['hashes'].items():
        check(digest(p)==h)
    save('consumed.json',dict(id='DEC-MERKMALSVERKNUEPFUNG-21-EINMAL',task='13e2f35e-99d3-4301-b3dc-6ecff061d12e',
                              domain=DOMAIN,hashes=hashes))
    hashes[str(D/'consumed.json')]=digest(D/'consumed.json')
    m.guard=guard
    m.start=c.start=start
    m.LIMIT=LIMIT
    c.setup(LIMIT,4190)
    check(m.hint.__globals__['guard'] is guard and c.limit==LIMIT and c.deadline==4190)
    m.prepare,m.receive,m.passive,m.acquire=m.measured_loop(Counter(),True,True)
    guard()
    execute(matrix)
    elapsed=clock()-start
    audit(matrix,hashes)
    final={}
    for p in D.iterdir():
        final[p.name]=digest(p)
        guard()
    save('complete.json',dict(hashes=final,count=c.count,fieldStage=elapsed,elapsed=clock()-start,
                              peak=c.peak_working_set(),worst=c.worst,minimum=c.minimum))
    guard()
    print('Complete',clock()-start,c.count,c.peak_working_set())

if __name__=='__main__':
    check({p.name for p in D.iterdir()}=={'PLAN.txt'})
    try:
        main()
    except BaseException:
        if (D/'complete.json').exists():(D/'complete.json').rename(D/'invalid.json')
        data=encode([c.count,clock()-start,traceback.format_exc()])
        if shutil.disk_usage(D).free>len(data) and sum(p.stat().st_size for p in D.iterdir())+len(data)<384<<20:
            with (D/'failed.json').open('xb') as f:f.write(data)
        raise
