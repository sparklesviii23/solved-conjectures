"""Independent checks for finite arithmetic, bounds and branch controls."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import align as a
from fractions import Fraction as Q
import random
from boxes import *
if not __debug__:raise ValueError('Run without -O')
assert a.eps.l*5000000<=S<=a.eps.h*5000000
assert a.goal.l*400<=7*S<=a.goal.h*400
assert a.threshold.l*500<=253*S<=a.threshold.h*500
rng=random.Random(301)
def inside(z,y):
    assert Q(z.l,S)<=y<=Q(z.h,S)
for _ in range(500):
    l,u=sorted(rng.randrange(-3*S,3*S) for i in range(2))
    b,d=sorted(rng.randrange(1,3*S) for i in range(2))
    x=B(l,u);y=B(b,d)
    q=Q(b,S);z=root(y)
    assert Q(z.l,S)**2<=q<=Q(d,S)<=Q(z.h,S)**2
    for v in [Q(l,S),Q(l+u,2*S),Q(u,S)]:
        for w in [q,Q(d+b,2*S),Q(d,S)]:
            for p,r0 in [(x+y,v+w),(x-y,v-w),(x*y,v*w),(x/y,v/w),
                         (x.sq(),v*v),(abs(x),abs(v)),(high(x,y),max(v,w)),(low(x,y),min(v,w))]:
                inside(p,r0)
print('4500 rational test pairs, eight operations and 500 square-root enclosures PASS')
# Recheck with an unrelated subdivision. Rejected boxes are fully covered by their two children.
def cover(l,h,n=0):
    try:a.far(B(l,h))
    except Wide:
        if n>25:raise
        t=l+(h-l)*9//20
        return cover(l,t,n+1)+cover(t,h,n+1)
    return 1
m=a.threshold.l
print('alternate covering boxes',sum(cover(m+(S-m)*j//31,m+(S-m)*(j+1)//31) for j in range(31)))
for x,h in [(B(1)/2,a.eps),(a.threshold,B(1)/10000)]:
    try:a.far(x,h)
    except Wide as e:print('outside control rejected:',e.args[0])
    else:raise ValueError('missing failure')
print('PASS')
