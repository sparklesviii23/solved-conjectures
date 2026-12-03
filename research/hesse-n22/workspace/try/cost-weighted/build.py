from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
p=Path(__file__).resolve().parent
with ZipFile(p/'verify_cost_weighted.pyz','w',ZIP_DEFLATED) as out:
    with ZipFile(p.parent/'verify_dual_polar.pyz') as old:
        out.writestr('verify_dual_polar.py',old.read('verify_dual_polar.py'))
    for name in ('verify.py','constants.json','diagnostic.py','algebra.py'):
        out.write(p/name,name)
    out.writestr('__main__.py','from verify import main\nmain()\n')
