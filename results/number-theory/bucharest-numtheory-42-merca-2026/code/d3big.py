# D3_l(n) via pod table (exact ints) for large n: H_l(n) = pod(n-a_l) - pod(n-a_l-2l-1)
import sys
X = int(sys.argv[1])
T = lambda r: r*(r+1)//2
tri = [T(r) for r in range(1, 2*X) if T(r) <= X]
pod = [0]*(X+1); pod[0] = 1
for n in range(1, X+1):
    s = 0
    for r, t in enumerate(tri, start=1):
        if t > n: break
        s += pod[n-t] if t % 2 else -pod[n-t]
    pod[n] = s
pd = lambda m: pod[m] if m >= 0 else 0
def H(l, n): a = l*(2*l+1); return pd(n-a) - pd(n-a-2*l-1)
for l in range(1, 16):
    neg = [n for n in range(0, X+1, 7) if H(l, n)-3*H(l+1, n)+3*H(l+2, n)-H(l+3, n) < 0]
    print('l', l, 'neg (sampled every 7):', len(neg), (neg[0], neg[-1]) if neg else '')
