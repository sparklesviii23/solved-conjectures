"""Build the portable conditioning-witness sign-flip verifier."""
from pathlib import Path
import zipfile
import hashlib
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p/'cpu_witness.pyz','w') as z:
    for label,file in [('__main__.py','cpu_witness_verify.py'),('cpu_witness.json','cpu_witness.json')]:
        z.writestr(zipfile.ZipInfo(label,(2020,1,1,0,0,0)),(p/file).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(hashlib.sha256((p/'cpu_witness.pyz').read_bytes()).hexdigest())
