from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here=Path(__file__).resolve().parent
old=here.parents[1]/'free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz'
with ZipFile(old) as source, ZipFile(here/'verify_fixture.pyz','w',ZIP_DEFLATED) as out:
    for path in ('deleted.py','reweighted_tuple.json','fixed_tools.py','star_base.py','check.py'):
        out.writestr(path,source.read(path))
    out.write(here/'fixture.py','__main__.py')
