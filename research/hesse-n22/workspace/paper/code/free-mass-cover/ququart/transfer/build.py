"""Package the ququart transfer proof and its complete qutrit dependency."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

here = Path(__file__).resolve().parent
qutrit = here.parents[1]/"fixedframe"/"paircover"
star = here.parents[2]/"joint-certificates"/"qutrit-moments"/"check.py"
driver = """import json,sys,subprocess,tempfile
from pathlib import Path
from zipfile import ZipFile
from fractions import Fraction as F
from transfer import small_tail,verify
from star_reference import check,parameters,QUQUART
if not __debug__: raise RuntimeError('Enable assertions.')
with ZipFile(sys.argv[0]) as arc:
    with tempfile.TemporaryDirectory() as directory:
        dep=Path(directory)/'qutrit.pyz'
        dep.write_bytes(arc.read('qutrit.pyz'))
        subprocess.run([sys.executable,'-ISB',str(dep)],check=True)
    check(parameters(QUQUART),F(5669,10000),True,4)
    small_tail()
    bands=[(F(3,5),F(0),F(43,100))]
    bands.extend(verify(json.loads(arc.read(n))) for n in sorted(arc.namelist()) if n.startswith('profiles/'))
for target,required in [(F(3,5),F(1))]:
    end=F(0)
    for low,high in sorted((a,b) for v,a,b in bands if v>=target):
        if low<=end:end=max(end,high)
    assert end>=required
    print('Verified physical ququart contacts at',target,'with minimum trace at most',end)
print('Unrestricted ququart projective simulability certified at 3/5.')
"""
with ZipFile(here/'verify_transfer.pyz','w',ZIP_DEFLATED) as z:
    z.writestr('__main__.py',driver)
    z.write(here/'verify.py','transfer.py')
    z.write(star,'star_reference.py')
    z.write(star,'star_base.py')
    z.write(qutrit/'verify.py','pair_tools.py')
    z.write(qutrit/'verify_pair_cover.pyz','qutrit.pyz')
    for file in sorted((here/'profiles').glob('3-5_*.json')):
        if file.name != '3-5_19-20_1-1.json':z.write(file,'profiles/'+file.name)
