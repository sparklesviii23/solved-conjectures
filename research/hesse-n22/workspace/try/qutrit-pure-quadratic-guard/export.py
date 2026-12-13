from symmetric import *
from features import profile
import json
data={}
rng=np.random.default_rng(87322)
for key in ['next','edge']:
    coeff=np.load(key+'.npz')['z']
    f=make(coeff)
    data[key]=[round(1.e10*a) for a in coeff]
    delta=0.
    for j in range(50):
        x,r,t,a=rng.uniform([0,-1,.1,.1],[.637415,1,.3,.34])
        b=(1-t)/2-a
        X=np.array([t,a,b,0,0,a,b,0,0])
        F=profile([x,x,r,np.sqrt(1-r*r)],5,6,2,1)
        value=coeff@np.einsum("ijk,j,k->i",F,X,X)
        delta=max(delta,abs(value-f([x,r,t,a,0,0])))
    print(key,"max discrepancy",delta)
    assert delta<1.e-10
open("coeff.json","w").write(json.dumps(data)+"\n")
