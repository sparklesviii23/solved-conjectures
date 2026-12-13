"""Independent exact reconstruction by tensor inner products, symmetry and kernel checks."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from ring import *
def vector_sum(*xs):
    return [sum(col)for col in zip(*xs,strict=True)]
def scaled(x,y):return [z*y for z in x]
def dot(x,y):return sum(u.conj()*v for u,v in zip(x,y,strict=True))
def tensor(x,y):return [u*v for u in x for v in y]
def adjoint(x,y):return tensor(x,[z.conj()for z in y])
def profiles(U):
    yield from U
    for i in range(len(U)):
        for j in range(i):
            for m in (-1,1):
                yield vector_sum(U[i],scaled(U[j],m))
def compare(A,B):
    return [dot(f,g).real()for f,g in zip(profiles(A),profiles(B),strict=True)]
def cheb(z):
    T=[P(1),z]
    for _ in range(3):T.append(2*z*T[-1]-T[-2])
    return T
def reconstruct():
    t=X[0]
    W=[[P(1),P(0)],[r,e]]
    E=[[P(0),P(1)],[-e,r.conj()]]
    for w,d in zip(W,E):
        assert dot(w,w).a==dot(d,d).a==P(1).a and not dot(w,d).a
    radial=[cheb(z*F(2000000,637415)-1)for z in (x,y)]
    free=[[]for i in range(2)]
    triple=[];scalar=[]
    for i in [0,1]:
        k=1-i
        D=X[4*i+1:4*i+5]
        a,b=D[:2];c=D[2]+I*D[3]
        w,d=W[i],E[i];z=W[k]
        m=dot(w,z)
        h=dot(d,z)
        l=[x,y][k];q=[sa*ca,sb*cb][k]
        H=[t*t,t*a,t*b,a*a,a*b,b*b,(c*c.conj()).real()]
        J=[l-F(1,3),q*m.real(),(1-l)*((m*m.conj()).real()-F(1,2))]
        L=[q*(c*h).real(),(1-l)*(c*h*m.conj()).real()]
        free[i]=[u*v for u in radial[i]for v in ([a*b for a in H for b in J]+[a*b for a in L for b in [t,D[0],D[1]]])]
        prices=[t,a,b]
        scalar.append([[t],[a],[b]])
        C=scaled(d,c.conj())
        M=adjoint(w,w)
        M[0]-=F(1,2);M[3]-=F(1,2)
        def pair(A,B):
            U=[scaled(A,p)for p in prices]+[B]
            return U+[scaled(u,radial[i][1])for u in U]
        triple.append([pair(w,C),pair(M,vector_sum(adjoint(C,w),adjoint(w,C))),
                       pair(tensor(w,w),vector_sum(tensor(C,w),tensor(w,C)))])
    K=[q for i in range(3)for q in compare(triple[0][i],triple[1][i])]
    L=compare(*scalar)
    m=dot(W[0],W[1])
    n=dot(E[0],E[1])
    d=dot(W[0],E[1])*dot(E[0],W[1])
    for degree in range(3,7):
        for j in range(degree//2+1):
            k=degree-j
            A=sum(comb(k,b)*comb(j,b)*(m**(k-b))*(n**(j-b))*(d**b)for b in range(j+1))
            K.extend([q*A.real()for q in L])
    assert len(K)==300 and len(free[0])==len(free[1])==135
    assert min(O.coeff[135:])>=0
    return (sum(v*u for v,u in zip(vector_sum(*free),O.coeff[:135],strict=True))
           -sum(v*u for v,u in zip(K,O.coeff[135:],strict=True)))*F(1,10**10)
def symmetry(S):
    # Swap the contacts and take conjugates. The new complement phases negate each c.
    rep=[0,5,6,7,8,1,2,3,4]
    T={}
    for (i,p,q),c in S.a.items():
        assert i==0 and len(p)==2
        k=tuple(sorted(rep[j]for j in p))
        s=q[2:4]+q[:2]+q[4:]
        T[0,k,s]=c*(-1)**sum(j in [3,7]for j in p)
    assert T==S.a
def bound():
    V=F(79313,100000)
    assert V==F(O.V0,O.D0)
    t=3+6*V
    assert t>6 and t*(t-6)**2>24
    a=(1-V)/3
    x=F(637415,10**6)
    assert a==F(O.a0,O.D0)
    assert 0<1-a*(3-4*a)-x
    assert (1-a*(3-4*a)-x)**2<8*a*a*(1-a)*(1-2*a)
    assert x<F(16,25)
if __name__=="__main__":
    bound()
    q=score()
    assert q.a==reconstruct().a
    symmetry(q)
    print("cap < 637415/1000000, 135 free and 300 Gram terms")
    print("verified score coefficients",len(q.a),"and exact exchange symmetry")
    print("PASS")
