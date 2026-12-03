"""Check the cost-dependent spare label and the universal ququart visibility."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json
from pathlib import Path
import sys
from zipfile import ZipFile, is_zipfile

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if is_zipfile(sys.argv[0]):
    from star_reference import parameters, QUQUART, positive_polynomial, check, minors, binverse
    with ZipFile(sys.argv[0]) as z:
        tangents = json.loads(z.read("spare_tangents.json"))
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"joint-certificates/qutrit-moments"))
    from check import parameters, QUQUART, positive_polynomial, check, minors, binverse
    tangents = json.loads(Path(__file__).with_name("spare_tangents.json").read_bytes())


def collision_bounds(x, ratio, za, zb, v, par):
    _,_,_,diag,off,h,_ = minors(par, F(1), x, F(0), F(1), ambient=4)
    d0,ell,d2 = diag
    da = (1-x)*d0+x*d2-2*x*(1-x)*off[1][0]
    alpha = (1-v)/4
    single = ell-alpha*(3*h+ell)+za*(da-ell)
    repeated = 3*h-ell-alpha*(9*h-ell)+zb*(ell-d2)
    old = v*(ratio*par[12]+par[10]+par[11]*x)
    return old, ratio*single+repeated


def halves(values):
    # de Casteljau subdivision in the Bernstein basis.
    left, right = [], []
    while values:
        left.append(values[0])
        right.append(values[-1])
        values = [(a+b)/2 for a,b in zip(values,values[1:])]
    return left, list(reversed(right))


def certify_policy(par, v, policy):
    aa,bb,cc,ee = policy
    R = 4/(1-v)-3
    deg = 4
    samples = [F(i,deg) for i in range(deg+1)]
    inv = binverse(deg)
    constraints = []
    for ratio,za,zb in product((1/R,R), (0,1), (0,1)):
        pairs = []
        for x in samples:
            base, whole = collision_bounds(x,ratio,za,zb,v,par)
            line = aa*ratio+bb+cc*x+ee*zb*(1-x)
            pairs.append((base-line, whole-line))
        coeff = [[sum(a*b for a,b in zip(row,values)) for row in inv]
                 for values in zip(*pairs)]
        constraints.append(coeff)
    def visit(branch, depth):
        low, high = F(0), F(1)
        for old,whole in branch:
            for a,b in zip(old,whole):
                if a == b:
                    if a < 0:
                        high = -1
                elif b > a:
                    low = max(low,-a/(b-a))
                else:
                    high = min(high,-a/(b-a))
        if low <= high:
            return 1
        assert depth < 32, "An oriented-collision interval did not close"
        pairs = [(halves(old), halves(whole)) for old,whole in branch]
        return sum(visit([(c[i],d[i]) for c,d in pairs], depth+1) for i in (0,1))
    count = visit(constraints,0)
    print(f"Oriented collision policy checked on {count} rational intervals.")
    
    
def verify_bound(par, v, N):
    data = tangents[str(N)]
    policy = [F(z,10**9) for z in data["policy"]]
    certify_policy(par,v,policy)
    aa,bb,cc,ee = policy
    a,b,c,e,f,g,L,H,J,K,m,j,u,tilt,kap = par
    w = c/2-e/4+f/8+3*L/8+3*kap/32
    same = F(1,3)+9*a/4+15*b/16+27*H/16
    A = 3*(same-m-j-u)
    B = 3*(m+j/4)
    R = 4/(1-v)-3
    alpha = (1-v)/4
    k = F(1,3)-alpha
    gain = 9*kap/8
    assert len(data["cells"]) == 10
    edges = [1/R+(1-1/R)*i/10 for i in range(11)]
    count = 0
    for low,high,row in zip(edges,edges[1:],data["cells"]):
        T0,T1,T2,beta,eta,mix = [F(n,10**9) for n in row]
        assert min(beta,eta) >= 0 and 0 <= mix <= 1
        for n in (low, high):
            switch = 3*k*(1-n)
            assert 0 <= switch <= 1-n/4
            for s,t in product((n,R*n),(0,switch,1-n/4)):
                bounds = [max(0,k*(1-n)-t/3),(1-t)/3+alpha*(R*n-1)]
                assert 0 <= bounds[0] <= bounds[1]
                for x in bounds:
                    def lower(p):
                        ins = p*p*(3*k*(s-1)+t+3*x)
                        recovered = (1-beta-eta)*p*x+beta*v*(1-n)/(4*N)+eta*ins
                        old = 3*v*u*p*p+v*s*(A*p**3+B*p*p)
                        new = 3*aa*p*p+s*((3*bb+3*(cc+ee)/4)*p*p+3*(v*same-aa-bb-cc)*p**3)
                        return ((w-v)/N+old+mix*(new-old)
                                +gain*recovered-T0*(p-F(1,N))
                                -T1*(p*s-F(1,N))-T2*(p*t-F(1,4*N)))
                    positive_polynomial(lower, 3, F(0), F(1,4))
                    count += 1
    print(f"All {count} adaptive spare-label cubics strictly positive.")
    print(f"All physical ququart contacts with at most {N} rays pass at {v}.")


if __name__ == "__main__":
    par = parameters(QUQUART)
    check(par, F(5669,10000), True, 4)
    for N,v in [(6,F(131,200)),(8,F(5,8)),(10,F(61,100)),(12,F(3,5)),(16,F(59,100))]:
        verify_bound(par,v,N)
    print("Every finite complex ququart POVM is projectively simulable at 59/100 = 0.59.")
    w = F(7,10)
    sqrt3_upper = F(173205081,100000000)
    assert sqrt3_upper**2 > 3
    A = 1-w+3*w*w
    B_lower = 3-4*sqrt3_upper/5
    d_upper = (9*w-4)/5-B_lower*(1-w)**2/(3*A)
    assert d_upper < 4 and (4*w-d_upper)/(4-d_upper) > F(66361698,10**8)
    print("The sharp-flag transfer at qutrit visibility 0.70 exceeds 0.66361698.")
