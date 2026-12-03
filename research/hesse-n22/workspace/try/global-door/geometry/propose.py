from triple_pencil import *
import numpy as np
from scipy.optimize import minimize_scalar

def complex_matrix(a):
    w=np.exp(2j*np.pi/3)
    return np.array([[x+y*w for x,y in row] for row in a])
A,B,K=map(complex_matrix,pencil())
target=Q('5.172513655430')
def propose(l,r):
    y=float((l+r)/2)
    C=K+y*B+y*y*np.eye(3)
    obj=lambda z:np.linalg.eigvalsh(A-z*C)[-1]
    opt=minimize_scalar(obj,bounds=(0,1000),method='bounded',options={'xatol':1e-13})
    return Q(round(opt.x*10**9),10**9)
def run():
    leaves=[]
    stack=[(Q(0),Q(7,4))]
    while stack:
        l,r=stack.pop();mu=propose(l,r)
        if valid(l,r,mu,target):leaves.append([str(r),str(mu)])
        else:
            assert r-l>Q(1,10**12),(l,r,mu)
            m=(l+r)/2
            stack.extend(((m,r),(l,m)))
    data={'target':str(target),'leaves':leaves}
    print(verify(data))
    Path(__file__).with_name('hesse_triple.json').write_text(json.dumps(data,indent=2)+'\n')
run()
