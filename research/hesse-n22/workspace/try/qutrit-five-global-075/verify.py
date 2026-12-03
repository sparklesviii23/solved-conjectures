"""Verify direct aggregate simulability and the case-63 physical neighborhood."""
from fractions import Fraction as F
import itertools,json,sys,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
raw=json.loads((root/'case63.json').read_text())
assert raw['i']==63
def cmul(a,b):
    x,y=a;s,t=b
    return x*s-y*t,x*t+y*s
def bar(a):return a[0],-a[1]
def pd(A):
    a,b,c=A[:3];x,y,z=[A[k:k+2] for k in (3,5,7)]
    sq=lambda p:p[0]**2+p[1]**2
    assert a>0 and a*b>sq(x) and a*b*c+2*cmul(cmul(x,z),bar(y))[0]>a*sq(z)+b*sq(y)+c*sq(x)
def norm(A):
    rows=list(map(abs,A[:3]))
    for k,(i,j) in enumerate(itertools.combinations(range(3),2)):
        x,y=A[3+2*k:5+2*k];rows[i]+=abs(x)+abs(y);rows[j]+=abs(x)+abs(y)
    return max(rows)
unit=10**10
I=[1]*3+[0]*6
records=json.loads((root/'primal.json').read_text())
if 'badslot' in sys.argv:records[0][2][0]=-1
agg=[[0]*9 for i in range(5)]
total=0
for labels,m,s,t in records:
    assert m>0 and len(labels)==3 and all(i in range(5) for i in labels)
    total+=m
    slots=[[u[0],u[1],unit-u[0]-u[1],*u[2:]] for u in (s,t)]
    slots.append([a*unit-b-c for a,b,c in zip(I,*slots)])
    for i,Z in zip(labels,slots):
        pd(Z)
        for k,z in enumerate(Z):agg[i][k]+=m*z
r=[[(F(x),F(y)) for x,y in row] for row in raw['frame']]
E=[[sum(x*x for x in z) for z in row]+[q for i,j in itertools.combinations(range(3),2) for q in cmul(row[i],bar(row[j]))] for row in r]
assert norm([sum(v)-i for v,i in zip(zip(*E),I)])<F(1,10**12)
w=F('.79845874');u=F('.708')
for v,radius in [(F('.79837'),F(1,10**10)),(F(3,4),F(1,60))]:
    if 'overreach' in sys.argv:v=F('.81')
    assert v<w
    alpha=v/w
    for A,M in zip(E,agg):
        c=sum(A[:3])
        err=norm([F(k,total*unit)-w*z-(1-w)*c*b/3 for k,z,b in zip(M,A,I)])
        assert (1-alpha)*c/3 > (2*v/u-1)*radius*c+alpha*(2/u-1)*err
    print('EXACT_CASE63',v,'relative effect radius',radius)
