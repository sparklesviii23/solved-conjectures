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


def check_row_box(net,p,pr,sl,sr,v,ml,depth=0):
    if min(min(row) for row in net)>=0:return True
    if sl*(1-v+3*v*p)>1+2*v or sr*v*(2-3*p)<1-v or p*sl+(1-p)*ml>1:return True
    if depth==12:return False
    # De Casteljau halves of the bidegree (3,2) row polynomial.
    def halves(line):
        tri=[line]
        while len(tri[-1])>1:
            line=tri[-1];tri.append([(a+b)/2 for a,b in zip(line,line[1:])])
        return [r[0] for r in tri],[r[-1] for r in reversed(tri)]
    if depth%2==0:
        split=[halves(list(r)) for r in zip(*net)];pm=(p+pr)/2
        return (check_row_box(list(zip(*(z[0] for z in split))),p,pm,sl,sr,v,ml,depth+1) and
                check_row_box(list(zip(*(z[1] for z in split))),pm,pr,sl,sr,v,ml,depth+1))
    split=[halves(row) for row in net];sm=(sl+sr)/2
    return (check_row_box([z[0] for z in split],p,pr,sl,sm,v,ml,depth+1) and
            check_row_box([z[1] for z in split],p,pr,sm,sr,v,ml,depth+1))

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
        drop=[max(F(0),table[ii,js][-1]-table[ii,js+1][-1]) for ii in (ip,ip+1)]
        values=[]
        for i in range(4):
            x=F(i,3);p=(1-x)*P[ip]+x*P[ip+1];line=[]
            for j in range(3):
                y=F(j,2);s=(1-y)*S[js]+y*S[js+1]
                weights=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
                A,B,C,D,lam=[sum(k*r[g] for k,r in zip(weights,vertices)) for g in range(5)]
                bound=(w-v)*s+3*v*same*s*p*p+3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                bound+=lam*(alpha*s-k*mh)+h*(2*alpha-v*mh/3)-nu*(s-1)-F(1,10**12)
                curvature=(S[js+1]-S[js])*y*(1-y)*((1-x)*drop[0]+x*drop[1])
                line.append(p*(bound-curvature/4)-mu*(1-9*p))
            values.append(line)
        net=[[sum(inv3[i][a]*inv2[j][b]*values[a][b] for a,b in product(range(4),range(3))) for j in range(3)] for i in range(4)]
        if not check_row_box(net,P[ip],P[ip+1],S[js],S[js+1],v,ml):
            raise ArithmeticError(f"row {(ip,js)} fails physical subcell check")
    count=0
    active=sorted({(ip+i,js+j) for ip,js in cells for i,j in product(range(2),repeat=2)})
    for n,m in combinations_with_replacement(active,2):
        i,a=n;j,b=m
        pl,ul=P[max(0,i-1)],P[max(0,j-1)]
        sl,sh=S[max(0,a-1)],S[min(len(S)-1,a+1)]
        tl,th=S[max(0,b-1)],S[min(len(S)-1,b+1)]
        c1=1-2*alpha-alpha*tl/sh;c2=1-2*alpha-alpha*sl/th
        if min(c1,c2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:continue
        xmax=min(F(1),(1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
        p,s,u,t=P[i],S[a],P[j],S[b]
        A,B,C,D,la=table[n];E,G,H,J,lb=table[m]
        good=alpha*(la*t+lb*s)/2
        base=plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s+good,ONE),(-B-G-good,X))
        one=plus((s*u,by),(-s*p,bx),(-C,ONE));two=plus((t*p,by),(-t*u,bx),(-H,ONE))
        charge=h+(la+lb)/2
        for y,z,bounds in polygon(c1,c2,sl/th,tl/sh,v,xmax):
            poly=plus((1,base),(y[0],one),(y[1],variable_times(one)),
                              (z[0],two),(z[1],variable_times(two)))
            cost=tuple(charge*(s*ya+t*za) for ya,za in zip(y,z))
            if not check_polar(poly,cost,bounds):
                raise ArithmeticError(f"pair {n},{m} interval {tuple(map(float,bounds))} y={y}, z={z}")
            count+=1
    print("Verified unrestricted trace-slope polar qutrit band",v,ml,mh,"cells",len(cells),"pair vertices",count,flush=True)
    return v,ml,mh
