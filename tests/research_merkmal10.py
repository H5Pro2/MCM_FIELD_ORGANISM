"""One-shot execution of the unchanged MV09 design."""
from time import perf_counter as clock
start=clock()
import json,sys,os,shutil,hashlib,traceback,platform,math
from pathlib import Path
from statistics import stdev,mean
from collections import Counter,defaultdict
from tests import research_merkmal09 as m
from tests import research_compare16 as c
from numpy import __version__ as numpy_version

OUT=Path('docs/merkmal10')
LIMIT=2764800
CAP=805306368
used=0
raw=hashlib.sha256()
count=0
ID='DEC-MERKMALSVERKNUEPFUNG-10-EINMAL'

def guard():
    c.check(c.count<=LIMIT and clock()-start<4190 and c.peak_working_set()<256*1024**2)

def digest(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while b:=f.read(1024**2):
            h.update(b)
            guard()
    return h.hexdigest()

def encode(obj):
    return (json.dumps(obj,default=float,allow_nan=False,separators=(',',':'))+'\n').encode()

def write(f,b,reserve):
    global used
    c.check(used+len(b)+reserve<=CAP)
    used+=len(b)
    c.check(f.write(b)==len(b))

def save(name,obj):
    guard()
    with (OUT/name).open('xb') as f:write(f,encode(obj),1024**2)
    guard()

def emit(**obj):
    global count
    b=encode(obj)
    write(log,b,16*1024**2)
    raw.update(b)
    count+=1

def sources():
    files={Path(x.__file__).resolve() for x in tuple(sys.modules.values())
           if getattr(x,'__file__',None) and x.__name__.split('.')[0] in ('tests','mcm_field_organism')}
    files.update(Path(p).resolve() for p in ['docs/MERKMAL09_PLAN.txt','docs/MERKMAL10_ENTSCHEIDUNG.txt',
                 'docs/merkmal09/README.txt','docs/merkmal09/consumed.json','docs/merkmal09/complete.json',
                 'mcm_field_organism/research_ring.c',c.DLL,__file__])
    return {str(p):digest(p) for p in sorted(files)}

def verify(plan):
    expected={(z,j,s,n):m.ARMS if n<8 else m.CORE for z in ('00','01','10','11','null')
              for j in (1,3) for s in (-1,1) for n in range(8 if z=='null' else 48)}
    c.check(len(plan)==len(expected)==800 and dict(plan)==expected)
    c.check(Counter(a for k,arms in plan for a in arms)==
            Counter(field=800,last=800,exp=800,balanced=160,cut=160,fourth=160))

def secondary(plan,data):
    tables=defaultdict(Counter)
    with (OUT/'rows.jsonl').open('rb') as f:
        for key,arms in plan:
            cell,j,s,n=key
            first=json.loads(next(f))
            c.check(tuple(first['key'])==key)
            ev=first['events']
            base=[]
            for arm in arms:
                rows=[]
                for k in range(320):
                    a,b=json.loads(next(f)),json.loads(next(f))
                    c.check(all(tuple(v['key'])==key and v['k']==k and v['arm']==arm for v in (a,b)))
                    row=(a['choice'],m.sign(a['x']),m.sign(b['y']),a['p'],a['d'])
                    rows.append(row)
                    w='early' if k<64 else 'late'
                    x,y,r,flip,odd,lost=ev[k]
                    hit=int(bool(b['y']))
                    t=tables[f'{cell}/{w}/{arm}']
                    t['simultaneous']+=int(flip and odd)
                    t['tieF']+=int(k%2==0 and b['scores'][0]==b['scores'][1])
                    if hit and a['x']==-b['y']:
                        c.check(b['g']>0 and abs(b['dq'])<=1e-12)
                        t['cancelGain']+=b['g']
                    if arm=='field':
                        base.append(row)
                        if n<8:tables[f'{cell}/{w}/subset']['hit']+=hit
                    else:
                        v=base[k]
                        t['differentSite']+=int(v[0]!=row[0])
                        t['differentAddress']+=int((v[0],v[4])!=(row[0],row[4]))
                        t['fieldOnly']+=int(v[2]!=0 and hit==0)
                        t['armOnly']+=int(v[2]==0 and hit==1)
                rec=json.loads(next(f))
                windows,episodes=m.evaluate(key,ev,rows,64)
                c.check(tuple(rec['key'])==key and rec['arm']==arm and rec['integrations']==960)
                c.check(rec['windows']==windows and rec['episodes']==episodes)
                c.check(data[key][arm]==windows[1]['hit']/256)
                for w,v in zip(('early','late'),windows):
                    tables[f'{cell}/{w}/{arm}'].update(v)
                    tables[f'{cell}/{w}/{arm}/{j}/{s}'].update(v)
                for e in episodes:
                    w='early' if e['start']<64 else 'late'
                    for field in ('confirmation','correct'):
                        tag=str(e[field]-e['start']+1) if e[field]!=None else ('end' if e['end']==319 else 'switch')
                        tables[f'{cell}/{w}/{arm}/{field}'][tag]+=1
                guard()
        c.check(not f.read(1))
    return tables

def main():
    global log
    c.start=start
    c.setup(LIMIT,4190)
    m.guard=guard
    m.emit=emit
    m.prepare,m.receive,m.passive,m.acquire=m.measured_loop(Counter(),True,True)
    c.check(c.count==0 and c.limit==LIMIT and c.deadline==4190 and c.start==start)
    c.check(m.run.__globals__['guard'] is guard and m.trial.__globals__['guard'] is guard)
    plan=list(m.design())
    verify(plan)
    hashes=sources()
    free=shutil.disk_usage(OUT).free
    c.check(free>CAP)
    save('manifest.json',dict(decision='docs/MERKMAL10_ENTSCHEIDUNG.txt',task='19837b79-5971-4f6e-a87e-ec992b40f8e9',
         generator='research_merkmal09.events MV09-20261217-8cd2c717, SHA256 first 64 bits, x/flip/odd/lost/relation',
         schedule=plan,arms=2880,integrations=LIMIT,windows=[64,256],free=free,cap=CAP,seconds=[4190,4200],
         peakMiB=256,workers=1,threads=1,python=sys.version,platform=platform.platform(),numpy=numpy_version,
         checks='c.inspect via c.setup, passive and arm via m.guard, streaming byte cap, SHA256 readback before compare',
         hashes=hashes))
    save('consumed.json',dict(id=ID,manifest=digest(OUT/'manifest.json'),pid=os.getpid()))
    prior={name:digest(OUT/name) for name in ('manifest.json','consumed.json')}
    data={}
    with (OUT/'rows.jsonl').open('xb') as log:
        for i,(key,arms) in enumerate(plan,1):
            guard()
            c.check(key not in data)
            ev=list(m.events(key))
            c.check(len(ev)==320)
            data[key]=m.trial(key,arms,ev,64)
            c.check(tuple(data[key])==arms)
            log.flush()
            guard()
            if i%20==0:print(i,c.count,round(clock()-start,1),used,c.peak_working_set(),flush=True)
    c.check(c.count==LIMIT and count==800+2880*641 and len(data)==800)
    prior['rows.jsonl']=raw.hexdigest()
    for name,h in prior.items():c.check(digest(OUT/name)==h)
    c.check(all(digest(p)==h for p,h in hashes.items()))
    c.check(sum(p.stat().st_size for p in OUT.iterdir())==used)
    tables=secondary(plan,data)
    save('secondary.json',tables)
    prior['secondary.json']=digest(OUT/'secondary.json')
    results={}
    for cell in m.CELLS[:-1]:
        out=m.compare(data,cell)
        for arm,r in out.items():
            ds=[[v['field']-v[arm] for (z,i,t,n),v in data.items() if (z,i,t)==(cell,j,s)]
                for j in (1,3) for s in (-1,1)]
            r['sd_by_stratum']=list(map(stdev,ds))
            r['pooled_within_sd']=math.sqrt(mean(x*x for x in r['sd_by_stratum']))
            c.check(all(len(g)==48 for g in ds) and abs(r['pooled_within_sd']/math.sqrt(192)-r['se'])<1e-12)
        results[cell]=out
        guard()
    save('primary.json',results)
    save('rates.json',list(data.items()))
    for name in ('primary.json','rates.json'):prior[name]=digest(OUT/name)
    guard()
    save('complete.json',dict(status='complete',hashes=prior,elapsed=clock()-start,peak=c.peak_working_set(),
          count=c.count,rows=count,minimum=c.minimum,worst=c.worst,bytes_before_status=used))
    print(c.count,clock()-start,used,flush=True)

if __name__=='__main__':
    OUT.mkdir(exist_ok=False)
    try:main()
    except BaseException:
        with (OUT/'failed.txt').open('xb') as f:
            write(f,('BLOCKED '+str(c.count)+' '+str(clock()-start)+'\n'+traceback.format_exc()[-32000:]).encode(),0)
        raise
