"""Verify the flagged-Hesse deletion obstruction and its physical repair."""
import gzip
import json
import sys
from fractions import Fraction as Rat
from pathlib import Path
from zipfile import ZipFile, is_zipfile

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if not is_zipfile(sys.argv[0]):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import verify_threshold as threshold
from verify_directional import Interval as I


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def conjugate(z):
    return z[0], -z[1]


def times(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def scale(z, k):
    return z[0] * k, z[1] * k


def real(x):
    return I(x), I(0)


def matrix_sum(*terms):
    return [[sum_complex(scale(M[i][j], coeff) for coeff, M in terms)
             for j in range(3)] for i in range(3)]


def sum_complex(entries):
    out = real(0)
    for z in entries:
        out = add(out, z)
    return out


def matmul(A, B):
    return [[sum_complex(times(x, y) for x, y in zip(row, col))
             for col in zip(*B)] for row in A]


def trace_pair(A, B):
    return sum(times(A[i][j], B[j][i])[0] for i in range(3) for j in range(3))


def ray_data():
    identity = [[real(int(i == j)) for j in range(3)] for i in range(3)]
    omegas = [real(1), (I(-1)/2, I(3).sqrt()/2), (I(-1)/2, -I(3).sqrt()/2)]
    rays = []
    for z in range(3):
        for x in range(3):
            raw = [scale(omegas[(j*z) % 3], [0,1,-1][j]) for j in range(3)]
            vec = [raw[(j-x) % 3] for j in range(3)]
            rays.append([[scale(times(a, conjugate(b)), Rat(1,2)) for b in vec] for a in vec])
    return identity, rays


def deletion_test(identity, rays):
    singular = [I(*bounds) for bounds in (threshold.d, threshold.m, threshold.h)]
    d, m, h = singular
    u = (m + h)/(3 - d)
    alpha = (1-u*u)/3
    v = 1-4*alpha
    b = Rat(-17,25)
    white = alpha*(1+4*b+d)
    majorant = v*(1+b)+white
    assert min(majorant.lo, v.lo, (-v*(b+d)-white).lo) > Rat(1,10)
    active = sorted({tuple(sorted(permutation[j] for j in (0,1,3)))
                     for permutation in threshold.maps})
    triples = [S for S in active if 0 not in S]
    assert len(active) == 72 and len(triples) == 48
    for S in triples:
        frame = matrix_sum(*[(1, rays[i]) for i in S])
        projectors = []
        for j in range(3):
            s, t, k = [singular[(j+i) % 3] for i in range(3)]
            numerator = matmul(matrix_sum((1,frame),(-t*t,identity)),
                               matrix_sum((1,frame),(-k*k,identity)))
            projectors.append(matrix_sum((1/((s*s-t*t)*(s*s-k*k)), numerator)))
        C = matrix_sum((u/d,projectors[0]), (1/m,projectors[1]), (1/h,projectors[2]))
        f = trace_pair(rays[0], projectors[0]) - Rat(1,3)
        a = I(0)
        for i in S:
            Q = matrix_sum((1,identity), (-1,rays[i]))
            V = matmul(matmul(matmul(matmul(Q,C),rays[i]),C),Q)
            a += trace_pair(rays[0], matrix_sum((1,V),(-alpha,Q)))
        assert (f-4*a).lo > Rat(2,25)
    print("All 48 active triples omitting ray zero satisfy the strict 2/25 separator.")


def read_atoms():
    if is_zipfile(sys.argv[0]):
        with ZipFile(sys.argv[0]) as archive:
            data = archive.read("deleted_frame.json.gz")
    else:
        data = Path(__file__).with_name("deleted_frame.json.gz").read_bytes()
    return json.loads(gzip.decompress(data))


def integer_dot(left, right):
    return (sum(a*c+b*d for (a,b),(c,d) in zip(left,right)),
            sum(a*d-b*c for (a,b),(c,d) in zip(left,right)))


def absolute_bound(z):
    return max(abs(z.lo), abs(z.hi))


def repaired_frame(identity, rays):
    den = 10**12
    mass_den = 24*den
    atoms = read_atoms()
    assert len(atoms) == 96 and sum(a['mass'] for a in atoms) == mass_den
    totals = [[[[0,0] for j in range(4)] for i in range(4)] for l in range(9)]
    polar_error = Rat(1,10**10)
    for atom in atoms:
        weight, labels, M = atom['mass'], atom['labels'], atom['matrix']
        assert weight > 0 and len(set(labels)) == 4
        assert len(M) == 4 and all(len(row) == 4 for row in M)
        columns = list(zip(*M))
        for i, col in enumerate(columns):
            error = 0
            for j, other in enumerate(columns):
                x, y = integer_dot(col, other)
                error += abs(x-int(i == j)*den**2) + abs(y)
            assert error <= polar_error * den**2
        for col, label in zip(columns, labels):
            assert 1 <= label <= 9
            for i in range(4):
                for j in range(4):
                    if (i == 3) != (j == 3):
                        continue
                    x, y = integer_dot([col[j]], [col[i]])
                    totals[label-1][i][j][0] += weight*x
                    totals[label-1][i][j][1] += weight*y
    whitening = matrix_sum((1/I(3).sqrt(), identity),
                            (1/I(2).sqrt()-1/I(3).sqrt(), rays[0]))
    s = Rat(79145045,10**8)
    b = Rat(79145,100000)
    lmbda = b/s
    # Distances from the symmetrized approximate matrices to D_s(E_i).
    for label in range(1,10):
        tr = Rat(3,8) if label < 9 else Rat(1)
        top = matmul(matmul(whitening, rays[label]),whitening) if label < 9 else matrix_sum((0,identity))
        M = totals[label-1]
        row_err = []
        for i in range(4):
            err = 0
            for j in range(4):
                e = top[i][j] if i < 3 and j < 3 else real(int(i == j == 3 and label == 9))
                desired = add(scale(e,s), real((1-s)*tr*int(i == j)/4))
                for a, c in zip(desired, M[i][j]):
                    err += absolute_bound(a-Rat(c, mass_den*den**2))
            row_err.append(err)
        # Each label occurs at most once per atom.
        error = max(row_err) + 3*polar_error
        assert error < Rat(2,10**9)
        assert 7*lmbda*error < (1-lmbda)*tr/4
    # Independent perturbations of all nine normalized ququart effects.
    t = Rat(782331,10**6)
    assert t > threshold.vh
    radius = Rat(1,5000)
    assert (8*t-1)*radius < (1-t/b)*Rat(3,32)
    assert b*Rat(53,1000)**2 < (b-t)/4
    print("Radius 53/1000 in each used ray certifies the full complementary-cost family at 782331/1000000.")
    print("Whitened eight-ray qutrit + sharp flag passes at 79145/100000.")
    print("Every normalized nine-effect perturbation of per-effect operator radius 1/5000 passes at 782331/1000000.")


if __name__ == "__main__":
    ident, projectors = ray_data()
    deletion_test(ident, projectors)
    repaired_frame(ident, projectors)
