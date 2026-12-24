# U_N: y^N = U_N y + d U_{N-1} mod chi(y) = y^2 - s y - d, s = 1+t-2t^2, d = t^3(1-t)
from forms import padd, pmul, psc
s = [1, 1, -2]; d = [0, 0, 0, 1, -1]
U = [[0], [1]]
for N in range(2, 40): U.append(padd(pmul(s, U[-1]), pmul(d, U[-2])))
def neg(p): return [i for i, x in enumerate(p) if x < 0]
for N in range(1, 40):
    u = U[N]; uw = pmul(u, [1, -1])
    print(N, 'deg', len(u)-1, 'neg U at', neg(u)[:6], 'neg (1-t)U at', neg(uw)[:6])
