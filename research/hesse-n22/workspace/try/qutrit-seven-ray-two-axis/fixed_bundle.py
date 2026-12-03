"""Bundle standard-library certificate checker and records."""
import hashlib
from pathlib import Path
import zipfile
p=Path(__file__).resolve().parent
target=p/'fixed_verify.pyz'
with zipfile.ZipFile(target,'w') as archive:
    for source,name in [('fixed_verify.py','__main__.py'),('fixed_records.json','fixed_records.json')]:
        archive.writestr(zipfile.ZipInfo(name,(2020,1,1,0,0,0)),(p/source).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(target.name,hashlib.sha256(target.read_bytes()).hexdigest())

old=p.parent/'qutrit-seven-ray-universal-075'
with zipfile.ZipFile(p/'fixed_hesse.pyz','w') as archive:
    for source,name in [(p/'fixed_hesse.py','__main__.py')]+[(old/k,k) for k in ('sharp.py','algebra.py','certificates.py','hesse-sharp.json')]:
        archive.writestr(zipfile.ZipInfo(name,(2020,1,1,0,0,0)),source.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print('fixed_hesse.pyz',hashlib.sha256((p/'fixed_hesse.pyz').read_bytes()).hexdigest())

with zipfile.ZipFile(p/'fixed_flag.pyz','w') as archive:
    for source,name in [(p/'fixed_flag.py','__main__.py')]+[(p/k,k) for k in ('fixed_verify.py','fixed_flag_cases.json')]:
        archive.writestr(zipfile.ZipInfo(name,(2020,1,1,0,0,0)),source.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print('fixed_flag.pyz',hashlib.sha256((p/'fixed_flag.pyz').read_bytes()).hexdigest())
