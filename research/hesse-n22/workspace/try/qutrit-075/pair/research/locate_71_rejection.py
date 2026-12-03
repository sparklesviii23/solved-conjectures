"""Expose the exact pointwise test at one rejected pair of the .71 trial."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import sys

here=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(here))
source=(here/'optimal.py').read_text()
first='for n,m in combinations_with_replacement(active,2):'
source=source.replace(first,first+'\n        if (n,m)!=((0,0),(6,9)):\n            continue')
old='''                    if left==right or depth>=max_depth:
                        return False'''
new='''                    if left==right or depth>=max_depth:
                        q=1-region[1]
                        k=isqrt(q.numerator*10**16//q.denominator)
                        for i in range(65):
                            root=F(k+i,10**8)
                            x=1-root**2
                            if not region[0]<=x<=region[1]:
                                continue
                            yy,zz=y[0]+y[1]*x,z[0]+z[1]*x
                            def value(poly):
                                return sum(c*x**j for j,c in enumerate(poly))
                            score=value(base)+value(one)*yy+value(two)*zz
                            score+=charge*x*(A*yy+B*zz)/2
                            score-=charge*(1-root)*(s*yy+t*zz)/2
                            if score<0:
                                print('exact local certificate test',region,
                                      'x',x,'y',y[0]+y[1]*x,'z',z[0]+z[1]*x,
                                      'score',score,flush=True)
                                break
                        return False'''
assert old in source
source=source.replace(old,new)
namespace={}
exec(compile(source,'diagnostic_optimal.py','exec'),namespace)
data=json.loads((here/'research/fit_safe_0.71_0.404_0.41_10_9_10_1_1_2_1.json').read_text())
v,ml,mh=map(lambda k:F(str(data[k])),('v','ml','mh'))
scale=10**10
P=[F(i,3*(len(data['P'])-1)) for i in range(len(data['P']))]
S=[F(round(s*scale),scale) for s in data['S']]
S[0],S[-1]=ml,(3/(1-v)-2)*mh
coefficients=[round(value*scale) for value in data['coefs']]
n=len(data['nodes'])
rows=[coefficients[5*i:5*i+5] for i in range(n)]
for row in rows:
    row[0]-=round(scale*F(os.environ.get("PAIR_DIAGNOSTIC_PAD","1/8000")))
mu,nu=coefficients[-3:-1]
profile=dict(v=str(v),ml=str(ml),mh=str(mh),P=list(map(str,P)),S=list(map(str,S)),
             scale=scale,nodes=data['nodes'],values=rows,
             multipliers=list(map(str,(F(mu,scale),F(nu,scale),
                 F(round(data['polar']*scale),scale),F(round(data['normal']*scale),scale)))),
             optimize=True,sharp=10,ratio=True,adapt=True,row=2)
try:
    namespace['verify'](profile)
except ArithmeticError as failure:
    print(failure)
