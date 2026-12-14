"""Numerical cross-check of the algebra in the proof. NumPy and SciPy."""
from scout import *
import full3
from pathlib import Path
src=(Path(__file__).parent/'full3.py').read_text()
src=src[src.index('def budget'):src.index('if __name__')]
src=src.replace('return net','return locals()').replace('ca=min(1/3,1/12+r)','op=r*np.sqrt(27/40);ca=min(1/3,1/12+op)').replace('/12+r*(T*T','/12+op*(T*T').replace('E2/3)*r','E2/3)*op').replace('1/12-r','1/12-op').replace('u0/12-r*','u0/12-op*')
exec(src)
def hs(A):return np.sqrt((abs(A)**2).sum())
def tr(A):return np.trace(A,axis1=-2,axis2=-1).real
def tf(A):return A-I*tr(A)[...,None,None]/3
def adj(A):
    a=tr(A)
    return A@A-A*a[...,None,None]+.5*(a*a-tr(A@A))[...,None,None]*I
def basis():
    yield np.diag([1,-1,0])/np.sqrt(2)
    yield np.diag([1,1,-2])/np.sqrt(6)
    for i,j in [(0,1),(0,2),(1,2)]:
        for x in [1.,1j]:
            M=np.zeros((3,3),complex);M[i,j]=x/np.sqrt(2);M[j,i]=np.conj(x)/np.sqrt(2);yield M
T=np.stack(list(basis()))
def real(A):return np.einsum('iab,...ba->...i',T,A).real
def lap(A):return real(T@A+A@T)
def tt(A,B):return np.sum(A*B)
Mats=np.array([lap(t) for t in T])
err={};limits={}
def check(k,a,b):
    e=abs(np.array(a)-np.array(b)).max()
    err[k]=max(err.get(k,0.),e)
    assert e<1.e-8,(k,e,a,b)
def ge(k,a,b):
    s=np.min(a-b);limits[k]=min(limits.get(k,1000.),s)
    assert s>=-2.e-8,(k,s,a,b)
def run(U,prob,d,pure):
    Y=mat(3,3);X=tf(Y+Y.conj().T)
    if pure:
        L=U[rng.integers(len(prob))]
        X=pure*tf(np.outer(L,L.conj()))
    X*=d/hs(X);Y=I+X
    P=U[:,:,None]*U[:,None,:].conj()
    pair=prob[:,None]*prob[None,:]
    check('resolve',prob@P.reshape(len(P),9),I.flatten()/3)
    y=real(P)
    C=(y.T*prob)@y;D=C-np.eye(8)/12
    r=hs(D)
    check('orthogonal',np.einsum('abc,bc->a',Mats,D),0)
    check('Gram L',np.einsum('abc,dbc->ad',Mats,Mats),np.eye(8)*10/3)
    p=3*np.sqrt(6)*np.linalg.det(X).real/d**3
    ell=budget(d,r,p)
    a=ell['op'];ge('operator',a,abs(np.linalg.eigvalsh(D)).max())
    ad=adj(Y);Z=ad@ad
    check('tau',ell['tau'],tr(Z));check('u',1+d*d*ell['u'],np.linalg.det(Y).real)
    R=ell['R'];B=ell['B'];c=ell['c']
    V=-tf(Z)/d;W=((B*(R-2)-c/3)*X-B*tf(X@X))/(2*d)
    check('norms',[ell[k] for k in ['A','W','M','T','J']],list(map(hs,[V,W,V-W,V-3*W,3*V-7*W])))
    G=-(V-W)-tr(P@(V-W))[:,None,None]*I+P@V+V@P
    b=np.einsum('iab,jba->ij',G,P).real
    check('pair symmetry',b,b.T)
    z=real(G);V0=real(V);T0=real(W-V/3);J=lap(V)
    check('pair cross',prob@np.sum((z@D)*z,1),T0@D@T0+V0@D@V0/18+tr(D@J@D@J))
    check('cross two',tr(D@J@J),2/3*V0@D@V0)
    ge('pair energy',ell['E2'],prob@tr(G@G));ge('g2',ell['g2'],tt(pair,b*b))
    q1=I-P;A=q1@np.einsum('ij,j,jab->iab',b,prob,P)@q1
    ge('m',ell['m'],prob@tr(A)**2);ge('sub',prob@(tr(A@A)-tr(A)**2/2),ell['sub'])
    ind=triples(len(P));S=P[ind].sum(1)
    det=np.linalg.det(S).real;law=27*det*np.prod(prob[ind],1)
    F=tr(Z@adj(S));L=tr(S@Y);h=L-3;e=.5*(R*L-tr(S@Y@Y))-B
    zeta=3-tr(S@S)/2 # tr(S^2)=3+2 sum overlaps
    s0=.75-zeta
    Zsum=tr(V@adj(S))+2*tr(W@S)
    i,j,k=ind.T
    check('pair sum',Zsum,b[i,j]+b[j,k]+b[i,k])
    ov=abs(U@U.conj().T)**2
    check('variance identity',law@(Zsum**2),4.5*tt(pair,(1-ov)*b*b)+27*prob@(tr(A)**2-tr(A@A)))
    ge('pair variance',ell['sig'],law@(Zsum**2))
    ge('e2',ell['var']*d*d,law@(e*e));ge('overlap',ell['svar']*r*r,law@(s0*s0))
    f=(e+B)**2-F-c
    check('energy decomposition',f-c*h/3,tr(Z)/3*s0+d*Zsum+e**2)
    gap=12*R*np.linalg.det(Y).real**2*det-3/L*(f+c)**2
    check('division',law@gap,12*R*np.linalg.det(Y).real**2*(law@det)-c*c-2*c*(law@f)-law@(3/L*(f-c*h/3)**2))
    ge('slack',law@gap,ell['net']*d*d)
    # upper envelope evaluated over a second arbitrary probe frame
    R1,w=haar(9)
    m=np.sqrt(al)*I+(np.sqrt(v+al)-np.sqrt(al))*(R1[:,:,None]*R1[:,None,:].conj())
    ge('noise',R,3*w@np.linalg.eigvalsh(m@Y@m)[:,-1])
if __name__=='__main__':
    count=0
    for _ in range(50):
        for name,U,p in [*frames(),*[(str(n),*haar(n)) for n in range(4,10)]]:
            run(U,p,rng.uniform(.001,.2),rng.choice([-1,0,0,0,1]));count+=1
    print('frames',count)
    for k,e in err.items():print('identity',k,'max error %.6g'%e)
    for k,e in limits.items():print('inequality',k,'min slack %.6g'%e)
