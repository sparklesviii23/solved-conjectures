"""Exact per-pivot qutrit Givens inequalities. Uses only Python's standard library."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import comb, isqrt

from pairs import polynomials, required_cells, plus, variable_times, int_coeff, root_check, binverse

ONE=(1,0,0,0)
X=(0,1,0,0)
GRID=10**9


@lru_cache(maxsize=4096)
def transform(left,right):
    """Positive multiple of the Bernstein coefficient transform on a rational interval."""
    bounds=[]
    for x in (1-right,1-left):
        num=x.numerator*GRID**2
        den=x.denominator
        low=isqrt(num//den)
        bounds.append((low,low+(low**2*den<num)))
    a,b=bounds[0][0],bounds[1][1]
    return tuple(tuple(GRID**(6-i)*(60//comb(6,j))*sum(
        comb(i,k)*a**(i-k)*b**k*comb(6-i,j-k)
        for k in range(max(0,j+i-6),min(i,j)+1)) for i in range(7)) for j in range(7))


def positive_controls(c,depth=0):
    if min(c)>=0:return True
    if min(c[0],c[-1])<0 or depth>=20:return False
    left=[2**(6-j)*sum(comb(j,k)*c[k] for k in range(j+1)) for j in range(7)]
    right=[2**j*sum(comb(6-j,k)*c[j+k] for k in range(7-j)) for j in range(7)]
    return positive_controls(left,depth+1) and positive_controls(right,depth+1)


def check_polar(poly,cost,interval):
    if cost==(0,0):
        return root_check(int_coeff(poly),*interval)
    a,b,c,d=poly
    first=(cost[0]+cost[1])/2
    last=cost[1]/2
    pp=int_coeff((a+b+c+d-first,first,-b-2*c-3*d+last,-last,c+3*d,0,-d))
    return positive_controls([sum(i*j for i,j in zip(row,pp)) for row in transform(*interval)])


def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])


TILTS = tuple((F(k), F(d)) for k, d in (
    ('7/25', '1/25'), ('11/25', '103/1000'), ('3/5', '1/5'),
    ('4/5', '2/5'), ('12/13', '8/13'), ('1', '1'),
))
assert all(0 <= k <= 1 and 0 <= d <= 1 and k*k <= 2*d-d*d for k, d in TILTS)
ZERO=(F(0),F(0))
ONE_MINUS=(F(1),F(-1))


@lru_cache(maxsize=4096)
def polygon(c1,c2,r1,r2,v):
    def upper(c,d,r):
        slope=c*c/(c+d/r) if c else F(0)
        return [(c,-slope),ONE_MINUS]
    yu=upper(c1,c2,r1);zu=upper(c2,c1,r2)
    r=min(1,r1,r2)
    sums=[((1+r)*v*(1+t*t)/(2*t)+1-r,-(1+r)*v/(2*t)-1+r)
          for t in map(F,('1/2','13/20','4/5','19/20'))]
    candidates=set(product([ZERO,*yu],[ZERO,*zu]))
    for g in sums:
        for y in [ZERO,*yu]:candidates.add((y,sub(g,y)))
        for z in [ZERO,*zu]:candidates.add((sub(g,z),z))
    return tuple(yu),tuple(zu),tuple(sums),frozenset(candidates)


def feasible(bounds, *checks):
    a,b=bounds
    if a>b:
        return
    for c,d in checks:
        if d>0:
            a=max(a,-c/d)
        elif d<0:
            b=min(b,-c/d)
        elif c<0:
            return
        if a>b:
            return
    return a,b


def polygon_domain(bounds, y, z, yu, zu, sums, facets):
    return feasible(bounds,y,z,*[sub(h,y) for h in yu],*[sub(h,z) for h in zu],
                    *[sub(sub(h,y),z) for h in sums],
                    *[sub(h,linear(a,y,b,z)) for a,b,h in facets])


def sharp_facets(c1,c2,r1,r2,right):
    facets=[]
    for theta in map(F,('7/20','11/20','7/10','17/20','1')):
        k=2*theta-theta*theta
        facets.extend(((1,-right*theta*theta/r1,(c1,-c1*k)),
                       (-right*theta*theta/r2,1,(c2,-c2*k))))
    return facets


def ratio_facets(r1,r2,v,flip):
    if flip:
        result=[(1,-1,ZERO)]
        a,b,r=1,r2,r2
    else:
        result=[(-1,1,ZERO)]
        a,b,r=r1,1,r1
    for tangent in map(F,('1/2','13/20','4/5','19/20')):
        factor=(1+r)*v/(2*tangent)
        result.append((a,b,(factor*(1+tangent*tangent),-factor)))
    return result


def normal_regions(low_s,low_t,alpha,mh):
    ds=(1-alpha)*low_s+alpha*mh
    dt=(1-alpha)*low_t+alpha*mh
    estimates=[(0,0,ZERO),(low_s,0,(-ds,ds)),(0,low_t,(-dt,dt))]
    for a,b,constant in estimates:
        yield a,b,constant,[(c-a,d-b,sub(constant,rhs))
                            for c,d,rhs in estimates if (a,b,constant)!=(c,d,rhs)]


@lru_cache(maxsize=1024)
def extend_candidates(yu,zu,sums,points,facets):
    lines=[(1,0,y) for y in [ZERO,*yu]]
    lines.extend((0,1,z) for z in [ZERO,*zu])
    lines.extend((1,1,cap) for cap in sums)
    result=set(points)
    for a,b,rhs in facets:
        for c,d,other in lines:
            det=a*d-b*c
            if det:
                y=scaled(linear(d,rhs,-b,other),1/F(det))
                z=scaled(linear(-c,rhs,a,other),1/F(det))
                result.add((y,z))
        lines.append((a,b,rhs))
    return frozenset(result)


def scaled(a, c):
    return a[0]*c,a[1]*c


def linear(a, y, b, z):
    return tuple(a*yi+b*zi for yi,zi in zip(y,z))


@lru_cache(maxsize=1024)
def gain_sectors(low_s,high_s,low_t,high_t,u):
    # r=y/(y+z). Every candidate gain divided by x(y+z)/2 is affine in r.
    terms=[ZERO]
    for k,d in TILTS:
        radical=1-k*k+k*k*u*u
        root=F(isqrt(radical.numerator*GRID**2//radical.denominator),GRID)
        discount=min(k,d*u,k*k*u/(1+root))
        terms.append(((k-discount)*low_s, -(k+discount)*high_t))
        terms.append((-(k+discount)*high_s, (k-discount)*low_t))
    sectors=[]
    for a,b in terms:
        region=feasible((F(0),F(1)), *((b-e,a-c-b+e) for c,e in terms))
        if region is not None:
            sectors.append((a,b,*region))
    return sectors


def ray_points(r,yu,zu,sums,facets):
    if r>0:
        for y in yu:
            yield y, scaled(y,(1-r)/r)
    if r<1:
        for z in zu:
            yield scaled(z,r/(1-r)),z
    for g in sums:
        yield scaled(g,r),scaled(g,1-r)
    for a,b,rhs in facets:
        den=a*r+b*(1-r)
        if den:
            yield scaled(rhs,r/den),scaled(rhs,(1-r)/den)


@lru_cache(maxsize=2048)
def domain_vertices(domain,full,facets):
    yu,zu,sums,points=domain
    if facets:
        points=extend_candidates(yu,zu,sums,points,facets)
    return tuple((y,z,region) for y,z in points if (
        region:=polygon_domain(full,y,z,yu,zu,sums,facets)) is not None)


def verify_gain(base,one,two,charge,s,t,trace_box,domain,full,optimize,facets=(),max_depth=12):
    yu,zu,sums,_=domain
    facets=tuple(facets)
    vertices=domain_vertices(domain,full,facets)
    if not vertices:
        return 0,0

    def test(y,z,bounds,A=0,B=0):
        a,b=linear(A,y,B,z)
        poly=plus((1,base),(y[0],one),(y[1],variable_times(one)),
                  (z[0],two),(z[1],variable_times(two)),
                  (charge/2,(0,a,b,0)))
        cost=tuple(charge*c for c in linear(s,y,t,z))
        return check_polar(poly,cost,bounds)

    pending=[(y,z,bounds) for y,z,bounds in vertices if not test(y,z,bounds)]
    if not pending:
        return len(vertices),0
    if not (optimize and charge):
        return None,len(vertices)

    # Bisect only bands where the polar control failed. A rational outward
    # upper bound on sqrt(1-x) gives rational sector and polygon coordinates.
    checked=0
    def cover(left,right,depth):
        nonlocal checked
        if not any(max(left,a)<=min(right,b) for _,_,(a,b) in pending):
            return True
        q=1-left
        high=isqrt(q.numerator*GRID**2//q.denominator)
        high+=high**2*q.denominator<q.numerator*GRID**2
        sectors=gain_sectors(*trace_box,F(high,GRID))
        for A,B,lo,hi in sectors:
            cuts=set(ray_points(lo,yu,zu,sums,facets))|set(ray_points(hi,yu,zu,sums,facets))
            extra=((y,z,polygon_domain((left,right),y,z,yu,zu,sums,facets)) for y,z in cuts)
            for y,z,bounds in [*vertices,*extra]:
                if bounds is None:
                    continue
                region=feasible((max(left,bounds[0]),min(right,bounds[1])),
                                linear(1-lo,y,-lo,z),linear(hi-1,y,hi,z))
                if region is None:
                    continue
                checked+=1
                if not test(y,z,region,A,B):
                    if left==right or depth>=max_depth:
                        return False
                    middle=(left+right)/2
                    return cover(left,middle,depth+1) and cover(middle,right,depth+1)
        return True
    return (len(vertices)+checked if cover(*full,0) else None),checked


def verify(data):
    v,ml,mh=map(F,(data['v'],data['ml'],data['mh']))
    assert 0<v<1 and 0<ml<=mh<=1
    P=list(map(F,data['P']));S=list(map(F,data['S']));scale=data['scale']
    assert P[0]==0 and P[-1]==F(1,3) and 0<S[0]<=ml and S[-1]>=(3/(1-v)-2)*mh
    assert all(a<b for seq in (P,S) for a,b in zip(seq,seq[1:]))
    table={tuple(n):tuple(F(x,scale) for x in row) for n,row in zip(data['nodes'],data['values'],strict=True)}
    assert all(len(row)==5 and row[-1]>=0 for row in table.values())
    mu,nu,h,rho=map(F,data['multipliers']);assert mu<=0 and h>=0 and rho>=0
    optimize=data['optimize'];assert isinstance(optimize,bool)
    row_split=data.get('row',1);assert isinstance(row_split,int) and row_split>=1
    sharp=data.get('sharp',0);assert isinstance(sharp,int) and sharp>=0
    use_ratio=data.get('ratio',False);assert isinstance(use_ratio,bool)
    adapt=data.get('adapt',False);assert isinstance(adapt,bool)
    alpha=(1-v)/3;k=F(1,2)-alpha
    w,same,bx,by,U,V=polynomials(v)
    cells=list(required_cells(v,ml,P,S));inv3=binverse(3);inv2=binverse(2)
    for ip,js in cells:
        vertices=[table[ip+i,js+j] for i,j in product(range(2),repeat=2)]
        low_p_drop=max(F(0),vertices[0][-1]-vertices[1][-1])
        high_p_drop=max(F(0),vertices[2][-1]-vertices[3][-1])
        trace_width=S[js+1]-S[js]
        for pleft,tleft in product(range(row_split),repeat=2):
            tau=F(pleft,row_split)
            eta=F(tleft,row_split)
            plo=(1-tau)*P[ip]+tau*P[ip+1]
            tlo=(1-eta)*S[js]+eta*S[js+1]
            thi=tlo+(S[js+1]-S[js])/row_split
            upper=(1+2*v)/(1-v+3*v*plo)
            if plo:
                upper=min(upper,ml+(1-ml)/plo)
            lower=(1-v)/(v*(2-3*plo))
            if thi<lower or tlo>upper:
                continue
            for endpoint in range(2 if rho else 1):
                values=[]
                for i in range(4):
                    x=(pleft+F(i,3))/row_split;p=(1-x)*P[ip]+x*P[ip+1];line=[]
                    for j in range(3):
                        y=(tleft+F(j,2))/row_split;s=(1-y)*S[js]+y*S[js+1]
                        weights=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
                        A,B,C,D,lam=[sum(k*r[g] for k,r in zip(weights,vertices)) for g in range(5)]
                        bound=(w-v)*s+3*v*same*s*p*p+3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                        normal_cap=endpoint*((1-2*alpha)*mh-alpha*s)
                        bound+=lam*(alpha*s-k*mh+normal_cap/2)+h*(2*alpha-v*mh/3)
                        bound+=rho*(ml/3-normal_cap)-nu*(s-1)-F(1,10**12)
                        drop=((1-x)*low_p_drop+x*high_p_drop)*trace_width*y*(1-y)
                        bound-=drop/4
                        line.append(p*bound-mu*(1-9*p))
                    values.append(line)
                for i,j in product(range(4),range(3)):
                    val=sum(inv3[i][a]*inv2[j][b]*values[a][b] for a,b in product(range(4),range(3)))
                    if val<0:raise ArithmeticError(f"row {ip,js} negative Bernstein coefficient {val}")
    count=0
    neighbors={}
    for ip,js in cells:
        box=(P[ip],S[js],S[js+1])
        for i,a in product(range(2),repeat=2):
            neighbors.setdefault((ip+i,js+a),[]).append(box)
    active=sorted(neighbors)
    for n,m in combinations_with_replacement(active,2):
        i,a=n;j,b=m
        p,s,u,t=P[i],S[a],P[j],S[b]
        A,B,C,D,la=table[n];E,G,H,J,lb=table[m]
        good=alpha*(la*t+lb*s)/2
        base=plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s+good,ONE),(-B-G-good,X))
        one=plus((s*u,by),(-s*p,bx),(-C,ONE));two=plus((t*p,by),(-t*u,bx),(-H,ONE))
        charge=h+(la+lb)/2

        def check_box(first,second):
            pl,sl,sh=first
            ul,tl,th=second
            c1=1-2*alpha-alpha*tl/sh;c2=1-2*alpha-alpha*sl/th
            if min(c1,c2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:
                return 0,0
            xmax=min(F(1),(1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
            r1,r2=sl/th,tl/sh
            domain=polygon(c1,c2,r1,r2,v)
            args=base,one,two,charge,s,t,(sl,sh,tl,th),domain
            has_extra=sharp or use_ratio or adapt
            checked,subdivisions=verify_gain(*args,(F(0),xmax),optimize,max_depth=3 if has_extra else 12)
            if checked is not None or not has_extra:
                return checked,subdivisions
            checked=0
            slabs=max(1,sharp)
            h0=max(F(0),(sl-th)/(sl+th),(tl-sh)/(tl+sh))
            for nslab in range(slabs):
                left,right=F(nslab,slabs),min(xmax,F(nslab+1,slabs))
                if left>right:
                    break
                facets=sharp_facets(c1,c2,r1,r2,right) if sharp else []
                spread_cap=max(F(0),v-left*(1-alpha)**2*h0**2/(2*v))
                for flip in range(2 if use_ratio else 1):
                    ratio=ratio_facets(r1,r2,spread_cap,flip) if use_ratio else []
                    regions=normal_regions(sl,tl,alpha,mh) if adapt else [(0,0,ZERO,[])]
                    for a,b,(c,d),normal in regions:
                        test_args=(plus((1,base),(charge,(c,d,0,0))),
                                   plus((1,one),(charge*a,ONE)),
                                   plus((1,two),(charge*b,ONE)),*args[3:])
                        detail,subdivisions=verify_gain(*test_args,(left,right),optimize,facets+ratio+normal)
                        if detail is None:
                            return None,subdivisions
                        checked+=detail
            return checked,subdivisions

        def hull(boxes):
            return min(box[0] for box in boxes),min(box[1] for box in boxes),max(box[2] for box in boxes)

        def enclose_cell_pair(first_box,second_box,depth=0):
            detail,attempted=check_box(first_box,second_box)
            if detail is not None or depth == 3:
                return detail,attempted
            p0,s0,s1=first_box
            q0,t0,t1=second_box
            if (s1-s0)*t0 >= (t1-t0)*s0:
                middle=(s0+s1)/2
                parts=(((p0,s0,middle),second_box),
                       ((p0,middle,s1),second_box))
            else:
                middle=(t0+t1)/2
                parts=((first_box,(q0,t0,middle)),
                       (first_box,(q0,middle,t1)))
            total=0
            for new_first,new_second in parts:
                inner,attempted=enclose_cell_pair(new_first,new_second,depth+1)
                if inner is None:
                    return None,attempted
                total+=inner
            return total,attempted

        first,second=neighbors[n],neighbors[m]
        checked,subdivisions=check_box(hull(first),hull(second))
        if checked is None:
            checked=0
            for first_box,second_box in product(first,second):
                detail,subdivisions=enclose_cell_pair(first_box,second_box)
                if detail is None:
                    raise ArithmeticError(f"pair {n},{m} failed after {subdivisions} Givens vertex checks")
                checked+=detail
        count+=checked
    print("Verified conditional-Givens qutrit band",v,ml,mh,"cells",len(cells),"pair vertices",count,flush=True)
    return v,ml,mh
