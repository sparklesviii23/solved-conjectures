"""Independent floating-point checks of the majorant and the low-degree lifts."""
import numpy as np
import lift as l
rng=np.random.default_rng(59174)
I=np.eye(3,dtype=complex)
alpha=(5-4*np.cos(np.pi/9))/18
p0=np.sqrt(4+4*np.cos(np.pi/9))
q0=(p0**2-3)/2
r0=np.sqrt(3/8)
h0=p0*q0-r0
t0=np.sqrt(1.5+2*r0)
def adj(B):
    return B@B-np.trace(B)*B+I*((np.trace(B)**2-np.trace(B@B))/2)
def polar(V):
    U,s,W=np.linalg.svd(V)
    return U@W,s
def vec(v):
    return np.outer(v,v.conj())
def normcols(V):
    return V/np.linalg.norm(V,axis=0)
def cases():
    yield 'H',np.array([[0,1,1],[1,0,-1],[-1,-np.exp(2j*np.pi/3),0]])/np.sqrt(2)
    yield 'O',I
    yield 'S',I[:,[0,0,0]]
    yield 'S',I[:,[0,1,1]]
    for i in range(300):
        V=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        if i%7==0:
            V[:,2]=V[:,0]+(1.4-0.1j)*V[:,1]
            yield 'S',normcols(V)
        else:
            yield 'R',normcols(V)
def evaluate(terms,V,x,y):
    # Evaluate packed edge polynomials independently of the SDP compiler.
    G=V.conj().T@V
    edges=G[[0,1,1,2,2,0],[1,0,2,1,0,2]]
    def scalar(t):
        return sum(c*np.prod(edges**[(m>>(4*i))%16 for i in range(6)]) for m,c in t.items())
    ans=np.zeros((3,3),complex)
    for (a,b),A in terms.items():
        H=I*scalar(A.c)
        for (i,j),z in A.B.items():
            H+=np.outer(V[:,i],V[:,j].conj())*scalar(z)
        ans+=(x**a*y**b)*H
    return ans
worst_lift=0
worst_lo=0
worst_hi=0
counts={}
P,A=l.polar(alpha),l.anchor(alpha)
for name,V in cases():
    counts[name]=counts.get(name,0)+1
    B=V@V.conj().T
    U,s=polar(V)
    r=np.prod(s)
    D=r*r
    p=sum(s)
    q=(p*p-3)/2
    g=p*r
    Q=I-vec(V[:,0])
    Y=((3+q0)*I-B+p0/r0*adj(B))@V/h0
    V2=V.copy()
    V2[:,1:]=Q@V[:,1:]
    Z=V2[:,1:]@V2[:,1:].conj().T
    U2,_=polar(V2)
    Y2=(I-Q+(Q+(np.trace(Z)*Q-Z)/r0)/t0)@V2
    if name=='H':
        assert abs(D-3/8)<1e-12
        assert np.linalg.norm(Y-U)+np.linalg.norm(Y2-U2)<1e-12
    for target,F in [(U,Y),(U2,Y2)]:
        if D>=1/6:
            z=np.linalg.svd(F,compute_uv=False)
            assert min(z)>=.6 and max(z)<=5/3
        for m in range(1,5):
            H=I+F.conj().T@F
            F=2*F@adj(H)/np.linalg.det(H)
            for i in range(3):
                dif=(vec(F[:,i])-vec(target[:,i])+I-F@F.conj().T+
                      (1-np.linalg.norm(F[:,i])**2)*I)
                eig=np.linalg.eigvalsh(dif)
                worst_lo=min(worst_lo,min(eig))
                if D>=1/6:
                    worst_hi=max(worst_hi,max(eig)-12*.25**(2**m))
    def check(H,K,i):
        global worst_lift
        Q=I-vec(V[:,i])
        worst_lift=max(worst_lift,np.linalg.norm(Q@(H-K)@Q))
    check(evaluate(P,V,q,g),D*(p*q-r)**2*(vec(U[:,0])-alpha*I),0)
    rho=r*np.prod(np.linalg.norm(V2[:,1:],axis=0))
    V3=normcols(V2) if name!='S' else I
    U3,_=polar(V3)
    for i in range(2):
        check(evaluate(A[i],V,rho,0),2*rho*(1+i)*(vec(U3[:,i])-alpha*I),i)
print('cases',counts)
print('maximum lift error',worst_lift)
print('minimum majorant eigenvalue including roundoff',worst_lo)
print('maximum excess over uniform bound',worst_hi)
assert max(-worst_lo,worst_hi,worst_lift)<1e-10
print('PASS')
