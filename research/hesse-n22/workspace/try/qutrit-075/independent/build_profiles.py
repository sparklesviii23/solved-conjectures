"""Bundle only exact profiles and the arithmetic needed to replay them."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here=Path(__file__).resolve().parent
prior=here.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'
profiles=sorted((here/'profiles').glob('exact_*.json'))
assert profiles
driver='''import sys,json
from fractions import Fraction as F
from zipfile import ZipFile
from star_base import STAR,parameters,check
from verify_independent import verify
if not __debug__:
    raise RuntimeError("Enable assertions before checking this proof.")
check(parameters(STAR),F(2703,4000),True)
with ZipFile(sys.argv[0]) as archive:
    profiles=[name for name in archive.namelist() if name.startswith("profiles/")]
    assert profiles
    for name in profiles:
        verify(json.loads(archive.read(name)))
'''
destination=here/'verify_independent.pyz'
staged=destination.with_suffix('.tmp')
with ZipFile(prior) as older, ZipFile(staged,'w',ZIP_DEFLATED) as out:
    out.writestr('__main__.py',driver)
    for name in ('pairs.py','star_base.py','conditional.py'):
        out.writestr(name,older.read(name))
    for name in ('verify_independent.py','pinching.py','Independent.md'):
        out.write(here/name,name)
    for profile in profiles:
        out.write(profile,'profiles/'+profile.name)
staged.replace(destination)
