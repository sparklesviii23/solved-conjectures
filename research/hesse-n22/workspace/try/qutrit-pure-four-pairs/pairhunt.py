from allcap import *
from scipy.optimize import differential_evolution
from hunt import params
import sys
def setup(r,alltriples=False,al=alpha):
    n=len(r)
    rr=np.vstack([r,I[0]])
    prob=Problem(rr,al=al)
    prob.cost[-1]=0
    prob.cost[-1,0]=F
    prob.C=prob.cost.copy();prob.C[:,0]-=al*I
    t=np.array(list(combinations(range(n),2)))
    tri=np.c_[t,np.full(len(t),n)]
    b=np.array([(i,j) for i in range(n+1) for j in range(n+1) if i!=j and (alltriples or n in (i,j))])
    H=P(rr[b[:,0]])
    prob.add(b,np.stack([H,I-H],axis=1))
    u=np.cross(r[t[:,0]],r[t[:,1]]).conj()
    u[:,2]=0
    u=normalize(np.where((norm(u)<1.e-10)[:,None],I[0][None],u))
    prob.complete(u,tri[:,[2,0,1]])
    x=np.stack([r[t[:,0]],r[t[:,1]],u],axis=2)
    if alltriples:
        tri=np.vstack([tri,triples(n)])
        x=np.concatenate([x,r[triples(n)].transpose(0,2,1)])
        A=triples(n)
        prob.complete(r[A[:,2]],A[:,[2,0,1]])
    prob.complete(r[tri[:,0]],tri)
    prob.complete(r[tri[:,1]],tri[:,[1,0,2]])
    U,s,V=np.linalg.svd(x)
    X=U@V
    prob.add(tri,projectors(X))
    return prob,tri,b,X
def solve_it(r,alltriples=False,steps=10,al=alpha,cutoff=-1.e-6,quiet=True):
    prob,t,b,U=setup(r,alltriples,al)
    finish=0.
    for it in range(steps):
        x=prob.solve(tol=1.e-8)
        C=np.einsum('ndij,nd->nij',prob.C,x[:-1].reshape(-1,4))
        if not quiet:print('step',it,x[-1],finish,flush=True)
        if x[-1]<cutoff:break
        i,j=b.T
        W=C[i]-C[j];val,V=np.linalg.eigh(W)
        loss=val[:,0]+np.trace(C[j],axis1=1,axis2=2).real
        ok=loss<x[-1]-5e-7
        if np.any(ok):
            R=P(V[ok,:,0])
            prob.add(b[ok],np.stack([R,I-R],axis=1))
        U,v=jacobi(C,t,U,12 if it==0 else 6)
        act=v<x[-1]-5e-7
        if act.any():prob.add(t[act],projectors(U[act]))
        finish=min(loss.min(),v.min())
        if not ok.any() and not act.any():break
    return x,C,finish,it
def pool():
    for m in ['unit','partial','edge','base']:
        A=np.load(m+'.npy')
        yield m,normalize(A),norm(A)**2
    for j,(r,a) in enumerate(samples(600,1919)):yield str(j),r,a
if __name__=='__main__':
    data=[]
    for name,r,a in pool():
        if max(abs(r[:,2])**2)>.637415:continue
        x,C,f,it=solve_it(r,False,steps=18)
        if x[-1]>0 or not name.isdigit():
            y,_,g,jt=solve_it(r,True,steps=18)
            print(name,x[-1],f,y[-1],g,it,jt,flush=True)
        data.append((x[-1],name,f,it))
    print("worst",max(data),"positive",sum(x[0]>0 for x in data),len(data),flush=True)
