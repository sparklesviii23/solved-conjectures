"""Try a fresh exact band using existing rational Givens potentials."""
from fractions import Fraction as F
import json
import os
from pathlib import Path
import sys

from optimal import verify

HERE = Path(__file__).resolve().parent


def stretch(path, lo, hi, target=None):
    """Update the trace endpoints and write a profile only if verification succeeds."""
    profile = json.loads(path.read_text())
    v = F(profile['v']) if target is None else F(target)
    lo, hi = F(lo), F(hi)
    profile.update(v=str(v), ml=str(lo), mh=str(hi))
    old_min, second = map(F,profile['S'][:2])
    if lo<old_min:
        table={tuple(node):row for node,row in zip(profile['nodes'],profile['values'],strict=True)}
        change=(lo-old_min)/(second-old_min)
        for (i,j),value in table.items():
            if j==0 and (other:=table.get((i,1))) is not None:
                value[:]=[round(a+change*(b-a)) for a,b in zip(value,other)]
                value[-1]=max(0,value[-1])
        profile['S'][0]=str(lo)
    profile['row']=max(2,profile.get('row',1))
    if 'STRETCH_SHARP' in os.environ:
        profile['ratio']=True
        profile['sharp']=int(os.environ['STRETCH_SHARP'])
    profile['S'][-1] = str(max(F(profile['S'][-1]),(3/(1-v)-2)*hi))
    result = verify(profile)
    name = '_'.join(map(str,result)).replace('/','-')+'.json'
    (HERE/'profiles'/name).write_text(json.dumps(profile,separators=(',',':'))+'\n')


if __name__ == '__main__':
    stretch(Path(sys.argv[1]), *sys.argv[2:])
