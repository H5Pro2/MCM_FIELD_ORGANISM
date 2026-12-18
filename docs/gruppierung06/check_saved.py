"""Read-only comparison, independent of verify.py's overwritten d binding."""
from pathlib import Path
import runpy,json,hashlib,collections
root=Path('docs/gruppierung06')
for name,h in json.loads((root/'complete.json').read_bytes())['hashes'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h
report=runpy.run_path(str(root/'verify.py'),run_name='audit')['result']
assert json.loads(json.dumps(report))==json.loads((root/'analysis.json').read_bytes())
print(dict(report['cost']))
for k,v in report['stats'].items():print(k,dict(v))
for j in (1,3):
    for key in ('number','partition'):
        print(j,key,collections.Counter(tuple(a[key] or ()) for a in report['timing'] if a['site']==j))
