# Independent cross-check of the sigma-coordinate formulas of asym/qxlib.py (proof_part1_all_n.md section 2), which the
# proof says are checked against the t-plane formulas but for which no such check exists in asym/.
# At random t with Re sigma > 0 (sigma = principal sqrt((1+3t)/(1-t))) compare, in 40-digit mp arithmetic:
#   G_s = T0 + (1-c) T1   (T0 = t Lam+'/Lam+, T1 = t/(1-t), by numerical differentiation of log Lam+),
#   a_s = t d/dt G,  da_s = t d/dt a,  A_s = Lam+^2/((1-t) s),  m_s dA_s = t d/dt A_I,  rho_s = Lam-/Lam+,
#   m_s drho_s = t d/dt rho,  and  P_n = (Lam+^{n+2} - Lam-^{n+2})/((1-t) s)  against the path polynomial
#   P_n = sum_j C(n+1-j, j) t^j (1-t)^{n-j}  (n = 7, 30),  and Q_n = Lam+^n + Lam-^n against the cycle polynomial.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'asym'))
import mpmath as mp
mp.mp.dps = 40
from math import comb

def sig(t): return mp.sqrt((1 + 3*t)/(1 - t))
def G_s(S, c): return ((1-2*c)*S*S - S + 3 + 2*c - 3/S)/8
def m_s(S): return (S*S*S + 2*S - 3/S)/8
def a_s(S, c): return m_s(S)*(((2-4*c)*S - 1 + 3/(S*S))/8)
def da_s(S, c):
    hp = ((2-4*c)*S - 1 + 3/(S*S))/8
    return m_s(S)*((3*S*S + 2 + 3/(S*S))/8*hp + m_s(S)*((2-4*c) - 6/(S*S*S))/8)
def A_s(S): return (1+S)**2/(4*S)
def dA_s(S): return (S*S - 1)/(4*S*S)
def rho_s(S): return (1-S)/(1+S)
def drho_s(S): return -2/(1+S)**2

def Lp(t): s = mp.sqrt((1-t)*(1+3*t)); return ((1-t) + s)/2
def Lm(t): s = mp.sqrt((1-t)*(1+3*t)); return ((1-t) - s)/2
random.seed(1)
worst = 0; worstP = 0; cnt = 0
for _ in range(200):
    r = mp.mpf(random.uniform(0.03, 0.95)); th = mp.mpf(random.uniform(-3.1, 3.1)); c = mp.mpf(random.uniform(0.40, 0.48))
    t = r*mp.expj(th); S = sig(t)
    if not mp.re(S) > mp.mpf('0.01'): continue
    if abs(mp.re((1-t)*(1+3*t))) < mp.mpf('0.01') and mp.im((1-t)*(1+3*t)) < 0: continue
    # the t-plane principal sqrt((1-t)(1+3t)) and (1-t) sigma agree iff Re((1-t) sigma) > 0; use the sigma branch
    s = (1-t)*S; L = ((1-t) + s)/2; Lmn = ((1-t) - s)/2
    tdd = lambda f: t*mp.diff(f, t)
    logL = lambda z: mp.log(((1-z) + (1-z)*sig(z))/2)
    G_t = tdd(logL) + (1-c)*t/(1-t)                        # T0 + (1-c) T1, with T0 = t d/dt log Lam+
    Gfun = lambda z: z*mp.diff(logL, z) + (1-c)*z/(1-z)
    a_t = tdd(Gfun)
    afun = lambda z: z*mp.diff(Gfun, z)
    da_t = tdd(afun)
    AIf = lambda z: ((1-z)*(1+sig(z))/2)**2/((1-z)*(1-z)*sig(z))
    rhof = lambda z: (1 - sig(z))/(1 + sig(z))
    errs = [abs(G_s(S, c) - G_t), abs(a_s(S, c) - a_t), abs(da_s(S, c) - da_t)/max(1, abs(da_t)),
            abs(A_s(S) - L*L/((1-t)*s)), abs(m_s(S)*dA_s(S) - tdd(AIf)), abs(rho_s(S) - Lmn/L),
            abs(m_s(S)*drho_s(S) - tdd(rhof))]
    worst = max(worst, max(errs)); cnt += 1
    for n in (7, 30):
        Pn = mp.fsum(comb(n+1-j, j)*t**j*(1-t)**(n-j) for j in range((n+1)//2 + 2) if n+1-j >= j)
        Qn = mp.fsum(mp.mpf(n*comb(n-j, j))/(n-j)*t**j*(1-t)**(n-j) for j in range(n//2 + 1))
        worstP = max(worstP, abs(Pn - (L**(n+2) - Lmn**(n+2))/((1-t)*s))/abs(Pn), abs(Qn - (L**n + Lmn**n))/abs(Qn))
print('sigma formulas vs t-plane (numerical derivatives, %d random points with Re sigma > 0.01): max error %s' % (cnt, mp.nstr(worst, 3)))
print('Binet forms of P_n (path) and Q_n (cycle) in sigma, n = 7, 30: max relative error %s' % mp.nstr(worstP, 3))
assert worst < mp.mpf('1e-15') and worstP < mp.mpf('1e-25')
print('sigma_check: OK')
