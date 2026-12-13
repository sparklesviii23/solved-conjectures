"""Independent exact check. Standard library only, no optimization code."""
from fractions import Fraction as Q
from functools import lru_cache
import sys, gzip, json

assert __debug__
alpha=Q(20687,300000)
xi=Q(637415,10**6)
assert (1-alpha*(3-4*alpha)-xi)**2 < 8*alpha**2*(1-alpha)*(1-2*alpha)
assert xi*Q('1.56') < 1
t=3+6*(1-3*alpha)
assert t>6 and t*(t-6)**2>24

# Base-64 digits encode powers of the six directed inner products, u and v.
# All products below have total degree < 64 in this representation.
edges=((0,1),(1,0),(1,2),(2,1),(2,0),(0,2))
d=[64**i for i in range(8)]
rad=Q(4,5)
assert xi<=rad**2<1
def digit(m,i):return (m>>(6*i))&63
def add(p,m,c):
    a=p.get(m,0)+c
    if a:p[m]=a
    else:p.pop(m,None)
class P(dict):
    def __add__(a,b):
        if not isinstance(b,P):b=P({0:b})
        r=P(a)
        for k,v in b.items():add(r,k,v)
        return r
    __radd__=__add__
    def __neg__(a):return P((k,-v) for k,v in a.items())
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if isinstance(b,dict) and not isinstance(b,P):return NotImplemented
        if not isinstance(b,P):return P((k,t*b) for k,t in a.items() if b*t)
        r=P()
        for k,v in a.items():
            for j,w in b.items():add(r,k+j,v*w)
        return r
    __rmul__=__mul__
    def norm(a):
        return sum(abs(c)*rad**sum(digit(m,i) for i in (2,3,4,5)) for m,c in a.items())
    def flip(a):return P((swap(m),v) for m,v in a.items())
flip=(1,0,2)
perm=[edges.index((flip[i],flip[j])) for i,j in edges]+[7,6]
@lru_cache(None)
def swap(m):return sum(digit(m,i)*d[j] for i,j in enumerate(perm))
one=P({0:1})
G={(i,j):(P({d[edges.index((i,j))]:1}) if i!=j else one) for i in range(3) for j in range(3)}
def cofactor(i,j):
    a,b=(i+1)%3,(i+2)%3
    c,e=(j+1)%3,(j+2)%3
    return G[a,c]*G[b,e]-G[a,e]*G[b,c]
r,x,y=[G[i,j]*G[j,i] for i,j in [(0,1),(0,2),(1,2)]]
abc=d[0]+d[2]+d[4]
tri=P({abc:1,d[1]+d[3]+d[5]:1})
det=one-r-x-y+tri
u,v=P({d[6]:1}),P({d[7]:1})
labels=(0,1,2)
identity=(-1,-1)
class M(dict):
    def __add__(a,b):
        z=M(a)
        for k,p in b.items():z[k]=z.get(k,P())+p
        return z
    def __neg__(a):return M((k,-p) for k,p in a.items())
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):return M((k,p*b) for k,p in a.items())
    __rmul__=__mul__
    def trace(a):return sum((p*(3 if (i,j)==identity else G[j,i]) for (i,j),p in a.items()),P())
    def pure(a):return sum((p if (i,j)==identity else p*G[2,i]*G[j,2] for (i,j),p in a.items()),P())
    def flip(a):return M(((identity if i<0 else (flip[i],flip[j])),p.flip()) for (i,j),p in a.items())
    def bound(a,omit=None):
        # det(G) I = V adj(G) V* holds by continuity at singular G too.
        c=a.get(identity,P());h=P()
        while True:
            q=P((m-abc,z) for m,z in c.items() if digit(m,0) and digit(m,2) and digit(m,4))
            if not q:break
            c=c-q*det
            h=h+q
        return c.norm()+sum((a.get((i,j),P())+h*cofactor(j,i)).norm()
                            for i,j in G if omit not in (i,j))
