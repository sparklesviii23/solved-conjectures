# Supplementary local checks for dec14-caterpillar-duophase.md and duoinverse.md.
# Series class adapted from dec14-caterpillar-jensen.py.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 29
inv = lambda x: pow(x, -1, p)
class T(tuple):
    def __new__(cls, x=0):
        if isinstance(x, int):
            x = (x,)
        x = tuple(v%p for v in x)
        return tuple.__new__(cls, (x + (0,)*sz)[:sz])
    def __add__(x,y):
        if isinstance(y,int):
            return T((x[0]+y,)+x[1:])
        return T(a+b for a,b in zip(x,y))
    __radd__ = __add__
    def __neg__(x):
        return T(-a for a in x)
    def __sub__(x,y):
        return x+(-y)
    def __rsub__(x,y):
        return y+(-x)
    def __mul__(x,y):
        if isinstance(y,int):
            return T(a*y for a in x)
        z = [0]*sz
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y[:sz-i]):
                    z[i+j] += a*b
        return T(z)
    __rmul__ = __mul__
    def __pow__(x,n):
        if n<0:
            return x.recip()**(-n)
        y = T(1)
        while n:
            if n&1:
                y *= x
            n >>= 1
            if n:
                x *= x
        return y
    @lru_cache(None)
    def recip(x):
        a = inv(x[0])
        y = [a]
        for i in range(1,sz):
            y.append(-a*sum(x[j]*y[i-j] for j in range(1,i+1))%p)
        return T(y)
    def __truediv__(x,y):
        return x*(inv(y) if isinstance(y,int) else y.recip())
    def log(x):
        assert x[0] == 1
        v = x-1
        return v-v*v/2+v**3/3

eps = T((0,1))
from fractions import Fraction as F
from math import factorial



def cv(x):
    return x.numerator*inv(x.denominator)%p
def drop(x,n):
    assert not any(x[:n])
    return T(x[n:])

def K(z):
    s=sum(z)
    return [s-x for x in z]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def pair(x,y):
    return sum(x)*sum(y)/3-dot(x,y)

