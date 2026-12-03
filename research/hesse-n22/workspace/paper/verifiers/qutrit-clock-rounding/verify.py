"""Exact qutrit three-slot and direct nine-output certificates, standard library."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json


class Eisen:
    """a + b sqrt(-3), with rational coefficients."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, z):
        return Eisen(self.a+z.a, self.b+z.b)

    def __sub__(self, z):
        return Eisen(self.a-z.a, self.b-z.b)

    def __mul__(self, z):
        return Eisen(self.a*z.a-3*self.b*z.b, self.b*z.a+self.a*z.b)

    def scale(self, t):
        return Eisen(self.a*t, self.b*t)

    def conj(self):
        return Eisen(self.a, -self.b)

    def zero(self):
        return self.a == self.b == 0

    def abs_upper(self):
        return abs(self.a)+2*abs(self.b)


def inner(x,y):
    return sum((u.conj()*v for u,v in zip(x,y)), Eisen())


def projector(x):
    n=inner(x,x)
    assert n.b==0 and n.a>0
    return [[(z*w.conj()).scale(1/n.a) for w in x] for z in x]


def exact_frame():
    omega=Eisen(F(-1,2),F(1,2))
    rays=[]
    for j in range(3):
        for phase in (Eisen(1),omega,omega.conj()):
            v=[Eisen(),Eisen(1),phase.scale(-1)]
            rays.append(v[-j:]+v[:-j] if j else v)
    for (i,j),t in zip(((0,4),(1,8),(2,6),(3,7)), map(F,('1/17','1/12','2/19','1/7'))):
        a,b=rays[i],rays[j]
        phase=inner(a,b)
        assert (phase*phase.conj()-Eisen(1)).zero()
        c=(1-3*t*t)/(1+3*t*t)
        h=Eisen(0,2*t/(1+3*t*t))
        rays[i]=[z.scale(c)+h*phase.conj()*w for z,w in zip(a,b)]
        rays[j]=[w.scale(c)+h*phase*z for z,w in zip(a,b)]
    for x in rays:
        assert (inner(x,x)-Eisen(2)).zero()
    ps=list(map(projector,rays))
    for i in range(3):
        for j in range(3):
            assert (sum((p[i][j] for p in ps), Eisen())-Eisen(3*int(i==j))).zero()
    gram=[[(inner(a,b)*inner(b,a)).a/4 for b in rays] for a in rays]
    assert len({tuple(sorted(row)) for row in gram})>1
    # Linear independence of the effects certifies extremality and excludes a common reducing space.
    mat=[row[:] for row in gram]
    for col in range(9):
        assert mat[col][col]>0
        for j in range(col+1,9):
            ratio=mat[j][col]/mat[col][col]
            mat[j]=[u-ratio*v for u,v in zip(mat[j],mat[col])]
    assert any((inner(rays[i],rays[j])*inner(rays[j],rays[k])*inner(rays[k],rays[i])).b
               for i,j,k in combinations(range(9),3))
    # The single-triple sufficient condition cannot certify this example.
    for tri in combinations(range(9),3):
        sq=[(z*z.conj()).a/4 for i,j in combinations(tri,2) for z in (inner(rays[i],rays[j]),)]
        assert max(sq)>F(7,20)**2
    return ps


def exact_basis(vectors):
    a,b=[[Eisen(x,y) for x,y in row] for row in vectors]
    t=inner(a,b).scale(1/inner(a,a).a)
    c=[v-t*u for u,v in zip(a,b)]
    assert inner(a,c).zero()
    p,q=projector(a),projector(c)
    return (p,q,[[Eisen(int(i==j))-p[i][j]-q[i][j] for j in range(3)] for i in range(3)])


def verify_frame():
    ps=exact_frame()
    data=json.loads(Path(__file__).with_name('clock-bases.json').read_text())
    total=sum(sum(row['weights'][0]) for row in data)
    assert total>0 and len(data)==47
    sim=[[[Eisen() for j in range(3)] for i in range(3)] for n in ps]
    denom=10**14
    for row in data:
        weights=row['weights']
        assert len(weights)==3 and all(len(w)==9 and min(w)>=0 and sum(w)>0 for w in weights)
        mass=F(sum(weights[0]),total)
        for p,lab in zip(exact_basis(row['vectors']),weights):
            for n,k in enumerate(lab):
                if k==0:
                    continue
                w=mass*k/sum(lab)
                for i in range(3):
                    for j in range(3):
                        z=p[i][j].scale(w)
                        sim[n][i][j]=sim[n][i][j]+Eisen(F(z.a*denom//1,denom),F(z.b*denom//1,denom))
    probe=F(817320447,10**9)
    bound=F(0)
    for p,actual in zip(ps,sim):
        for i in range(3):
            row_sum=F(0)
            for j in range(3):
                target=p[i][j].scale(probe/3)+Eisen((1-probe)*int(i==j)/9)
                # Every component of each of at most 3*47 summands was rounded down.
                row_sum+=(target-actual[i][j]).abs_upper()+F(9*len(data),denom)
            bound=max(bound,row_sum)
    assert bound<F(1,10**6)
    for v,ray_radius in ((F(817,1000),0),(F(3,4),F(1,50))):
        allocated=v/probe
        assert 2*(allocated*bound+v*ray_radius/3)<(1-allocated)/8
    print('Exact equal-weight nine-ray POVM verified at 817/1000; 3/4 for projector radius 1/50.')
    print('47 rational orthonormal-basis measurements and a positive binary correction.')


def verify_triple():
    # At the exact cutoff (24t+1)^2=88; bounds locate the relevant positive root.
    def poly(t):
        return (24*t+1)**2-88
    assert poly(F(349,1000))<0<poly(F(7,20))
    # t=1/3 gives diagonal polar fidelity 25/27, hence visibility 7/9.
    assert 3*F(25,27)-2==F(7,9)>F(3,4)
    # Isotropic Hesse: the cosine triple-angle identity gives this visibility polynomial.
    def hesse_poly(t):
        return 72*t**3-36*t*t-18*t+1
    assert hesse_poly(F(7931284,10**7))<0<hesse_poly(F(7931285,10**7))
    print('Sharp single-triple 3/4 threshold lies between 349/1000 and 7/20 in overlap amplitude.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    verify_triple()
    verify_frame()
