"""Bundle exact qutrit row profiles, coverage tests, and the ternary positivity proof."""
import json
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here=Path(__file__).resolve().parent
project=here.parents[1]
extension=project/'ladder/normalized-polar/verify_polar_extension.pyz'
driver='''import json,sys
from fractions import Fraction as F
from math import isqrt
from zipfile import ZipFile
from conditional import verify as check_conditional
from previous import verify as check_scalar,polar_majorant
from star_base import STAR,check,parameters
if not __debug__:
    raise RuntimeError("Enable assertions.")
v=F(141,200)
check(parameters(STAR),F(2703,4000),True)
a,b=polar_majorant(v)
R=3/(1-v)-2
scale=10**8
upper=F(1+isqrt((R*scale**2).__floor__()),scale)
assert upper*upper>R>1
lower=4*upper/(9*(1+upper)**2)
end=F(7,20)
assert (2*(1-v)-v*end)/3-a+b*lower>0
print("Certified qutrit small-trace tail at",v,"through",end,flush=True)
bands=[]
with ZipFile(sys.argv[0]) as archive:
    for name in sorted(archive.namelist()):
        if name.startswith(("middle/","upper/")):
            checker=check_conditional if name.startswith("middle/") else check_scalar
            level,lo,hi=checker(json.loads(archive.read(name)))
            assert level>=v and 0<=lo<=hi<=1
            bands.append((lo,hi))
for lo,hi in sorted(bands):
    assert lo<=end,"Uncovered normalized-minimum interval"
    end=max(end,hi)
assert end==1
print("Unrestricted qutrit projective simulability certified at",v,flush=True)
'''
with ZipFile(extension) as older, ZipFile(here/'verify_conditional_pair.pyz','w',ZIP_DEFLATED) as out:
    out.writestr('__main__.py',driver)
    out.write(here/'conditional.py','conditional.py')
    out.write(project/'fixedframe/paircover/verify.py','pairs.py')
    out.writestr('star_base.py',older.read('star_base.py'))
    out.writestr('previous.py',older.read('verify.py'))
    for name in older.namelist():
        if name.startswith('profiles/'):
            d=json.loads(older.read(name))
            if F(d['v'])==F(141,200) and F(d['ml'])>=F(11,20):
                out.writestr('upper/'+Path(name).name,older.read(name))
    for file in sorted((here/'profiles').glob('*.json')):
        out.write(file,'middle/'+file.name)
    out.write(here/'Conditional-pair.md','Conditional-pair.md')
    out.write(project/'recovery/Polar-pairs.md','Polar-pairs.md')
    out.write(project/'fixedframe/paircover/Pair-cover.md','Pair-cover.md')
