# Replay: python3 -I cert.py
# Exact certificate that mu*(Q) < 1 = N^2/n^2 for the square Q=(-1,1)^2 (N=2) with boundary poles
# a1=(0,1), a2=(0,-1),  V = |a1-a2|^2 / (|x-a1|^2 |x-a2|^2).
# Test function u = (1-x^2)(1-y^2) P(x,y), P with the rational coefficients below (in H^1_0(Q)).
#  G = int_Q |grad u|^2 is computed exactly (polynomial integration).
#  L <= int_Q V u^2 is a rigorous lower Riemann sum in exact rational arithmetic on an adaptive
#  quadtree over [0,1]^2 (u and V are even in x and in y, so int_Q = 4 int_[0,1]^2).
# Output G/L >= Rayleigh quotient of u, hence an upper bound for mu*(Q).
from fractions import Fraction as F
import sys
C={(0,0):F(1),(0,1):F(846,1000),(0,2):F(686,1000),(0,3):F(288,1000),(0,4):F(106,1000),
   (1,0):F(-779,1000),(1,1):F(-3739,1000),(1,2):F(-6483,1000),(1,3):F(-1790,1000),
   (2,0):F(1233,1000),(2,1):F(10506,1000),(2,2):F(9886,1000),
   (3,0):F(-2178,1000),(3,1):F(-10111,1000),(4,0):F(1601,1000)}
# keys (i,j): coefficient of x^{2i} y^{2j}  (order as in num.py: i outer, j inner)
def pmul(a,b):
    c={}
    for (i,j),u in a.items():
        for (k,l),v in b.items(): c[(i+k,j+l)]=c.get((i+k,j+l),0)+u*v
    return c
P={(2*i,2*j):c for (i,j),c in C.items()}
B={(0,0):F(1),(2,0):F(-1),(0,2):F(-1),(2,2):F(1)}
U=pmul(B,P)
dx={(i-1,j):c*i for (i,j),c in U.items() if i>0}; dy={(i,j-1):c*j for (i,j),c in U.items() if j>0}
def integ(p):  # over (-1,1)^2
    s=F(0)
    for (i,j),c in p.items():
        if i%2==0 and j%2==0: s+=c*F(2,i+1)*F(2,j+1)
    return s
G=integ(pmul(dx,dx))+integ(pmul(dy,dy))
terms=[(2*i,2*j,c) for (i,j),c in C.items()]
def cell(x0,x1,y0,y1):
    lo=hi=F(0)
    for a,b,c in terms:
        mn=x0**a*y0**b; mx=x1**a*y1**b
        if c>0: lo+=c*mn; hi+=c*mx
        else: lo+=c*mx; hi+=c*mn
    bmin=(1-x1*x1)*(1-y1*y1); bmax=(1-x0*x0)*(1-y0*y0)
    if lo>=0: umin2=(bmin*lo)**2; umax2=(bmax*hi)**2
    elif hi<=0: umin2=(bmax*hi)**2; umax2=(bmin*lo)**2
    else: umin2=F(0); umax2=max(bmax*hi,-bmax*lo)**2 if True else 0
    Vmin=F(4)/((x1*x1+(1-y0)**2)*(x1*x1+(1+y1)**2))
    d1=x0*x0+(1-y1)**2
    Vmax=F(4)/(d1*(x0*x0+(1+y0)**2)) if d1>0 else None
    area=(x1-x0)*(y1-y0)
    lower=area*Vmin*umin2
    upper=area*Vmax*umax2 if Vmax is not None else None
    return lower,upper
target=G/4   # need lower sum over the quarter > G/4
import heapq
cells=[]
def push(x0,x1,y0,y1):
    lo,up=cell(x0,x1,y0,y1)
    gap=(up-lo) if up is not None else (x1-x0)*(y1-y0)*100
    heapq.heappush(cells,(-float(gap),x0,x1,y0,y1,lo))
n=8
for i in range(n):
    for j in range(n): push(F(i,n),F(i+1,n),F(j,n),F(j+1,n))
L=sum(c[5] for c in cells); it=0
while L<=target*F(101,100):
    g,x0,x1,y0,y1,lo=heapq.heappop(cells); L-=lo
    xm=(x0+x1)/2; ym=(y0+y1)/2
    for a,b in ((x0,xm),(xm,x1)):
        for c,d in ((y0,ym),(ym,y1)):
            lo2,_=cell(a,b,c,d); L+=lo2; push(a,b,c,d); cells.pop() if False else None
    # recompute L lazily is exact because we track it incrementally
    it+=1
    if it%5000==0: print('iter',it,'cells',len(cells),'L/target',float(L/target),flush=True)
L=sum(c[5] for c in cells)
print('G =',G,'~',float(G))
print('rigorous lower bound for int V u^2 ~',float(4*L),'(exact rational, cells:',len(cells),')')
print('Rayleigh quotient upper bound G/(4L) =',float(G/(4*L)),' < 1 :',G<4*L)
