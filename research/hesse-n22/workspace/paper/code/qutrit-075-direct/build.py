"""Build a self-contained deterministic, standard-library zip application."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import json

here=Path(__file__).resolve().parent
out=here/'verify_075_direct.pyz'
entries={'__main__.py':(here/'main.py').read_bytes()}
for p in list((here/'fixture').glob('*.json')):
    if p.name!='wh_diagnostic.json':
        entries[p.name]=p.read_bytes()
for fn in ('fixture/replay.py','fixture/cover.py','blocks/verify_blocks.py','blocks/reducible_qutrit.py','coupling/verify_coupling.py','coupling/identities.py','blocks/qutrit_edges.gz'):
    entries[Path(fn).name]=(here/fn).read_bytes()
entries['archived_poles.py']=(here.parent/'qutrit-075/poles/verify_poles.py').read_bytes()
with ZipFile(here.parent/'qutrit-075/independent/verify_fixture.pyz') as z:
    for name in ('deleted.py','fixed_tools.py','star_base.py','check.py'):
        entries[name]=z.read(name)
axes={}
for dst,src in (('portfolio','portfolio'),('belt','belt'),('heterogeneous','portfolio_heterogeneous'),('polar_failure','polar')):
    raw=json.loads((here/'search'/(src+'.json')).read_text())['b3_axis']
    axes[dst]=[[round(v*10**8) for v in pair] for pair in raw]
entries['axes.json']=json.dumps(axes,sort_keys=True).encode()
with ZipFile(out,'w') as z:
    for name,data in sorted(entries.items()):
        z.writestr(ZipInfo(name,(2026,1,1,0,0,0)),data,compress_type=ZIP_DEFLATED)
