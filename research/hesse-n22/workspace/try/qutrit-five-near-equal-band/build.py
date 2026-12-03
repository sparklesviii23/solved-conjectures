"""Build the portable band proof from the archived GPU records plus new vertices."""
import gzip
import hashlib
import json
from pathlib import Path
import sys
import zipfile

p=Path(__file__).resolve().parent
old=p.parent/'qutrit-five-equal-cover'
archive=old/'verify_equal_five.pyz'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='5bad207a7703afab1cdf88ce2fefc313d2b36ff685640154e374c6b744807a2a'
with zipfile.ZipFile(archive) as z:
    cover=z.read('cover.py').decode()
    verifier=z.read('verify.py')
    records=json.loads(gzip.decompress(z.read('corners.json.gz')))
for before, after in [('GRID = 512','C_MIN = Q(1199,2000)\nGRID = 512'),
                      ('Q(2,5)*(1+rhi)','(1-C_MIN)*(1+rhi)'),
                      ('(1-B/W)*Q(3,5)','(1-B/W)*C_MIN'),
                      ('every trace is >= 3/5','every trace is >= C_MIN')]:
    assert cover.count(before)==1
    cover=cover.replace(before,after)
ns={}
exec(compile(cover,'cover.py','exec'),ns)
leaves,keys,_=ns['partition']()
sys.path.insert(0,str(old))
from propose import frame,pack,cpu_groups,FullSDP
from verify import certify
solver=FullSDP(4)
new={}
for key in keys:
    label=','.join(map(str,key))
    if label not in records:
        new[label]=pack(cpu_groups(solver,frame(key)))
        certify(key,new[label])
records.update(new)
records={','.join(map(str,k)):records[','.join(map(str,k))] for k in keys}
print('Corner records reused',len(keys)-len(new),'additional',len(new))
with zipfile.ZipFile(p/'verify_band.pyz','w') as z:
    for name,blob in [('__main__.py','from band import main\nmain()\n'),
                      ('cover.py',cover),('verify.py',verifier),('band.py',(p/'band.py').read_bytes()),
                      ('corners.json.gz',gzip.compress(json.dumps(records,separators=(',',':'),sort_keys=True).encode(),mtime=0))]:
        z.writestr(zipfile.ZipInfo(name),blob)
