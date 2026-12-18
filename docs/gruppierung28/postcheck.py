"""Passive only. Preserve failed run, original hashes and verifier."""
import json, hashlib, shutil
from pathlib import Path
p=Path('docs/gruppierung28')
assert json.loads((p/'failed.json').read_bytes())[0]==46440
assert not (p/'complete.json').exists()
s=(p/'verify.py').read_text(encoding='utf8')
line='  assert norm(flight(node))==plan'
assert s.count(line)==1
audit={'__name__':'audit'}
exec(s.replace(line,'  for tail in node[3]:tail[-1][2]=tuple(tail[-1][2])\n'+line),audit)
r=audit['result']
for j in (1,3):
 a,b=[z for z in r['audit'] if z[0]==j][:2]
 assert a[3]==b[3] and a[2][-1][-2:]!=b[2][-1][-2:]
print(r['stats'])
r['status']='post-abort passive audit only'
r['sha256']={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in p.iterdir() if f.name not in ('postcheck.json','README.txt')}
blob=json.dumps(r,separators=(',',':')).encode()
out=p/'postcheck.json'
if out.exists():assert out.read_bytes()==blob
else:
 assert shutil.disk_usage(p).free>len(blob)+2097152 and sum(f.stat().st_size for f in p.iterdir())+len(blob)<14680064
 with out.open('xb') as f:assert f.write(blob)==len(blob)
 assert out.read_bytes()==blob
