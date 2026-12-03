from pathlib import Path
from fractions import Fraction as F
import sys,json
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz')]
from verify_default import verify
def accept(file):
 d=json.loads(Path(file).read_text());v,ml,mh=[F(str(d[k])) for k in ['v','ml','mh']];scale=10**10
 P=[F(j,3*(len(d['P'])-1)) for j in range(len(d['P']))]
 S=[F(round(x*scale),scale) for x in d['S']];S[0]=ml;S[-1]=(3/(1-v)-2)*mh
 n=len(d['nodes']);values=[round(x*scale) for x in d['coefs']];assert len(values)==5*n+4
 for pad in [F(1,30000),F(1,50000),F(1,100000),F(1,16000),F(1,10000),F(1,8000),F(1,25000),F(1,50000)]:
  V=[values[5*i:5*i+5] for i in range(n)]
  for row in V:row[0]-=round(pad*scale)
  q=dict(v=str(v),ml=str(ml),mh=str(mh),P=list(map(str,P)),S=list(map(str,S)),nodes=d['nodes'],values=V,scale=scale,
   multipliers=[str(F(i,scale)) for i in [values[-4],values[-3],values[-2],round(d['polar']*scale)]])
  try: verify(q)
  except (ArithmeticError,AssertionError,KeyError) as e:
   print('reject pad',pad,str(e)[:240],flush=True);continue
  target=root/'profiles'/(str(v)+'_'+str(ml)+'_'+str(mh)).replace('/','-')
  target.parent.mkdir(exist_ok=True)
  target.with_suffix('.json').write_text(json.dumps(q,separators=(',',':'))+'\n')
  return
if __name__=='__main__':accept(sys.argv[1])
