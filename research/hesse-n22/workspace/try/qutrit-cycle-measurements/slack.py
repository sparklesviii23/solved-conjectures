from mix import *
def prism(d=12,n=500):
    P=library(d)
    R=np.vstack([random(n),sym(32),P[-1:]])
    D=P[:-1]
    more=D.copy()
    more[:,7:]=0
    return np.vstack([R,D,more])
def feasibility(C,x,m=None):
    a=target(x,0);d=a-target(x,1)
    if m is not None:d[7:]=-m
    A=np.vstack([C,d]).T
    l=linprog(np.r_[np.zeros(A.shape[1]-1),-1],A_eq=A,b_eq=a,method='highs-ds',options={'presolve':False,'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
    return -l.fun if l.success else 0
if __name__=="__main__":
    for d in [10,16]:
        C=prism(d,900)
        bad=[]
        for i,j,k in product(range(9),repeat=3):
            if i>min(j,k) or i+j+k>12:continue
            x=np.array([i,j,k])/8
            v=feasibility(C,x)
            bad.append((v,i,j,k))
        print(d,sorted(bad)[:10],flush=True)
