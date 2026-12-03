"""Exact two-type obstruction to the scalar polar row relaxation at .71."""
from fractions import Fraction as F
from pathlib import Path
import sys

# The standalone archive exposes its exact STAR polynomials as a Python module.
sys.path.insert(0, str(Path(__file__).with_name("verify_polar_extension.pyz")))
from verify import polynomials, polar_majorant


def linear_solve(columns, target):
    size = len(target)
    rows = [list(row) + [rhs] for row,rhs in zip(zip(*columns), target)]
    for j in range(size):
        pivot = next(i for i in range(j,size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [z/rows[j][j] for z in rows[j]]
        for i in range(size):
            if i != j:
                factor = rows[i][j]
                rows[i] = [a-factor*b for a,b in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def run():
    v = F(71,100)
    alpha = (1-v)/3
    p = [F(3,16),F(1,20)]
    counts = [4,5]
    s = [F(9,25), F(73,25)]
    assert sum(k*x for k,x in zip(counts,p)) == 1
    assert sum(k*x*y for k,x,y in zip(counts,p,s)) == 1
    assert all((1-v)/(v*(2-3*a)) <= b <= (1+2*v)/(1-v+3*v*a) for a,b in zip(p,s))
    raw, same, bx, by, U, V = polynomials(v)
    def value(poly,x):
        return sum(a*x**k for k,a in enumerate(poly))
    # Each atom chooses one unordered pair type, an overlap x/30,
    # and the two endpoint switches for its normalized directional costs.
    atoms = [(0,0,0,0,0), (0,0,0,1,1), (0,0,10,1,1),
             (0,1,7,1,0), (0,1,0,0,1), (0,1,16,1,1), (1,1,19,1,1)]
    columns, losses = [], []
    for i,j,k,first,second in atoms:
        x = F(k,30)
        a,b = p[i],p[j]
        c,d = s[i],s[j]
        assert 9*a*b*x <= (1-3*a)*(1-3*b)
        # The 999/1000 shrink makes both planted-binary caps strict.
        z1 = first*F(999,1000)*min(1-x, 1-2*alpha-alpha*d/c)
        z2 = second*F(999,1000)*min(1-x, 1-2*alpha-alpha*c/d)
        assert 0 <= z1 <= 1-x and 0 <= z2 <= 1-x
        assert z1 < 1-2*alpha-alpha*d/c and z2 < 1-2*alpha-alpha*c/d
        col = [F(0)]*7
        col[i+j] = F(1)
        ci = (counts[j] - int(i==j))*b
        cj = (counts[i] - int(i==j))*a
        if i==j:
            ci /= 2
            cj /= 2
        col[3+i] += ci*x
        col[3+j] += cj*x
        col[5+i] += ci*z1
        col[5+j] += cj*z2
        columns.append(col)
        copies = counts[i]*counts[j] if i!=j else counts[i]*(counts[i]-1)//2
        cost = (c*b+d*a)*value(U,x) + (c*a+d*b)*value(V,x)
        cost += (b*value(by,x)-a*value(bx,x))*c*z1
        cost += (a*value(by,x)-b*value(bx,x))*d*z2
        losses.append(3*copies*a*b*cost)
    target = [F(1)]*3 + [F(1,3)-a for a in p] + [F(1,3)]*2
    masses = linear_solve(columns,target)
    assert all(mass > 0 for mass in masses)
    assert all(sum(weight*col[i] for weight,col in zip(masses,columns))==rhs for i,rhs in enumerate(target))
    surplus = raw-v+3*v*same*sum(k*a**3*b for k,a,b in zip(counts,p,s))
    surplus += sum(a*b for a,b in zip(masses,losses))
    a,b = polar_majorant(v)
    polar_cut = sum(n*pi*si*(a-b*pi) for n,pi,si in zip(counts,p,s))-2*alpha+v*s[0]/3
    assert surplus < -F(2,1000) and polar_cut > 0
    print("At v=71/100 and normalized minimum 9/25, the pair relaxation has surplus",surplus)
    print("Its scalar necessary polar-row inequality has strictly positive left side",polar_cut)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run()
