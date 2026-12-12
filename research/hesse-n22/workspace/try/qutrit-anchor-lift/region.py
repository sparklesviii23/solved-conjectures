"""Transport a fixed minimum-anchor certificate by summing the change in its moments."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftcheck import *
from math import comb
from itertools import product
def controls(v):
    # Bernstein coefficients on the unit interval from equispaced samples
    n=len(v)-1
    A=[[F(comb(n,j))*F(i,n)**j*(1-F(i,n))**(n-j) for j in range(n+1)]+[v[i]] for i in range(n+1)]
    for i,r in enumerate(A):
        c=r[i];A[i]=[x/c for x in r]
        for j in range(n+1):
            if j!=i:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [r[-1] for r in A]
def halve(c):
    L=[];R=[]
    while c:
        L.append(c[0]);R.append(c[-1])
        c=[(x+y)/2 for x,y in zip(c,c[1:])]
    return L,R[::-1]
def pieces(c,n):
    if n==0:yield c
    else:
        for a in halve(c):yield from pieces(a,n-1)
def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))
def direct(z,d,x,p,q,y):
    # a contraction with normalized first cost. First part is linear in the centered third ray.
    r=2*x-1;h=(p+q)/3
    g=[h-p-q*x,h-p*x-q,-2*h*x]
    J=g+[b*y for b in g]+[h-q*y,(h-q)*y,-q*x*y]
    a=sum(dot(J,z[i*9:i*9+9])*r**i for i in range(d+1))
    w=z[(d+1)*9:]
    b=sum((w[2*i]+y*w[2*i+1])*r**i for i in range(d+2)) if w else 0
    return a,b

class Change:
    def __init__(self,data):
        A,B,v,d,h,S,ex,u,extra=parameters2(data)
        assert B and u and h<=2 and d<=2
        self.A=A;self.B=B;self.v=v;self.R=3/(1-v)-2;self.T=A+B
        self.d=d;self.h=h
        z=[F(b,data['scale']) for b in data['z']]
        n=size(d);m=size(h);r=9*(h+1)
        self.t=z[:n]
        self.f=z[n:n+m];self.g=z[n+m:n+2*m];n+=2*m
        self.r=z[n:n+h+2];n+=h+2
        self.b=z[n:n+4];n+=4
        self.U=z[n:n+ex];n+=ex
        self.e=z[n:n+r];self.j=z[n+r:n+2*r];n+=2*r
        self.k=z[n:n+h+2];n+=h+2
        assert n==len(z)-1
        self.delta=z[-1];self.um=sum(map(abs,self.U))
        self.raw=data
    def budget(self,al,ah,tl,th):
        scale=self.raw['scale']
        assert al>=self.A, 'capacity requires actual anchor weight at least the reference'
        a,M,v,e0,error=recover(self.raw,drop_trace=True)
        w=1-al;m=th-al
        cert=e0*w*w*m*F(81,2)+charge2(error,self.R,w,m)
        dev=(ah-self.A)*e0
        return (cert+81*dev*w*(m+w/2))/scale
    def H(self,a,total,p,s,x,y,z):
        A=self.A;B=self.B;M=total-a;w=1-a;h=self.h
        r=2*x-1
        def at(v,l=0):return sum(c*r**(i+l) for i,c in enumerate(v))
        # Sum of ordinary coefficients for orders with one member the marked point.
        c1,b1=direct(self.t,self.d,x,p,a,y)
        c2,b2=direct(self.t,self.d,x,a,p,z)
        ref=s*(c1+(w-p)*b1)+c2+(w-p)*b2+2*(M-p*s)*at(self.U,2)
        D=(a-A)*ref
        for foo,bar,f,t,c in [(self.f,self.e,s,y,0),(self.g,self.j,F(1),z,1)]:
            def val(v,u):
                return direct(v,h,x,u if c else p,p if c else u,t)
            g,b=val(foo,a)
            r1,_=val(foo,A)
            z0=val(bar,a)[0]-val(bar,A)[0]
            D+=f*((1-A-p)*g-(w-p)*r1+F(7,10)*(A-a)*b+z0)
        D+=((1-A-p)*(M-p*s)-(w-p)*(B-p*s))*at(self.r)+(M-B)*at(self.k)
        return D
    def C(self,a,total,allowance=0):
        A=self.A;M=total-a
        return 63*(M*self.delta+(A-a)*(self.b[0]+self.b[1])+(M-self.B)*self.b[3])-allowance

def inequalities(obj,depth):
    # Each H has bidegree (2,1) in a and the total. For each resulting
    # coefficient require an affine lower bound on the anchor pair.
    R=obj.R
    d=2+max(obj.d,obj.h)
    for p,s,e,g in product([F(0),F(1,3)],[F(1),R],[0,1],[0,1]):
        values=[]
        for i in range(d+1):
            x=F(i,d);y=e*(1-x);z=g*(1-x)
            # H(A,T)=0. Its polynomial coefficients in da,dT.
            f=obj.H
            A,T=obj.A,obj.T
            a1=f(A+1,T,p,s,x,y,z);a0=f(A-1,T,p,s,x,y,z)
            assert f(A,T,p,s,x,y,z)==0
            u=(a1-a0)/2;v=(a1+a0)/2
            t=f(A,T+1,p,s,x,y,z);b=f(A+1,T+1,p,s,x,y,z)-a1-t
            # 1,s,x,z, linear shift, square shift, total shift, cross shift, neighbor mass penalty.
            values.append([F(1),s,x,z,u,v,t,b,p])
        tabs=[list(pieces(controls(list(a)),depth)) for a in zip(*values)]
        for block in zip(*tabs):
            yield from map(tuple,zip(*block))
def linear(obj,box):
    al,ah,tl,th=box
    assert 0<=al<=ah<=F(1,3) and 1<=tl<=th<=obj.R
    for i,j in product(range(3),range(2)):
        a=al+(ah-al)*F(i,2);T=[tl,th][j];da=a-obj.A
        db=(al-obj.A)*(ah-obj.A) if i==1 else da*da
        st=T-obj.T
        yield [da,db,st,st*da,abs(st)*obj.um],obj.C(a,T)
def cover(data,region,depth=1):
    obj=Change(data)
    ineq=list(inequalities(obj,depth));count=0
    for rec in region:
        box=list(map(F,rec['box']));al,ah,tl,th=box
        allowance=obj.budget(al,ah,tl,th)
        net=[]
        for (u,C),f in zip(linear(obj,box),rec['lower'],strict=True):
            f=list(map(F,f))
            for w in ineq:
                # The last coefficient is p*penalty, the constant term is handled below.
                assert dot(w[:4],f)<=dot(w[4:],u)-(1-al)*u[-1]
                count+=1
            L=min(dot(f,[1-a,T-a,F(1,3)-a,F(1,3)]) for a,T in product([al,ah],[tl,th]))
            net.append(C+81*L-allowance)
        print('anchor',al,ah,'total',tl,th,'margin',min(net),'decimal',float(min(net)),flush=True)
        assert min(net)>0
    return count
if __name__=='__main__':print('inequalities',cover(load(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text())))
