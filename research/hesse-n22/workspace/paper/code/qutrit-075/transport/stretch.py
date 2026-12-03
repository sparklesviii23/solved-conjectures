"""Try new endpoints for an existing exact table, with a fresh full proof."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz')]
from slope import verify

def test(filename,level,lo,hi):
    q=json.loads(filename.read_text());base=list(map(F,q['S']));z=q['scale']
    original=q['values'];v=F(level);m=F(lo);h=F(hi)
    assert m<h and m<base[1]
    for mode in ('knots','scale'):
        q['v'],q['ml'],q['mh']=str(v),str(m),str(h)
        a=m;b=max(base[-1],(3/(1-v)-2)*h)
        knots=([a,*base[1:-1],b] if mode=='knots' else [a+(t-base[0])*(b-a)/(base[-1]-base[0]) for t in base])
        q['S']=list(map(str,knots))
        for pad in (0,F(1,20000),F(1,5000),F(1,2500),-F(1,30000)):
            q['values']=[row[:] for row in original]
            for (_,j),row in zip(q['nodes'],q['values']):row[0]-=round(z*pad*knots[j])
            try:verify(q)
            except (KeyError,AssertionError,ArithmeticError) as exc:
                print('reject',mode,pad,str(exc)[:125],flush=True);continue
            dest=root/'slope_verified'/('_'.join(str(k) for k in (v,m,h)).replace('/','-')+'.json')
            dest.write_text(json.dumps(q,separators=(',',':'))+'\n')
            return
if __name__=='__main__':test(Path(sys.argv[1]),*sys.argv[2:])
