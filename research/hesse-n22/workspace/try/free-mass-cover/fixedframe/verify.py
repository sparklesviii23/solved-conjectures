"""Check free-mass qutrit covers with complex integer arithmetic. Stdlib only."""
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZERO=(0,0)


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def bar(x):
    return x[0],-x[1]


def scale(c,x):
    return c*x[0],c*x[1]


def sub(x,y):
    return x[0]-y[0],x[1]-y[1]


def total(entries):
    z=ZERO
    for x in entries:
        z=add(z,x)
    return z


def mm(f):
    return [[f(i,j) for j in range(3)] for i in range(3)]


def eye(k):
    return mm(lambda i,j: (k if i==j else 0,0))


def unpack(v):
    assert len(v)==9
    return mm(lambda i,j: tuple(v[3*i+j]))


def tr(a):
    x=total(a[i][i] for i in range(3))
    assert x[1]==0
    return x[0]


def adj(a):
    def cofactor(i,j):
        x,y=[k for k in range(3) if k!=j]
        u,v=[k for k in range(3) if k!=i]
        return scale((-1)**(i+j),sub(mul(a[x][u],a[y][v]),mul(a[x][v],a[y][u])))
    return mm(cofactor)


def is_psd(a):
    assert all(a[i][j]==bar(a[j][i]) for i in range(3) for j in range(3))
    if any(a[i][i][0]<0 for i in range(3)):
        return False
    c=adj(a)
    if any(c[i][i][0]<0 or c[i][i][1]!=0 for i in range(3)):
        return False
    det=total(mul(a[0][j],c[j][0]) for j in range(3))
    return det[0]>=0 and det[1]==0


def quadratic(x,a):
    val=total(mul(mul(bar(x[i]),a[i][j]),x[j]) for i in range(3) for j in range(3))
    assert val[1]==0
    return val[0]


def trace_det_parameters(f,g):
    q=sum(x*x+y*y for x,y in g)
    assert q>0
    t=tr(f)
    u=q*t-quadratic(g,f)
    z=quadratic(g,adj(f))
    return q,t,u,z


def contains(params,v):
    # Check Tr and det of alpha*t*I - compression(F,P^perp).
    w=(1-v)/3
    a,b=w.numerator,w.denominator
    for q,t,u,z in params:
        if 2*a*t*q<b*u or a*a*t*t*q-a*b*t*u+b*b*z<0:
            return False
    return True


def robust_ball(F,ray,alpha):
    """Rational projector-radius test using the off-diagonal block of F/tr F."""
    q,t,u,z=trace_det_parameters(F,ray)
    if t==0:
        return 1000000
    a_p=Fraction(q*t-u,q*t)
    F2=mm(lambda i,j: total(mul(F[i][k],F[k][j]) for k in range(3)))
    cross_sq=Fraction(quadratic(ray,F2),q*t*t)-a_p*a_p
    assert cross_sq>=0
    lo,hi=-1,10**10
    while hi-lo>1:
        k=(hi+lo)//2
        if contains([(q,t,u,z)],1-3*Fraction(k,10**10)):
            hi=k
        else:
            lo=k
    leakage=Fraction(hi,10**10)
    lo,hi=0,1000001
    while hi-lo>1:
        k=(hi+lo)//2
        r=Fraction(k,10**6)
        diff=alpha-leakage-max(0,a_p-leakage)*r*r
        if diff>=0 and diff*diff>=4*r*r*cross_sq:
            lo=k
        else:
            hi=k
    return lo


def physical_radius(F,g,ray_scale,total_mass,mix,target):
    """Radius in per-effect operator norm around unwhitened exact integer data."""
    base=Fraction(1,4)
    assert 0 < mix < 1 and base < target
    denominator=ray_scale*ray_scale
    centers=[]
    for effect,ray in zip(F,g):
        trace=tr(effect)
        q=sum(x*x+y*y for x,y in ray)
        shift=(base-target)*total_mass*q+denominator*mix*(1-base)*trace
        centers.append(mm(lambda i,j: add(add(scale(3*target*total_mass,mul(ray[i],bar(ray[j]))),
                      scale(-3*denominator*mix,effect[i][j])),(shift if i==j else 0,0))))
    lo,hi=0,1000001
    while hi-lo>1:
        k=(lo+hi)//2
        step=3*total_mass*denominator*(2*target-base)*Fraction(k,10**6)
        if all(is_psd(mm(lambda i,j: sub(a[i][j],(step if i==j else 0,0)))) for a in centers):
            lo=k
        else:
            hi=k
    return lo


