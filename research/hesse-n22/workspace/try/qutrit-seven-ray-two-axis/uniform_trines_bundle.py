"""Build the portable exact replay for the two-trine continuum."""
from pathlib import Path
import hashlib
import zipfile

root = Path(__file__).resolve().parent
archive = root/'uniform_trines.pyz'
files = {'algebra.py':root.parent/'qutrit-seven-ray-universal-075'/'algebra.py','__main__.py':root/'uniform_trines.py','uniform_trines.json':root/'uniform_trines.json'}
with zipfile.ZipFile(archive,'w') as bundle:
    for label,p in files.items():
        bundle.writestr(zipfile.ZipInfo(label,(2020,1,1,0,0,0)),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(archive.name,hashlib.sha256(archive.read_bytes()).hexdigest())
