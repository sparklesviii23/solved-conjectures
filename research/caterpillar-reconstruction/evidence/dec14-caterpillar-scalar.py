from fractions import Fraction as Q
from math import isqrt
def A(P):
 t=(-3)**P
 return Q(P*(t+1),t-1)
def nu(n,p):
 r=0
 while n%p==0:r+=1;n//=p
 return r
def check():
 K={Q(0):(1,1)}
 for t in range(1,15):
  for p,q in [(7*t,2*t),(2*t,7*t)]:K[(A(p)-A(q))/2]=(p,q)
 counts=[0]*4
 for d in range(1,128):
  for r in range(1,19):
   if 3**(r+1)>12*d*d*(d+2*r):continue
   for D in [r,-r]:
    if 2*D==d:continue
    N=(36*d*d-25)*abs(2*D-d)
    for a in range(1,isqrt(N)+1):
      if N%a:continue
      for C in (a,N//a) if a*a!=N else (a,):
       if C<=6*d-5 or (C-6*d+5)%4:continue
       j=(C-6*d+5)//4;i=j+3*d
       counts[0]+=1
       if i%3 or nu(j,3)-nu(i,3)!=D:continue
       counts[1]+=1
       y=i*(-3)**max(D,0);z=j*(-3)**max(-D,0)
       if y==z:continue
       F=i*(2*i-5)
       if 2*F*(2*D-d)%(d*C):continue
       counts[2]+=1
       g=Q(i*i+i*j+j*j-1,9*C)
       L=Q(2*D-d,2)*(Q(F,3*d*C)-Q(y,y-z))
       if (L-g) in K:
        counts[3]+=1;print("possible",d,r,D,i,j,K[L-g],L,g)
 assert counts==[24071,117,9,0],counts
 print("counts",counts)
def small():
 def f(i):return i*(2*i-5)
 def b(i):return i*(2*i**2+6*i-17)
 def K(i):return Q(f(i),3*(3-4*i))
 seen={}
 for i in range(10):
  for j in range(i+1):
   sig=f(i)+f(j),b(i)+b(j)
   assert sig not in seen
   seen[sig]=(i,j)
 for s,check in [(21,[(6,1),(27,2)]),(105,[(342,4)])]:
  hits=[]
  for v in range(1,8):
   for k in range(1,27):
    u=Q(s*v-3*k*(4*v-3),s-4*k*(4*v-3))
    if u>v and u.denominator==1:
      u=int(u)
      if s==21 or (K(u)-K(v))%1 in (Q(2,5),Q(3,5)):
       hits.append((u,v))
  assert hits==check,hits
 ne=0
 for m in range(1,40):
  d=3*m
  for a in range(1,(m+1)//2):
   y=(-3)**a;z=(-3)**(m-a)
   B=Q(d*((2*d+5)*(y+z)-10),(y-1)*(z-1))
   # B=2*(j+d)*(2j-5)
   disc=(2*d+5)**2+4*B
   if disc.denominator==1 and disc>=0:
    j=(isqrt(int(disc))-2*d+5)//4
    assert j<=0 or 2*(j+d)*(2*j-5)!=B
   ne+=1
 assert 3**20-1>120*(245)*(3*245+1)
 for d in range(1,12):assert 3**(d+6)>12*d*d*(3*d+10)
 d=128
 assert 3**(3*d)>(72*Q(3*d,5)*d*528*d**3*132**2*d**6)**5
 assert 3**(2*d)>(156*132**2*d**6)**5
 assert 3**70>72*70*d*528*d**3*132**2*d**6
 assert 3**19>132*d**3
 print("small",len(seen),ne)

if __name__=='__main__':small();check()
# Finite-field jet checks for dec14-caterpillar-scalar.md.
# Run Python 3 with assertions enabled. No third-party dependencies.
from itertools import product, permutations
from functools import lru_cache
from collections import defaultdict
from random import Random

p = 1009
sz = 10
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

def kapp(e):return F(e*(2*e-5),3*(3-4*e))
def K0(e):return -F(e*(e-1)*(12*e-23),12*(3*e-2)*(4*e-3))
def L0(e):return -F(e*(e-1)*(2*e**2-52*e+93),27*(4*e-3)**2)
def R(i,j):return F((3*(i+j)-7)*(2*i*j-5*(i+j)+2),9*(2*(i+j)-5))

def series(pal):
    m = len(pal)-1
    gamma=[(j-sum(pal)*inv(m+1))%p for j in pal]
    xs=[T(c**k*inv(factorial(k)) for k in range(sz)) for c in gamma]
    S=sum(xs)
    def dot(u,v):return sum(x*a*b for x,a,b in zip(xs,u,v))
    def lift(start,f):
        a = T(start)
        assert f(a)[0] == 0
        df = (f(a+eps)-f(a))[1]
        for i in range(1,sz):a -= eps**i * (f(a)[i]*inv(df))
        assert f(a) == T()
        return a
    lam=[lift(m,lambda t:sum(x/(t+x) for x in xs)-1)]
    vec=[[(x+lam[0]).recip() for x in xs]]
    alpha=[None]
    for a in range(p):
        if a not in gamma and sum(inv(c-a) for c in gamma)%p==0:
            aa=lift(a,lambda t:sum(x/(T(x[1:])-t) for x in xs)-eps)
            alpha.append(a)
            lam.append(-1-eps*aa)
            vec.append([(T(x[1:])-aa).recip() for x in xs])
    assert len(lam)==m+1
    modes=range(1,m+1)
    nu=[dot(v,v).recip() for v in vec]
    mu=[nu[0]]+[a*eps**2 for a in nu[1:]]
    ell={i:(-lam[i]).log() for i in modes}
    def rd(a):return a.numerator*inv(a.denominator)%p
    def f(e):return (-e*inv(m)+(m+1)*e*(e-1)//2*inv(m*m))%p
    def k(e):return (1-e*(m+1)*inv(m))%p
    def ka(e):return f(e)*inv(k(e))%p
    def b(e):return (e*(e-1)//2*inv(m*m)-(m+1)*e*(e-1)*(e-2)//6*inv(m**3)+e*f(e)*inv(2*m))%p
    def g(e):return e*(2*e+195)*inv(9)%p
    def norm(x):return x/x[0]
    def sqrt(x):
        # constant one
        assert x[0]==1
        h=T(1)
        for _ in range(3):h=(h+x/h)/2
        return h
    @lru_cache(None)
    def W(e):return [(S-x)**e for x in xs]
    @lru_cache(None)
    def K(i,e):return dot(vec[i],W(e))
    @lru_cache(None)
    def Z(i,j,e):return dot(vec[i],[x*y for x,y in zip(W(e),vec[j])])
    @lru_cache(None)
    def H(i,e):return nu[i]*Z(i,i,e)
    @lru_cache(None)
    def B(i,j,e):return T(Z(i,j,e)[2:])/sqrt(norm(H(i,e)*H(j,e)))/m**e
    cnt=[0,0,0,0]
    rng=Random(251514)
    def sw(e,d,h,j,r,s,t):
        # h and j are the cut positions on the left and right respectively.
        G=T(K(r,e[0])[1:])*T(K(t,e[-1])[1:])
        for i in range(1,len(d)):
            if i==h:G*=T(Z(r,s,e[i])[2:])
            elif i==len(d)-j:G*=T(Z(s,t,e[i])[2:])
            else:G*=H(r if i<h else s if i<len(d)-j else t,e[i])
        G*=lam[r]**sum(d[:h])*lam[s]**sum(d[h:-j])*lam[t]**sum(d[-j:])
        return G/(k(e[0])*k(e[-1])*3**sum(e)*(-1 if sum(d)%2 else 1))
    def mix(e,d,h,j,t):
        # One negative run, arbitrary complement lengths.
        G=K(0,e[0]) if h else T(K(t,e[0])[1:])
        G*=K(0,e[-1]) if j else T(K(t,e[-1])[1:])
        for i in range(1,len(d)):
            if i==h or i==len(d)-j:G*=T(Z(t,0,e[i])[1:])*nu[0]
            else:G*=H(0 if i<h or i>len(d)-j else t,e[i])
        G*=lam[0]**(sum(d[:h])+sum(d[len(d)-j:]))*lam[t]**sum(d[h:len(d)-j])
        return G
    def X(e,d,i):
        return sum(d[:i])+ka(e[0])-(2*sum(e[1:i])+e[i])*inv(6)
    def test(e,d,u,v,w):
        R=u+v+w
        assert len(d)==R and len(e)==R+1
        L=sum(d)+ka(e[0])+ka(e[-1])-sum(e[1:-1])*inv(3)
        ps=lambda i:X(e,d,i)-L*inv(2)
        qs=lambda i:X(e[::-1],d[::-1],i)-L*inv(2)
        for h,j in [(u,w),(0,w),(u,0),(0,0)]:
            for t in (1,2,3):
                H=mix(e,d,h,j,t)
                assert H[0]
                a=X(e,d,h)-inv(6) if h else 0
                c=X(e[::-1],d[::-1],j)-inv(6) if j else 0
                assert norm(H)[1]==alpha[t]*(L-a-c)%p
                cnt[0]+=1
        for r,s,t in permutations(modes):
            A,B0,C=alpha[r],alpha[s],alpha[t]
            H=sw(e,d,u,w,r,s,t)
            M=f(e[u])*f(e[~w])%p
            assert H[0]==M and H[1]==(M*((A-B0)*ps(u)+(C-B0)*qs(w)-B0*L*inv(2))
              -C*b(e[u])*f(e[~w])-A*f(e[u])*b(e[~w]))%p
            cnt[1]+=1
        if e[u]!=e[~u]:return
        # Exchange p,q at symmetric u and v keeping earlier sizes fixed.
        D=[sum(d[:a])%p for a in range(R+1)]
        dU=(ps(u)-qs(u))%p
        if not dU:return
        for a in (u,v):
            if a==v:
                # Set p_v−q_v to the prescribed ratio, by choosing one offset.
                D[v]+=(f(e[u])*dU*inv(f(e[v]))-ps(v)+qs(v))%p
        d0=[D[i+1]-D[i] for i in range(R)]
        for a in (u,v):
            H=(X(e,d0,a)-X(e[::-1],d0[::-1],a))%p
            D[a]-=H
            D[R-a]-=H
        d1=[D[i+1]-D[i] for i in range(R)]
        def F3(m,d):
            return sum(sw(e,d,m[a],m[c],a,b,c) for a,b,c in permutations(modes))
        U=lambda i:X(e,d0,i)-L*inv(2)
        V=lambda i:X(e[::-1],d0[::-1],i)-L*inv(2)
        for r,s,t in permutations(modes):
            z={r:u,s:v,t:w}
            G=F3(z,d0)-F3(z,d1)
            A,B0,C=alpha[r],alpha[s],alpha[t]
            x=(f(e[w])-f(e[~w]))%p
            beta=(b(e[w])-b(e[~w]))%p
            Y=(f(e[w])*U(w)-f(e[~w])*V(w))%p
            eta=lambda a:b(e[a])*inv(f(e[a]))
            W=(A-B0)*((L+U(u)+V(u)+U(v)+V(v))*x*inv(2)-beta+Y)-C*(eta(u)-eta(v))*x
            assert G[:3]==(0,0,(-(A-B0)*dU*f(e[u])*W)%p),(e,d,u,v,w,G[:3],W)
            cnt[2]+=1
    for _ in range(120):
        u,v,w=rng.sample(range(6,12),3)
        r=u+v+w
        e=[rng.randint(1,14) for i in range(r+1)]
        d=[rng.randint(-3,7) for i in range(r)]
        if _%2==0:e[~u],e[~v]=e[u],e[v]
        else:
            if e[u]==e[~u]:e[u]+=1
        test(e,d,u,v,w)
    # §5 three-mode orientation relation.
    for _ in range(100):
        x,y,A,B0,C,H=tuple(rng.randrange(p) for i in range(6))
        a,b0,c1,b1,c2=tuple(rng.randrange(p) for i in range(5))
        def R(s,b2,c):
            X=[x,s*y,-x]; beta=[A,s*B0,-C]; Y=[a,b2,c]
            def row(i,j,k):
                return (Y[i]*(X[j]+X[k])-Y[j]*X[k]-Y[k]*X[j]
                 -X[i]*(beta[j]+beta[k])-H*X[j]*X[k]*inv(2))
            return row(0,1,2)+row(2,0,1)-2*row(1,0,2)
        assert (R(1,b0,c1)-R(-1,b1,c2)-3*x*(c1-c2)+4*y*(C-A))%p==0
        cnt[3]+=1
    print('jets',cnt)
if __name__=='__main__':series((0,1,2,3))
