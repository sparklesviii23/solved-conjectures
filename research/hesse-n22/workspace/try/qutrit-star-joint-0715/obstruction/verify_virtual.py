"""Exact two-type finite edge measure and a five-contact consistency cut."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

def solve(A,b):
    rows=[[v for v in line]+[rhs] for line,rhs in zip(A,b)]
    for i in range(len(b)):
        k=next(k for k in range(i,len(b)) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        line=[v/rows[i][i] for v in rows[i]]
        rows[i]=line
        for j in range(len(b)):
            if j!=i:
                a=rows[j][i];rows[j]=[u-a*v for u,v in zip(rows[j],line)]
    return [row[-1] for row in rows]

def root_hi(z):
    q=10**16
    k=isqrt(z.numerator*q*q//z.denominator)
    return F(k+(k*k*z.denominator!=z.numerator*q*q),q)

def verify():
    from pairs import polynomials
    v=F(143,200);alpha=(1-v)/3;beta=(1-F(81649,100000))/2
    u=F(1801,10000);m=F(1617,5000)
    n=(4,5);w=(u,(1-4*u)/5);s=(m,(1-4*u*m)/(1-4*u))
    cap=(F(6667,10000),F(1922,10000))
    for wi,si in zip(w,s):
        assert (1-v)/(v*(2-3*wi))<=si<=min((1+2*v)/(1-v+3*v*wi),(3/(1-v)-2)*m)
    raw,hs,bx,by,U,V=polynomials(v)
    val=lambda f,x: sum(a*x**k for k,a in enumerate(f))
    cols=[];values=[]
    atoms=((0,0,0,16,16),(0,0,8,21,21),(0,0,11,23,23),
           (0,1,0,0,19),(0,1,6,0,2),(0,1,11,0,19),(1,1,15,24,24))
    for i,j,x0,Y0,Z0 in atoms:
        x,Y,Z=[F(k,24) for k in (x0,Y0,Z0)];y,z=(1-x)*Y,(1-x)*Z
        col=[F(0)]*7;sc=[F(0)]*6;col[i+j]=F(1)
        assert 9*w[i]*w[j]*x<=(1-3*w[i])*(1-3*w[j])
        for a,b,yy,zz in ((i,j,y,z),(j,i,z,y)):
            K=s[a]-alpha*(2*s[a]+s[b]);A,B=s[a]*yy,s[b]*zz
            assert min(K*(1-x)*2+B-A,(K+s[b]-s[a])*(1-x)+A-B,K*K*(1-x)+K*(B-A)-A*B)>0
            assert (alpha-F(1,2))*s[b]+B/2<=m*(alpha-F(1,2)+cap[a]/2)
            # Conditional mass per neighbor type and symmetrization on equal types.
            mass=(n[b]-int(a==b))*w[b]/(1+int(a==b))
            col[3+a]+=mass*x;col[5+a]+=mass*yy
            disc=root_hi((1-x)*(A+B)**2+x*(A-B)**2)
            cost=(A+B-disc)/2
            sc[0]+=3*n[a]*w[a]*s[a]*mass*(w[b]*val(U,x)+w[a]*val(V,x)+(w[b]*val(by,x)-w[a]*val(bx,x))*yy)
            sc[1+a]+=3*mass*(alpha*s[b]*(1-x)-cost)/2
            switch=(alpha-beta)*(1-x)*(s[a]-s[b])-(1-2*beta)*A+((1-beta)*x-beta)*B
            sc[3+a]+=3*mass*((alpha-beta)*(1-x)*s[b]+(beta-(1-beta)*x)*B+max(0,switch))
            sc[5]-=3*n[a]*w[a]*mass*cost/2
        cols.append(col);values.append(sc)
    target=[F(1)]*3+[F(1,3)-p for p in w]+[F(1,3)]*2
    mass=solve(list(zip(*cols)),target)
    assert min(mass)>0 and all(sum(a*b for a,b in zip(row,mass))==v for row,v in zip(zip(*cols),target))
    base=[raw-v+3*v*hs*sum(nn*ww**3*ss for nn,ww,ss in zip(n,w,s)),
          *[alpha*t+m*(alpha-F(1,2)+cap[i]/2) for i,t in enumerate(s)],
          alpha*s[0],alpha*s[1],2*alpha-v*m/3]
    b=[a+sum(t*row[i] for t,row in zip(mass,values)) for i,a in enumerate(base)]
    mix=(192*b[0]+6*max(b[1:3])+max(b[3:5])+b[5])/200
    assert mix<-F(254,100000)
    # BB pairs attain the complementary diagonal 1; AB edges have A cost zero.
    assert all(A==0 for i,j,_,A,_ in atoms if (i,j)==(0,1))
    bb=[F(xx,24) for i,j,xx,_,_ in atoms if i==j==1]
    assert bb==[F(5,8)]
    # X_BB = (1-x)I + x J for five labels, whose Gram tail is 3/8.
    assert (1-bb[0])/4==F(3,32)>0
    total_cap=5*(1-2*alpha-alpha*s[1]/m)
    assert total_cap==F(937969,45211320)<F(3,32)
    assert 1-bb[0]-4*total_cap==F(13202369,45211320)>0
    assert 4*total_cap<F(1,4)  # violates the affine five-ray cut even with optimal directed entries
    K=s[0]-alpha*(2*s[0]+s[1])
    # Forced common zero determinants, and the 0-overlap AB atom with Z=19/24.
    det=K**3+K*K*(s[1]-s[0])+K*s[0]*s[1]*(F(5,24)-1)
    assert K>0 and det<0
    print('Virtual m',m,'type weights',w,'traces',s,'atom masses',*[str(a) for a in mass])
    print('Fixed mixture on pair-marginal relaxation <= -127/50000. Five-ray physicality requires sum_B p_iB >= 3/32. Common-determinant binary cut also excludes this measure.')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    # Load arithmetic from the standalone release, including when launched with -IS.
    from zipfile import ZipFile
    from io import BytesIO
    from tempfile import TemporaryDirectory
    release=Path(__file__).resolve().parents[1]/'verify_star_joint_0715.pyz'
    with ZipFile(release) as z:
        nested=[n for n in z.namelist() if n.endswith('.pyz')]
        assert len(nested)==1
        prior=ZipFile(BytesIO(z.read(nested[0])))
        mid=ZipFile(BytesIO(prior.read('prior.pyz')))
        base=mid.read('baseline.pyz')
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'arithmetic.pyz';p.write_bytes(base);sys.path.insert(0,str(p));verify()
