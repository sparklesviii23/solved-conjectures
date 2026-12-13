from balance import *
def local(power):
    v=phase(0)
    n=9
    q=comp(v)
    # x_i is horizontal. Order real 2 then imaginary 2.
    X=np.einsum('ij,jka->ijka',np.eye(n),q)
    X=np.concatenate([X,1j*X],axis=3).transpose(0,3,1,2).reshape(36,9,3)
    L=X[:,:,:,None]*v[None,:,None,:].conj()
    dP=L+star(L);L=L-star(L)
    W=L.sum(1).reshape(36,9);gauge=(W@star(W)).real
    du=-4/9*np.einsum("iab,kjba->ki",P(v),dP).real
    J,T,Q,U=system(v,np.full(9,1/3))
    V=v[J].swapaxes(-1,-2)
    dw=3*du[:,J].sum(-1)+2*power*np.einsum("tja,ktja->kt",np.linalg.inv(V),X[:,J]).real
    z,d=fields(U,J,T,v)
    assert np.max(abs(z[::4]-ah))<1.e-12
    d=d.reshape(36,-1)
    A=pieces(v)
    B=star(U)[:,None,None]@A[J]@U[:,None,None]
    c=np.einsum('tjljj->tjl',B).real;c[:,:,0]-=ah
    L1=star(U)[:,None,None]@(A[J]@L[:,J,None]-L[:,J,None]@A[J])@U[:,None,None]
    c1=np.einsum("ktjljj->ktjl",L1).real
    f=np.einsum("ktjl,tji->ilk",c1+c[None]*dw[:,:,None,None],np.eye(9)[J]).reshape(36,36)/24
    return v,X,L,gauge,J,U,d,f,dw
def loss(v,X,J,U,dw,Y):
    V=star(v[J].swapaxes(-1,-2))@U;O=np.diagonal(V,axis1=-2,axis2=-1)
    dX=X[:,J].conj()@U
    Y=Y.reshape(len(J),6,36)
    Z=np.einsum("taj,ars->jtrs",Y,K)
    h=np.diagonal(dX+V@Z,axis1=-2,axis2=-1)
    c=np.einsum("jtb,ktb->jk",h.conj(),h).real
    v2=np.einsum("jtba,ktab,tb->jk",2*dX+V@Z,Z,O.conj(),optimize=True).real
    v2-=np.einsum("jtba,ktba,tb->jk",X[:,J].conj(),X[:,J],abs(O)**2,optimize=True).real
    m=np.einsum("jt,ktb,tb->jk",dw,h,O.conj()).real
    return (c+(v2+v2.T)*.5+m+m.T)/432
def fit(power):
    v,X,L,W,J,U,d,f,dw=local(power)
    y=-np.linalg.pinv(d)@f
    print('rank',np.linalg.eigvalsh(d@d.T)[[0,1,-1]],np.linalg.norm(d@y+f),'K',np.linalg.norm(y,2))
    print('Y0',np.linalg.eigvalsh(loss(v,X,J,U,dw,y)+W))
    from coupled import get
    r=get(v,np.full(9,1/3),2,True)
    H=r['inv'];print(H.shape)
    # Hessian of loss sum/3, and mixed derivative
    B=star(U)[:,None]@(L[:,J]@P(v[J])-P(v[J])@L[:,J])@U[:,None]
    F=-np.einsum("akj,xtjkj->tax",K.conj(),B).real/3
    T=np.einsum("tab,tbk->tak",H,F).reshape(-1,36)
    B=np.einsum("tab,tbk->tak",H,d.T.reshape(-1,6,36)).reshape(-1,36)
    y=-T+B@np.linalg.pinv(d@B)@(d@T-f)
    print('opt',np.linalg.eigvalsh(loss(v,X,J,U,dw,y)+W),np.linalg.norm(d@y+f),np.linalg.norm(y,2))
    np.savetxt('response%d.txt'%power,np.rint(y*10**12),fmt='%d')


if __name__=="__main__":
    for power in [1,2,4]:fit(power)
