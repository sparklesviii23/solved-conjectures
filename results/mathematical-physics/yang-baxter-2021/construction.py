"""Exact local completions and global families for Iantovics--Nichita (2021).

The order of a public triple is (alpha, beta, gamma), as in Eq. (4).
No floats are needed. The command-line interface uses fractions.Fraction.
"""
import argparse
from fractions import Fraction
from itertools import product
import json


def to_dec(triple):
    a, b, c = triple
    return a-c, b-c, a


def from_dec(triple):
    d, e, k = triple
    return k, k+e-d, k-d


def completion_constraints(first, second):
    """Return P and row L in (d,e,k) coordinates (Theorem 1)."""
    d1, e1, k1 = to_dec(first)
    d2, e2, k2 = to_dec(second)
    return (d2*d1, e2*e1, d1*k2+e2*k1), (e1*k2, d2*k1, -d2*e1)


def completion_basis(first, second):
    """A basis of all permissible third triples, in (alpha,beta,gamma)."""
    point, row = completion_constraints(first, second)
    if any(point):
        return (from_dec(point),)
    pivot = next((i for i, value in enumerate(row) if value), None)
    basis = []
    for i in range(3):
        if i == pivot:
            continue
        vector = [0] * 3
        if pivot is None:
            vector[i] = 1
        else:
            # Division-free: v = row[pivot] e_i - row[i] e_pivot.
            vector[i] = row[pivot]
            vector[pivot] = -row[i]
        basis.append(from_dec(vector))
    return tuple(basis)


def residuals(first, second, third):
    """Left sides of equations (5)--(9), in the same printed order."""
    a,b,c = first
    d,e,f = second
    g,h,i = third
    return (
        (e-f)*(a*h-g*b)+(a-c)*(d*h-g*e),
        e*(b-c)*(g-i)+(d-f)*(h*c-b*i),
        a*e*(g-i)+d*i*(c-a)+f*(a*i-g*c),
        a*e*(h-i)+e*i*(c-b)+f*(b*i-h*c),
        a*(d-f)*(h-i)+(b-c)*(g*f-d*i),
    )


def compatible(first, second, third):
    p, ell = completion_constraints(first, second)
    v = to_dec(third)
    return (all(p[i]*v[j] == p[j]*v[i] for i,j in ((0,1),(0,2),(1,2)))
            and sum(a*b for a,b in zip(ell,v)) == 0)


def invertibility_factor(triple):
    """Nonzero iff R is invertible on a finite-dimensional unital A, dim >=2."""
    a,b,c = triple
    return c*(a+b-c)


def affine_family(x, u, v, a, f, chi=lambda x: 1, h=lambda x: 0,
                  divide=lambda a, b: a/b):
    """Normalized affine solution using any character and affine cocycle.

    a and f are color functions; chi is multiplicative on spectral addition,
    h satisfies h(x+y)=h(y)+chi(y)*h(x). For integer or rational color data,
    use divide=fractions.Fraction or pass Fraction values to a for exactness.
    """
    r = divide(chi(x)*a(v), a(u))
    k = a(v)*(f(v)-chi(x)*f(u)+h(x))
    return from_dec((1,r,k))


def polynomial_example(x, u, v):
    q = u*v*(x+v-u)
    return q, q+v-u, q-u


def self_test():
    triples = tuple(product((-1,0,1), repeat=3))
    pair_counts = {1:0, 2:0, 3:0}
    n = 0
    for first, second in product(triples, repeat=2):
        basis = completion_basis(first, second)
        pair_counts[len(basis)] += 1
        assert all(not any(residuals(first, second, vector)) for vector in basis)
        for third in triples:
            assert compatible(first,second,third) == (not any(residuals(first,second,third)))
            n += 1
    for x,y,u,v,w in product(range(1,4),repeat=5):
        for fun in (
            polynomial_example,
            lambda x,u,v: affine_family(x,u,v,Fraction,lambda v:v,h=lambda x:2*x),
            lambda x,u,v: affine_family(x,u,v,Fraction,lambda v:v,chi=lambda x:2**x),
            lambda x,u,v: (v,v-1,v-1),
            lambda x,u,v: (1,u,1),
            lambda x,u,v: (0,1,0),
            lambda x,u,v: from_dec((0,0,1) if x%2 else (1,1,0)),
        ):
            assert not any(residuals(fun(x,u,v),fun(y,v,w),fun(x+y,u,w)))
    assert all(pair_counts.values())
    print(f"{n:,} exact coefficient tests; all completion dimensions {pair_counts}; "
          "seven exact spectral constructions passed.")


def parse_triple(value):
    try:
        a,b,c=(Fraction(x) for x in value.split(","))
        return a,b,c
    except (ValueError,ZeroDivisionError) as err:
        raise argparse.ArgumentTypeError("expected three comma-separated rationals") from err


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="command", required=True)
    solve = cmds.add_parser("complete",help="return a basis for all compatible third triples")
    solve.add_argument("first",type=parse_triple)
    solve.add_argument("second",type=parse_triple)
    check = cmds.add_parser("check",help="check all five equations at a prescribed triple of slots")
    for arg in ("first","second","third"):
        check.add_argument(arg,type=parse_triple)
    cmds.add_parser("test",help="run exact local and spectral smoke tests")
    args = parser.parse_args()
    if args.command == "complete":
        space = completion_basis(args.first,args.second)
        print(json.dumps({"coordinates":["alpha","beta","gamma"],
                          "basis":[list(map(str,row)) for row in space]},indent=2))
    elif args.command == "check":
        residual = residuals(args.first,args.second,args.third)
        print(json.dumps({"compatible":not any(residual),
                          "residuals":list(map(str,residual)),
                          "third_invertibility_factor":str(invertibility_factor(args.third))},indent=2))
    else:
        self_test()


if __name__ == "__main__":
    main()
