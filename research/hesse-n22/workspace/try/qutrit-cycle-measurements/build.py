from pathcols import *
from check import rule
import math
from fractions import Fraction as Q
def inputs():
    C=[];items=[]
    def extend(c,t):
        C.append(c);items.append(t)
    for z in recipes():
        for i,j in product(range(3),range(2)):
            extend(get(z,i,j),["P",i,j,*z])
    d=11
    for g,h in permutations(range(3),2):
        ps=distributions(d)
        for p,row in zip(ps,ordered(g,h,ps/d)):
            extend(row,["D",g,h,d,*map(int,p)])
        a,b,c=345458,15780851,83873691
        t=np.roll([a,b,c] if h==(g+1)%3 else [b,a,c],g)
        extend(ordered(g,h,t[None]/1.e8)[0],["D",g,h,100000000,*map(int,t)])
    W=Rotation.concatenate([Rotation.random(360,random_state=10),Rotation.from_rotvec(np.linspace(0,2*np.pi/3,33)[:,None]*np.ones(3)/np.sqrt(3))])
    U=np.rint(W.as_quat()*10**7).astype(int)
    U=np.vstack([U,[-1,-1,-1,3]])
    for t,row in zip(U,frommat(Rotation.from_quat(U).as_matrix())):
        row[7:]*=.93969262078/np.cos(np.pi/9)
        extend(row,["R",*map(int,t)])
    return np.vstack(C+list(-base)),items+[-3,-2,-1]
def fit(C,items,x,f):
    u=np.array(x,float)
    a=target(u,0);d=a-target(u,1)
    d[7:]=-np.array(f,float)
    A=np.vstack([C,d]).T
    l=linprog(np.r_[np.zeros(A.shape[1]-1),-1],A_eq=A,b_eq=a,method='highs-ds',options={'presolve':False,'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
    assert l.success
    return -l.fun,[items[j] for j in np.flatnonzero(l.x[:-1]>1.e-11)]
def work():
    seq=knots()
    s=roots(seq)
    pts=vertices([a*b for a,b in zip(s,s[1:])])
    print(len(pts),flush=True)
    C,items=inputs()
    low=[];bad=[]
    res=[]
    for j,x in enumerate(pts):
        f=extreme(x,s)
        if all(u==(x[i]+1-x[(i+1)%3])/2 for i,u in enumerate(f)):
            res.append([])
            continue
        v,ans=fit(C,items,x,f)
        res.append(ans)
        low.append((round(v,8),[round(float(z),6) for z in x],[round(float(z),6) for z in f]))
        if v<.79313:bad.append(low[-1])
        if j%500==0:print(j,len(bad),min(low),flush=True)
    print(len(low),len(bad))
    for k in sorted(low)[:8]:print(k)
    with gzip.open('cycle.gz','wt') as file:json.dump(dict(seq=[str(t) for t in seq],cases=res),file,separators=(',',':'))
if __name__=="__main__":work()