def check_exact_input(data, reference_rays, effects, total_mass):
    ref=data["physical_reference"]
    vis=Fraction(ref["visibility"])
    mass=Fraction(ref["mixture_millionths"],10**6)
    white=Fraction(1,4)
    assert white<vis<1 and 0<mass<1
    weights=[Fraction(n,d) for n,d in ref["weights"]]
    assert len(weights)==len(reference_rays)==len(effects) and min(weights)>0
    normalized=[]
    for c,ray,approximate in zip(weights,reference_rays,effects):
        norm=sum(x*x+y*y for x,y in ray)
        effect=mm(lambda i,j: scale(c/norm,mul(ray[i],bar(ray[j]))))
        normalized.append(effect)
        sim=mm(lambda i,j: scale(Fraction(1,total_mass),approximate[i][j]))
        scalar=((white-vis)*c+mass*(1-white)*tr(sim))/3
        residual=mm(lambda i,j: add(sub(scale(vis,effect[i][j]),scale(mass,sim[i][j])),
                                    (scalar if i==j else 0,0)))
        assert is_psd(residual)
    assert mm(lambda i,j: total(e[i][j] for e in normalized))==eye(1)
    print(f"  Exact original physical input {ref['file']} passes at {vis}.")


def check_data(data,reference_rays=None):
    den=data["scale"]
    g=data["rays"]
    n=len(g)
    assert den>0 and len(g)>0 and all(len(row)==3 for row in g)
    # The stored center admits an exact physically scalable neighbor by whitening.
    # Gershgorin bounds the defect ||sum |g><g|/ray_scale^2-I||.
    rd=data["ray_scale"]
    gram=mm(lambda i,j: total(mul(x[i],bar(x[j])) for x in g))
    rows=[sum(abs(gram[i][j][0]-(rd**2 if i==j else 0))+abs(gram[i][j][1]) for j in range(3)) for i in range(3)]
    assert max(rows)*10**7<rd*rd
    F=[eye(0) for _ in g]
    weight_sum=0
    for atom in data["patterns"]:
        labels=atom["labels"]
        weight=atom["weight"]
        assert len(labels)==3 and all(0<=i<n for i in labels) and weight>0 and len(atom["slots"])==2
        weight_sum+=weight
        x,y=map(unpack,atom["slots"])
        z=mm(lambda i,j: sub(sub((den if i==j else 0,0),x[i][j]),y[i][j]))
        for a,i in zip([x,y,z],labels):
            assert is_psd(a)
            assert tr(a)==den
            F[i]=mm(lambda j,k: add(F[i][j][k],scale(weight,a[j][k])))
    assert all(total(a[i][j] for a in F)==eye(den*weight_sum)[i][j] for i in range(3) for j in range(3))
    if "physical_reference" in data:
        if reference_rays is None:
            path=HERE/"gram"/data["physical_reference"]["file"]
            reference_rays=json.loads(path.read_text())["rays"]
        check_exact_input(data,reference_rays,F,den*weight_sum)
    params=[trace_det_parameters(f_i,g_i) for f_i,g_i in zip(F,g)]
    lo=0
    hi=1000001
    while hi-lo>1:
        mid=(lo+hi)//2
        if contains(params,Fraction(mid,10**6)):
            lo=mid
        else:
            hi=mid
    v=Fraction(lo,10**6)
    assert v>Fraction(793129,10**6) and contains(params,v)
    target=Fraction(793129,10**6)
    radius=min(robust_ball(a,x,(1-target)/3) for a,x in zip(F,g))
    assert radius>=1
    # Whitening moves unit projectors less than 2e-7 in operator norm.
    print(f"{data['name']:14} {len(data['patterns']):3} patterns, center v >= {lo}/1000000, independent ray radius {radius}/1000000 at {target}")
    if "mix_millionths" in data:
        mix=Fraction(data["mix_millionths"],10**6)
        rad=physical_radius(F,g,rd,den*weight_sum,mix,target)
        assert rad>2
        # A higher target with a fixed small uniform operator ball around the input.
        sharp=Fraction(int(target/mix*10**5)-10,10**5)
        if "physical_reference" in data:
            sharp=Fraction(data["physical_reference"]["visibility"])-Fraction(1,1000)
        sharp_rad=physical_radius(F,g,rd,den*weight_sum,mix*sharp/target,sharp)
        assert sharp_rad>=1
        print(f"  actual POVMs within {rad}/1000000 per effect pass {target}, within {sharp_rad}/1000000 pass {sharp}")
    return lo,radius


