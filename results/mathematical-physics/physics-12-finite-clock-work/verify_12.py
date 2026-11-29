import numpy as np

eta = 1/32
Ω = 1.
checks=0
for d in range(5,98,2):
    k=np.arange(-(d-1)//2,(d+1)//2)
    angles=2*np.pi*np.arange(d)/d
    T=np.exp(1j*angles[:,None]*k)/np.sqrt(d)
    F=T.conj().T@np.diag(np.sin(angles))@T
    H=np.diag(k*Ω)
    G=T.conj().T@np.diag(np.exp(-1j*eta*np.sin(angles)))@T
    shift=np.roll(np.eye(d),1,axis=0)
    assert np.allclose(T.conj().T@shift@T,np.diag(np.exp(-2j*np.pi*k/d)))
    B=G.conj().T@H@G
    C=1j*(F@H-H@F)
    v=np.ones(d)/np.sqrt(d)
    for x in [0.,0.125,0.5,1.,2.5,d-0.5]:
        u=v*np.exp(-2j*np.pi*x*k/d)
        actual=np.real(np.vdot(v,B@v)-np.vdot(u,B@u))
        derivative=np.real(np.vdot(v,C@v)-np.vdot(u,C@u))
        exact=Ω*(d-1)/d*(np.cos(2*np.pi*x/d)-np.cos(2*np.pi*x*(d-1)/d))
        assert np.isclose(derivative,exact,atol=1e-11)
        assert abs(actual-eta*derivative)<=4*Ω*eta**2*np.exp(2*eta)+1e-12
        if x==0.5:
            assert actual-eta*Ω*(np.cos(np.pi/d)-1)>=Ω/64
        checks+=2
for d in range(2,51):
    H=np.diag(np.r_[np.arange(d),np.arange(d)])
    V=np.zeros((2*d,2*d),complex)
    U=np.zeros_like(V)
    for k in range(d):
        pair=[k,d+(k-1)%d]
        u=np.exp(-2j*np.pi*k/d)
        U[pair,pair]=u
        V[np.ix_(pair,pair)]=np.exp(-1j*np.pi*k/d)*np.array([[0,1],[1,0]])
    assert np.allclose(V@V,U)
    assert np.allclose(H-U.conj().T@H@U,0)
    W=H-V.conj().T@H@V
    assert np.allclose(np.diag(W)[:d],np.r_[1-d,np.ones(d-1)])
    assert np.isclose(np.abs(np.diag(W)[:d]).mean(),2*(d-1)/d)
    checks+=4
print(f"{checks} numerical checks passed.")
