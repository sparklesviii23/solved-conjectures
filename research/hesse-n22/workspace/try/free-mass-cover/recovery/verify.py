"""Exact collision-recovery certificate. Source tree or bundled archive, Python -IS."""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm
from pathlib import Path
import json
import sys

try:
    import star_certificate as star
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "joint-certificates/qutrit-moments"))
    import check as star


def loss_pair(x, ratio, plane_mass, singleton_plane, v, par):
    _, _, _, diag, off, h, _ = star.minors(par, F(1), x, F(0), F(1))
    single = diag[1]
    if singleton_plane:
        single = (1-x)*diag[0] + x*diag[2] - 2*x*(1-x)*off[1][0]
    single -= (1-v)*h
    repeated = (1+2*v)*h - diag[1] + plane_mass*(diag[1]-diag[2])
    constants = v*(par[12]*ratio + par[10] + par[11]*x)
    return constants, ratio*single + repeated


def halve(row):
    n = len(row)-1
    left = [2**(n-k)*sum(comb(k,i)*row[i] for i in range(k+1)) for k in range(n+1)]
    right = [2**k*sum(comb(n-k,i)*row[k+i] for i in range(n-k+1)) for k in range(n+1)]
    return left, right


def verify_pair(policy, v, par):
    a, b, c, e = policy
    ratio_bound = 3/(1-v)-2
    inverse = star.binverse(4)
    pairs = []
    for ratio, z, transverse in product((1/ratio_bound, ratio_bound), (0,1), (False,True)):
        old, whole = [], []
        for x in (F(i,4) for i in range(5)):
            left, right = loss_pair(x, ratio, z, transverse, v, par)
            lower = a*ratio + b + c*x + e*z*(1-x)
            old.append(left-lower)
            whole.append(right-lower)
        def controls(values):
            return [sum(w*t for w,t in zip(row,values)) for row in inverse]
        A, B = controls(old), controls(whole)
        scale = lcm(*(v.denominator for v in A+B))
        pairs.append(([int(v*scale) for v in A], [int(v*scale) for v in B]))

    def recur(entries, depth):
        lo, hi = F(0), F(1)
        for old, whole in entries:
            for a, b in zip(old, whole):
                if a >= 0 and b >= 0:
                    continue
                if a == b:
                    hi = -1
                    break
                cut = F(a,a-b)
                if b>a:
                    lo = max(lo,cut)
                else:
                    hi = min(hi,cut)
            if lo>hi:
                break
        if lo<=hi:
            return 1
        if depth>=26:
            raise ArithmeticError("Unproved oriented-pair lower bound")
        children = [(halve(left),halve(right)) for left,right in entries]
        return sum(recur([(left[i],right[i]) for left,right in children],depth+1) for i in (0,1))
    return recur(pairs,0)


def coefficients(policy, tilt, v, raw, same, count):
    a,b,c,e = policy
    t,u = tilt
    # The coordinate x below is 3p. Return the cubic at s=0 and its derivative in s.
    intercept = [t/count, (u-t)/3, a/3, F(0)]
    slope = [F(0), (raw-v-u)/3, (3*b+c+e)/9, (v*same-a-b-c)/9]
    scale = lcm(*(y.denominator for y in intercept+slope))
    return [int(y*scale) for y in intercept], [int(y*scale) for y in slope]


def cubic_cell(row, k, D):
    a,b,c,d = row
    def total(j):
        return ((d*j+c*D)*j+b*D*D)*j+a*D**3
    def derivative(j):
        return (3*d*j+2*c*D)*j+b*D*D
    left=3*total(k)
    right=3*total(k+1)
    return left,left+derivative(k),right-derivative(k+1),right


def verify_balanced(coeff, v, par):
    a,b,c = coeff
    assert a>=0 and b<=0 and c<=0
    def residual(x,z):
        _,_,_,ds,o,h,_=star.minors(par,F(1),x,F(0),F(1))
        normal=3*v*h-v*(par[12]+par[10]+par[11]*x)
        direction=ds[0]-ds[2]-2*x*o[1][0]
        y=z*(1-x)
        return normal+direction*y-a-b*x-c*y
    for z in (0,1):
        star.positive_polynomial(lambda x:residual(x,z),4,0,1)


