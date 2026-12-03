"""Package local certificates and the fixed algebraic dependencies from the prior replay."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
with ZipFile(p.parent/'polar-repair'/'verify_repair.pyz') as old, ZipFile(p/'verify_planted.pyz','w',ZIP_DEFLATED) as out:
    for name in old.namelist():
        if name.endswith('.py') and name!='__main__.py':out.writestr(name,old.read(name))
    for name in ['geometry.py','check_frames.py','symmetry.py','theorems.py','trace_split.py','verify_planted.py']:
        out.write(p/name,name)
    for f in sorted(p.glob('*.gz')):out.write(f,f.name)
    out.writestr('__main__.py','from verify_planted import run\nrun()\n')
