"""cap.py: continuum model K=[0,R]^2, d(p,q)=ceil|p-q|. Check the cap quadruple of answer.md Prop C
(lower bound mu(lam) >= R/(2(lam+1)) - 2) with exact rational-free float arithmetic and margins."""
import math
def ceil_d(p,q): return math.ceil(math.dist(p,q)-1e-12)
print("R lam L a  d(u,v)+d(v,w)=d(u,w)  d(v,w)+d(w,x)=d(v,x)  defect  R/(2(lam+1))-2  upper 4+2D/lam  inbox")
for R in (100,1000,10000):
    for lam in (1,2,4,9,19):
        L=lam+1; a=(R-L)//2; c=1-1/(2*L); s=math.sqrt(1-c*c)
        v=(0.0,0.0); w=(float(L),0.0); u=(-a*c,-a*s); x=(L+a*c,-a*s)
        xs=[p[0] for p in (u,v,w,x)]; ys=[p[1] for p in (u,v,w,x)]
        inbox = (max(xs)-min(xs)<=R) and (max(ys)-min(ys)<=R)
        b1 = ceil_d(u,v)+ceil_d(v,w)==ceil_d(u,w); b2 = ceil_d(v,w)+ceil_d(w,x)==ceil_d(v,x)
        # margins: |uw| must exceed a+L-1 by a safe amount
        m1 = math.dist(u,w)-(a+L-1)
        K = ceil_d(u,v)+ceil_d(v,w)+ceil_d(w,x)-ceil_d(u,x)
        D = math.ceil(math.sqrt(2)*R)
        print(R,lam,L,a,b1,b2,K, round(R/(2*(lam+1))-2,2), round(4+2*D/lam,1), inbox, "margin",round(m1,3))
