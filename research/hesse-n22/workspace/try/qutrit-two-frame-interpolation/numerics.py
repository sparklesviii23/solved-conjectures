"""Independent evaluation on ordered rephased triples. Floating point only."""
import itertools as it
import numpy as np

I=np.eye(3)
ids=tuple(range(3))
pairs=list(it.combinations(ids,2))
x=1/np.sqrt(3)
q=min(np.roots([(3+x)**2,4/3-2*(3+x),1/3]))
t=(1+4*np.cos(np.pi/9))/6
z=np.roots([1,-3,9/4,-3/8])
a,b,c=np.linalg.solve(np.vander(z,3,increasing=True),8*np.sqrt(z)/3)
def columns(V):
    G=V.conj().T@V
    D=np.linalg.det(G).real
    adj=G@G-3*G+(9-np.trace(G@G).real)/2*I
    E=V@adj
    J=D*V
    return a*E+b*J+c*J@G,J,E,G
def fit(r,s,j,h):
    # All real, in the reference gauge.
    m=np.column_stack([j[:,h],s[:,h]])
    result=np.linalg.lstsq(m,r,rcond=None)[0]
    assert np.linalg.norm(m@result-r)<1e-12
    return result
def rules(i,j):
    k=3-i-j
    V=I.copy()
    V[:,j]=x*I[:,i]+np.sqrt(1-x*x)*I[:,j]
    R,J,E,G=columns(V)
    p=(V[:,i]+V[:,j])/np.sqrt(2*(1+x))
    m=(V[:,i]-V[:,j])/np.sqrt(2*(1-x))
    r,s,f={},{},{}
    for h in ids:
        r[h]=fit(R[:,h],E,J,h)
        plane=p/np.sqrt(2)+np.sqrt(.5-q)*m if h==i else (
              p/np.sqrt(2)-np.sqrt(.5-q)*m if h==j else np.sqrt(2*q)*m)
        s[h]=fit(plane,E,J,i)
        f[h]=fit(np.sqrt(q if h!=k else 1-2*q)*I[:,k],E,J,k)
    return r,s,f
rule={u:rules(*u) for u in pairs}
def P(v):
    return np.outer(v,v.conj())
def generators(V):
    R,J,E,G=columns(V)
    XX={u:abs(G[u])**2-.25 for u in pairs}
    M=np.zeros((3,3,3),complex)
    for u,(r,s,f) in rule.items():
        i,j=u
        k=3-i-j
        selector=3*XX[u]-1.8*sum(XX.values())
        def use(coeff,h):
            return selector*(coeff[0]*J[:,h]+coeff[1]*E[:,h])
        for h in ids:
            R[:,h]-=use(r[h],h)
            M[h]+=P(use(s[h],i))+P(use(f[h],k))
    return M+np.array([P(v) for v in R.T])
def verify(F,w,v):
    rng=np.random.default_rng(763)
    U,_=np.linalg.qr(rng.normal(size=I.shape)+1j*rng.normal(size=I.shape))
    F=U@F*np.exp(1j*rng.uniform(-np.pi,np.pi,len(w)))
    assert np.linalg.norm((F*w)@F.conj().T-3*I)<1e-12
    out=np.zeros((len(w),3,3),complex)
    count=0
    err=0
    for J in it.permutations(range(len(w)),3):
        V=F[:,J]
        R=generators(V)
        full=int(abs(np.linalg.det(V))>.01)
        err=max(err,np.linalg.norm(sum(R)-full*I),
                np.linalg.norm(np.trace(R,axis1=1,axis2=2)-full))
        count+=full
        for h,j in enumerate(J):
            out[j]+=R[h]*np.prod([w[l] for l in J])
    norm=np.trace(sum(out))/3
    target=np.array([b/3*(v*P(f)+(1-v)/3*I) for b,f in zip(w,F.T)])
    gap=np.linalg.norm(out/norm-target)
    print('independent ordered triples',count,'max balance',err,'effect error',gap)
    assert err<1e-11 and gap<1e-11
omega=np.exp(2j*np.pi/3)
H=np.array([np.roll([0,1,-omega**j],i) for i in ids for j in ids]).T/np.sqrt(2)
F=np.array([[1.,0,0]]+[[x,np.sqrt(2/3)*omega**j,0] for j in ids]+[[0,0,1.]]).T
verify(H,np.ones(9),t)
verify(F,[1.5]*4+[3.],1-3*q)
verify(F[:,[0,0,1,1,2,3,4,4,4]],[.4,1.1,.5,1,1.5,1.5,1.5,.9,.6],1-3*q)
