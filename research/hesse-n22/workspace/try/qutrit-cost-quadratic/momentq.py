from quadratic import *
def test():
    rng=np.random.default_rng(108)
    n=9
    q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
    p=(abs(q)**2).sum(1)/3
    r=q/np.sqrt(3*p[:,None])
    v=adj(np.linalg.svd(r[:,None,:].conj(),full_matrices=True)[2])[:,:,1:]
    basis=v[:,None]@sigma@adj(v)[:,None]/2
    P=r[:,:,None]*r[:,None,:].conj()
    Y=rng.normal(size=(n,4))
    Y[:,0]=np.exp(Y[:,0]);Y/=p@Y[:,0]
    A=np.einsum('id,idjk->ijk',Y,basis)
    err=0
    v=0
    for i,j in itertools.permutations(range(n),2):
        x=np.trace(P[i]@P[j]).real;y=np.trace(A[i]@P[j]).real/Y[i,0]
        z=np.trace(A[j]@P[i]).real/Y[j,0]
        u=quad(p[i],p[j],Y[i,0],Y[j,0],x,y,z,2,2)
        v+=p[i]*p[j]*u
    g=0
    Mat=buildQ(r[:3],.4)[-1]
    for L in itertools.combinations(range(n),3):
        F=qform(r[list(L)],basis[list(L)],Mat)
        h=Y[list(L)].ravel()
        z=np.outer(np.r_[1,h],np.r_[1,h])[np.tril_indices(13)]
        g+=np.prod(p[list(L)])*F@z
    print('max absolute error',max(abs(v-g)))
    assert np.allclose(v,g,atol=1e-12,rtol=0.)
if __name__=='__main__':test()
