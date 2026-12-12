from pairhunt import *
def controls(r,mode='A',al=alpha):
    p,t,b,U=setup(r,False,al)
    if 'P' not in mode:p.rows=p.rows[:1]
    if 'A' not in mode:p.socs=p.socs[:1]
    if 'F' not in mode:p.socs=p.socs[1:]
    for it in range(35):
        x=p.solve(1.e-8)
        if x[-1]<-1.e-5:break
        i,j=b.T
        C=np.einsum('ndij,nd->nij',p.C,x[:-1].reshape(-1,4))
        W=C[i]-C[j];val,V=np.linalg.eigh(W)
        loss=val[:,0]+np.trace(C[j],axis1=1,axis2=2).real
        ok=loss<x[-1]-5e-7
        if not np.any(ok):break
        R=P(V[ok,:,0])
        p.add(b[ok],np.stack([R,I-R],axis=1))
    return x
if __name__=='__main__':
    data=[t for t in pool() if max(abs(t[1][:,2])**2)<.637415]
    for m in ['A','F','P','AF','AP','FP','AFP']:
        z=[(controls(r,m)[-1],name) for name,r,a in data]
        print(m,len(z),sum(x[0]>0 for x in z),max(z),flush=True)
