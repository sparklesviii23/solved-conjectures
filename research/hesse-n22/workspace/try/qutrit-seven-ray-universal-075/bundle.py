"""Build the deterministic standard-library seven-ray proof archive."""
from pathlib import Path
import zipfile,hashlib
p=Path(__file__).resolve().parent
files={n:p/n for n in ('algebra.py','certificates.py','sharp.py','uniform.py','hesse-sharp.json','hesse-blocks.json','library-barrier.json')}
files['__main__.py']=p/'verify.py'
files['statement1.pyz']=p.parent/'qutrit-dstar-and-k7/verify_k7_statement1.pyz'
target=p/'verify_seven.pyz'
with zipfile.ZipFile(target,'w') as z:
    for name,file in files.items():
        z.writestr(zipfile.ZipInfo(name,(2020,1,1,0,0,0)),file.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(target.name,hashlib.sha256(target.read_bytes()).hexdigest())
