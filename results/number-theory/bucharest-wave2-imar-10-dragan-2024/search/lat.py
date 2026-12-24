import sys
from gen import out, relabel
def lattice(L, r2):
    S=[(a,b) for a in range(-4,5) for b in range(-4,5) if 0<a*a+b*b<=r2]
    V=[(x,y) for x in range(L) for y in range(L)]; P=set(V)
    E=[(p,(p[0]+a,p[1]+b)) for p in V for a,b in S if (p[0]+a,p[1]+b) in P]
    return relabel(V,E)
if __name__=="__main__":
  for r2 in [1,2,5,10]:
    for L in [4,6,8,10,12,14]:
        out(f"lat_r2={r2}_L{L}",*lattice(L,r2))
