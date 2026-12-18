"""Read stored W blocks only. Run from workspace."""
from pathlib import Path
import math,hashlib,json,gzip,time
from collections import Counter,defaultdict
start=time.perf_counter()
P=Path('docs/merkmal21')
O=Path(__file__).parent
def get(name):return json.loads((P/(name+'.json')).read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
for line in (P/'SHA256.txt').read_text().splitlines():
    digest,name=line.split()
    with (P/name).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest
secondary=get('secondary')
assert len(get('primary'))==8
arms=('link','last','exp','majority')
stats=defaultdict(Counter)
def inc(group,*labels):
    for label in labels:stats[group][str(label)]+=1
def direct(path):return 'X' in path
def matches(path,e):return direct(path) and int('Z' in path)==e
def analyze(key,seq,arm,rows,rep):
    _,j,_,_,E,_=key
    e=int(E=='XZ')
    cuts=[k for k in range(64,320) if seq[k][4]]+[320]
    out=[]
    assert len(cuts)==1+len(rep['episodes'])
    warn=set()
    for k,((path,(u,v),ab,noise,sw),(i,x,p,d,y,g,pre,post,*_)) in enumerate(zip(seq,rows,strict=True)):
        if not direct(path):continue
        z=int('Z' in path)
        idx=i,z
        if k>=64 and arm=='link' and not k%2 and x and p:
            name=('E' if z==e else 'F')+('_warn' if idx in warn else '_plain')
            inc(name,'n','correctState' if pre[z]*ab[z]>0 else 'wrongState',
                'missing' if not v else 'hit' if y else 'miss')
            if not y:inc(name,'nullAbsent' if not v else 'nullOtherSlot')
        if x*y:warn.discard(idx)
        elif not k%2 and x and p:warn.add(idx)
    for a,b,ep in zip(cuts[:-1],cuts[1:],rep['episodes'],strict=True):
        t=seq[a][2][e]
        ok=rows[a][6][e]*t>0
        k0=next((k for k in range(a,b) if rows[k][7][e]*t>0),None)
        assert (a,b-a,ok,None if k0 is None else k0-a)==(ep['k'],ep['length'],ep['pre'],ep['times'][0])
        result='prior' if ok else 'open' if k0 is None else 'fixed'
        group=arm+'_'+result
        end='switch' if b<320 else 'end'
        length=b-a
        window='1-4' if length<=4 else '5-8' if length<=8 else '9-16' if length<=16 else '17+'
        inc(group,'n',end,window)
        if rows[a][6][e]==0:inc(group,'empty')
        f=seq[a][2][1-e]
        held=rows[a][6][1-e]*f>0
        loss=next((k for k in range(a,b) if rows[k][7][1-e]*f<=0),None)
        assert held==ep['held'] and (loss is None)==(ep['lost'] is None)
        if held:
            inc(arm,'held')
            if loss is not None:
                inc(arm,'lost')
                if any(rows[k][7][1-e]*f>0 for k in range(loss+1,b)):inc(arm,'regained')
        if ok:
            out.append((a,b,result,k0,'prior',{},None))
            continue
        flags=Counter()
        for k in range(a,b if k0 is None else k0+1):
            path,(u,v),ab,noise,sw=seq[k]
            if not matches(path,e):continue
            i,x,p,d,y,g,pre,post,*_=rows[k]
            flags['direct']+=1
            if not u*v:
                flags['bothAbsent' if not u and not v else 'firstAbsent' if not u else 'secondAbsent']+=1
                continue
            if u*v!=t:
                flags['mislead']+=1
                if g:flags['misread']+=1
                continue
            flags['offer']+=1
            if i!=j:
                flags['place']+=1
                continue
            assert x==u
            if not y:
                flags['address']+=1
                flags['searchMiss' if k%2 else 'falseFocus' if p and p!=v else 'fallbackMiss']+=1
            else:
                assert g>0 and x*y==t
                flags['read']+=1
                flags['searchRead' if k%2 else 'focusRead']+=1
                if post[e]*t<=0:flags['resisted']+=1
                elif arm=='link':assert math.isclose(post[e],math.exp(-.15)*pre[e]+t*g,abs_tol=1e-12)
        cat=next((v for v in ('read','address','place','direct') if flags[v]),'none')
        inc(group,'cat_'+cat)
        inc(group+'_cross',(cat,end,window))
        for name,val in flags.items():
            if val:
                inc(group+'_any',name)
                stats[group+'_events'][name]+=val
        if result=='open':
            inc(group+'_patterns',','.join(sorted(k for k,v in flags.items() if v)) or 'none')
            if flags['falseFocus']>=2:inc(group,'repeat')
        follow=None
        if k0 is not None:
            inc(group,'correctSearch' if k0%2 else 'correctFocus')
            later=[k for k in range(k0+1,b) if not direct(seq[k][0])]
            full=[k for k in later if all(seq[k][1])]
            focus=[k for k in full if k%2==0 and rows[k][0]==j]
            follow=('noI' if not later else 'noFull' if not full else 'noFocus' if not focus else
                    'focusHit' if any(rows[k][4] for k in focus) else 'focusMiss')
            inc(group+'_later',follow)
            if any(rows[k][4] for k in later):inc(group,'anyLaterSecond')
            if any(rows[k][4] for k in full):inc(group,'anyFullHit')
        out.append((a,b,result,k0,cat,flags,follow))
    return out

with (P/'blocks.gz').open('rb') as raw,gzip.open(O/'episodes.gz','xt',encoding='utf8') as log:
    seen=set()
    for line in (P/'index.jsonl').read_text().splitlines():
        key,pos,size,h,z=json.loads(line)
        if key[0]!='W' or len(key)==7 and key[-1] not in arms:continue
        assert tuple(key) not in seen
        seen.add(tuple(key))
        raw.seek(pos)
        blob=raw.read(size)
        assert sha(blob)==z
        data=gzip.decompress(blob)[:-1]
        assert sha(data)==h
        if len(key)==6:
            current=key
            seq=json.loads(data)
            paired={}
            continue
        assert key[:-1]==current
        rows,rep=json.loads(data)
        paired[key[-1]]=analyze(current,seq,key[-1],rows,rep)
        if len(paired)==4:
            print(json.dumps([current,paired],separators=(',',':')),file=log)
            for batch in zip(*(paired[x] for x in arms),strict=True):
                assert len({x[:2] for x in batch})==1
                inc('joint',tuple(x[2] for x in batch))
                for other,x in zip(arms[1:],batch[1:]):
                    inc('vs_'+other,(batch[0][2],x[2]))
    assert len(seen)==288*5
for arm in arms:
    q=secondary['W_'+arm]
    assert stats[arm+'_prior']['n']==q['episode_already']['n']
    assert stats[arm+'_open']['n']==q['time_notYet0']['None']
    assert stats[arm+'_fixed']['n']+stats[arm+'_open']['n']==q['episode_notYet']['n']
    assert sum(stats[arm+'_'+x]['n'] for x in ('prior','open','fixed'))==3637
    assert [stats[arm][k] for k in ('held','lost','regained')]==[q['episode_all'][k] for k in ('held','loss','recovered')]
with (O/'summary.json').open('x') as f:json.dump(stats,f,sort_keys=True,indent=1)
print(time.perf_counter()-start)