def outer(i,j):return M({(i,j):one})
I=outer(-1,-1)
X,Y,Z=[outer(i,i) for i in labels]
@lru_cache(None)
def atom(key,i,j):
    if key=='sca':return I
    if key=='vec':return outer(i,j)
    assert key=='nrm'
    a,b=(i+1)%3,(i+2)%3
    c,e=(j+1)%3,(j+2)%3
    return I*cofactor(i,j)-outer(c,a)*G[b,e]+outer(c,b)*G[a,e]+outer(e,a)*G[b,c]-outer(e,b)*G[a,c]

def check_pd(n,lower):
    assert len(lower)==n*(n+1)//2 and all(type(a)==int for a in lower)
    H=[[lower[max(i,j)*(max(i,j)+1)//2+min(i,j)] for j in range(n)] for i in range(n)]
    den=1
    for i in range(n):
        diag=H[i][i]
        assert diag>0
        for j in range(i+1,n):
            for k in range(i+1,n):
                H[j][k],rem=divmod(diag*H[j][k]-H[j][i]*H[i][k],den)
                assert not rem
        den=diag

def prep(desc):
    key,gi,items=desc
    assert key in ('sca','vec','nrm') and type(gi)==int and 0<=gi<=4
    m=[]
    for a,e in items:
        assert type(a)==int and (a==-1 if key=='sca' else a in labels)
        assert len(e) in (6,8) and all(type(t)==int and t>=0 for t in e) and sum(e[:6])<=8
        assert all(t<=1 for t in e[6:])
        m.append((a,sum(d[z]*t for z,t in enumerate(e)),sum(d[z^1 if z<6 else z]*t for z,t in enumerate(e))))
    cols=[]
    for h,(a,s,sc) in enumerate(m):
        for k,(b,t,tc) in enumerate(m[:h+1]):
            factors=[(atom(key,a,b),s+tc)]
            if h!=k:factors.append((atom(key,b,a),t+sc))
            cols.append([(ij,exp+shift,c) for U,shift in factors for ij,p in U.items() for exp,c in p.items()])
    assert m
    return key,len(m),[one,one-r,one-x,one-y,det][gi],cols

def geom(lo,hi):
    weights=[w*z for w in (u*u,u*(1-u),(1-u)*(1-u)) for z in (v*v,v*(1-v),(1-v)*(1-v))]
    weights.extend([(1-u)*(1-v)-u*v*r,1-u*x-v*y,u*(xi-x),u*v*(xi-x),u*(1-r)*(1-v*r)])
    if lo>3:weights.append(3-lo+u+v)
    if hi<2:weights.append(hi-u-v)
    if len(weights)<15: weights.append(P())
    a=Q(259,2000)
    def B(z):
        return [(1-z)*(1-z),2*(1-z)*(z-a),(z-a)*(z-a)]
    weights.extend([w*t*Q(1,(1-a)**4) for w in B(u) for t in B(v)])
    weights.append(one)
    return weights

def gram(lo,hi,descriptions,records):
    table=[prep(desc) for desc in descriptions]
    scale=10**6*1741**4
    weights=[]
    for p in geom(lo,hi):
        assert all(Q(c*scale).denominator==1 for c in p.values())
        weights.append(P((m,int(c*scale)) for m,c in p.items()))
    total={}
    for mode,i,j,idx,w,lower in records:
        assert mode in ('T','S','B','R') and i in labels and j in labels and i!=j
        key,n,g,cols=table[idx]
        assert mode!='R' or key=='sca'
        check_pd(n,lower)
        A=M()
        for a,col in zip(lower,cols):
            for ij,m,c in col:add(A.setdefault(ij,P()),m,c*a)
        q=(mode,i,j)
        total[q]=total.get(q,M())+A*(g*weights[w])
    for (mode,i,j),A in total.items():yield mode,i,j,A*Q(1,scale)


def zero_terms(n):
    def cross(i,j):return outer(i,j)*G[i,j]+outer(j,i)*G[j,i]
    tests=[]
    for A in I,Z:
        tests.extend([(0,A*(1-u*x-4*v*y)),(0,A*((1-u)*x-v*tri*Q(4,2)))])
    tests.extend([(0,Z*2-cross(0,2)*u-cross(1,2)*(4*v)),
                  (2,I*(1-u*x-4*v*y)),(2,I*((1-u)*x-v*tri*Q(4,2)))])
    for i,A in tests:
        p=one
        for _ in range(n+1):
            for w in one,u:yield i,A*(p*w)
            p=p*(2*x-1)
def bern(n):
    for j in range(n+1):
        p=one
        for k in range(n):p=p*(x if k<j else 1-x)
        yield p
def positive_terms(lo,hi,n):
    R=I-X*u-Y*(4*v)
    h=1-u-4*v*r
    cap=[(0,R),(0,I-Z-R)]
    for i,A in [(0,I),(0,Z),(2,I)]:
        cap.extend([(i,A*h),(i,A*(1-x-h))])
    basic=[(0,I),(0,Z),(0,I-Z),(2,I)]
    for p in bern(n):
        for i,A in cap:
            for w in one,u,1-u:yield i,A*(p*w)
        for i,A in basic:
            for a in u,1-u:
                for b in v,1-v:yield i,A*(p*(xi-x)*a*b)
    for p in bern(n):
        for i,A in basic:
            for w in one,u:
                yield i,A*(p*w*(hi-u-4*v))
                yield i,A*(p*w*(u+4*v-lo))
    t=min(1,3-lo)
    for p in bern(n):
        for w in one,u,1-u:
            for i,A in basic:
                yield i,A*(p*w*(t*(1-x)-h))
                if hi<2:yield i,A*(p*w*(h-(2-hi)*(1-x)))
            yield 0,((I-Z)*t-R)*(p*w)
    for p in bern(n-1):
        for i,A in [(0,I),(0,Y),(0,Z),(2,I)]:yield i,A*(p*(1-u*x-v*y))
        yield 0,(I-Y*v)*p

def harmonic(data):
    m=r-tri+x*y
    g=(1-x)*(1-y)
    t=tri*Q(1,2)-x*y
    z=x*(1-x)
    kernels=[(one,one,2),(2*m-g,(1-x)*(1-x),1),
             (6*m*m-6*m*g+g*g,(1-x)*(1-x)*(1-x)*(1-x),0),
             (t,z,1),((3*m-2*g)*t,z*(1-x)*(1-x),0),
             (2*t*t-x*y*m,z*z,0)]
    assert len(data)==len(kernels)
    for (K,L,n),C in zip(kernels,data):
        basis=[p*q for p in (one,u) for q in (one,x,x*x)[:n+1]]
        check_pd(len(basis),C)
        A=P()
        for i,p in enumerate(basis):
            for j,q in enumerate(basis[:i+1]):
                c=C[i*(i+1)//2+j]*(1 if i==j else 2)
                A=A+c*p*(q.flip()*K+q*L*Q(1,4))
        yield A

def cost_harmonic(data,hi):
    bound=((1-alpha*(3-4*alpha))*hi-1)/(alpha*(1-alpha))
    assert bound>0
    m=r-tri+x*y
    g=(1-x)*(1-y)
    t=tri*Q(1,2)-x*y
    z=x*(1-x)
    kernels=[(one,one,2),(2*m-g,(1-x)*(1-x),1),
             (6*m*m-6*m*g+g*g,(1-x)*(1-x)*(1-x)*(1-x),0),
             (t,z,1),((3*m-2*g)*t,z*(1-x)*(1-x),0),
             (2*t*t-x*y*m,z*z,0)]
    assert len(data)==8
    it=iter(data)
    for k,(K,L,n) in enumerate(kernels):
        special=k in (3,5)
        D=one if k==3 else z
        basis=[(0,p*q) for p in (one,u) for q in (one,x,x*x)[:n+1]]
        basis.extend([(l,u*z0) for l in (1,2) for z0 in (one,x)[:n+1]])
        if special:basis.append((3,u))
        left=outer(2,1)*G[2,1]-Z*y
        right=outer(1,2)*G[1,2]-Z*y
        if k==5:
            left=left*(G[2,1]*G[1,0]*G[0,2]-x*y)
            right=right*(G[0,1]*G[1,2]*G[2,0]-x*y)
        for adj in range(1+int(special)):
            C=next(it)
            check_pd(len(basis),C)
            for i,(l,p) in enumerate(basis):
                for j,(b,q) in enumerate(basis[:i+1]):
                    c=C[i*(i+1)//2+j]*(1 if i==j else 2)
                    if l==0:
                        yield 2,I*(p*(q.flip()*K+q*L*Q(1,4))*c)
                    elif b==0:
                        if l==3:
                            M=(left+right)*(q.flip()*Q(1,2))-Z*(x*D*q*Q(1,4))
                        else:
                            M=(I if l==1 else Z)*(K*q.flip()+L*q*Q(1,4))
                        yield 0,M*(p*c)
                    else:
                        if l==3 and b==3:
                            M=(I-Z if adj else Z*2)*D
                            scale=u
                        elif l==3:
                            M=Z*(-x*D*int(b==1 or adj))
                            scale=q
                        else:
                            M=(I if l==b==1 else Z)*L
                            # p and q include exactly one u factor each.
                            scale=P((m-d[6],v) for m,v in (p*q).items() if digit(m,6)==2)
                            assert scale*u==p*q
                        yield 0,M*(scale*bound*c*Q(1,4))

def check(fn):
    with gzip.open(fn,'rt') as f:unit,a,b,z,scalars,table,records,harm,config=json.load(f)
    kind,n=config
    assert kind in (0,1,2) and n in (3,4)
    assert type(unit)==int and unit>0 and type(a)==type(b)==str
    assert all(type(k)==int for k in z+scalars) and min(scalars)>=0
    lo,hi=Q(a),Q(b)
    assert Q('1.56')<=lo<hi<=3
    T=[M(),M(),M()]
    S=[M(),M(),M()]
    def insert(Y,i,A):
        Y[i]=Y[i]+A
        Y[flip[i]]=Y[flip[i]]+A.flip()
    def weighted(coeffs,terms):
        seq=list(terms)
        assert len(seq)==len(coeffs)
        for (i,A),c in zip(seq,coeffs):
            if c:insert(S,i,A*c)
    weighted(z[:-1],zero_terms(n))
    insert(S,2,I*z[-1])
    weighted(scalars,positive_terms(lo,hi,n))
    if kind:
        for i,A in cost_harmonic(harm,hi):insert(S,i,A)
    else:
        for p in harmonic(harm):insert(S,2,I*p)
    for mode,i,j,A in gram(lo,hi,table,records):
        if mode=='T':
            insert(T,i,A)
            insert(S,i,A-I*(A.trace()*alpha))
        if mode=='S':insert(S,i,A)
        if mode=='B':
            insert(S,i,I*(A.trace()*(1-2*alpha))-A)
            insert(S,j,A-I*(A.trace()*alpha))
        if mode=='R':
            insert(S,i,A)
            insert(S,j,A*(-alpha/(1-2*alpha)))
    tau=T[2].trace()
    L=T[0]+T[1]+T[2]-I*tau
    r=[A.trace()-tau for A in T]
    av=sum(r,P())*Q(1,3)
    adjust=[(I*(av-x)-L)*Q(1,3) for x in r]
    eps=max(A.bound() for A in adjust)
    rmax=1/alpha-2
    orig=rmax*(S[0].bound(0)+S[1].bound(1))+S[2].pure().norm()
    amended=[A+B+I*(x*alpha) for A,B,x in zip(S,adjust,r)]
    combined=rmax*(amended[0].bound(0)+amended[1].bound(1))+amended[2].pure().norm()
    costerr,ternerr=min([(orig,2*eps*(2*rmax+1)),(combined,(1-3*alpha)*eps*(2*rmax+1))],key=sum)
    margin=2*z[-1]-costerr-ternerr
    print(a,b,'blocks',len(records),'units 1e-12, lower target, upper cost, upper ternary, lower gap',
          2*z[-1]*10**12//unit,-(-costerr*10**12//unit),-(-ternerr*10**12//unit),margin*10**12//unit,flush=True)
    assert margin>0
    return lo,hi,len(records)
if __name__=='__main__':
    for path in sys.argv[1:]:
        check(path)
