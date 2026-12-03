"""Bundle the inherited simulator positivity proof and the new exact certificates."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
root=Path(__file__).resolve().parent
with ZipFile(root.parent/'compressed-dual'/'verify_compressed.pyz') as prior, ZipFile(root/'verify_recovery_v2.pyz','w',compression=ZIP_DEFLATED) as out:
    for name in prior.namelist():
        if name!='__main__.py':
            out.writestr(name,prior.read(name))
    for name in ['ranked_gain.py','ranked_gain.json','polar_cut.py','ordered_pivots.py','ordered_pivots.json','adjugate_polar.py','polar_trace.py']:
        out.write(root/name,name)
    out.writestr('__main__.py', """import json,sys,zipfile
from fractions import Fraction as F
from verify_repair import universal
from switch import data
from ranked_gain import verify,constants
from polar_cut import verify as check_polar
if not __debug__:raise RuntimeError('assertions required')
universal()
assert constants()==data(3)[:4]
with zipfile.ZipFile(sys.argv[0]) as z:
    d=json.loads(z.read('ranked_gain.json'))
v=F(d['v'])
assert v>F('.67058554076')
cnt,margin=verify(v,F(d['q']),F(d['eps']),list(map(F,d['L'])),list(map(F,d['M'])))
assert margin>0
print('[VERIFIED] unrestricted qutrit visibility >=',d['v'],'; certified leaves',cnt,'; exact positive lower bound on score gap',margin)
check_polar()
from adjugate_polar import verify as check_adjugate
from polar_trace import verify as check_trace
from ordered_pivots import verify as check_ordered
check_adjugate()
check_trace()
with zipfile.ZipFile(sys.argv[0]) as z:
    final=json.loads(z.read('ordered_pivots.json'))
leaves,margin=check_ordered(final)
assert F(final['v'])>=v and margin>0
print('[VERIFIED] unrestricted qutrit visibility >=',final['v'],'; ordered pivot branches',leaves,'; exact net margin',margin)
""")
