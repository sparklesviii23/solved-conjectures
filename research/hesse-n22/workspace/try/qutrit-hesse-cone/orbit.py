"""Short nonnegative quadratic certificate invariant under affine relabeling."""
from linear import *
from itertools import product
def orbits():
    G=[]
    for a,b,c,d,e,f in product(range(3),repeat=6):
        if (a*d-b*c)%3==0:continue
        L=[3*((a*i+b*j+e)%3)+(c*i+d*j+f)%3 for i,j in product(range(3),repeat=2)]
        G.append([J.index(tuple(sorted(L[h] for h in y))) for y in J]+[72+h for h in L])
    G=np.array(G)
    assert all(abs(K[np.ix_(p[:72],p[:72])]-K).max()<1.e-10 for p in G)
    lab=np.full((81,72),-1)
    n=0
    for i,j in product(range(81),range(72)):
        if lab[i,j]<0:
            lab[G[:,i],G[:,j]]=n;n+=1
    return lab,n
def best():
    labels,n=orbits()
    print("orbit count",n)
    P=(labels==np.arange(n)[:,None,None]).astype(float)
    D=P@Proj@W
    a=np.r_[np.zeros(72),np.ones(9)]
    C=W.T@F@W
    A=(D+D.transpose(0,2,1))/2
    T=np.vstack([np.outer(a,a)[None],A])
    r,c=np.tril_indices(81)
    res=linprog(np.r_[1,np.zeros(n)],A_ub=-T[:,r,c].T,b_ub=-C[r,c]-1.e-7,bounds=(None,None))
    print("LP",res.message,res.fun)
    q=res.x[1:];Y=np.einsum("i,ijk->jk",q,P)
    Z=Y@Proj@W
    D=res.fun*np.outer(a,a)+(Z+Z.T)/2-C
    print("min slack",D.min(),"max",D.max(),"dual vars",np.round(q,6))
    print('Hesse entries',np.unique((Proj@H).round(7),return_counts=True))
    print('norm estimate',576*np.max(F)-48*np.min(F@H)+np.max(H.T@F@H))
    for lim in [res.fun*t*t,res.fun*(.8)**2]:
        print("E*",np.roots([2,-4-lim,2]),"max slot distance",np.sqrt(min(np.roots([2,-4-lim,2]))/9))
    np.savez("orbit",q=q,labels=labels,T=Y@Proj,Ki=Ki,F=F,Proj=Proj)
if __name__=="__main__":best()
