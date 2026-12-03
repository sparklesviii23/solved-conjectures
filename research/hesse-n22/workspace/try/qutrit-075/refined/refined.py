"""Exact per-pivot qutrit polar inequalities. Uses only Python's standard library."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import comb, isqrt, lcm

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


@lru_cache(maxsize=4096)
def polygon(c1,c2,r1,r2,v,xmax):
    zero=(F(0),F(0));one_minus=(F(1),F(-1))
    def upper(c,d,r):
        slope=c*c/(c+d/r) if c else F(0)
        return [(c,-slope),one_minus]
    yu=upper(c1,c2,r1);zu=upper(c2,c1,r2)
    r=min(1,r1,r2)
    sums=[((1+r)*v*(1+t*t)/(2*t)+1-r,-(1+r)*v/(2*t)-1+r)
          for t in map(F,('1/2','13/20','4/5','19/20'))]
    candidates=set(product([zero,*yu],[zero,*zu]))
    for g in sums:
        for y in [zero,*yu]:candidates.add((y,sub(g,y)))
        for z in [zero,*zu]:candidates.add((sub(g,z),z))
    result=[]
    for y,z in candidates:
        a,b=F(0),xmax
        for c,d in (y,z,*[sub(h,y) for h in yu],*[sub(h,z) for h in zu],
                    *[sub(sub(h,y),z) for h in sums]):
            if d>0:a=max(a,-c/d)
            elif d<0:b=min(b,-c/d)
            elif c<0:break
            if a>b:break
        else:
            result.append((y,z,(a,b)))
    assert result
    return result


def verify(data):
    v,ml,mh=map(F,(data['v'],data['ml'],data['mh']))
    assert 0<v<1 and 0<ml<=mh<=1
    P=list(map(F,data['P']));S=list(map(F,data['S']));scale=data['scale']
    assert P[0]==0 and P[-1]==F(1,3) and 0<S[0]<=ml and S[-1]>=(3/(1-v)-2)*mh
    assert all(a<b for seq in (P,S) for a,b in zip(seq,seq[1:]))
    table={tuple(n):tuple(F(x,scale) for x in row) for n,row in zip(data['nodes'],data['values'],strict=True)}
    assert all(len(row)==5 and row[-1]>=0 for row in table.values())
    mu,nu,h=map(F,data['multipliers']);assert mu<=0 and h>=0
    alpha=(1-v)/3;k=F(1,2)-alpha
    w,same,bx,by,U,V=polynomials(v)
    cells=list(required_cells(v,ml,P,S));inv3=binverse(3);inv2=binverse(2)
    for ip,js in cells:
        vertices=[table[ip+i,js+j] for i,j in product(range(2),repeat=2)]
        assert vertices[1][-1]>=vertices[0][-1] and vertices[3][-1]>=vertices[2][-1]
        values=[]
        for i in range(4):
            x=F(i,3);p=(1-x)*P[ip]+x*P[ip+1];line=[]
            for j in range(3):
                y=F(j,2);s=(1-y)*S[js]+y*S[js+1]
                weights=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
                A,B,C,D,lam=[sum(k*r[g] for k,r in zip(weights,vertices)) for g in range(5)]
                bound=(w-v)*s+3*v*same*s*p*p+3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                bound+=lam*(alpha*s-k*mh)+h*(2*alpha-v*mh/3)-nu*(s-1)-F(1,10**12)
                line.append(p*bound-mu*(1-9*p))
            values.append(line)
        for i,j in product(range(4),range(3)):
            val=sum(inv3[i][a]*inv2[j][b]*values[a][b] for a,b in product(range(4),range(3)))
            if val<0:raise ArithmeticError(f"row {ip,js} negative Bernstein coefficient {val}")

    from bisect import bisect_right
    maxdepth=int(data.get('depth',12))
    values={(P[i],S[j]):row for (i,j),row in table.items()}
    @lru_cache(maxsize=None)
    def sample(n):
        if n in values:return values[n]
        p,s=n;i=min(len(P)-2,bisect_right(P,p)-1);j=min(len(S)-2,bisect_right(S,s)-1)
        # At a boundary choose a nonempty adjacent cell.
        adj=[(u,t) for u in (i,i-1) for t in (j,j-1) if (u,t) in allowed and P[u]<=p<=P[u+1] and S[t]<=s<=S[t+1]]
        i,j=adj[0]
        x=(p-P[i])/(P[i+1]-P[i]);y=(s-S[j])/(S[j+1]-S[j])
        weights=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
        return tuple(sum(w*table[i+di,j+dj][k] for w,(di,dj) in zip(weights,product(range(2),repeat=2))) for k in range(5))
    allowed=set(cells)
    @lru_cache(maxsize=100000)
    def good(n,m,domain):
        pl,ul,sl,sh,tl,th=domain
        c1=1-2*alpha-alpha*tl/sh;c2=1-2*alpha-alpha*sl/th
        if min(c1,c2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:return True
        xmax=min(F(1),(1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
        (p,s),(u,t)=n,m
        A,B,C,D,la=sample(n);E,G,H,J,lb=sample(m)
        good=alpha*(la*t+lb*s)/2
        base=plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s+good,ONE),(-B-G-good,X))
        one=plus((s*u,by),(-s*p,bx),(-C,ONE));two=plus((t*p,by),(-t*u,bx),(-H,ONE))
        charge=h+(la+lb)/2
        for y,z,bounds in polygon(c1,c2,sl/th,tl/sh,v,xmax):
            poly=plus((1,base),(y[0],one),(y[1],variable_times(one)),
                              (z[0],two),(z[1],variable_times(two)))
            cost=tuple(charge*(s*ya+t*za) for ya,za in zip(y,z))
            if not check_polar(poly,cost,bounds):
                return False
        return True

    def hull(c):
        i,j=c
        return ((P[i],P[i+1]),(S[j],S[j+1]))
    def feasible(box):
        (p,_),(sl,sh)=box
        return (sl*(1-v+3*v*p)<=1+2*v and sh*v*(2-3*p)>=1-v
                and p*sl+(1-p)*ml<=1)
    def visit(box,other,depth):
        if not (feasible(box) and feasible(other)):return
        (pl,pr),(sl,sh)=box
        (ul,ur),(tl,th)=other
        if pl*(sl-ml)+ul*(tl-ml)+ml>1:return
        d=(pl,ul,sl,sh,tl,th)
        if all(good(n,m,d) for n in product(*box) for m in product(*other)):return
        if depth>=maxdepth:raise ArithmeticError(f'pair cells fail at {box} and {other}')
        rect=list(box+other)
        # Use the axis with greatest remaining size in natural units.
        widths=[float((b-a)/(max(F(1,3),a) if k%2==0 else max(ml,a))) for k,(a,b) in enumerate(rect)]
        k=max(range(4),key=widths.__getitem__)
        lo,hi=rect[k];mid=(lo+hi)/2
        for v0,v1 in [(lo,mid),(mid,hi)]:
            rect[k]=(v0,v1)
            visit(tuple(rect[:2]),tuple(rect[2:]),depth+1)
    active=sorted({(ip+i,js+j) for ip,js in cells for i,j in product(range(2),repeat=2)})
    parents={n:[] for n in active}
    for ip,js in cells:
        for di,dj in product(range(2),repeat=2):parents[ip+di,js+dj].append((ip,js))
    needed=set()
    for n,m in combinations_with_replacement(active,2):
        i,a=n;j,b=m
        d=P[max(0,i-1)],P[max(0,j-1)],S[max(0,a-1)],S[min(len(S)-1,a+1)],S[max(0,b-1)],S[min(len(S)-1,b+1)]
        if not good((P[i],S[a]),(P[j],S[b]),d):
            needed.update(tuple(sorted((c1,c2))) for c1 in parents[n] for c2 in parents[m])
    for a,b in sorted(needed):visit(hull(a),hull(b),0)
    print('Refined conditional-pair certificate',v,ml,mh,'cells',len(cells),'rechecked cell pairs',len(needed),flush=True)
    return v,ml,mh
