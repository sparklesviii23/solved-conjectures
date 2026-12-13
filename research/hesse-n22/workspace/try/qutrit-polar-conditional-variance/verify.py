"""Bivariate sign check. Integer endpoints with common scale. Python 3.10+."""
from math import comb,lcm
from fractions import Fraction as F
import sys
if not __debug__:raise RuntimeError('Assertions required')
S=10**100
def mul(x,y):
 a,b=x;c,d=y
 v=(a*c,a*d,b*c,b*d)
 return min(v)//S,-((-max(v))//S)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[1],-x[0])
class P:
 def __init__(self,x):
    if isinstance(x,dict):self.v=x
    elif isinstance(x,tuple):self.v={(0,0):x}
    else:self.v={(0,0):(int(x*S//1),int(-((-x*S)//1)))}
 def __add__(self,z):
    a=self.v.copy()
    for k,b in cv(z).v.items():a[k]=add(a.get(k,(0,0)),b)
    return P(a)
 __radd__=__add__
 def __neg__(self):return P({k:neg(x) for k,x in self.v.items()})
 def __sub__(self,z):return self+-cv(z)
 def __rsub__(self,z):return cv(z)+-self
 def __mul__(self,z):
    a={}
    for (i,j),x in self.v.items():
        for (h,k),y in cv(z).v.items():
            a[i+h,j+k]=add(a.get((i+h,j+k),(0,0)),mul(x,y))
    return P(a)
 __rmul__=__mul__
 def __pow__(self,n):
    assert isinstance(n,int) and n>=0
    a=P(1)
    for _ in range(n):a=a*self
    return a
 def __truediv__(self,z):
    if isinstance(z,int):return self*F(1,z)
    assert list(z.v)==[(0,0)]
    a,b=z.v[0,0];assert a>0
    return self*P((S*S//b,-((-S*S)//a)))
 def __rtruediv__(self,z):return cv(z)/self
 def interval(self):return self.v[0,0]
def cv(z):
 assert isinstance(z,(int,F,P))
 return z if isinstance(z,P) else P(z)
def root():
 a,b=7*S,8*S
 while a+1<b:
    m=(a+b)//2
    if m*(m-6*S)**2>24*S**3:b=m
    else:a=m
 assert a*(a-6*S)**2<24*S**3<b*(b-6*S)**2
 return P((a,b))
T=root(); w0=(T-6)/8
x0=(T-3)/6;y0=9*w0/((T-3)/2)**2
den0=((T-3)/2-w0)**2
a=(P(F(3,8))+3*w0/2+w0**2)/den0
b=(P(F(3,16))+3*w0/8)/den0
c=a/4-b
assert a.interval()[1]<162*S//1000 and a.interval()[0]>0
assert -18*S//1000<c.interval()[0]<c.interval()[1]<0
def coeff(K,L):
 U=3+6*P({(1,0):(S,S)})
 z=P({(0,1):(S,S)})/9
 g=(U-3)/2;w=z*g*g;d=U*w*w
 s=2*U*w-U*(U-6)/4
 r=s/3+F(1,4)
 l=2-2*r;t=d-1+5*r-4*r*r
 den=(1-z*g)**2
 # A,B,... carry denominator den
 W=z*z*g*g
 A=(U+1)*W+z*l
 B=2*U*W*r+z*t
 p=d*den-W*(g+l+U*w)**2
 p1=-2*W*(g+l+U*w)
 p2=-W
 q=A*t-B*l
 q1=W*((U+1)*(4*r-1)+U*(l-2*r))
 f=q-den*(a*(d-F(1,4)+s-2*r*r)+c*l)
 f1=q1-den*(2*a*r+c)
 f2=p2+2*a*den
 m=p-d*(1-T/9)*den
 const=p*p-q*q+f*f+4*d*den*((a*a*den-2*a*A)*r*r-c*c*den-2*c*(B-A*r))+m*m
 var=p1*p1-q1*q1+2*p2*(p-q)+f1*f1+2*f*(f2-3*a*den)+4*d*den*(-(a*a*den-2*a*A)/2+2*a*z*r+c*z)+p1*p1+2*m*p2
 skew=2*p2*(p1-q1)+2*f1*f2-8*d*den*a*z+2*p1*p2
 sq=3*f2*f2/2-6*a*den*f2+9*a*a*den*den+3*p2*p2/2
 rem=d*(U-T)-T*(T-6)/(3*(T-2))*(d-F(3,8))+s/(T-2)+s*s/25
 zero=(K*s*s/3+L*rem)*den**2-const
 out=[zero]
 for v,denom in ((4*r**3-(d-F(1,4)+s)**2,2*r),(2*(1-r)**2,P(1)),(2*r*r,P(1))):
    for h in (-r/2,(1-r)/2):
        out.append(zero*denom**2+v*((3*K*den**2-var-skew*h)*denom-sq*v))
 return out,[-r,r-1,3*U*z-1,(d-F(1,4)+s)**2-4*r**3,r-F(1,2),F(1,2)-r,r-F(1,10),F(1,10)-r]
def bern(p,sign=1):
 n=max(i for i,j in p.v);m=max(j for i,j in p.v)
 def trans(n):
    k=lcm(*(comb(n,j) for j in range(n+1)))
    return [[comb(i,j)*(k//comb(n,j)) for j in range(i+1)] for i in range(n+1)]
 A=trans(n);B=trans(m)
 t=[[sum(h*(sign*p.v.get((l,j),(0,0))[0 if sign==1 else 1]) for l,h in enumerate(row)) for j in range(m+1)] for row in A]
 return [[sum(h*r[l] for l,h in enumerate(row)) for row in B] for r in t]
def split(M,ax):
    if not ax:M=list(zip(*M))
    a=[];b=[]
    for row in M:
        l=[];r=[]
        while row:
            l.append(row[0]<<(len(row)-1));r.append(row[-1]<<(len(row)-1))
            row=[x+y for x,y in zip(row,row[1:])]
        a.append(l);b.append(r[::-1])
    if not ax:return list(zip(*a)),list(zip(*b))
    return a,b
def convex(A,B):
 # B is a lower array for minus the polynomial
 n=len(A)-1;m=len(A[0])-1
 xx=min(A[i][j]+A[i+2][j]+2*B[i+1][j] for i in range(n-1) for j in range(m+1))
 yy=min(A[i][j]+A[i][j+2]+2*B[i][j+1] for i in range(n+1) for j in range(m-1))
 xy=max(-C[i][j]-C[i+1][j+1]-D[i+1][j]-D[i][j+1] for C,D in [(A,B),(B,A)] for i in range(n) for j in range(m))
 return xx>0 and yy>0 and xx*yy*(n-1)*(m-1)>xy*xy*n*m
def proof(K,L):
 tests,guards=coeff(K,L)
 roots=[x0.interval(),y0.interval()]
 pos=lambda M:min(map(min,M))>=0
 strict=lambda M:min(map(min,M))>0
 tables=[bern(p) for p in tests+guards]+[bern(tests[0],-1)]
 for k in range(7):
    guard=[7,8,9,10]+([11,14] if k in (1,2) else [12] if k in (3,4) else [13] if k else [])
    pack={j:tables[j] for j in [k]+guard+([15] if k==0 else [])}
    stack=[(pack,0,0,0)]
    count=deep=hess=0
    while stack:
        d,i,j,level=stack.pop();count+=1;deep=max(level,deep)
        if pos(d[k]) or any(strict(d[h]) for h in guard):continue
        nx=1<<((level+1)//2);ny=1<<(level//2)
        if k==0 and i*S<=roots[0][0]*nx<=roots[0][1]*nx<=(i+1)*S and j*S<=roots[1][0]*ny<=roots[1][1]*ny<=(j+1)*S and convex(d[0],d[15]):
            hess+=1;continue
        if level>=48 or count>20000:
            print("unresolved",k,i/nx,j/ny,level,count,flush=True)
            raise ArithmeticError
        ax=level%2
        tmp={h:split(v,ax) for h,v in d.items()}
        for s in (0,1):
            stack.append(({h:v[s] for h,v in tmp.items()},i if ax else 2*i+s,2*j+s if ax else j,level+1))
    print("test",k,"boxes",count,"max depth",deep,"Hessian",hess,flush=True)
if __name__=="__main__":
 K,L=map(F,sys.argv[1:] or ('0.023','0.18'))
 print("X",K,"remainder",L)
 proof(K,L)
