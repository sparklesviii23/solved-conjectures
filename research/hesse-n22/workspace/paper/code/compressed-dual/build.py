"""Bundle the exact checks and fixed upstream algebra, without numerical packages."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
root=Path(__file__).resolve().parent
with ZipFile(root/'verify_compressed.pyz','w',ZIP_DEFLATED) as out:
    with ZipFile(root.parent/'planted-hybrid'/'verify_planted.pyz') as old:
        for name in old.namelist():
            if name.endswith('.py') and name!='__main__.py':
                out.writestr(name,old.read(name))
    with ZipFile(root.parent/'verify_dual_polar.pyz') as old:
        out.writestr('verify_dual_polar.py',old.read('verify_dual_polar.py'))
    for name in ('switch.py','moments.py','tetra.py','ranked.py','ranked_constants.json','tetra_contact.json','verify.py'):
        out.write(root/name,name)
    out.writestr('__main__.py','from verify import main\nmain()\n')
