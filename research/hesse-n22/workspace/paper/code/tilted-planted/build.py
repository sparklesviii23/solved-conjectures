from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json
p=Path(__file__).resolve().parent
with ZipFile(p/'verify_tilt.pyz','w',ZIP_DEFLATED) as out:
    with ZipFile(p.parent/'auxiliary-helstrom'/'verify_auxiliary.pyz') as old:
        names=[s[:-3] for s in old.namelist() if s.endswith('.gz') and not s.startswith('cert')]
        out.writestr('names.json',json.dumps(names))
        for s in old.namelist():
            if s.endswith('.gz') or s in ('input.pyz','geometry.py','check_frames.py','replay_h2.py','verify_directional.py','replay.py'):
                if (p/s).exists():out.write(p/s,s)
                else:out.writestr(s,old.read(s))
    with ZipFile(p.parent/'verify_dual_polar.pyz') as old:
        for s in ('master_dual.py','verify_threshold.py','verify_dual_polar.py'):out.writestr(s,old.read(s))
    out.write(p.parent/'master_ladder.py','master_ladder.py')
    for s in ('contacts.py','check_tilt.py','universal.py','roof.gz','identities.py','fresh_primal.gz','primal3.gz','primal4.gz','fresh.gz','dispersion.json'):out.write(p/s,s)
    out.write(p/'main.py','__main__.py')
