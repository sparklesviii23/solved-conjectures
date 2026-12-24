# r5_xj.py -- from r5_columns.out compute, for integers 21 <= j <= JMAX, s_top(j) = max_c min(s_c, beta_c/j) and the
# coverage bound X_j >= x(s_top(j), j) = (N^ + beta a~)/s^2 <= (c^2 + s^2/24 + j s ATMAX_c)/s^2 (Theorem S: (ii) holds
# for all n >= X_j + 1).  Prints selected j and the maximum of X_j over 21 <= j <= J for J in a list.
# Replay: python -I r5_xj.py [JMAX]
import math, sys
C = math.pi*math.sqrt(2/3); c = C/2
cols = [tuple(float(t) for t in l.split()) for l in open('r5_columns.out') if l.strip()]
def X(j):
    best = None
    for (N, KD, sb, beta, at) in cols:
        st = min(sb, beta/j)
        if best is None or st > best[0]: best = (st, at, N)
    st, at, N = best
    return (c*c + st*st/24 + j*st*at)/(st*st), st, N
if __name__ == "__main__":
    JM = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    mx = 0
    for j in range(21, JM+1):
        x, st, N = X(j); mx = max(mx, x)
        if j in (21, 30, 40, 50, 60, 70, 80, 90, 100, 120, 150, 200, 300, 500, 1000, 2000, 5000, 10000) or j == JM:
            print("j=%5d  s_top=%.6g (column N'_b=%g)  X_j <= %.6g   X_j/j^2 = %.3f   max_{21<=i<=j} X_i <= %.6g" % (j, st, N, x, x/j**2, mx))
