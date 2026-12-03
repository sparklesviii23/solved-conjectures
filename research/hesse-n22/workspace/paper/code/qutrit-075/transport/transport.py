"""Check whether existing rational profiles survive an increase in visibility."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
from zipfile import ZipFile
here=Path(__file__).resolve().parent
source=here.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'
sys.path.insert(0,str(source))
from conditional import verify as middle
sys.path.insert(0,str(here))
from upper import verify as upper

def transport(name,v):
    with ZipFile(source) as z:
        q=json.loads(z.read(name))
    q['v']=str(v)
    q['S'][-1]=str((3/(1-v)-2)*F(q['mh']))
    (middle if name.startswith('middle/') else upper)(q)
    dest=here/'profiles'/str(v).replace('/','-')/name
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(q,separators=(',',':'))+'\n')

if __name__=='__main__':
    v=F(sys.argv[1])
    with ZipFile(source) as z:
        names=[n for n in z.namelist() if n.startswith(('middle/','upper/'))]
    for name in names:
        try: transport(name,v)
        except (AssertionError,KeyError,ArithmeticError) as exc: print('failed',name,str(exc)[:125],flush=True)
