from resplit import *
import json
from pathlib import Path
unit=10**11
def matrix(M):
    return [int(np.rint(q*unit)) for V in [M.real,M.imag] for q in V.ravel()]
def make(A,R,i,j,E,r,label):
    g=g4 if i==j else g5
    T=I+(1.-1.e-6)*np.sqrt(g)*E
    W=T@R@adj(T)
    theta=min(r,1./np.linalg.eigvalsh(W)[-1])*(1.-2.e-6)
    S=I-theta*W
    C=A-col(tr(A))*g*I
    H=sqrtm(S)
    eig,U=np.linalg.eigh(H@(C[i]-C[j])@H)
    F=H@(U*(eig<0))@adj(U)@H
    F=(1-2.e-6)*F+1.e-6*S if i!=j else F*0
    F=.5*(F+adj(F))
    # Keep both summands away from the boundary.
    if i!=j:
        W=S-3.e-7*I;H=sqrtm(W)
        eig,U=np.linalg.eigh(H@(C[i]-C[j])@H)
        F=H@(U*(eig<0))@adj(U)@H+1.e-7*I
        F=.5*(F+adj(F))
    assert np.linalg.eigvalsh(S-F).min()>1.e-7
    z=np.trace(T@R)/tr(R)
    b=[int(np.rint(q*unit)) for q in [z.real,z.imag]]
    print(label,i,j,"residual floor",np.linalg.eigvalsh(S-F).min(),"value",ct(C[i],F)+ct(C[j],S-F)+theta*max(tr(A))/cap*((1-g)*tr(T@R@adj(T))-abs(np.trace(T@R))**2/tr(R)))
    return dict(row=int(label),i=int(i),j=int(j),k=int(np.argmax(tr(A))),A=[matrix(M)for M in A],R=matrix(R),T=matrix(T),theta=int(np.rint(theta*unit)),F=matrix(F),b=b)
def main():
    d=np.load("rows.npz")
    z={int(t[0]):t for t in np.load("tilted.npz")["data"]}
    L=[]
    for a in np.flatnonzero(d["vals"]<-1.e-8):
        A,R=data(d['rows'][a],d['cost'][a])
        if a in z:
            p=z[a];i,j=map(int,p[2:4]);r=p[4]
            E=(p[5:14]+1j*p[14:]).reshape(3,3)
        else:
            _,i,j,r=best(A,R)
            E=0.*I
        L.append(make(A,R,i,j,E,r,a))
    Path("cuts.json").write_text(json.dumps(L,separators=(',',':'))+"\n")
if __name__=="__main__":main()
