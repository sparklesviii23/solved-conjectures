from mix import *
from mesh import *
base=np.eye(10)[7:]
def tryone(C,x,f):
    x=np.array(x,float)
    a=target(x,0);d=a-target(x,1)
    d[7:]=-np.array(f,float)
    A=np.vstack([C,-base,d]).T
    l=linprog(np.r_[np.zeros(A.shape[1]-1),-1],A_eq=A,b_eq=a,method='highs-ds',options={'presolve':False,'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
    return -l.fun if l.success else 0
if __name__=="__main__":
    import time
    s=roots(knots())
    pts=vertices([a*b for a,b in zip(s,s[1:])])
    print(len(pts),flush=True)
    C=np.vstack([random(360),sym(32),library(11)])
    low=[];bad=[]
    for j,x in enumerate(pts):
        f=extreme(x,s)
        if all(u==(x[i]+1-x[(i+1)%3])/2 for i,u in enumerate(f)):continue
        v=tryone(C,x,f)
        low.append((round(v,8),[round(float(z),6) for z in x],[round(float(z),6) for z in f]))
        if v<.79313:bad.append(low[-1])
        if j%500==0:print(j,len(bad),min(low),flush=True)
    print(len(low),len(bad))
    for k in sorted(low)[:16]:print(k)
