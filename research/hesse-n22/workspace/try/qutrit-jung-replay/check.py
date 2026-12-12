"""Independent dyadic interval verification of the weighted qutrit ball lemma.

Python standard library only. Integer arithmetic determines all successful leaves.
Floating point can choose a cut coordinate and nonnegative multiplier.
"""
from math import isqrt
from time import monotonic
import sys

BITS=42
Q=1<<BITS
N=5
zero=(0,0)
unit=(Q,Q)
nil=(zero,)*N
if not __debug__:
    raise RuntimeError("Run without -O")

def prod(x,y):
    a,b=x
    c,d=y
    if a>=0:
        if c>=0:return (a*c>>BITS,-(-b*d>>BITS))
        if d<=0:return (b*c>>BITS,-(-a*d>>BITS))
        return (b*c>>BITS,-(-b*d>>BITS))
    if b<=0:
        if c>=0:return (a*d>>BITS,-(-b*c>>BITS))
        if d<=0:return (b*d>>BITS,-(-a*c>>BITS))
        return (a*d>>BITS,-(-a*c>>BITS))
    if c>=0:return (a*d>>BITS,-(-b*d>>BITS))
    if d<=0:return (b*c>>BITS,-(-a*c>>BITS))
    return (min(a*d,b*c)>>BITS,-(-max(a*c,b*d)>>BITS))

def square(x):
    a,b=x
    return (max(0,a,-b)**2>>BITS,-(-max(-a,b)**2>>BITS))

