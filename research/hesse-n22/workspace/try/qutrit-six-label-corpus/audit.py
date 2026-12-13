"""Second check. Use ambient Hermitian matrices in place of compressed eigenvalues."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from verify import *
def lift(q,M,r):
    # Seek F / tr F <= (A/D) I + lambda(P-(r/D)^2 I).
    # If preferred, use any b >= ||Q F P||/tr(F) * D.
    b=upper(q,M)[1]
    h=sum(map(abs2,q))
    t=tr(M)
    H=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        (x,y),(z,w)=q[i],q[j]
        H.append((x*z+y*w,y*z-x*w))
    P=list(map(abs2,q))+[x for x,y in H]+[y for x,y in H]
    L=[(A*D-(r+b)*r)*t*r*h*int(i<3)+D*D*(r+b)*t*u-D*D*r*h*v for i,(u,v)in enumerate(zip(P,M))]
    pd(L)
def check_lift():
    n=0
    R=rays(src)
    for ix,g,B,T in load("effects.json.gz")+load("extras.json.gz"):
        F=collect(len(g),B,T)
        for j,M in zip(g,F):
            assert tr(M)>0
            lift(R[ix][j],M,949212)
            n+=1
    assert 3*(949212*10**4+1)*350<10**14
    print("uniform radius 949212/10^10, ambient positive definite tests",n)
    print("PASS")
if __name__=="__main__":check_lift()
