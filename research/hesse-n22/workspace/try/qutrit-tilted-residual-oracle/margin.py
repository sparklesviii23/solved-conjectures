from grad import *
def maximin(row,F,mode):
    q=build(row[None])[1][0]
    M,b,C=program(q,0,.79313)
    n=(13,139,len(b))[mode]
    D=M[:n].toarray()
    b=b[:n]
    if mode==0:C=C[:4]
    if mode==1:C=C[:10]
    Z=np.block([[D,np.zeros((n,1))],[-np.pad(F,((0,0),(0,10))),np.ones((len(F),1))]])
    b=np.r_[b,np.zeros(len(F))]
    C=C+[cl.NonnegativeConeT(len(F))]
    s0=settings()
    W=cl.DefaultSolver(sp.csc_matrix((23,23)),np.r_[np.zeros(22),-1.],sp.csc_matrix(Z),b,C,s0)
    t=W.solve()
    z=np.array(t.z[-len(F):])
    return t.x[-1],t.status,z, max(t.r_dual,t.r_prim)
def run():
    d=np.load('tight.npz')
    out=[]
    for i,r in enumerate(d["rows"]):
        F=d["filters"];F=F[F[:,0]==i,1:]
        if i==7:F=np.load("last.npz")["z"]
        worst=[maximin(r,F,k)for k in range(3)]
        print(i, " ".join(f"{z[0]:.10g} {z[1]} {z[3]:.1g}"for z in worst),flush=True)
        out.extend(np.column_stack([np.full(len(F),i),*(t[2]for t in worst),F]))
    np.savez("margin.npz",data=out)
if __name__=="__main__":run()
