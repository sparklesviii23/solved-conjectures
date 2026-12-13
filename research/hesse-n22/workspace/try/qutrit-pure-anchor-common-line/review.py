"""Independent exact checks of control positivity and polynomial contractions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from field import *
from audit import sylvester,symm,inner
from random import Random
def geom(w):
    s=2*w/(1+w*w);c=(1-w*w)/(1+w*w)
    x=s*s;r=s*c;p=2*x/F(637415,10**6)-1
    H=[1,p]
    while len(H)<5:H.append(2*p*H[-1]-H[-2])
    return s,c,x,r,H
def direct(w,v,sign,X):
    s,c,x,r,H=geom(w);u,d,y,t,J=geom(v)
    Z=X.copy()
    B=0
    for i,si,co,xx,rr,K,e,yy,tt in [(1,s,c,x,r,H,1,y,t),(5,u,d,y,t,J,sign,x,r)]:
        a,b,m,n=X[i:i+4]
        Z.extend([xx*a,e*rr*a,e*co*m,si*m,e*co*n,si*n])
        q=X[0]
        for j,h in enumerate(K):
            for k,g in enumerate([q*q,q*a,q*b,a*a,a*b,b*b,m*m+n*n]):
                off=j*27+k*3
                B+=h*g*sum(z*l for z,l in zip(L.coeff[off:off+3],[yy-F(1,3),sign*tt,(1-yy)/2]))
    pos=135
    A=[X[0],X[1],X[2]]
    D=[X[0],X[5],X[6]]
    for a,c in [(sign,sign),(F(1,2),2),(1,2)]:
        for i,j,z in L.products(range(8)):
            f=[0]*8;f[i]=1;f[j]+=z
            U=[p+q*H[1]for p,q in zip(f[:4],f[4:])]
            V=[p+q*J[1]for p,q in zip(f[:4],f[4:])]
            B-=L.coeff[pos]*(a*sum(k*l for k,l in zip(U,A))*sum(k*l for k,l in zip(V,D))
                              +c*U[3]*V[3]*(X[3]*X[7]+X[4]*X[8]))
            pos+=1
    for n in range(3,7):
        for j in range(n//2+1):
            for i,k,z in L.products(range(3)):
                B-=L.coeff[pos]*sign**n*(A[i]+z*A[k])*(D[i]+z*D[k])
                pos+=1
    assert pos==435
    return F(B,10**10),Z
def review(name):
    data=json.loads(Path(name).read_text());sign=data['sign']
    Z={};R={};rng=Random(2359)
    for a,b,c,d,z in data['nodes']:
        k=F(a,b),F(c,d)
        Z[k]=z;R[k]=bind(sign,z)
        p=0
        for n in L.dims:
            sylvester([z[p+i*n:p+i*n+n] for i in range(n)])
            p+=n*n
        assert p==len(z)
    def walk(box,T):
        if T is not None:
            k,A,B=T;x,y=children(box,k)
            return walk(x,A)+walk(y,B)
        xv,yv,u,v=box
        pts=list(corner(box))
        rows,N=controls2(box,[R[t] for t in pts])
        assert N>0
        X=[rng.randrange(-5,6)for i in range(19)]
        total=0;cnt=0
        for k,r in enumerate(rows):
            i,j=divmod(k,18)
            total+=inner(X,r)*comb(17,i)*2**(17-i)*comb(17,j)*3**j*2**(17-j)
            M=symm(r)
            imag=(4,8,12,14,16);re=tuple(k for k in range(19)if k not in imag)
            assert all(M[a][b]==0 for a in imag for b in re)
            for subset in (re,imag):
                sylvester([[M[a][b] for b in subset] for a in subset])
            cnt+=1
        assert cnt==324
        w=(2*xv+yv)/3;h=(2*u+3*v)/5
        score,X31=direct(w,h,sign,X)
        zz=[4*a+6*b+2*c+3*d for a,b,c,d in zip(*(Z[k]for k in pts))]
        test=sum(a*b for a,b in zip(zz,[t for row in L.lifted(X31) for t in row]))/(15*L.D0**2*L.scale)
        goal=score-test-F(sum(q*q for q in X),L.margin)
        assert F(total,N*(3*5)**17)==2*(1+w*w)**8*(1+h*h)**8*goal
        return 1
    n=walk(domain,data['tree'])
    print("unrounded Sylvester",len(Z)*63,n*324,"interior rational checks",n,"sign",sign)
    print("PASS")
if __name__=="__main__":review(sys.argv[1])