def inverse(x):
    a,b=x
    if a<=0:raise ZeroDivisionError
    return (Q*Q//b,-(-Q*Q//a))

def sqrt_i(x):
    a,b=x
    assert a>=0
    return (isqrt(a<<BITS),isqrt(b<<BITS)+1)

def both(g,f,h,k):
    for x,y in zip(g,h):
        if x==zero:
            yield zero if y==zero else prod(y,k)
        elif y==zero:yield prod(x,f)
        else:
            a,b=prod(x,f)
            c,d=prod(y,k)
            yield (a+c,b+d)

def negate(x):return (-x[1],-x[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[1],x[1]-y[0])
def sc(g,f):return tuple(zero if a==zero else prod(a,f) for a in g)

class D:
    __slots__=('box','mid','g')
    def __init__(self,x,y=None,g=None):
        self.box=x
        self.mid=x if y is None else y
        self.g=g
    def __neg__(self):
        if self.g is None:return D(negate(self.box))
        return D(negate(self.box),negate(self.mid),tuple(map(negate,self.g)))
    def __add__(self,y):
        if self.g is None:
            if y.g is None:return D(add(self.box,y.box))
            g=y.g
        elif y.g is None:g=self.g
        else:g=tuple(map(add,self.g,y.g))
        return D(add(self.box,y.box),add(self.mid,y.mid),g)
    def __sub__(self,y):
        if self.g is None:
            if y.g is None:return D(sub(self.box,y.box))
            g=tuple(map(negate,y.g))
        elif y.g is None:g=self.g
        else:g=tuple(map(sub,self.g,y.g))
        return D(sub(self.box,y.box),sub(self.mid,y.mid),g)
    def __mul__(self,y):
        if self.g is None:
            if y.g is None:return D(prod(self.box,y.box))
            g=sc(y.g,self.box)
        elif y.g is None:g=sc(self.g,y.box)
        else:g=tuple(both(self.g,y.box,y.g,self.box))
        return D(prod(self.box,y.box),prod(self.mid,y.mid),g)
    def sq(self):
        if self.g is None:return D(square(self.box))
        return D(square(self.box),square(self.mid),sc(self.g,add(self.box,self.box)))
    def inv(self):
        z=inverse(self.box)
        if self.g is None:return D(z)
        return D(z,inverse(self.mid),sc(self.g,negate(square(z))))
    def __truediv__(self,y):return self*y.inv()
    def root(self):
        z=sqrt_i(self.box)
        if self.g is None:return D(z)
        return D(z,sqrt_i(self.mid),sc(self.g,inverse(add(z,z))))
    def clamp(self):
        def clip(v):
            a,b=v
            l,r=max(a,-Q),min(b,Q)
            assert l<=r
            return l,r
        return D(clip(self.box),clip(self.mid),self.g)

def rat(a,b=1):return D((a*Q//b,-(-a*Q//b)))
def var(x,i):
    l,r=x
    t=(l+r)//2
    return D(x,(t,t),nil[:i]+(unit,)+nil[i+1:])

one,two,three=rat(1),rat(2),rat(3)
third,half,quarter,threeq=rat(1,3),rat(1,2),rat(1,4),rat(3,4)
s0=third.root()
d0=(two*third).root()
c0=-third
k=three+s0
L=two*k-rat(4,3)
q=(L-(L.sq()-rat(4,3)*k.sq()).root())/(two*k.sq())
p=(one-two*q).root()
v=one-three*q
p2,q2=p.sq(),q.sq()
pq2=two*p*q
kappa=two*(v/p).sq()-one
rho=one-two*kappa
smin=((one-kappa)*half).root()
smax=kappa/smin
emax=(one-(smin/smax).sq()).root()
zmax=one+v/q
A=p2+q2-v.sq()
K0=half*(p2-q2)-p*q*(third-c0)/(rat(4)*d0*s0)
beta=two*q*(q*s0+p*d0)/(K0*s0*(one-c0))
assert min(x.box[0] for x in (p,q,v,one-k*q,rho,kappa,K0,one-smax,p*smin-q))>0
assert (v-rat(798452204,10**9)).box[0]>0
assert (rat(798452205,10**9)-v).box[0]>0

def coef(*vals):return [rat(a,10**6) for a in vals]
f11,f20,f22,f31,f33,f40,f42,f44=coef(847724,-138167,784404,35713,141227,-67411,461078,-641705)
b21,b30,b32,b41,b43=coef(-116459,-323575,-184995,31128,-163443)
g20,g31,g42,h20=coef(61981,29644,54742,167817)
L=rat(2,5)
cut=(rat(12)*kappa.sq()).inv()
hc=(rat(12)*kappa).inv()
def h_endpoint(t):
    x=D((t,t))
    if t<cut.box[0]:return (kappa*x+hc).box,kappa.box
    value=(third*x).root().box
    slope=(rat(12)*x).root().inv().box
    if t>cut.box[1]:return value,slope
    def hull(u,v):return min(u[0],v[0]),max(u[1],v[1])
    return hull(value,(kappa*x+hc).box),hull(slope,kappa.box)
def hmin(x):
    a,da=h_endpoint(x.box[0])
    b,db=h_endpoint(x.box[1])
    l=h_endpoint(x.mid[0])[0][0]
    r=h_endpoint(x.mid[1])[0][1]
    return D((a[0],b[1]),(l,r),sc(x.g,(db[0],da[1])))

class Cell:
    def __init__(self,X):
        self.X=X
        self.rad=tuple((b-a+1)//2 for a,b in X)
        self.best=-1e100
        self.weight=(0,)*N
    def test(self,f,g=None,w=0):
        assert w>=0
        if w:
            ml=f.mid[0]+(w*g.mid[0]>>BITS)
            grad=((a+(w*c>>BITS),b-(-w*d>>BITS)) for (a,b),(c,d) in zip(f.g,g.g))
        else:
            ml=f.mid[0]
            grad=f.g
        cost=tuple(r*max(-l,u) for r,(l,u) in zip(self.rad,grad))
        spread=sum(cost)
        if ml*Q>spread:return True
        score=ml/max(1,spread)
        if score>self.best:
            self.best=score
            self.weight=tuple(a/max(1,spread) for a in cost)
        return False
    def balance(self,f,g):
        for (a,b),(c,d) in zip(f.g,g.g):
            if (a+b)*(c+d)<0:
                u=(-(a+b)<<BITS)//(c+d)
                if self.test(f,g,u):return True
        return False
    def check(self,quadrant,mode):
        s,z,e,r,t=map(var,self.X,range(N))
        if mode:
            Z,U=(one,e) if mode==1 else (e,one)
            z,e=z*Z,z*U
        t2=t.sq()
        w=r/(one+t2)
        a,b=w*(one-t2),two*t*w
        for _ in range(quadrant):a,b=-b,a
        ss=s.sq()
        dd=one-ss
        d=dd.root()
        c=ss+ss-one
        ee=e.sq()
        rem=one-r.sq()
        W=rem*(dd+ss*ee)
        m=s*d+z*(d*a+s*e*b)
        z2=z.sq()
        P=m.sq()+z2*W
        base=p2*dd+q2*ss-v.sq()+A*ee/(one-ee)+q2*(two*z*(s*a-e*d*b)+z2*(one-ee))
        if P.box[0]>0:
            norm=P.root()
            losses=[base+pq2*norm]
        else:
            norm=None
            losses=[base+pq2*m,base-pq2*m]
        for loss in losses:
            if loss.box[0]>0 or self.test(loss):return True
        u,w=(s*a+d*b).clamp(),(s*a-d*b).clamp()
        D2=rat(4)*ss*dd*rem
        def row(y,l,E):
            x=z*E
            y2=y.sq()
            xx=x.sq()
            inv=(one+L*xx).sq().inv()
            f=f11*y+x*(f20+f22*y2+x*(y*(f31+f33*y2)+x*(f40+y2*(f42+f44*y2))))
            bstar=b21*y+x*(b30+b32*y2+x*y*(b41+b43*y2))
            xy=x*(one-y)
            gstar=g20+xy*(g31+g42*xy)
            F=threeq+x*f*inv
            ZB=l-c*y
            ZG=rho*(one-c)*(one-y2)-D2
            ZH=l.sq()-c*y2-kappa*(one-c)
            GH=gstar*ZG+h20*ZH
            value=F*c+hmin(F)+quarter*(c-two*third)+x*inv*((x*bstar-beta)*ZB+x*GH)
            if mode and norm and F.box[0]>0:
                fhat=E*f*inv
                bhat=bstar+beta*L*x*(two+L*xx)
                R=E.sq()*inv*(bhat*ZB+GH)-fhat.sq()/(rat(9)*(half+(F*third).root()).sq())
                return value,fhat,R
            return value,None,None
        left,rowF,rowR=row(u,w,one+e)
        right,colF,colR=row(w,u,one-e)
        phi=(left+right)*half
        if phi.box[0]>0 or self.test(phi):return True
        if any(self.balance(phi,loss) for loss in losses):return True
        if mode and norm and rowF is not None and colF is not None:
            S=s*d+s0*d0
            K=half*(p2-q2)-p*q*(third-c)/(two*S)
            J1=p*q/(two*S)*(one+(third-c0)*(third-c)/(rat(8)*s0*d0*S))
            J=q*(q/(s+s0)-p/(d+d0))-beta*(K*((one-c)/(two*(s+s0))-s0)+J1*s0*(one-c0))
            O=half*(rowF+colF)+J*a/K
            lam=one+z*O
            if lam.box[0]>=0:
                T=two*q*(q*s+p*d)
                V=two*q*(p*s-q*d)
                C=K*(rowR+colR)*half+lam*(q2*(one-ee)+pq2*W/(norm+m))+O*T*a
                test=Z.sq()*C+(lam*V+K*beta*d*(one+c))*Z*U*b+lam*A*U.sq()/(one-ee)
                if test.box[0]>0 or self.test(test) or self.balance(test,phi) or self.balance(test,losses[0]):return True
        return False
    def split(self,mode):
        X=self.X
        scale=[.12,max(.15,sum(X[1])/(2*Q)),1.0 if mode else .65,1.,.6]
        i=max(range(N),key=lambda j:(self.rad[j]/scale[j])*(.15+self.weight[j]))
        l,h=X[i]
        t=(l+h)//2
        if l>=t or t>=h:raise RuntimeError(('inconclusive',X))
        return [X[:i]+((l,t),)+X[i+1:],X[:i]+((t,h),)+X[i+1:]]

def initial(j):
    if not 0<=j<16:raise ValueError(j)
    angle=rat(415,1000)
    assert (angle+one-two.root()).box[0]>0
    cut=rat(1,5)
    F=(0,Q)
    if j<8:Z,E=(0,cut.box[1]),F
    elif j<12:Z,E=(0,cut.box[1]),(cut.box[0],emax.box[1])
    else:Z,E=(cut.box[0],zmax.box[1]),(0,emax.box[1])
    mode=1+j//4 if j<8 else 0
    return j%4,mode,((smin.box[0],smax.box[1]),Z,E,F,(-angle.box[1],angle.box[1]))

def replay(job,limit=None):
    j,index,parts=job
    quadrant,mode,X=initial(j)
    if index<0 or index>=parts:raise ValueError(job)
    a,b=X[-1]
    X=X[:-1]+((a+(b-a)*index//parts,a+(b-a)*(index+1)//parts),)
    todo=[X]
    count=0
    start=monotonic()
    while todo:
        cell=Cell(todo.pop())
        count+=1
        if limit and count>limit:raise RuntimeError(('incomplete',job,count,monotonic()-start))
        try:
            if cell.check(quadrant,mode):continue
        except ZeroDivisionError:pass
        todo.extend(cell.split(mode))
    print("PASS",job,count,"boxes",round(monotonic()-start,3),"seconds",flush=True)
    return count

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="one":
        replay((int(sys.argv[2]),0,1),int(sys.argv[3]) if len(sys.argv)>3 else None)
    else:
        import multiprocessing as mp
        workers=int(sys.argv[1]) if len(sys.argv)>1 else 4
        jobs=[(j,0,1) for j in range(12)]+[(j,i,16) for i in range(16) for j in [15,12,14,13]]
        with mp.get_context("spawn").Pool(workers) as pool:
            counts=list(pool.imap_unordered(replay,jobs))
        assert len(counts)==len(jobs)
        print("PASS all",len(jobs),"tasks",sum(counts),"boxes",flush=True)