def check0():
    q=eps**2
    x=[q**i for i in range(4)]
    B=[sum(x)-y for y in x]
    @lru_cache(None)
    def rt(s,d):
        # Returns h=ord lambda, w=lambda/eps^h, V=eps^h v,
        # j=ord(z^2), z^2/eps^j.
        g=[a*b**s for a,b in zip(x,B)]
        h=6 if d else s+1
        def vec(w):
            return [eps**(h-m)/(drop(y,m)+w*eps**(h-m))
                    for i,y in enumerate(g) for m in [min(h,2*(i if i else s))]]
        k=int(h==1)
        def sec(w):
            return drop(sum(1-w*v for v in vec(w))-1,k)
        w=T(cv(-F(3,2))) if d else T(1)
        dw=(sec(w+eps)-sec(w))[1]
        assert sec(w)[0]==0
        for i in range(1,sz-k):
            w-=eps**i*(sec(w)[i]*inv(dw))
        V=vec(w)
        z=w/drop(dot(V,[1-w*v for v in V]),k)
        assert z[0]==cv(-F(3,8) if d else 2 if s else F(1,2))
        return h,w,V,2*h-k,z
    @lru_cache(None)
    def weights(e):
        return [a*b**e for a,b in zip(x,B)]
    def direct(s,t,W,da,db,end=False):
        d=[da,db]
        l0,w0,*_=rt(0,da)
        l1,w1,*_=rt(1,db)
        h,w,V,j,z=rt(t,d[t])
        hs,ws,Vs,js,zs=rt(s,d[s])
        v=V
        for e in reversed(W):
            v=K([f*g for f,g in zip(v,weights(e))])
        a=pair([T(1)]*4 if end else Vs,v)
        i,c=next((i,c) for i,c in enumerate(a) if c)
        # Squared leading term, in units of q.
        m,n=len(W)-sum(W),sum(W)
        power=2*i+j-2*h+(0 if end else js-2*hs)-2*(l0*m+l1*n)
        lc=c*c*z[0]*(1 if end else zs[0])*pow(w0[0],-2*m,p)*pow(w1[0],-2*n,p)
        return F(power,4),lc%p
    count=[0]*5
    for end in (False,True):
        for s,t in product(range(2),repeat=2):
            if end and s:continue
            for m in range(6):
                for W in product(range(4 if m>=3 else 8),repeat=m):
                    if m and (W[-1]==t or W[0]==s):continue
                    if not m and not end and s==t:continue
                    dd,lead=direct(s,t,W,1,1,end)
                    count[int(end)]+=1
                    if end:
                        if m>=2:assert dd<0
                        elif m==0:assert dd==0
                        elif W[0]-t==1:assert dd==3-t
                        else:assert dd==1
                    elif m>2:assert dd<0
                    else:
                        assert dd==0
                        mag=1
                        if m==2:
                            a,b=W[0]-s,W[1]-t
                            if a==b==-1:mag=F(2,3)
                            elif min(a,b)==-1:mag=1+F(max(a,b),6)
                        assert lead==cv(mag**2)
                        (pp,coef),(dp,_),(pd,_)=[direct(s,t,W,*u)
                                                   for u in ((0,0),(1,0),(0,1))]
                        psi=15*pp+dp+pd
                        if m==0:
                            assert (pp,dp,pd)==(-F(1,4),2,F(7,4))
                            assert coef==cv(F(1,4))
                        elif m==1:
                            assert psi<0
                            assert pp==(-F(abs(W[0]-s),2) if s==t else F(1,4)-F(W[0],2))
                            assert psi==16*pp+(0 if s==t else F(5,2))
                        else:
                            ds,dt=F(1-s,2),F(1-t,2)
                            m0=min(a+dt,b+ds,1+ds+dt)
                            assert pp==F(-2+s+t,4)+m0-F(a+b,2)
                            if s==t and a==b and abs(a)==1:
                                assert pp==psi==0
                                assert coef==(9 if s==1 and a==1 else 1)
                                if s==0:assert dp==4
                            else:
                                assert psi<0 and pp<0
                        count[2+m]+=1
    print("branch motifs",count)
check0()

sz=9
eps=T((0,1))
@lru_cache(None)
def root(a):
    return next(i for i in range(p) if (i*i-a)%p==0)

def sqr(z,first):
    first%=p
    assert first*first%p==z[0] and first
    y=T(first)
    for i in range(1,sz):
        y+=(z-y*y)[i]*inv(2*first)*eps**i
    return y

