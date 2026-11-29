from fractions import Fraction as F
from itertools import product

def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def plus(A,B):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
def trans(A): return list(map(list,zip(*A)))
def tr(A): return sum(A[i][i] for i in range(len(A)))
def det3(A):
    a,b,c=A[0];d,e,f=A[1];g,h,i=A[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
K0=[[F(3,5),0],[0,F(4,5)]]
R=[[F(3,5),-F(4,5)],[F(4,5),F(3,5)]]
K1=mm(R,[[F(4,5),0],[0,F(3,5)]])
K=[K0,K1]
assert plus(mm(trans(K0),K0),mm(trans(K1),K1))==[[1,0],[0,1]]
rho=[[F(1,2)]*2 for _ in range(2)]
def p(w):
    A=rho
    for a in w:
        B=K[int(a)]
        A=mm(mm(B,A),trans(B))
    return tr(A)
pre=("", "0", "00")
suf=("", "0", "10")
assert det3([[p(u+v) for u in pre] for v in suf])!=0
for n in range(6):
    for w in product('01',repeat=n):
        s=''.join(w)
        assert p(s)>=0 and p(s)==p(s+'0')+p(s+'1')
cyc=('001','010','100')
def pc(w):
    return F(sum((v*((len(w)+2)//3))[:len(w)]==w for v in cyc),3)
H=[[pc(u+v) for u in cyc] for v in cyc]
assert H==[[F(i==j,3) for j in range(3)] for i in range(3)]
print("Exact completeness, both rank-three witnesses, and 63 prefix checks passed.")
