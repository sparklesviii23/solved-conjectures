from expand import *
from savecuts import matrix,unit
import json
from pathlib import Path
def herm(z):
    M=np.zeros((6,6))
    i,j=np.tril_indices(6)
    M[i,j]=M[j,i]=z*np.where(i==j,1.,np.sqrt(.5))
    return M[:3,:3]+M[3:,3:]+1j*(M[3:,:3]-M[:3,3:])
def generate(i):
    d=np.load(('target' if i in (10,13)else 'mix')+str(i)+'.npz')
    row=d['row']
    V,Q=build(row[None])
    P=outer(V[0],V[0])
    R=I-(col(row[5:8])*P).sum(axis=0)
    Y=[herm(h) for h in d['z'].reshape(6,21)]
    A=np.zeros_like(P)
    for (a,b),H in zip(permutations(range(3),2),Y):
        A[a]+=H-(1-v0)/3*tr(H)*I
        A[b]-=H-(1+2*v0)/3*tr(H)*I
    delta=int(-d["margin"].item()*unit/25)
    tau=5*delta/unit
    out=[]
    for n in np.flatnonzero(d['u']>1.e-7):
        a,b=pair[d['k'][n]];k=int(d['b'][n])
        g=g4 if a==b else g5
        T=d['T'][n];w=d['rho'][n];F=d['P'][n]
        T=I+(T-I)*(1.-1.e-7)
        w*=1.-tau
        F=(F+adj(F))*.5*(1.-tau)+tau*.2*I
        G=I-F-w*T@R@adj(T)
        assert np.linalg.eigvalsh(G).min()>1.e-7 and np.linalg.norm(T-I,2)<np.sqrt(g)
        z=trace(T@R)/tr(R)
        alpha=d['u'][n]
        A[a]+=alpha*(F-g*tr(F)*I)
        A[b]+=alpha*(G-g*tr(G)*I)
        H=adj(T-z*I)@(T-z*I)-g*adj(T)@T
        A[k]+=alpha*w*ct(R,H)/cap*I
        out.append(dict(i=int(a),j=int(b),k=k,weight=int(round(alpha*unit)),
            T=matrix(T),theta=int(round(w*unit)),F=matrix(F),b=[int(round(x*unit))for x in [z.real,z.imag]]))
    U=Q[0]
    value=np.linalg.eigvalsh(adj(U)@A@U).max()
    print(i,len(out),value,d['margin'].item(),flush=True)
    assert value<-2.e-5
    return dict(row=i,delta=delta,P=[matrix(W)for W in P],R=matrix(R),Y=[matrix(t+2.e-9*I) for t in Y],cuts=out)
def main():
    data=[generate(i) for i in [0,1,2,3,6,9,10,11,13,14]]
    Path("shape.json").write_text(json.dumps(data,separators=(',',':'))+"\n")
if __name__=="__main__":main()
