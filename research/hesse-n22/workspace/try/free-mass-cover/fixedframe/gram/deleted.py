"""Exact physical nine-ray obstructions to two classes of fixed triple averages."""
from fractions import Fraction as F
from math import isqrt
from itertools import permutations,combinations
import sys
from pathlib import Path
import json

try:
    import fixed_tools as m
    from star_base import STAR,parameters
except ImportError:
    import importlib.util
    here=Path(__file__).resolve().parent
    spec=importlib.util.spec_from_file_location("fixed_tools",here.parent/"verify.py")
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    sys.path.insert(0,str(here.parents[2]/"joint-certificates"/"qutrit-moments"))
    from check import STAR,parameters


def multiply(a,b):
    return m.mm(lambda i,j:m.total(m.mul(a[i][k],b[k][j]) for k in range(3)))


def projector(g):
    q=sum(x*x+y*y for x,y in g)
    return m.mm(lambda i,j:m.scale(F(1,q),m.mul(g[i],m.bar(g[j]))))


def identity_weights(P):
    def coords(a):
        return [a[i][i][0] for i in range(3)]+[a[i][j][k] for i,j in ((0,1),(0,2),(1,2)) for k in (0,1)]
    M=[list(row)+[rhs] for row,rhs in zip(zip(*(coords(p) for p in P)),coords(m.eye(1)))]
    for i in range(9):
        j=next(j for j in range(i,9) if M[j][i])
        M[i],M[j]=M[j],M[i]
        d=M[i][i];M[i]=[z/d for z in M[i]]
        for j in range(9):
            if i!=j:
                k=M[j][i];M[j]=[x-k*y for x,y in zip(M[j],M[i])]
    w=[row[-1] for row in M]
    assert min(w)>0 and all(m.total(m.scale(c,p[i][j]) for c,p in zip(w,P))==m.eye(1)[i][j] for i in range(3) for j in range(3))
    return w


