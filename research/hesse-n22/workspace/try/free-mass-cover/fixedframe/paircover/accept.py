"""Verify a floating proposal, then save only its exact rational knots and coefficients."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from verify import decode,verify

HERE=Path(__file__).resolve().parent


def accept(name):
    d=json.loads(Path(name).read_text())
    v,m,h,P,S,_,_,_,pad=decode(d)
    output=HERE/'profiles'/(str(v).replace('/','_')+'-min-'+str(m).replace('/','_')+'-'+str(h).replace('/','_')+'.json')
    if output.exists():
        print("Previously verified",output.name,flush=True);return
    z=10**10
    candidate={'v':str(v),'ml':str(m),'mh':str(h),'P':list(map(str,P)),'S':list(map(str,S)),
             'scale':z,'polar':round(z*d.get('polar',0)),'coefs':[round(i*z) for i in d['coefs']],'nodes':d['nodes']}
    errors=[]
    for fixed in dict.fromkeys([pad,F(1,20000),F(1,50000),F(1,100000),F(1,200000)]):
        candidate['pad']=str(fixed)
        try:
            verify(candidate)
        except (ArithmeticError,AssertionError,KeyError) as e:
            errors.append((str(fixed),str(e)));continue
        output.parent.mkdir(exist_ok=True)
        output.write_text(json.dumps(candidate,separators=(',',':'))+'\n')
        print("Accepted",output.name,flush=True)
        return
    print("Failed",name,errors,flush=True)


if __name__=="__main__":
    for name in sys.argv[1:]:
        accept(name)
