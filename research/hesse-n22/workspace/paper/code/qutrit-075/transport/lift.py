"""Retarget an accepted rational profile, then verify every inequality again."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'))
from conditional import verify

def lift(file,v):
    d=json.loads(file.read_text());a=F(d['ml']);b=F(d['mh'])
    dest=root/'verified'/('_'.join(str(t) for t in (v,a,b)).replace('/','-')+'.json')
    if dest.is_file():return
    dv=v-F(d['v'])
    d['v']=str(v);d['S'][-1]=str((3/(1-v)-2)*b)
    original=d['values']
    for multiplier in [0,F(1,4),F(3,4),F(1,10),F(3,2)]:
        d['values']=[r[:] for r in original]
        for (_,j),row in zip(d['nodes'],d['values']):
            row[0]-=round(multiplier*dv*F(d['S'][j])*d['scale'])
        try:verify(d)
        except (AssertionError,ArithmeticError,KeyError):continue
        dest.write_text(json.dumps(d,separators=(',',':'))+'\n');return
    print('unused',v,a,b,flush=True)

if __name__=='__main__':
    v=F(sys.argv[1])
    for f in sorted((root/'verified').glob('353-500_*.json')):lift(f,v)
