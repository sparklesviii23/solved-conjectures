from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
with ZipFile(p/'verify_auxiliary.pyz','w',ZIP_DEFLATED) as out:
    with ZipFile(p.parent/'planted-hybrid'/'verify_planted.pyz') as old:
        for name in old.namelist():
            if name.endswith('.gz') or name in ('verify_directional.py','geometry.py','check_frames.py','replay_h2.py'):
                out.writestr(name,old.read(name))
    with ZipFile(p.parent/'verify_dual_polar.pyz') as old:
        out.writestr('verify_dual_polar.py',old.read('verify_dual_polar.py'))
    out.write(p.parent/'compressed-dual'/'verify_compressed.pyz','input.pyz')
    for name in ('middle.py','extra_checks.py','theory.py','replay.py','check.py','cert3.json.gz','cert4.json.gz'):
        out.write(p/name,name)
    out.writestr('__main__.py','from check import run\nrun()\n')