def mixed_rows(lo,hi,policies,tilt,v,raw,same,count,par,settings):
    coeff,thresholds,mix = settings
    a,b,c=coeff
    t,u=tilt
    def interpolate(vals):
        f0,f1,f2,f3=vals
        d1=f1-f0;d2=f2-2*f1+f0;d3=f3-3*f2+3*f1-f0
        return [f0,3*d1-3*d2/2+d3,9*(d2-d3)/2,9*d3/2]
    result=[[] for _ in policies]
    for s in (0,1):
        columns=[[] for _ in policies]
        for j in range(4):
            q=(lo+(hi-lo)*F(j,3))/3
            common=(raw-v)*q*s+3*v*same*q**3*s
            old=common+3*v*par[12]*q*q+3*v*s*(-(par[10]+par[11]+par[12])*q**3+(par[10]+par[11]/3)*q*q)
            base=-t*(q-F(1,count))-u*q*(s-1)
            for threshold,weight in zip(thresholds,mix[1:]):
                base+=weight*(old+3*q*s*min(q,threshold)*(a*(1-q)+b*(F(1,3)-q)+c/3)-3*a*q*max(threshold-q,0))
            for pol,vals in zip(policies,columns):
                pa,pb,pc,pe=pol
                vals.append(base+mix[0]*(common+3*q*q*(pa*(1-q*s)+s*(pb*(1-q)+pc*(F(1,3)-q)+pe/3))))
        for item,vals in zip(result,columns):
            item.append(interpolate(vals))
    rows=[]
    for offset,one in result:
        slope=[y-x for x,y in zip(offset,one)]
        scale=lcm(*(v.denominator for v in offset+slope))
        rows.append(([int(x*scale) for x in offset],[int(x*scale) for x in slope]))
    return rows