def compare(data,ref,coverage):
    """Separate a direct physical-input threshold from its fixed-kernel cost test."""
    from itertools import combinations_with_replacement
    W=list(map(unpack,data["W"]))
    rd=ref["ray_scale"]
    den=data["scale"]
    assert len(W)==9
    assert all(w[i][j]==bar(w[j][i]) for w in W for i in range(3) for j in range(3))
    required=set(combinations_with_replacement(range(9),3))
    ceilings=[]
    for row in data["roofs"]:
        S=tuple(row["S"])
        required.remove(S)
        y=unpack(row["Y"])
        for i,t in zip(S,row["t"],strict=True):
            mat=mm(lambda j,k: sub(add(y[j][k],(t if j==k else 0,0)),W[i][j][k]))
            assert is_psd(mat)
        ceilings.append(Fraction(tr(y)+sum(row["t"]),den))
    assert not required
    v=Fraction(821,1000)
    score=Fraction(0)
    slope=Fraction(0)
    lipschitz=Fraction(0)
    for w,g in zip(W,ref["rays"],strict=True):
        trace=sum(x*x+y*y for x,y in g)
        score+=(v*quadratic(g,w)+(1-v)*trace*tr(w)/3)/(den*rd*rd)
        slope+=(quadratic(g,w)-Fraction(trace*tr(w),3))/(den*rd*rd)
        lipschitz+=Fraction(3*max(sum(abs(x)+abs(y) for x,y in row) for row in w),den)
    radius=Fraction(1,10**6)
    surplus=score-radius*lipschitz-max(ceilings)
    assert surplus>Fraction(1,10000)
    # The exact physical WH central effects use the same phase convention as the data.
    low=Fraction(1732050807568877,10**15)
    high=low+Fraction(1,10**15)
    assert low*low<3<high*high
    seed=[0,4,5]
    for idx,g in enumerate(ref["rays"]):
        shift,phase=divmod(idx,3)
        def entry(i,j):
            exponent=phase*(i-j)%3
            factor=Fraction(seed[(i-shift)%3]*seed[(j-shift)%3],123)
            re=factor if not exponent else -factor/2
            sc=0 if not exponent else (1 if exponent==1 else -1)*factor/2
            z=mul(g[i],bar(g[j]))
            return abs(Fraction(z[0],rd*rd)-re)+max(abs(Fraction(z[1],rd*rd)-sc*b) for b in (low,high))
        assert max(sum(entry(i,j) for j in range(3)) for i in range(3))<Fraction(1,10**9)
    sharp=Fraction(817845,10**6)
    assert score+(sharp-v)*slope-Fraction(1,10**9)*lipschitz-max(ceilings)>Fraction(1,10**6)
    assert ref["rays"]==coverage["rays"]
    # If ||R_i-E_i^{WH}||<1e-9 and E_i^{WH}=P_i/3, each normalized
    # ray moves <1e-8. Test that entire ball directly in the compressed mixture.
    phys=coverage["patterns"]
    mats=[eye(0) for _ in range(9)]
    D=coverage["scale"]
    for r in phys:
        x,y=map(unpack,r["slots"])
        z=mm(lambda i,j: sub(sub((D if i==j else 0,0),x[i][j]),y[i][j]))
        for i,b in zip(r["labels"],[x,y,z],strict=True):
            mats[i]=mm(lambda j,k:add(mats[i][j][k],scale(r["weight"],b[j][k])))
    higher=Fraction(1647,2000)
    assert all(robust_ball(a,g,(1-higher)/3)>=1 for a,g in zip(mats,ref["rays"],strict=True))
    print("Same (0,4,5) WH rays: every complementary cost passes at 1647/2000; "
          "the physical POVM fails at 817845/1000000. The entire 1e-6 effect ball fails at .821.")


