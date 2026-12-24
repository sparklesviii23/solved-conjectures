# beta^q_k for I_n (path edge ideal) and S/I_n, J_n (cycle) and S/J_n, exact.
# alpha_j(S/I_n) = C(n-j+1, j) (independent sets of path P_n); alpha_j(S/J_n) = n/(n-j) C(n-j, j) (cycle C_n), j < n
# Replay: python3 -I beta.py NMAX
import sys
from math import comb
def ind_path(n, j): return comb(n-j+1, j)
def ind_cycle(n, j):
    if j == 0: return 1
    return n*comb(n-j, j)//(n-j) if j < n else 0
def beta(alpha, q, k): return sum((-1)**(k-j)*comb(q-j, k-j)*alpha[j] for j in range(k+1))
def hdepth(alpha, n):
    best = 0
    for q in range(n+1):
        if all(beta(alpha, q, k) >= 0 for k in range(q+1)): best = q
    return best
def data(n):
    aIq = [ind_path(n, j) for j in range(n+1)]
    aI = [comb(n, j)-aIq[j] for j in range(n+1)]
    aJq = [ind_cycle(n, j) for j in range(n+1)]
    aJ = [comb(n, j)-aJq[j] for j in range(n+1)]
    return aI, aIq, aJ, aJq
if __name__ == '__main__':
    N = int(sys.argv[1])
    for n in range(3, N+1):
        aI, aIq, aJ, aJq = data(n)
        hI, hIq, hJ, hJq = (hdepth(a, n) for a in (aI, aIq, aJ, aJq))
        q = -(-(2*n+1)//3)
        # binding k at q = hdepth(I_n)+1 (first failing k)
        fk = [k for k in range(hI+2) if beta(aI, hI+1, k) < 0][:1] if hI < n else []
        print(n, 'hd(I)', hI, 'ceil((2n+1)/3)', q, 'ok' if hI >= q else 'FAIL', '| hd(S/I)', hIq, 'hd(J)', hJ, 'hd(S/J)', hJq, '| first failing k at q+1:', fk)
