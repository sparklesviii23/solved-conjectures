from channels import *
from design import fit
def check(args):
    N=args[0]
    for i in range(5):
        q,p=frame(5+i)
        basis=np.array([np.linalg.svd(a.conj()[None,:])[2].conj().T[:,1:] for a in q])
        assert np.max(abs(np.einsum("ni,nij->nj",q.conj(),basis)))<1.e-10
        assert np.linalg.norm((q.T*p)@q.conj()-I/3)<1.e-9
        T=np.array(list(product(range(len(q)),repeat=3)))
        weights=p[T].prod(axis=1)
        C=(np.roll(T,1,1)==np.roll(T,2,1))*1.
        F,free=features(inputs(q[T],basis[T],T,C),*args)
        G=F.reshape(len(T),-1,3,4)
        A=np.zeros((len(q),G.shape[1],4))
        for t,g,w in zip(T,G,weights):
            for j,u in enumerate(t):A[u]+=w*g[:,j]
        x=np.max(abs(A[:,:free]))
        L,R,U,V=np.moveaxis(A[:,free:],2,0)
        e=.5*(L+R+np.sqrt((L-R)**2+U*U+V*V))
        print(i,x,e.max())
        assert x<1.e-7 and e.max()<1.e-7
if __name__=="__main__":check((6,5,4,1,1))