def reject_near_tie(data):
    """An actual rational ONB defeats the rationalized near-zero joint dual."""
    rays=data["rays"]; assert len(rays)==9
    def projector(g):
        q=sum(a*a+b*b for a,b in g)
        return mm(lambda i,j: scale(Fraction(1,q),mul(g[i],bar(g[j]))))
    def multiply(a,b):
        return mm(lambda i,j: total(mul(a[i][k],b[k][j]) for k in range(3)))
    def coords(a):
        return [a[i][i][0] for i in range(3)]+[a[i][j][k] for i,j in ((0,1),(0,2),(1,2)) for k in (0,1)]
    P=[projector(g) for g in rays]
    augmented=[list(row)+[rhs] for row,rhs in zip(zip(*(coords(p) for p in P)),coords(eye(1)))]
    for i in range(9):
        pivot=next(k for k in range(i,9) if augmented[k][i])
        augmented[i],augmented[pivot]=augmented[pivot],augmented[i]
        divisor=augmented[i][i];augmented[i]=[z/divisor for z in augmented[i]]
        for j in range(9):
            if j!=i:
                factor=augmented[j][i];augmented[j]=[x-factor*y for x,y in zip(augmented[j],augmented[i])]
    weights=[row[-1] for row in augmented]
    assert all(w>0 for w in weights)
    assert all(total(scale(c,p[i][j]) for c,p in zip(weights,P))==eye(1)[i][j] for i in range(3) for j in range(3))
    denom=data["factor_scale"]
    A=[]
    for p,zz in zip(P,data["factors"],strict=True):
        z=unpack(zz)
        q=mm(lambda i,j: sub((int(i==j),0),p[i][j]))
        f=multiply(q,z)
        raw=multiply(f,mm(lambda i,j:bar(f[j][i])))
        a=mm(lambda i,j: scale(Fraction(1,denom**2),raw[i][j]))
        assert is_psd(a) and tr(a)>0 and multiply(p,a)==eye(0)
        A.append(a)
    B=list(map(projector,data["basis"]))
    assert all(total(b[i][j] for b in B)==eye(1)[i][j] for i in range(3) for j in range(3))
    cost=sum(tr(multiply(a,b)) for a,b in zip([A[i] for i in data["labels"]],B,strict=True))
    traces=sum(tr(A[i]) for i in data["labels"])
    passing=1-3*cost/traces
    assert passing>Fraction(793131,10**6)
    print("Nine-ray near-tie dual rejected: exact physical Gaussian-rational tuple and a basis"
          f" on labels {data['labels']} passing at 793131/1000000.")


def calibrate():
    lower,upper=Fraction(793128,10**6),Fraction(793129,10**6)
    def cubic(x):
        y=6*x-1
        return y**3-12*y-8
    assert cubic(lower)<0<cubic(upper)
    for v,r in [(Fraction(3,4),Fraction(1346,10000)),(Fraction(7,10),Fraction(1978,10000))]:
        assert lower*(1-3*r*r)>v
    assert Fraction(79845,100000)*(1-3*Fraction(471,10000)**2)>upper


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    files=sorted((HERE/"data").glob("*.json"))
    assert files
    calibrate()
    for f in files:
        check_data(json.loads(f.read_text()))
    read=lambda name: json.loads((HERE/name).read_text())
    compare(read("comparison.json"),read("data/physical_wh_4_5.json"),read("data/wh_4_5.json"))
    reject_near_tie(read("near_tie_dual.json"))


if __name__=="__main__":
    main()
