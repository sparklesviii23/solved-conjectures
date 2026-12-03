"""Build a deterministic self-contained verifier from these four track directories."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import stat

here = Path(__file__).resolve().parent
out = here/'verify_four_mechanisms.pyz'
items = {
    'track1': ['verify_track1.py'],
    'track2': ['verify_polarization.py'],
    'track3': ['__init__.py','check_track3.py','trace_sdp.py','frame_enclosure.py','fixtures.json','roof_model.py','shared_primal.py',
               'shared_primal.json.gz','shared_dual.json.gz'],
    'track4': ['__init__.py','cut_archive.py','weyl_field.py','verify_rational.py','verify_sic.py',
               'd2_archive.py','verify_hall.py','shared_upper.py','d2.json.gz','d2_blocks.json.gz',
               'exact_weyl.json.gz','shared_refined.json','shared_roofs.json'],
}
entry = """from track1.verify_track1 import verify as harmonics
from track2.verify_polarization import verify as polar
from track3.check_track3 import verify as moments
from track3.roof_model import verify as roofs
from track4.verify_hall import verify as hall
from track3.shared_primal import verify as shared
if not __debug__:
    raise SystemExit('The verifier requires assertions enabled.')
harmonics()
polar()
moments()
roofs()
shared()
hall()
print('All four mechanisms replayed.')
"""
def write(bundle,name,data):
    record = ZipInfo(name, date_time=(2026,1,1,0,0,0))
    record.compress_type = ZIP_DEFLATED
    record.external_attr = (stat.S_IFREG | 0o644)<<16
    bundle.writestr(record,data)
with ZipFile(out,'w') as bundle:
    write(bundle,'__main__.py',entry)
    for folder, files in items.items():
        if '__init__.py' not in files:
            write(bundle,folder+'/__init__.py','')
        for name in files:
            path=here/folder/name
            write(bundle,folder+'/'+name,path.read_bytes())
