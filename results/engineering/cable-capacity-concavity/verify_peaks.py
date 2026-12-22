"""Checks for Theorems C and D and for the load-dependent example.

traps():      exact fractions, standard library only.
one_peak():   exact fractions; numpy and scipy propose the bounds, fractions check them.
load():       interval arithmetic (python-flint). Every printed inequality is certified.
"""
import math
import sys
from fractions import Fraction as Q

C_LINK = Q(42846, 10**9)


# ---------- Traps in the fixed-gain model ----------
def totals(first, bins, N, c):
    """s_0..s_(N-1) for a launch signal of gain `first`; bins = [(gain, number of bins)]."""
    s, power = [Q(1)], [[g**i for i in range(N + 1)] for g, _ in bins]
    noise = [sum(n*power[b][i] for b, (_, n) in enumerate(bins)) for i in range(N + 1)]
    for i in range(1, N):
        s.append(first**i + c*sum(noise[i-l+1]*s[l-1] for l in range(1, i + 1)))
    return s


def trap(name, x, weak, empty, N, c):
    """One channel of gain x, `weak` channels of gain 1, `empty` noise-only bins of gain 1."""
    bins = [(x, 1), (Q(1), weak + empty)]
    s1, s2 = totals(x, bins, N, c), totals(Q(1), bins, N, c)
    M11 = c*sum(s/x**i for i, s in enumerate(s1)); M12 = c*sum(s/x**i for i, s in enumerate(s2))
    M21 = c*sum(s1); M22 = c*sum(s2)
    is_peak = M21*M12 > M11*(1 + M11)
    top, other = 1 + 1/M11, (1 + 1/(weak*M22))**weak
    print(f"{name}: strict local peak {is_peak}; capacity there {math.log2(top):.2f}, "
          f"with equal power in the other channels {weak*math.log2(1 + 1/(weak*M22)):.2f} bits; lower {top < other}")
    return is_peak and top < other


def traps():
    return all([trap("3 channels, gain 2:1:1, N=12, c=1/400", Q(2), 2, 0, 12, Q(1, 400)),
                trap("40 channels, 12 spans, 5 dB", Q(3162, 1000), 39, 39, 12, C_LINK),
                trap("40 channels, 50 spans, 1 dB", Q(1259, 1000), 39, 39, 50, C_LINK),
                trap("40 channels, 100 spans, 0.5 dB", Q(1122, 1000), 39, 39, 100, C_LINK)])


# ---------- One peak in the fixed-gain model ----------
def one_peak():
    import numpy as np
    from scipy.optimize import linprog
    K, N, ok = 40, 12, True
    for name, shape in (("tilt", lambda x: x/2), ("peak", lambda x: math.exp(-x*x/.02))):
        for dB in (.5, 1., 1.3):
            grid = [2*k/78 - 1 for k in range(79)]
            b = [Q(round(1e4*10**(dB*shape(x)/10)), 10**4) for x in grid]; a = b[::2]
            sums = [sum(g**i for g in b) for i in range(N + 1)]
            s = [[Q(1)]*K]
            for i in range(1, N):
                s.append([a[j]**i + C_LINK*sum(sums[i-l+1]*s[l-1][j] for l in range(1, i + 1)) for j in range(K)])
            M = [[C_LINK*sum(s[i][j]/a[k]**i for i in range(N)) for j in range(K)] for k in range(K)]
            L = np.log(np.array([[float(m) for m in row] for row in M])); A, h = [], []
            for k in range(K):
                for j in range(K):
                    r = np.zeros(2*K + 1); r[[k, K+j]] = -1; A.append(r); h.append(-L[k, j])
                    r = np.zeros(2*K + 1); r[[k, K+j]] = 1; r[-1] = -1; A.append(r); h.append(L[k, j])
            z = np.zeros(2*K + 1); z[-1] = 1
            y = linprog(z, A_ub=np.array(A), b_ub=h, bounds=[(None, None)]*(2*K) + [(0, None)]).x
            v, q = [Q(math.exp(t)).limit_denominator(10**12) for t in y[:K]], [Q(math.exp(t)).limit_denominator(10**12) for t in y[K:2*K]]
            ratio = [M[k][j]/(v[k]*q[j]) for k in range(K) for j in range(K)]
            r = min(ratio)/max(ratio)                      # exact, after a common rescaling of v
            small, large = min(M[k][k] for k in range(K)), max(M[k][k] for k in range(K))
            S = r*r/(K*large) - 1
            good = S > 0 and 1 + S >= 2*(1-r)/r and S*(1+S) > 2/(K*r*r*small); ok &= good
            print(f"12 spans, 40 channels, {name} {dB} dB: r = {float(r):.3f}, S = {float(S):.2f}; exactly one peak {good}")
    return ok


