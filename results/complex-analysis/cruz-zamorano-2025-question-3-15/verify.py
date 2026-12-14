"""Exact checks of the lengths and the geometric majorant in the proof."""
from fractions import Fraction as F

blocks = 0
for L in range(2, 9):
    for pi in range(2 * L):
        p = F(pi, 2)
        for q in [F(i, 2) for i in range(pi, 2 * L)] + [None]:
            for n in (1, 2, 5, 50, 500):
                wall = n * p / L
                mesh = n - wall if q is None else n * (q - p) / L
                gap = n - wall - mesh
                assert min(wall, mesh, gap) >= 0
                assert wall + mesh + gap == n and L * wall == n * p
                assert gap + mesh > 0
                if q is None:
                    assert gap == 0 and mesh > 0
                else:
                    assert L * (wall + mesh) == n * q
                blocks += 1
print("Block lengths including zero lengths and infinite q:", blocks)
# X=exp(-L), Y=exp(-L(D-1)). Then sinh(jL)/sinh(jLD)
# equals Y^j (1-X^(2j))/(1-(XY)^(2j)).
count = 0
for X in [F(1, m) for m in (3, 5, 10, 30)]:
    for Y in [F(1, k) for k in (3, 10, 30, 100, 1000)]:
        def ratio(j):
            return Y**j * (1 - X**(2*j)) / (1 - (X*Y)**(2*j))

        assert Y*(1-X**2) <= ratio(1) <= Y
        assert sum(2 * ratio(j) for j in range(2, 41)) <= 2*Y**2/(1-Y)
        # Middle-half first coefficient times sine >= 2/pi > 1/2.
        if Y <= F(1, 10):
            assert ratio(1)/2 - 2*Y**2/(1-Y) > Y/5
        count += 1
print("Rectangle ratio and series bounds:", count)
