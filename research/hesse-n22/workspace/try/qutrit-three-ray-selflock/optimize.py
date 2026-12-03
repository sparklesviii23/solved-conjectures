"""Constrained local extrema on the four-dimensional boundary."""
from triple import *
from scipy.optimize import minimize
import json
rng=np.random.default_rng(7461)
result=[]
for anchored in (True,False):
 for metric in range(3):
    def metrics(p):
        a,b,c,f=p
        G=np.array([[1,a,b],[a,1,c*np.exp(1j*f)],[b,c*np.exp(-1j*f),1]])
        e=np.linalg.eigvalsh(G)
        return e.prod(),e[0],-e[-1]/max(.00001,e[0])
    def constraint(p):
        if metrics(p)[1]<=0:return .1
        return .75-solve(rays(*p),anchored)
    rows=[]
    for seed in [[.58,0,0,0],[.35]*3+[0],[.32]*3+[np.pi],*rng.uniform([.05,.05,.05,0],[.55,.55,.55,np.pi],(5,4))]:
        op=minimize(lambda p:-metrics(p)[metric],seed,method='SLSQP',bounds=[(0,.99)]*3+[(0,np.pi)],constraints=[dict(type='ineq',fun=constraint),dict(type='ineq',fun=lambda p:metrics(p)[1]-.001)],options=dict(eps=2e-5,ftol=1e-8,maxiter=45))
        if abs(constraint(op.x))<2e-5 and metrics(op.x)[1]>.001:rows.append([float(metrics(op.x)[metric]),op.x.tolist(),float(constraint(op.x))])
    result.append(dict(anch=anchored,metric=metric,best=max(rows,key=lambda a:a[0]),runs=rows))
    open('optima.json','w').write(json.dumps(result,indent=2))