# ---------- Load-dependent gain ----------
def load():
    from flint import arb, ctx
    ctx.prec = 1000
    n, sig, c, ok = 79, range(0, 79, 2), arb(42846)/10**9, True

    def amplify(total, alpha, beta):
        """Certified enclosure of the inversion nu with sum exp(alpha + beta nu) total = 1."""
        out = lambda v: sum(((a + b*v).exp()*t for a, b, t in zip(alpha, beta, total)), arb(0)) - 1
        slope = lambda v: sum((b*(a + b*v).exp()*t for a, b, t in zip(alpha, beta, total)), arb(0))
        v = arb(0)
        for _ in range(200):
            step = (out(v)/slope(v)).mid(); v = (v - step).mid()
            if abs(step) < arb(10)**-210: break
        w = arb(10)**-200
        while not (out(v - w) < 0 and out(v + w) > 0): w *= 10
        assert w < arb(10)**-20
        return v + arb(0, w)

    def noise_ratios(p, alpha, beta, N):
        S = [arb(0)]*n; W = [arb(0)]*n; R = [arb(0)]*len(sig)
        for k, b in enumerate(sig): S[b] = p[k]
        on = [k for k in range(len(sig)) if not p[k] == 0]; states = []
        for _ in range(N):
            for k in on: R[k] += c/S[sig[k]]
            I = [s + w + c for s, w in zip(S, W)]; nu = amplify(I, alpha, beta)
            G = [(a + b*nu).exp() for a, b in zip(alpha, beta)]; states.append((S, I, G))
            S = [s*g for s, g in zip(S, G)]; W = [(w + c)*g for w, g in zip(W, G)]
        return R, on, states

    for N, dB, spread in ((12, "5", .3), (50, "1", .3), (50, "1", 0.), (100, "0.5", .3)):
        beta = [arb(1) + arb(round(spread*10))/10*(arb(2*b)/78 - 1) for b in range(n)]
        alpha = [arb(dB)*arb(10).log()/10] + [arb(0)]*(n - 1)
        R, _, states = noise_ratios([arb(1)] + [arb(0)]*39, alpha, beta, N); R1 = R[0]
        worst = None
        for j in sig[1:]:                               # move power from channel 1 to channel j
            dS1, dSj, dW, dR1, inv = arb(-1), arb(1), [arb(0)]*n, arb(0), arb(0)
            for S, I, G in states:
                dR1 -= c*dS1/S[0]**2; inv += c/dSj
                dI = list(dW); dI[0] += dS1; dI[j] += dSj
                dnu = -sum((g*d for g, d in zip(G, dI)), arb(0))/sum((g*b*i for g, b, i in zip(G, beta, I)), arb(0))
                dG = [g*b*dnu for g, b in zip(G, beta)]
                dW = [g*d + e*(i - s) for g, d, e, i, s in zip(G, dW, dG, I, S)]
                dS1, dSj = G[0]*dS1 + dG[0]*S[0], G[j]*dSj
            slope = 1/inv - dR1/(R1*(1 + R1))
            if not slope < 0: ok = False
            worst = slope if worst is None or slope.mid() > worst.mid() else worst
        R, on, _ = noise_ratios([arb(0)] + [arb(1)/39]*39, alpha, beta, N)
        here, there = (1 + 1/R1).log()/arb(2).log(), sum(((1 + 1/R[k]).log() for k in on), arb(0))/arb(2).log()
        lower = bool(here < there); ok &= lower
        print(f"load-dependent, {N} spans, {dB} dB, slope spread {spread}: largest directional slope {float(worst.mid()):.3g} "
              f"(all negative {bool(worst < 0)}); capacity {float(here.mid()):.2f} against {float(there.mid()):.2f} bits; lower {lower}")
    return ok


if __name__ == "__main__":
    ok = traps()
    if "--all" in sys.argv: ok &= one_peak(); ok &= load()
    print("PASS" if ok else "FAIL"); sys.exit(not ok)
