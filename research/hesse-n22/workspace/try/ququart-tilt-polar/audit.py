"""Standard-library negative controls and check of standalone code identity."""
import sys
import json
from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
from zipfile import ZipFile
if not __debug__: raise RuntimeError("Enable assertions")
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
import verify4 as v
from star_reference import parameters,QUQUART
with ZipFile(sys.argv[1] if len(sys.argv)>1 else d/'replay.pyz') as ar:
    for fn in ['verify4.py','pair_tools.py','star_reference.py','star_base.py']:
        assert ar.read(fn)==(d/fn).read_bytes()
    bands=sorted([json.loads(ar.read(n)) for n in ar.namelist() if n.startswith('bands/')],key=lambda t:F(t['ml']))
assert all(F(x['v'])==F(627,1000) for x in bands)
assert F(bands[0]['ml'])<=F(34,100) and F(bands[-1]['mh'])==1 and all(F(x['mh'])>=F(y['ml']) for x,y in zip(bands,bands[1:]))
print('Archive source files and band coverage OK')
t=next(t for t in bands if F(t['ml'])==F(17,25))
def reject(tag,mutate=None,pars=None):
    x=deepcopy(t)
    old=v.ADAPTIVE
    if pars is not None:v.ADAPTIVE=pars
    if mutate:mutate(x)
    try:v.verify(x,F(763,1000))
    except (AssertionError, ArithmeticError,KeyError) as err:
        print('rejected',tag,type(err).__name__,str(err)[:80],flush=True)
    else:raise ArithmeticError('mutation accepted '+tag)
    finally:v.ADAPTIVE=old
reject('overweight',lambda z:z.update(beta='1',eta='1'))
reject('no adaptive budget',lambda z:z.update(eta='0'))
reject('overdraw one row',lambda z:z['values'][0].__setitem__(5,10*z['scale']))
reject('negative overlap coefficient',lambda z:z['values'][0].__setitem__(5,-1))
reject('negative planted multiplier',lambda z:z['values'][0].__setitem__(4,-1))
reject('no rotation',lambda z:z.update(rot='0'))
reject('oversize rotation',lambda z:z.update(rot='1.1'))
reject('no planting',lambda z:z.update(extra=False))
reject('stronger qutrit input',lambda z:z.update(v3='.764'))
reject('lower qutrit input',lambda z:z.update(v3='.72'))
reject('wrong label count sign',lambda z:z['moments'].__setitem__(0,1))
reject('old ternary coefficients',pars=parameters(QUQUART))
print('All negative controls rejected')
