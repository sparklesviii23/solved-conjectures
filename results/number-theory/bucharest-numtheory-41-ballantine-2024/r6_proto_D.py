# r6_proto_D.py -- NOT a proof.  Float prototype of the condensed-regime chain (Theorem D of proof_r6.md):
#   h_j(e^{-z}) = x_1(z)^j prod_{k>=2} (1 - zeta_k(z))^{-1} (1 - theta(z)),  zeta_k = x_k/x_1 = k(e^z-1)/(e^{kz}-1),
#   |theta(z)| <= r^{-j-1} prod |1-zeta_k|/(1 - r|zeta_k|)  (Chernoff), log(1-theta) handled by Cauchy estimates on
#   a disc of radius rho around t.  Prints the M0 error budget and the main ratio for sample (t, j).
import numpy as np, math, cmath, sys
C = math.pi*math.sqrt(2/3); c = C/2

def zetas(z, K):
    k = np.arange(2, K+1)
    return k*(np.exp(z) - 1)/(np.exp(k*z) - 1)

def chern(z, j, K, rs):
    zk = zetas(z, K); a = np.abs(zk); one = np.abs(1 - zk)
    best = 1e300
    for r in rs:
        if r*a.max() >= 1: continue
        v = -(j+1)*math.log(r) + np.sum(np.log(one) - np.log1p(-r*a))
        best = min(best, v)
    return math.exp(best) if best < 700 else 1e300

def Xi(z, K):
    zk = zetas(z, K)
    return -np.sum(np.log(1 - zk))

def real_parts(t, j, K):
    k = np.arange(1, K+1, dtype=float); q = np.exp(-t*k); om = -np.expm1(-t*k)
    x = k*q/om; w = k/om; v = k*k*q/om**2; u3 = k**3*q*(1+q)/om**3; u4 = k**4*q*(1+4*q+q*q)/om**4
    z = x[1:]/x[0]; d = w[1:] - w[0]
    EL = np.sum(d*z/(1-z)); VL = np.sum(d*d*z/(1-z)**2); EL2 = np.sum((v[1:] - v[0])*z/(1-z))
    return dict(w1=w[0], v1=v[0], u3=u3[0], u4=u4[0], EL=EL, VL=VL, EL2=EL2)

def kappa_bar(n): return (C/4)*(n - 1 - 1/24)**-1.5*(1 + 1e-30)

def budget(t, j, rho_f=2.0, K_sig=7.0, verbose=False, rhoX_f=0.5):
    K = int(80/t) + 20
    R = real_parts(t, j, K)
    Np = c*c/t**2 - 1/(2*t) + 1/24
    n = Np + j*R['w1'] + R['EL']
    P2 = 2*c*c/t**3 - 0.5/t**2; P3 = -6*c*c/t**4 + 1/t**3
    AD = P2 + j*R['v1'] + R['EL2'] + R['VL']
    rho = min(rho_f*t**1.5, t/4)
    # delta on the circle |z-t| = rho (sampled)
    rs = 1 + t*np.linspace(0.02, 0.6, 30)
    dmax = 0.0
    for ang in np.linspace(0, math.pi, 25):
        zz = t + rho*cmath.exp(1j*ang)
        dmax = max(dmax, chern(zz, j, K, rs))
    if dmax >= 0.95:
        if verbose: print('   delta guard', dmax)
        return None
    Ld = -math.log(1 - dmax)
    g1, g2, g3 = Ld/rho, 2*Ld/rho**2, 6*Ld/rho**3
    # Xi derivative bounds via Cauchy (crude): max |Xi(z)-Xi(t)| on circle radius rho
    X0 = Xi(t, K).real
    rX = rhoX_f*t
    MX = max(abs(Xi(t + rX*cmath.exp(1j*a), K) - X0) for a in np.linspace(0, math.pi, 49))
    A_lo = AD - g2; A_hi = AD + g2
    if A_lo <= 0: return None
    tau1 = K_sig/math.sqrt(A_lo)
    if tau1 >= rho:
        if verbose: print('   tau1 guard', tau1, rho)
        return None
    B = abs(P3) + j*R['u3'] + 6*MX/rX**3 + g3
    C4parts = (24*c*c/t**5*1.2, j*R['u4']*1.2, 24*MX/(rX - tau1)**4, 24*Ld/(rho - tau1)**4)
    C4 = sum(C4parts)
    Dl = 1 + g1
    if C4*tau1**4/24 > 2:
        if verbose: print('   C4 guard', [p/A_lo**2 for p in C4parts])
        return None
    c4 = C4/24*math.exp(C4*tau1**4/24)
    err_num = 3*Dl*Dl/A_lo + (105/36)*B*B/A_lo**3 + 15*c4/A_lo**2
    err_den = 3*c4/A_lo**2
    m2_lo = (1/A_hi)*(1 - err_num)/(1 + err_den)
    kb = kappa_bar(n)
    if verbose:
        print("  n=%.4g beta=%.3g delta=%.3g Ld/rho=%.3g g2/A=%.2e  B^2/A^3=%.2e C4/A^2=%.2e  err_num=%.3e kap*A_hi=%.3f"
              % (n, j*t, dmax, g1, g2/AD, B*B/A_lo**3, C4/A_lo**2, err_num, kb*A_hi))
        print("   C4 parts / A^2:", [p/A_lo**2 for p in C4parts])
    return dict(n=n, ratio=m2_lo/kb, delta=dmax, err=err_num)

if __name__ == "__main__":
    for t in [0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001]:
        # find smallest j (on a geometric grid) with ratio > 1.05
        lo = None
        for j in [int(x) for x in np.unique(np.round(np.geomspace(5, 5e6, 300)))]:
            if j*t < 1: continue
            r = budget(t, j)
            if r is not None and r['ratio'] > 1.05:
                lo = j; break
        if lo is None: print("t=%g: none" % t); continue
        r = budget(t, lo, verbose=True)
        for jj in [int(lo*0.5), int(lo*0.7)]:
            print("   probe j=%d:" % jj); budget(t, jj, verbose=True)
        print("t=%g: first j=%d beta=%.2f  n=%.4g alpha=%.3f ratio=%.3f" % (t, lo, lo*t, r['n'], lo/math.sqrt(r['n']), r['ratio']))
