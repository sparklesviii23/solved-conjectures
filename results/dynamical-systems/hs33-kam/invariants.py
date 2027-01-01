"""Additional local consistency checks. These do not replace the tail proof."""
from itertools import combinations_with_replacement
from flint import arb_mat

N = range(6)
J = arb_mat(6, 6, [int(j == i+3) - int(i == j+3) for i in N for j in N])
modes = [list(combinations_with_replacement(N, d)) for d in range(4)]
lookups = {}
for d in (1, 2):
    for w in modes[d]:
        lookups[w] = [(modes[d+1].index(tuple(sorted(w + (j,)))), w.count(j)+1)
                      for j in N]


def field(x):
    a, b, c, l, m, n = x
    g = (b*n-c*m)/a
    w = (n-2*g)/a
    r = (b*b + c*c).sqrt()**3
    u = ((a-b)**2 + c*c).sqrt()**3
    return arb_mat(6, 1, [2*l+m, 2*m+l+c*w, 2*n-g-b*w,
                          -g*w-1/(a*a)-(a-b)/u, n*w-b/r+(a-b)/u, -m*w-c/r-c/u])


def vanishes(M, msg):
    if not all(z.is_finite() and z.contains(0) for z in M.entries()):
        raise ArithmeticError(msg)


def local_jet(p, y, D):
    A = D[0]
    vanishes(A * field(p) - field(y), "flow commutation")
    vanishes(A.transpose() * J * A - J, "constant symplectic defect")
    R = {}
    for w, selection in lookups.items():
        data = D[len(w)]
        R[w] = arb_mat(6, 6, [data[i, j] * m for i in N for (j, m) in selection])
        P = A.transpose() * J * R[w]
        defect = P - P.transpose()
        if len(w) == 2:
            i, j = w
            cross = R[i,].transpose() * J * R[j,]
            defect += cross if i == j else cross - cross.transpose()
        vanishes(defect, "higher symplectic defect")
