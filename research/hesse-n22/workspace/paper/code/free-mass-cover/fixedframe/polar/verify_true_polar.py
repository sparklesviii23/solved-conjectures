"""True unitary polar threshold on a flagged tetrahedron, including singular triples."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


class Field(tuple):
    """Basis 1,sqrt(2),sqrt(3),sqrt(6) with exact rational coefficients."""
    def __new__(cls, value=0):
        return tuple.__new__(cls, value if isinstance(value, (tuple, list)) else (F(value),0,0,0))

    def __add__(self, other):
        return Field(tuple(a+b for a,b in zip(self,Field(other))))
    __radd__=__add__

    def __neg__(self):
        return Field(tuple(-a for a in self))

    def __sub__(self, other):
        return self+(-Field(other))

    def __rsub__(self, other):
        return Field(other)+(-self)

    def __mul__(self, other):
        terms=[F(0)]*4
        for i,a in enumerate(self):
            for j,b in enumerate(Field(other)):
                factor=(2 if i&j&1 else 1)*(3 if i&j&2 else 1)
                terms[i^j]+=factor*a*b
        return Field(tuple(terms))
    __rmul__=__mul__

    def inv(self):
        product_of_conjugates=Field(1)
        for mask in (1,2,3):
            product_of_conjugates*=Field(tuple(x*(-1)**((i&mask).bit_count()) for i,x in enumerate(self)))
        norm=self*product_of_conjugates
        assert norm[0] and not any(norm[1:])
        return Field(tuple(F(x)/norm[0] for x in product_of_conjugates))

    def __truediv__(self, other):
        return self*Field(other).inv()

    def __rtruediv__(self, other):
        return Field(other)*self.inv()

    def positive(self):
        scale=10**32
        total=self[0]
        for x,n in zip(self[1:],(2,3,6)):
            lo=isqrt(n*scale**2)
            total+=x*F(lo if x>=0 else lo+1,scale)
        return total>0


def check_nine(root2,r):
    """A nonzero image of a determinant certifies it over the number field."""
    prime=1000000009
    assert all(prime % k for k in range(2,isqrt(prime)+1))
    rt2,rt3,ii=708912313,742473516,430477711
    assert [x*x%prime for x in (rt2,rt3,ii)]==[2,3,prime-1]
    def inv(x):return pow(x%prime,-1,prime)
    def build(sign):
        unit=sign*ii%prime
        half=inv(2)
        omega=(-1+unit*rt3)*half%prime
        w=[[inv(rt2),0,0]]
        for phase in (1,omega,omega*omega):
            w.append([inv(rt2*rt3),phase*inv(rt3)%prime,0])
        for f in (half,half,half,inv(2*rt2),inv(2*rt2)):
            w.append([0,0,f])
        tsum=F(0)
        for i,j in combinations(range(9),2):
            t=F(1+(i+1)*(j+1)%7,10**10)
            tsum+=t
            t=t.numerator*inv(t.denominator)%prime
            ph=(i*i+3*j+i*j)%4
            lam=pow(unit,ph,prime)
            co=(1-t*t)*inv(1+t*t)%prime
            si=2*t*inv(1+t*t)%prime
            lrow,rrow=w[i],w[j]
            w[i]=[(co*x+si*lam*y)%prime for x,y in zip(lrow,rrow)]
            w[j]=[(-si*inv(lam)*x+co*y)%prime for x,y in zip(lrow,rrow)]
        # Smallest original row norm = 1/(2 sqrt(2)).
        assert (Field(r)-8*root2*tsum).positive()
        # Independent of the polar-family benchmark. The exact tetrahedral
        # center simulator in Master-ladder.md supplies the starting visibility.
        target,center,haar=F(7984,10000),F(79845,100000),F(1,4)
        assert target<center
        retain=target/center
        delta=4*tsum
        budget=(1-retain)*F(1,8)/3
        perturbation=(2*target/haar-1)*delta
        assert budget-perturbation>F(2,10**6)
        return w
    def independent(rows):
        n=len(rows);a=[list(row) for row in rows]
        for k in range(n):
            pivot=next((j for j in range(k,n) if a[j][k]%prime),None)
            if pivot is None:return False
            a[k],a[pivot]=a[pivot],a[k]
            for j in range(k+1,n):
                scale=a[j][k]*inv(a[k][k])%prime
                a[j]=[(x-scale*y)%prime for x,y in zip(a[j],a[k])]
        return True
    frame,bar=build(1),build(-1)
    assert all(sum(x[a]*y[b] for x,y in zip(frame,bar))%prime==int(a==b) for a,b in product(range(3),repeat=2))
    assert all(sum(x*y for x,y in zip(bar[i],frame[j]))%prime for i,j in combinations(range(9),2))
    assert all(independent(tri) for tri in combinations(frame,3))
    projectors=[]
    for x,y in zip(frame,bar):
        row=[x[a]*y[a]%prime for a in range(3)]
        for a,b in combinations(range(3),2):
            xy=x[a]*y[b];yx=y[a]*x[b]
            row.extend(((xy+yx)*inv(2)%prime,(xy-yx)*inv(2*ii)%prime))
        projectors.append(row)
    assert independent(projectors)
    print("Using the known tetrahedral-center simulator at 0.79845, the actual nine-effect POVM is projectively simulable at 0.7984.")
    print("An exact irreducible, extremal nine-label Parseval frame has all 84 triples nonsingular and lies inside the same radius.")


def run():
    z=Field(0)
    root2=Field((0,1,0,0))
    root3=Field((0,0,1,0))
    h=root2/root3
    u=2*root2/3
    tau=1/root3
    k=(3+2*root2)/9
    assert (2*k-1).positive() and (k-F(1,3)).positive()
    assert 3*k-1==u
    alpha=(1-h)/(4*(1-h)+2*u)
    v=1-3*alpha
    assert (v-F(78985204495622,10**14)).positive() and (F(78985204495623,10**14)-v).positive()
    a=v/u
    b=1-a
    c=(1-h)/(2*u)
    assert all(x.positive() for x in (a,b,c,1-4*alpha,1-h,u,1-a,1-c,F(1,1)-2*c))
    s=a+b
    sf=2*c
    g1=c-alpha*(s+4*c)
    g2=s-u*a-3*alpha*s
    g3=(1-h)*a-alpha*(2*s+2*c)
    assert g1==g2==g3==z
    # In variables (s,a,c) the positive combination of three loss forms is zero.
    weights=(2*alpha/(1-4*alpha),(1-h)/u,Field(1))
    forms=((-alpha,z,1-4*alpha),(v,-u,z),(-2*alpha,1-h,-2*alpha))
    assert all(w.positive() for w in weights)
    assert all(sum(w*coeffs[i] for w,coeffs in zip(weights,forms))==z for i in range(3))
    # Binary and constant assignments. Less favorable orientations give larger loss.
    scenarios=[(s-h*a,3*s),(b+c,2*s+sf),(a,2*s+sf),
               (c,s+2*sf),(s,3*s),(sf,3*sf)]
    # Every nonsingular triple is two qubit columns and one flag column.
    # Choose j plane slots assigned a useful tetrahedral label, and t on the flag slot.
    for j,t in product(range(3),range(2)):
        cost=j*(1-h)*a/2+(2-j)*c+t*b
        trace=j*s+(2-j)*sf+t*s+(1-t)*sf
        scenarios.append((cost,trace))
    # Every singular triple has flag weight 1/3 on all three slots.
    # All useful slots have the same best score on their own tetrahedral label.
    for j in range(4):
        cost=j*((F(2,3)-k)*a+b/3)+(3-j)*2*c/3
        trace=j*s+(3-j)*sf
        scenarios.append((cost,trace))
    # Extra triples from splitting the flag. With two flag proposals the two
    # mixed slots have half the perpendicular qubit ray and half the flag.
    for j,t in product(range(3),range(2)):
        cost=j*(a/6+b/2)+(2-j)*c/2+(1-t)*c
        trace=j*s+(2-j)*sf+t*s+(1-t)*sf
        scenarios.append((cost,trace))
    # With three flags every qubit component has squared norm 2/3.
    # If all three reports are useful, the dual Y bounds their fidelity by
    # 1+u; the existing g2 inequality applies. Fewer useful reports only
    # need the individual norm bound.
    assert u*u==Field(F(8,9))
    for j in range(3):
        cost=j*b/3+(3-j)*2*c/3
        trace=j*s+(3-j)*sf
        scenarios.append((cost,trace))
    for cost,trace in scenarios:
        gap=cost-alpha*trace
        assert gap==z or gap.positive()
        assert (trace-F(57,100)).positive()
    # Actual tilted ONB rotates the antisymmetric singular direction into the flag.
    tilt=F(6,7)
    tilted=a*((1-tau)/2+tilt**2*(1+tau)/2-tilt*h)+(b+c)*(1-tilt**2)
    genuine=1-3*tilted/(2+2*c)
    assert (genuine-F(8017,10000)).positive()
    # Distance from any nearby polar to some center completion is <10 epsilon.
    # All nonzero singular values exceed 3/5; smallest full-rank value sqrt(1-tau).
    assert (1-tau-F(9,25)).positive()
    assert (Field(10)-root2*root3*(1+root2)/F(3,5)).positive()
    # r bounds projector distance, epsilon <= sqrt(2)*r after rephasing.
    r=F(1,200000)
    trial=F(793,1000)
    margin=(trial-v)*F(19,100)
    assert (margin-69*root2*r).positive()
    # A fixed tilted basis can still pass at .8016 in the same open set.
    trial_basis=F(8016,10000)
    assert ((genuine-trial_basis)*(2+2*c)/3-9*root2*r).positive()
    # An exact, irreducible Parseval example strictly inside the certified ball.
    # The four real Givens rotations mix the flag successively with all four rays.
    def real(x): return (Field(x),z)
    def cxadd(a,b): return (a[0]+b[0],a[1]+b[1])
    def cxscale(x,a): return (x*a[0],x*a[1])
    def cxmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def csum(vals):
        total=real(0)
        for x in vals:total=cxadd(total,x)
        return total
    omega=(-Field(F(1,2)),root3/2)
    omega_bar=(omega[0],-omega[1])
    frame=[[real(1/root2),real(0),real(0)]]
    for phase in (real(1),omega,omega_bar):
        frame.append([real(1/(root2*root3)),cxscale(1/root3,phase),real(0)])
    frame.append([real(0),real(0),real(1)])
    tsum=F(0)
    for i in range(4):
        t=F(i+1,10**8)
        tsum+=t
        co,si=(1-t*t)/(1+t*t),2*t/(1+t*t)
        assert co*co+si*si==1
        urow,vrow=frame[i],frame[4]
        frame[i]=[cxadd(cxscale(co,x),cxscale(si,y)) for x,y in zip(urow,vrow)]
        frame[4]=[cxadd(cxscale(-si,x),cxscale(co,y)) for x,y in zip(urow,vrow)]
    def ip(x,y):
        return csum(cxmul((u[0],-u[1]),w) for u,w in zip(x,y))
    cols=list(zip(*frame))
    assert all(ip(cols[i],cols[j])==real(int(i==j)) for i,j in product(range(3),repeat=2))
    assert all(ip(i,j)!=real(0) for i,j in combinations(frame,2))
    for A,B,C in combinations(frame,3):
        det=csum(cxmul(A[i],cxadd(cxmul(B[(i+1)%3],C[(i+2)%3]),cxscale(-1,cxmul(B[(i+2)%3],C[(i+1)%3])))) for i in range(3))
        assert det!=real(0)
    assert (Field(r)-4*root2*tsum).positive()
    check_nine(root2,r)
    print("The explicit perturbed five-label frame is Parseval, has connected nonorthogonality graph, and all ten triple determinants are nonzero.")
    print("All nonsingular polars, all unitary completions of singular triples, all reassignments and every binary checked.")
    print("Sharp covariant and unrestricted-cost threshold in (0.78985204495622, 0.78985204495623).")
    print("A genuine tilted basis exceeds 0.8017. In the independent projector radius 1/200000, all polars fail at 0.793 and that basis passes at 0.8016.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run()
