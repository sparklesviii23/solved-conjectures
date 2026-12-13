from restrictions import *
from scipy.optimize import minimize_scalar
def sqrtm(G):
    t,U=np.linalg.eigh(G)
    assert t.min()>-1.e-7
    return (U*np.sqrt(t.clip(min=0)))@U.conj().T
def data(row,c):
    V,Q=build(row[None])
    A=np.einsum("l,tlij->tij",c,Aplanes(Q)[0])
    R=I-sum(w*outer(v,v) for w,v in zip(row[5:8],V[0]))
    return A,R
def captrace(M,R):
    h=sqrtm(R)
    return sum(np.minimum(np.linalg.eigvalsh(h@M@h),0))
def split(A,R,q,i,j,price):
    g=g4 if i==j else g5
    C=A-col(tr(A))*g*I
    S=I-q*R
    return ct(C[j],S)+captrace(C[i]-C[j],S)-q*g*price*tr(R)
def best(A,R):
    price=max(tr(A))/cap
    z=1./max(np.linalg.eigvalsh(R))
    out=[]
    for i in range(3):
        for j in range(i+1):
            def obj(q):return split(A,R,q,i,j,price)
            t=minimize_scalar(obj,bounds=[0.,z],method="bounded")
            out.extend([(obj(0.),i,j,0.),(obj(z),i,j,z),(t.fun,i,j,t.x)])
    return min(out)
def run():
    d=np.load('rows.npz')
    ix=np.flatnonzero(d["vals"]<-1.e-8)
    hits=0
    for i in ix:
        a,r=data(d['rows'][i],d['cost'][i])
        w=best(a,r)
        print(i,round(d['vals'][i],8),round(w[0],8),w[1],w[2],round(w[3],7),np.linalg.eigvalsh(r).round(5),tr(a).round(5))
        hits+=w[0]<-1.e-8
    print("screened",hits,"of",len(ix))
if __name__=="__main__":run()