def run(data,reweighted=False):
    v=F(data["v"]);assert v==(F(3,4) if reweighted else F(18,25))
    alpha=(1-v)/3
    P=list(map(projector,data["rays"]))
    p=[z/3 for z in identity_weights(P)]
    A=[]
    for q,zz in zip(P,data["factors"],strict=True):
        k=m.mm(lambda i,j:m.sub((int(i==j),0),q[i][j]))
        u=multiply(k,m.unpack(zz));a=multiply(u,m.mm(lambda i,j:m.bar(u[j][i])))
        a=m.mm(lambda i,j:m.scale(F(1,data["factor_scale"]**2),a[i][j]))
        assert m.is_psd(a) and multiply(q,a)==m.eye(0)
        A.append(a)
    s=list(map(m.tr,A));assert min(s)>0
    # Shift each ordered binary lower bound by a common positive margin.
    for i,j in permutations(range(9),2):
        shift=s[i]-alpha*(2*s[i]+s[j])-F(1,100000)
        cap=m.mm(lambda a,b:m.add(m.sub(A[j][a][b],A[i][a][b]),(shift if a==b else 0,0)))
        assert m.is_psd(cap)
    assert min(v*z for z in s)>F(1,100000)
    # Compute the all-distinct average from the raw mean and every repeated draw.
    a,b,c,e,q,g,L,H,J,K=parameters(STAR)[:10]
    raw=2*c/3-4*e/9+2*q/9+2*L/3
    same=F(1,3)+2*a+8*b/9+4*H/3
    bar_s=sum(x*y for x,y in zip(p,s))
    residual=(raw-v)*bar_s
    residual+=sum(3*same*v*x**3*y for x,y in zip(p,s))
    y=[[m.tr(multiply(cost,ray)) for ray in P] for cost in A]
    for i,j in permutations(range(9),2):
        x=m.tr(multiply(P[i],P[j]))
        fx=(x-F(1,3))**2;fy=(x-F(1,3))*F(2,3)
        h=F(1,3)+2*a*x+b*(x-F(1,9))+H*(fx+2*fy)
        bX=2*(c+q)/3+2*L*x+J*fx+2*K*fy
        bY=2*(2*e+2*g*x-c-q*x)/3-2*L-J*fy-2*K*fx
        bZ=-2*(e+g)/3
        base=h-(bX+bY+2*x*bZ)/3
        # Singleton i, repeated j. Both costs annihilate their own kernel.
        cost=base*s[i]+bY*y[i][j]+(3*h-base)*s[j]-bX*y[j][i]
        restored=cost-(1-v)*h*(s[i]+2*s[j])
        residual+=3*p[i]*p[j]**2*restored
    # Independent direct sum over all 84 distinct triples.
    PP=[[multiply(i,j) for j in P] for i in P]
    overlap=[[m.tr(a) for a in row] for row in PP]
    direct=F(0)
    det_effects=[m.eye(0) for _ in P]
    det_cost=det_den=F(0)
    powered=[[F(0),F(0)] for _ in range(3)]
    def lin(*terms):
        return m.mm(lambda i,j:m.total(m.scale(c,a[i][j]) for c,a in terms))
    for triple in combinations(range(9),3):
        pair=[overlap[triple[i]][triple[(i+1)%3]] for i in range(3)]
        prod=multiply(PP[triple[0]][triple[1]],P[triple[2]])
        rr=m.total(prod[i][i] for i in range(3))[0]
        star=[(pair[i]-F(1,3))*(pair[(i-1)%3]-F(1,3)) for i in range(3)]
        h=F(1,3)+a*(sum(pair)-1)+b*(rr-F(1,9))+H*sum(star)
        raw_mats=[]
        for k0 in range(3):
            i,j,k=triple[k0:]+triple[:k0]
            raw_mats.append(lin((c+q*overlap[j][k],P[i]),(e,PP[j][k]),(e,PP[k][j]),
                          (g,multiply(PP[j][i],P[k])),(g,multiply(PP[k][i],P[j]))))
        mean=lin(*[(F(1,3),z) for z in raw_mats])
        total_cost=F(0)
        i0,j0,k0=triple
        det=1-sum(pair)+2*rr
        assert det>=0
        weight=6*p[i0]*p[j0]*p[k0]*det
        for k0 in range(3):
            i,j,k=triple[k0:]+triple[:k0]
            fx,fy,fz=star[k0:]+star[:k0]
            c0=L*(overlap[i][j]+overlap[i][k])+J*fx+K*(fy+fz)
            c1=-L*overlap[j][k]-J*fy/2-K*fx
            c2=-L*overlap[j][k]-J*fz/2-K*fx
            O=lin((1,raw_mats[k0]),(-1,mean),(c0,P[i]),(c1,P[j]),(c2,P[k]))
            identity=h-m.tr(O)/3
            total_cost+=m.tr(multiply(A[i],O))+identity*s[i]
            slot=lin((1,O),(identity,m.eye(1)))
            assert m.is_psd(slot) and m.tr(slot)==3*h
            det_effects[i]=lin((1,det_effects[i]),(weight,slot))
        i,j,k=triple
        direct+=6*p[i]*p[j]*p[k]*((1-v)*h*(s[i]+s[j]+s[k])-total_cost)
        det_den+=weight*h*(s[i]+s[j]+s[k])
        det_cost+=weight*total_cost
        for power,stats in enumerate(powered,2):
            factor=weight*det**(power-1)
            stats[0]+=factor*total_cost
            stats[1]+=factor*h*(s[i]+s[j]+s[k])
    assert direct==residual
    if reweighted:
        assert min(s)>0 and min(p)<F(8,100)<F(14,100)<max(p)
        assert residual < -F(1,10**5)
        assert (1-v)*det_den-det_cost < -F(1,10**5)
        print("At 3/4 the common physical tuple defeats both distinct-draw and determinant STAR averages by more than 1e-5 in unnormalized surplus.")
        # Every fixed default has the same pair plane cost and default projector I/3;
        # the least-trace label maximizes the surplus.
        scale=10**12
        plane_lower=F(0)
        for i,j in permutations(range(9),2):
            rad=1-overlap[i][j]
            upper=F(isqrt(rad.numerator*scale**2//rad.denominator)+1,scale)
            assert upper**2>=rad and y[i][j]>=0
            plane_lower+=3*p[i]*p[j]*y[i][j]*(1-upper)/2
        polar_surplus_upper=alpha*(2*bar_s+min(s))-min(s)/3-plane_lower
        assert polar_surplus_upper < -F(99,10**5)
        print("All fixed defaults also fail for the volume-weighted pair-polar law, surplus below -99/100000.")
        gain2=1-powered[0][0]/powered[0][1]
        assert gain2>F(7644,10000)
        print("Squared-determinant STAR passes the same tuple at 7644/10000.")
    else:
        assert 1-det_cost/det_den>F(8055,10000)
        assert m.contains([m.trace_det_parameters(z,w) for z,w in zip(det_effects,data["rays"])],F(7667,10000))
        robust=min(m.robust_ball(z,w,F(1,12)) for z,w in zip(det_effects,data["rays"]))
        assert robust>62000
        print("Determinant-reweighted STAR: original adverse tuple passes at .8055; every complementary cost on its kernels passes .7667.")
        print("At .75 the independent projector-radius certificate is",F(robust,10**6))
        assert residual < -F(1,100000)
    basis=list(map(projector,data["basis"]))
    assert all(m.total(z[i][j] for z in basis)==m.eye(1)[i][j] for i in range(3) for j in range(3))
    ids=data["labels"]
    total_cost=sum(m.tr(multiply(A[i],z)) for i,z in zip(ids,basis,strict=True))
    score=1-3*total_cost/sum(s[i] for i in ids)
    threshold=F(9374 if reweighted else 9313,10000)
    assert score>threshold
    print("All 9 Gaussian-rational labels are independent, positive, and normalized.")
    print("All 72 binary and 9 constant patterns strictly fail at",v,"with cost margin above 1e-5.")
    print("The actual ONB on labels",ids,"passes at",threshold)


if __name__=="__main__":
    assert __debug__
    for filename,reranked in (("deleted_tuple.json",False),("reweighted_tuple.json",True)):
        run(json.loads(Path(__file__).with_name(filename).read_text()),reranked)
