"""Rebuild the standalone verifier from the frozen prior archive and new certificates."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json

here=Path(__file__).resolve().parent
prior=here.parent/'polar-majorant-075'
entries={'prior.pyz':(prior/'verify_polar_majorant.pyz').read_bytes(),
         '__main__.py':(here/'main.py').read_bytes()}
for path in [*sorted((here/'moments').glob('*.py')), *sorted((here/'majorant').glob('*.py'))]:
    entries[path.name]=path.read_bytes()
for name in ('143-200_3887-12500_8-25','143-200_33-50_69-100','29-40_233-250_189-200'):
    path=here/'coupling'/('high_'+name+'.json')
    entries['cert/'+path.name]=path.read_bytes()
with ZipFile(here.parent/'qutrit-075-direct/verify_075_direct.pyz') as z:
    for name in ('replay.py','deleted.py','fixed_tools.py'):
        entries[name]=z.read(name)
    for name in ('belt','portfolio','heterogeneous','polar_failure'):
        d=json.loads(z.read(name+'.json'))
        entries['fixtures/'+name+'.json']=json.dumps({k:d[k] for k in ('rays','factors')}).encode()
entries['weights.json']=(here/'bands/weights.json').read_bytes()
for path in sorted(here.rglob('*.md')):
    entries['notes/'+str(path.relative_to(here))]=path.read_bytes()
with ZipFile(here/'verify_moment_profile.pyz','w') as z:
    for name,raw in sorted(entries.items()):
        z.writestr(ZipInfo(name,(2026,1,1,0,0,0)),raw,compress_type=ZIP_DEFLATED)
