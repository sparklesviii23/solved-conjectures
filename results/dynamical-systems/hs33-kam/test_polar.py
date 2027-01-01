"""Regression with an exact twisting rotation and nonlinear canonical shears."""
from itertools import product
from flint import arb, ctx
from polar import twist, require


def sheared(D):
    # S_j(q,p) = (q, p + t_j q^2). Generate the jet of S^-1 R_D S,
    # where R_D rotates the jth plane through theta_j + pi sum_k D_jk r_k^2.
    F = [{m: arb(0) for m in product(range(4), repeat=4) if 1 <= sum(m) <= 3}
         for _ in range(4)]

    def add(out, coeff, *indices):
        F[out][tuple(indices.count(k) for k in range(4))] += coeff

    for j, (theta, t) in enumerate([(arb(1)/2, 5), (arb(4)/3, -9)]):
        q, p = j, j+2
        s, c = theta.sin(), theta.cos()
        for k, x, y in ((q, c, s), (p, -s, c)):
            add(q, x, k)
            add(p, y, k)
            for i in range(4):
                a = arb.pi() * D[j][i % 2]
                add(q, -a*y, k, i, i)
                add(p, a*x, k, i, i)
            add(p, 2*s*t*t*x, q, q, k)
        add(q, -s*t, q, q)
        add(p, t*(c-c*c), q, q)
        add(p, 2*t*c*s, q, p)
        add(p, -t*s*s, p, p)
    return F


if __name__ == "__main__":
    ctx.prec = 352
    D = [[1, -3], [-3, 5]]
    _, _, _, signs, T, det = twist(sheared(D))
    require(signs == [1, 1], "wrong orientation")
    require(all(T[i][j].contains(D[i][j]) for i in range(2) for j in range(2)),
            "wrong twist")
    require(det.contains(-4) and det.rad() < arb("1e-70"), "wrong determinant")
    try:
        twist(sheared([[1, 2], [2, 4]]))
    except ArithmeticError as e:
        require(str(e) == "singular twist", "incorrect rejection")
    else:
        raise ArithmeticError("singular example accepted")
    print("PASS polarized normal form, two sheared exact regression cases")
