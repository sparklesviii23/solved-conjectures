# Test k*G_k - (k+1)*G_{k+1} >= 0 coefficientwise up to q^M (G_k = Guo-Zeng truncation error).
# Replay: python3 -I pairG.py M
import sys
Mx = sys.argv[1]; sys.argv = [sys.argv[0], Mx]
exec(open('gz.py').read().split('for k in range(1, 6):')[0])
Gs = {k: G(k) for k in range(1, 12)}
for k in range(1, 11):
    d = [k*x-(k+1)*y for x, y in zip(Gs[k], Gs[k+1])]
    neg = [i for i, x in enumerate(d) if x < 0]
    print(k, 'neg', len(neg), neg[:6], 'ratio G_{k+1}/G_k at end', round(Gs[k+1][M]/Gs[k][M], 4))