def verify_mean(policies, tilt, low, high, v, par, label, count, settings=None):
    raw=2*par[2]/3+(-4*par[3]+2*par[4]+6*par[6])/9
    same=star.minors(par,F(1),F(1),F(0),F(1))[5]
    endpoints=[F(0),F(1)]
    if settings:
        endpoints=sorted(set(endpoints+[3*q for q,mass in zip(settings[1],settings[2][1:]) if mass]))
    ratio_bound=3/(1-v)-2
    scale=2**26
    def ceiling(x):
        return -((-x.numerator)//x.denominator)
    def floor(x):
        return x.numerator//x.denominator
    def visit(k,D,l,h,depth):
        xmin=lo+(hi-lo)*F(k,D)
        l=max(l,floor(scale*(1-v)/(v*(2-xmin))))
        if k:
            h=min(h,ceiling(scale*(low+3*(1-low)/xmin)))
        if l>h:
            return 0
        for offset,gradient in rows:
            a=cubic_cell(offset,k,D)
            b=cubic_cell(gradient,k,D)
            if all(x*scale+min(l*y,h*y)>0 for x,y in zip(a,b)):
                return 1
        if depth>=48:
            raise ArithmeticError(f"Unproved weight cell {label}, x={k}/{D}, s in [{l},{h}]/{scale}")
        if D*(h-l)>4*scale and h>l+1:
            m=(h+l)//2
            return visit(k,D,l,m,depth+1)+visit(k,D,m,h,depth+1)
        return visit(2*k,2*D,l,h,depth+1)+visit(2*k+1,2*D,l,h,depth+1)
    leaves=0
    for lo,hi in zip(endpoints,endpoints[1:]):
        if settings:
            rows=mixed_rows(lo,hi,policies,tilt,v,raw,same,count,par,settings)
        else:
            rows=[coefficients(pol,tilt,v,raw,same,count) for pol in policies]
        leaves+=visit(0,1,floor(low*scale),ceiling(high*ratio_bound*scale),0)
    return leaves


def check_data(data, replay_base=True):
    assert __debug__
    count=data.get("count",9)
    assert 3<=count<=9
    v=F(data["v"]); sc=data["scale"]; par=star.parameters(star.STAR)
    if replay_base:
        star.check(par,F(2703,4000),True)
    policies=[[F(k,sc) for k in row] for row in data['policies']]
    bounds=[F(k,sc) for k in data['bounds']]
    tilts=[[F(k,sc) for k in row] for row in data['tilts']]
    assert 0<bounds[0]<=(1-v)/(2*v) and bounds[-1]==1 and all(l<h for l,h in zip(bounds,bounds[1:]))
    assert len(tilts)==len(bounds)-1
    bins=sum(verify_pair(p,v,par) for p in policies)
    configs=[None]*len(tilts)
    if "balanced" in data:
        balanced=[F(x,sc) for x in data["balanced"]]
        verify_balanced(balanced,v,par)
        thresholds=[F(x,sc) for x in data["thresholds"]]
        assert all(0<t<F(1,3) for t in thresholds)
        assert len(data["mixes"])==len(tilts)
        for i,row in enumerate(data["mixes"]):
            weights=[F(x,sc) for x in row]
            assert len(weights)==len(thresholds)+1 and min(weights)>=0 and sum(weights)==1
            configs[i]=(balanced,thresholds,weights)
    regions=sum(verify_mean(policies,tilt,lo,hi,v,par,i,count,configs[i])
                for i,(tilt,lo,hi) in enumerate(zip(tilts,bounds,bounds[1:])))
    print(f"Certified qutrit contact visibility {v} for up to {count} rays, {len(policies)} collision bounds, {bins} pair cells, {regions} weight cells.")
    return v


def check_low_trace():
    v=F(7,10)
    r_upper=F(99,35)
    assert r_upper*r_upper>8 and 3/(1-v)-2==8
    second=4*r_upper/(9*(1+r_upper)**2)
    q=F(53,70)
    p0=(2-1/q**2)/3
    assert 0<p0<F(1,3)
    a=F(1,2)-3*q/4+q**3/2
    b=3*q**3/4
    assert (2*(1-v)-v*F(27,80))/3 > a-b*second
    slope=F(131,1000)
    intercept=F(323,20000)
    def difference(u, cap):
        return slope*(1-u*u)+(intercept-(1-u)/2)*cap
    star.positive_polynomial(lambda u:difference(u,u*u),3,0,v)
    star.positive_polynomial(lambda u:difference(u,v*u),3,v,1)
    plane_cost=3*slope*(F(1,3)-second)+intercept
    assert plane_cost==F(10185027,89780000)
    assert plane_cost < (2*(1-v)-v*F(37,100))/3
    print("All qutrit contacts with min trace / mean trace <= 37/100 pass at 7/10.")


def check_hesse_average():
    params=star.parameters(star.STAR)
    raw=2*params[2]/3+(-4*params[3]+2*params[4]+6*params[6])/9
    same=star.minors(params,F(1),F(1),F(0),F(1))[5]
    x=F(1,4)
    _,_,_,diagonal,off,h,_=star.minors(params,F(1),x,F(0),F(1))
    transverse=(1-x)*diagonal[0]+x*diagonal[2]-2*x*(1-x)*off[1][0]
    def surplus(v):
        singleton=(diagonal[1]+transverse)/2-(1-v)*h
        repeated=(1+2*v)*h-(diagonal[1]+diagonal[2])/2
        return raw-v+v*same/27+F(8,27)*(singleton+repeated)
    cutoff=F(286391707545531,389032572993674)
    assert surplus(0)>0 and surplus(cutoff)==0 and surplus(F(3,4))<0
    print("Archived distinct-triple average on isotropic Hesse has exact ceiling",cutoff)


def check_bands(data):
    par=star.parameters(star.STAR)
    raw=2*par[2]/3+(-4*par[3]+2*par[4]+6*par[6])/9
    same=star.minors(par,F(1),F(1),F(0),F(1))[5]
    for row in data:
        v,lo,hi=map(F,(row['v'],row['low'],row['high']))
        coeffs=[[F(a,10**8) for a in pol] for pol in row['coefficients']]
        assert 0<lo<=hi<=F(1,3) and 0<v<1 and len(coeffs)==2
        for q,co in zip((lo,hi),coeffs):
            a,b,c=co
            for r,z in product((lo,hi),(0,1)):
                def residual(x):
                    _,_,_,ds,o,h,_=star.minors(par,F(1),x,F(0),F(1))
                    single=(ds[1] if z==0 else (1-x)*ds[0]+x*ds[2]-2*x*(1-x)*o[1][0])-(1-v)*h
                    repeated=(1+2*v)*h-(ds[1] if z==0 else ds[2])
                    return r*single+q*repeated-a-b*x-c*z*(1-x)
                star.positive_polynomial(residual,4,0,1)
        def score(q):
            w=(q-lo)/(hi-lo) if lo<hi else 0
            a,b,c=[(1-w)*l+w*h for l,h in zip(*coeffs)]
            return raw-v+3*v*same*q*q+3*(a*(1-q)+b*(F(1,3)-q)+c/3)
        if lo==hi:
            assert score(lo)>0
        else:
            star.positive_polynomial(score,2,lo,hi)
        print(f"All complementary qutrit costs pass at {v} for physical label probabilities in [{lo}, {hi}].")


if __name__=="__main__":
    root=Path(__file__).parent
    for i,file in enumerate(sorted(root.glob("n?.json"))):
        check_data(json.loads(file.read_text()),replay_base=(i==0))
    check_bands(json.loads((root/"bands.json").read_text()))
    check_low_trace()
    check_hesse_average()
