"""Check the spectral trace and multiplier coefficients on an explicit frame modulo 65537."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from angles import p,inv,vector,overlap
from itertools import permutations
from math import prod
from fractions import Fraction as Q
def mod(q):
    y=Q(q)
    return y.numerator*inv(y.denominator)%p
def check(data):
    n=data['contacts']
    assert 6<=n<=9
    # Weighted union of two orthonormal bases, with the last column split.
    t=vector((-2,1,3,-4,2))
    E=[[[int(k==j) for k in range(3)]]*2 for j in range(3)]
    def refl(j):
        return [[(int(i==j)-2*t[h][i]*t[1-h][j])%p for i in range(3)] for h in range(2)]
    v=E+[refl(0),refl(1)]+[refl(2)]*(n-5)
    u=[mod(Q(6,5))]*3+[mod(Q(9,5))]*2+[mod(Q(9,5*(n-5)))]*(n-5)
    g=[[overlap(a,b) for b in v] for a in v]
    assert all(g[i][i]==1 for i in range(n))
    assert all((sum(g[i][k]*u[k]*g[k][j] for k in range(n))-3*g[i][j])%p==0 for i in range(n) for j in range(n))
    s=[(i+2)**2 for i in range(n)]
    h=[i+1 for i in range(n)]
    obj=r.Proof(data)
    obj.spectrum()
    def direct(channel,W):
        z=0
        for e,arr in channel.items():
            for iq in permutations(range(n),3):
                val=prod(pow(u[j],k,p) for j,k in zip(iq,e))%p
                for i,M in enumerate(arr):
                    for (a,b,x),c in M.items():
                        assert a==b==-1
                        z+=val*W[iq[i]]*c*(prod(g[iq[y//4]][iq[y%4]] for y in x)%p)
        # Re-evaluate separately by exponent to handle the sorting multiplicity.
        return z%p
    def total(channel,W):
        return sum(direct({e:ar},W)*inv(len(r.sortings(e)[1])) for e,ar in channel.items())%p
    actual=(total(obj.C,s)+total(obj.H,h))*inv(obj.mult)%p
    w=sum(ui*(t-(1-mod(obj.cap))*y) for ui,t,y in zip(u,h,s))%p
    d=data['rad']
    z=0
    it=iter(data['average'])
    for k in range(d+1):
        for a,b in ([(0,0),(1,0),(1,1)] if d else [(0,0)]):
            c=next(it)
            for i,j in permutations(range(n),2):
                x=g[i][j]*g[j][i]%p
                z+=c*u[i]**a*u[j]**b*x**k*(1-x)**(d-k)
    assert (z*w*(n-2)-actual)%p==0
    print("centred terms and global multipliers match",actual)
    for i in range(3):
        for a,b in [(-1,-1)]+[(a,b) for a in range(3) for b in range(3)]:
            y=r.Proof(data)
            e=(3,2,1)
            y.drift(e,i,(a,b,()),1)
            mu=sum(c*prod(g[z//4][z%4] for z in x) for (_,_,x),c in y.H[e][i].items())
            assert (mu-(2 if a<0 else g[b][a]-g[b][i]*g[i][a]))%p==0
    print("30 drift substitutions")
    print("PASS")
if __name__=="__main__":check(r.read(sys.argv[1]))
