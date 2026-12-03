"""Build the portable five-ray verifier from read-only predecessor evidence."""
from pathlib import Path
import zipfile
root=Path(__file__).resolve().parent
archive=root/'verify_map.pyz'
local=['map.json','initial-queue.json','boxes.json','obstruction.json','atlas.py','domain.py','audit.py',
       'recycle.py','fibres.py','chart.py','enclose.py','check_escape.py','obstruction.py',
       'four/check.py','four/cover.py','four/verify.py','four/corners.json.gz']
old={'':['verify_five_global.pyz'],'qutrit-unrestricted-lift':['verify_lift.pyz'],
     'qutrit-five-equal-cover':['verify_equal_five.pyz'],'qutrit-five-band-585':['verify_band_585.pyz'],
     'qutrit-five-two-pair-580':['verify_two_pair_family.pyz'],
     'qutrit-five-global-075':['region.py','verify.py','case63.json','primal.json','verify_fibre.py','fibre.json.gz'],
     'qutrit-five-interpolation':['verify.py','chart.py','enclose.py','curvature.py','nodes.json.gz','corners.json.gz'],
     'qutrit-five-joint-deletions-580':['verify_joint_cell.pyz','verify_obstruction_direct.pyz']}
files=[(root/'entry.py','__main__.py')]+[(root/n,n) for n in local]
files.extend((p,p.name) for p in sorted(root.glob('*.json.gz')))
for folder,names in old.items():
    files.extend((root.parent/folder/n,str(Path('proofs')/folder/n)) for n in names)
with zipfile.ZipFile(archive,'w') as z:
    for source,name in files:
        info=zipfile.ZipInfo(name,(2020,1,1,0,0,0))
        z.writestr(info,source.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=5)
print(archive.name,archive.stat().st_size)
