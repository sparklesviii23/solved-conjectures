from orbits import *
import numpy as np
from scipy.optimize import linprog
def load():
    A=[]
    for k,M in orbits():
        W=np.zeros((72,72))
        i,j=zip(*M)
        W[i,j]=1
        A.append(W/k)
    N,L=gradients()
    K=np.array([[float(interval(t)[0]/interval(L)[1])for t in r]for r in N])
    x,T=np.linalg.eigh(K)
    select=x>1.e-6
    U=T[:,select]*np.sqrt(x[select])
    B=-np.array([U.T@w@U for w in A])
    return np.array(A),K,B
def optimize(B):
    dim=B.shape[-1]
    T=list(np.eye(dim))
    y=np.zeros(len(B))
    for k in range(400):
        C=np.einsum("ni,kij,nj->nk",T,B,T)
        D=linprog(np.ones(len(B)),A_ub=-C,b_ub=-np.ones(len(T)),bounds=(0,None),method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        assert D.success
        y=D.x
        w,V=np.linalg.eigh(np.einsum("kij,k->ij",B,y))
        if k%10==0 or w[0]>1-1.e-8:print(k,w[0],y.sum(),np.sqrt(2/(72*y.sum())))
        if w[0]>1-1.e-8:break
        T.extend(V[:,w<1.-1.e-8].T)
    return y
if __name__=="__main__":
    A,K,B=load()
    y=optimize(B)
    print("orbit coefficients",y)
    print(np.linalg.eigvalsh(np.einsum('kij,k->ij',B,y)))
    print("sparse integer list",np.round(1000*y).astype(int).tolist())