def check1():
    imag=root(-1)
    a=[0,root(5)*inv(2)%p,-root(5)*inv(2)%p]
    C=[cv(F(9,80)),cv(F(1,10)),cv(F(1,10))]
    slopes=[1,cv(F(2,3))]
    curve=[-1,cv(F(188,9))]
    x=[T([cv((F(c)-F(3,2))**i/factorial(i)) for i in range(sz)]) for c in range(4)]
    one=[T(1)]*4
    B=[(sum(x)-y)/3 for y in x]
    G=[x,[a*b for a,b in zip(x,B)]]
    # 0,1,2 negative, index 3 positive
    lam={}
    vec={}
    for s,i in product(range(2),range(4)):
        k=int(i<3)
        def eigval(w):return -1-eps*w if k else w
        def vl(w):return [drop(g+eigval(w),k).recip() for g in G[s]]
        def sec(w):return sum(vl(w))-3*eps**k/eigval(w)
        w=T(slopes[s]*a[i] if k else 3)
        assert sec(w)[0]==0
        dw=(sec(w+eps)-sec(w))[1]
        for u in range(1,sz-k):w-=eps**u*(sec(w)[u]*inv(dw))
        lam[s,i]=eigval(w)
        v=vl(w)
        z=sqr(lam[s,i]/dot(v,[y*t for y,t in zip(v,G[s])]),
              imag*slopes[s]*root(C[i]) if k else root(12))
        vec[s,i]=[z*t for t in v]
    L=[dot(G[1],vec[0,i]) for i in range(4)]
    H={(i,j):pair(vec[0,i],vec[1,j]) for i,j in product(range(4),repeat=2)}
    def h(i,j):return root(C[i])*root(C[j])*inv(a[i]-a[j])%p
    for i,j in product(range(4),repeat=2):
        assert H[i,j][0]==int(i==j)
        if i==j:assert H[i,j][1]==0
        elif max(i,j)<3:
            assert H[i,j][1]==h(i,j)
            for s in range(2):
                r=(lam[s,i]/lam[s,j]).log()
                assert r[1]==(a[i]-a[j])*slopes[s]%p
                assert r[2]==(C[i]-C[j])*curve[s]%p
        elif i==3:
            assert H[i,j][1]==imag*root(C[j])*inv(root(12))%p
            assert H[i,j][1]==-H[j,i][1]%p
            assert (L[j]/L[3])[1]==-H[i,j][1]*inv(3)%p
    rng=Random(9)
    count=[0,0,0,0]
    for r in (3,5,7):
      for trial in range(12):
        d=[rng.randint(55,120) for _ in range(r)]
        A=[rng.randint(1,3) for _ in range(r)]
        sym=(trial%2==0)
        if sym:
            for j in range(r//2):A[-j-1]=A[j]
        n=sum(A)
        cuts={sum(A[:j]):j for j in range(1,r)}
        signs={u:(-1)**(j+1) for u,j in cuts.items()}
        s=lambda u:signs.get(u,0)
        xval=lambda u:s(u)+s(n-u)
        # Alternate true lengths, preserving ordered slope sums on
        # asymmetric turns and unordered slope pairs at symmetric cuts
        X=[sum((3-j%2)*(d[j]-d[-1-j]) for j in range(t)) for t in range(1,r)]
        if sym:
            d=[6*f for f in d]
            delta=[0]+[(-6*X[j] if j%2==0 else 0) for j in range(r-1)]+[0]
            # keep delta symmetric
            for j in range(1,r//2+1):delta[-1-j]=delta[j]
        else:
            delta=[0]*(r+1)
            for u,j in cuts.items():
                if u<n-u and s(u)+s(n-u)==0:
                    delta[j]=delta[cuts[n-u]]=6
        d2=[d[j]+(delta[j+1]-delta[j])//(3-j%2) for j in range(r)]
        assert all(sum(d[k::2])==sum(d2[k::2]) for k in (0,1))
        def coord(D,u,L):
            return sum(D[j]*L[j%2] for j in range(cuts[u]))%p if u in cuts else 0
        powers={(ii,ss,dd):lam[ss,ii]**dd for ii,ss,dd in product(range(4),range(2),set(d+d2))}
        def mode_weight(D,word):
            result=L[word[0]]*L[word[-1]]
            for k,i in enumerate(word):
                result*=powers[i,k%2,D[k]]
                if k:result*=H[(word[k-1],i) if k%2 else (i,word[k-1])]
            return result
        # Leading one-interval product check
        fw=lambda u:cv(-F(1,3)) if not u else s(u)*pow(-3,coordint(d,u),p)%p
        def coordint(D,u):return sum(D[:cuts[u]]) if u in cuts else 0
        bw=lambda u:cv(-F(1,3)) if not u else -s(n-u)*pow(-3,sum(d)-coordint(d,n-u),p)%p
        ref=mode_weight(d,[3]*r)
        for i in range(3):
            y=defaultdict(T)
            for j,k in product(range(r),range(1,r+1)):
                if j>=k or (j==0 and k==r):continue
                word=[3]*j+[i]*(k-j)+[3]*(r-k)
                y[n-sum(A[j:k])]+=mode_weight(d,word)/ref
            for u,f in y.items():
                e=sum(fw(j)*bw(u-j) for j in range(u+1))
                assert f[2]*pow(-3,sum(d),p)%p==-C[i]*inv(12)*e%p
                count[0]+=1
        for i,j in permutations(range(3),2):
            sig={}
            for D in (d,d2):
                y=defaultdict(T)
                # More than three switches do not contribute below order six.
                for w in product((i,j),repeat=r):
                    if len(set(w))==1 or sum(u!=v for u,v in zip(w,w[1:]))>3:continue
                    y[sum(t for t,k in zip(A,w) if k==i)]+=mode_weight(D,w)
                base=(L[i]*L[j]*lam[0,j]**sum(D[::2])*lam[1,j]**sum(D[1::2]))*h(i,j)
                sig[id(D)]={u:drop(f,3)/drop(base,2) for u,f in y.items()}
            def diff(u,D,Q):return (coord(d,u,Q)-coord(D,u,Q))%p
            def U(v):return sum(s(a)*s(a+v)*(diff(a+v,d2,slopes)-diff(a,d2,slopes)) for a in cuts)%p
            for u,f in sig[id(d)].items():
                assert f[0]==(s(u)-s(n-u))%p
                vap=f-sig[id(d2)][u]
                assert vap[1]==0
                def mY(u):return s(u)*diff(u,d2,curve)
                def mX(u):
                    return s(u)*sum((coord(D,u,slopes)**2-coord(D2,u,slopes)**2) for D,D2 in [(d,d2)])
                # second derivative in reversed coordinate uses the reverse total;
                # difference of squares corrects by 2 * total * variation.
                total=sum(f*slopes[j%2] for j,f in enumerate(d))
                X2=mX(u)-mX(n-u)+2*total*s(n-u)*diff(n-u,d2,slopes)
                YY=mY(u)+mY(n-u)
                cand=(a[i]-a[j])**2*inv(2)*X2+(C[i]-C[j])*YY-C[j]*U(u)+C[i]*U(n-u)
                assert vap[2]==cand%p,(vap[2],cand%p,sym,d,d2,A,u,i,j)
                count[1]+=1
        # Three distinct negative modes. At order four test (4),
        # at order five test (7) before contraction; when symmetric
        # test the cross-term formula at order six too.
        sig=[]
        for D in (d,d2):
            y=defaultdict(T)
            for w in product(range(3),repeat=r):
                if len(set(w))<3:continue
                if sum(u!=v for u,v in zip(w,w[1:]))>(4 if sym else 3):continue
                y[tuple(sum(t for t,k in zip(A,w) if k==i) for i in range(3))]+=mode_weight(D,w)
            sig.append(y)
        scale=(-1)**sum(d)*inv(9)*C[0]*C[1]*C[2]
        for m,f in sig[0].items():
            l0=l1=l2=0
            for i,j,k in permutations(range(3)):
                u,w=m[i],m[k]
                if not s(u)*s(n-w):continue
                uu=s(u)*s(n-w)*inv(a[i]-a[j])*inv(a[j]-a[k])
                l0+=uu
                X=lambda D:coord(D,u,slopes)
                def Y(D):return sum(D[z]*slopes[z%2] for z in range(cuts[n-w],r))
                l1+=uu*((a[i]-a[j])*(X(d)-X(d2))+(a[k]-a[j])*(Y(d)-Y(d2)))
                l2-=s(u)*s(n-w)*(X(d)*Y(d)-X(d2)*Y(d2))
            assert f[4]==-scale*l0%p
            assert (f-sig[1][m])[5]==-scale*l1%p
            count[2]+=1
            if sym:
                assert (f-sig[1][m])[6]==-scale*l2%p
                count[3]+=1
    print("inverse jets",count)

check1()
