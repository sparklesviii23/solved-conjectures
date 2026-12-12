"""Exact Hesse test for the fixed ternary and binary average."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cert
from cert import ROOT,gram,I,norm,rot,back,yx,F,json,gzip
from model import G,P
from itertools import permutations
with gzip.open(ROOT/'p725.gz') as f:data=json.load(f)
v=F(data['v']);assert v==F(29,40)
cert.check(data['x'],data['D'],v)
it=iter(data['x'][36:])
T=gram(it,10).sym()
B=gram(it,10)
U=T+T.perm(rot)+T.perm(back)
h=F(norm(T.tr()*3-U.tr())+(U*3-I*U.tr()).bound(),9)
Tp=T+I*((U.tr()-T.tr()*3)*F(1,9))-(U*3-I*U.tr())*F(1,9)+I*h
W=B.perm(yx)
# Total effect for label X before offset. Multiplicity two for repeated labels.
E=Tp+(W-B+I*B.tr()).sym()
assert Tp.tr()==U.tr()*F(1,3)+3*h
cost=(E.tr()-E.c-sum((G[0,i]*t*G[j,0] for (i,j),t in E.B.items()),P()))*F(1,2)
# Ray i is a cyclic shift of (0,1,-omega^k)/sqrt(2). For i != j
# the inner product equals -omega^phase(i,j)/2.
def phase(i,j):
    a,k=divmod(i,3);b,l=divmod(j,3)
    if a==b:return (k-l)%3
    return (-k if (b-a)%3==1 else l)%3
def evaluate(p,i,j,k):
    ab,bc,ca=phase(i,j),phase(j,k),phase(k,i)
    return sum(c*(-F(1,2))**degree*(1 if (x*ab+y*bc+z*ca)%3==0 else -F(1,2))
               for c,degree,x,y,z in p)
def prepare(p):
    for key,c in p.items():
        a,b,d,e,f,g=[(key>>(4*i))&15 for i in range(6)]
        yield c,a+b+d+e+f+g,a-b,d-e,f-g
C=list(prepare(cost));R=list(prepare(E.tr()))
c=t=F(0)
for i,j,k in permutations(range(9),3):
    c+=evaluate(C,i,j,k)
    t+=evaluate(R,i,j,k)
assert t>0
zero=1-3*c/t
print('fixed average zero',zero,'approximation',float(zero))
print('positive at 29/40',zero>v,'positive at 3/4',zero>F(3,4))
assert F(29,40)<zero<F(3,4)
