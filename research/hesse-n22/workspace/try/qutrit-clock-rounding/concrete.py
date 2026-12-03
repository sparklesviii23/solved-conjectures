import numpy as np
from itertools import combinations
from test_clock import OMEGA
pairs=((0,4),(1,8),(2,6),(3,7))
parameters=(1/17,1/12,2/19,1/7)

def frame(parameters=parameters):
    xs=np.array([np.roll(np.array([0,1,-OMEGA**k],complex),j) for j in range(3) for k in range(3)])
    for (i,j),t in zip(pairs,parameters):
        a,b=xs[i].copy(),xs[j].copy();phase=np.vdot(a,b)
        c=(1-3*t*t)/(1+3*t*t);s=2*t/(1+3*t*t)
        xs[i]=c*a+1j*np.sqrt(3)*s*phase.conjugate()*b
        xs[j]=c*b+1j*np.sqrt(3)*s*phase*a
    return xs/np.sqrt(2)

if __name__=='__main__':
    x=frame()
    overlaps=np.abs(x.conj()@x.T)
    print(np.linalg.norm(x.T@x.conj()-3*np.eye(3)),min(max(overlaps[i,j] for i,j in combinations(t,2)) for t in combinations(range(9),3)))
