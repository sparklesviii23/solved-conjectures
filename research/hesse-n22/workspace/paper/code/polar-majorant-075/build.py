"""Build a deterministic isolated zip application, copying the unchanged baseline."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

here=Path(__file__).resolve().parent
entries={'__main__.py':here/'main.py','baseline.pyz':here.parent/'qutrit-075/verify_qutrit_075.pyz'}
for sub,files in (
    ('construction',['verify_construction.py']),
    ('obstruction',['verify_obstruction.py','control.py']),
    ('spectral',['parseval.py','contract.py','envelope.py','phase.py']),
    ('profiles',['collision.py','audit.py','joint.py','collision.json']),
):
    for name in files:
        entries[name]=here/sub/name
for p in (here/'profiles').glob('high_*.json'):
    entries[p.name]=p
with ZipFile(here/'verify_polar_majorant.pyz','w') as archive:
    for name,path in sorted(entries.items()):
        archive.writestr(ZipInfo(name,(2026,1,1,0,0,0)),path.read_bytes(),compress_type=ZIP_DEFLATED)
