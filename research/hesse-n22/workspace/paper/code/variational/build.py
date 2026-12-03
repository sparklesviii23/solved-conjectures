from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
with ZipFile(p/'verify_variational.pyz','w',ZIP_DEFLATED) as z:
    for s in ('local.py','tetra_local.py','equalize.gz','endpoints.gz','endpoint_check.py','invariants.py','diagnostic_invariants.json','axial_check.py','axial.gz'):z.write(p/s,s)
    z.write(p/'verify.py','__main__.py');z.write(p.parent/'master_ladder.py','master_ladder.py')
    z.write(p.parent/'verify_five_global.pyz','inherited.pyz')
    with ZipFile(p.parent/'planted-hybrid'/'verify_planted.pyz') as old:
        for s in ('check_frames.py','geometry.py','replay_h2.py','verify_directional.py'):z.writestr(s,old.read(s))
