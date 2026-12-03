"""Rigorous bounds for the finite volume-polar protocol, using integer pencils."""
from itertools import combinations, permutations
from math import isqrt, ceil
from operator import mul as multiply
import gzip,json,sys,zipfile
from replay_h2 import matrix,add,sub,mul,conj,times,total,norm,pd,payload,F

def adj(A):return [list(map(conj,r)) for r in zip(*A)]
def mm(A,B):return [[total(mul(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def eye_diff(A,k):return matrix(len(A),lambda i,j:sub(A[i][j],(k*(i==j),0)))
def det(A):
    z=(0,0)
    for p in permutations(range(len(A))):
        h=(1,0)
        for i,j in enumerate(p):h=mul(h,A[i][j])
        parity=sum(a>b for a,b in combinations(p,2))%2
        z=sub(z,h) if parity else add(z,h)
    return z
def dot(x,y):return sum(map(multiply,x,y))
def pack(A,weight=1):
    return [A[i][i][0] for i in range(len(A))]+[weight*x for i,j in combinations(range(len(A)),2) for x in A[i][j]]
def unpack(v,d):
    A=matrix(d,lambda i,j:(v[i] if i==j else 0,0))
    for k,(i,j) in enumerate(combinations(range(d),2)):
        A[i][j]=tuple(v[d+2*k:d+2*k+2]);A[j][i]=conj(A[i][j])
    return A
def project(r):return matrix(len(r),lambda i,j:mul(r[i],conj(r[j])))
def geometry(data):
    L=data['scale'];real,imag=data['frame']
    f=[list(zip(a,b)) for a,b in zip(real,imag)];n=len(f);d=len(f[0]);E=[project(r) for r in f]
    delta=F(norm(eye_diff(matrix(d,lambda i,j:total(A[i][j] for A in E)),L*L)),L*L)
    assert delta<F(1,10000)
    ef=2*d*delta
    # Named algebraic frames use direct component enclosures.
    key=data['name']
    if key in ('double','wh','sicsic','tet','flaghesse','hesse') or key.startswith(('fourier','axial')):
        from verify_directional import Interval as I
        zero=I(0);one=I(1);z=[(one,zero),(-one/2,I(3).sqrt()/2),(-one/2,-I(3).sqrt()/2)]
        if key.startswith('axial'):
            _,dd,cc=key.split('-');assert d==int(dd);c=F(int(cc),10000 if len(cc)==4 else 1000)
            rr=[[(I(c).sqrt(),zero),(zero,zero)]]+[[(I((1-c)/3).sqrt(),zero),tuple(a/I(3).sqrt() for a in zz)] for zz in z]
            rr=[r+[(zero,zero)]*(d-2) for r in rr]+[[(I(int(i==j)),zero) for j in range(d)] for i in range(2,d)]
        elif key.startswith('fourier'):
            _,dd,cc=key.split('-');assert int(dd)==d
            c=F(int(cc),1000);ep=F(1,10**30);m={3:7,4:13}[d]
            def kernel(x):
                terms=[1,x]
                for _ in range(2,(m+1)//2):terms.append(2*x*terms[-1]-terms[-2])
                return 1+2*sum(terms[1:])
            l,h=(F('.62'),F('.63')) if m==7 else (F('.88'),F('.89'))
            assert kernel(l)<0<kernel(h)
            for _ in range(100):
                mid=(l+h)/2
                if kernel(mid)<0:l=mid
                else:h=mid
            xx=I(l,h);yy=(1-xx*xx).sqrt();powers=[(one,zero)]
            for j in range(1,m):
                a,b=powers[-1];powers.append((a*xx-b*yy,a*yy+b*xx))
            rr=[[(I(c).sqrt() if i==0 else zero,zero) for i in range(d)]]
            rr += [[((1-I(ep)).sqrt() if a==i else zero,zero) for a in range(d)] for i in range(2,d)]
            amps=[(I(t)/m).sqrt() for t in [1-c,1]+[ep]*(d-2)]
            rr += [[tuple(a*amps[i] for a in powers[(j*k)%m]) for i,k in enumerate([0,1,3,9][:d])] for j in range(m)]
        elif key in ('wh','flaghesse','hesse'):
            rr=[]
            for j in range(3):
                base=[tuple(a*h/I(123 if key=='wh' else 6).sqrt() for a in z[(j*i)%3]) for i,h in enumerate((0,4,5) if key=='wh' else (0,1,-1))]
                for k in range(3):rr.append([base[(i-k)%3] for i in range(3)])
            if key=='flaghesse':rr=[row+[(zero,zero)] for row in rr]+[[(zero,zero)]*3+[(one,zero)]]
        else:
            tt=[[(one/I(2).sqrt(),zero),(zero,zero)]]+[[(one/I(6).sqrt(),zero),tuple(a/I(3).sqrt() for a in zz)] for zz in z]
            rr=[r+[(zero,zero)]*(d-2) for r in tt]
            rr += ([[(zero,zero)]*2+r for r in tt] if key=='sicsic' else [[(I(int(j==i)),zero) for j in range(d)] for i in range(2,d)])
        for r,s in zip(rr,f):
            for a,b in zip(r,s):
                for x,y in zip(a,b):assert y-2<=(x*L).lo<=(x*L).hi<=y+2
        ef=F(4*n*d,L)
    elif key.startswith(('random','adv','op','minframe','walk-')):
        # Connected overlap graph and unequal traces survive exact whitening.
        tr=[sum(A[i][i][0] for i in range(d)) for A in E]
        assert F(max(tr)-min(tr),L*L)>8*ef
        seen={0}
        for _ in f:
            seen|={j for i in seen for j in range(n) if max(map(abs,total(mul(conj(x),y) for x,y in zip(f[i],f[j]))))>4*ef*L*L}
        assert len(seen)==n
    assert ef<F(1,10000)
    return L,n,d,f,E,ef
