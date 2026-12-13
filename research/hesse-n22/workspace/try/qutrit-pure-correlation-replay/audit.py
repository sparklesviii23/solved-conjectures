"""Second scalar cover. No distinct-weight balancing lemma, no root rounding."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Assertions required')
def cover(m,B,U):
    # For 5 use the exact square and an upper enclosure on U
    K=Q(2) if m==5 else 9*U*U/4
    q=Q((m-1)*(m-2),m*m)
    def certified(l,r,u,v):
        # d=1/2-b in [l,r], f in [u,v]
        if r<=Q(1,2)-B:
            if v*(1-B)<l*(1-2*B+3*B*l/2):return True
        D=(Q(1,2)-r)*(l*l+u/2)
        c=27*D-6*v
        if c<=0:return False
        rhs=K-Q(7,4)-7*u/2+(1-6*u)*D/(4*c)
        return rhs<0 or 72*(1-U)*D>q*rhs*rhs
    l=Q(7,100);s=Q(1,2)-B;r=Q(1,3)
    boxes=[(a,b,Q(0),Q(1,8)) for a,b in [(l,s),(s,r)]]
    count=0
    while boxes:
        l,r,u,v=boxes.pop()
        count+=1
        if certified(l,r,u,v):continue
        assert count<50000 and r-l>Q(1,10**8)
        x=(l+r)/2;y=(u+v)/2
        boxes.extend((p,q1,i,j) for p,q1 in [(l,x),(x,r)] for i,j in [(u,y),(y,v)])
    print("PASS support",m,"boxes",count)
for m,b,v in [(5,3410,94281),(6,3398,94190),(7,3376,94030),(8,3360,93910)]:
    cover(m,Q(b,10000),Q(v,100000))
