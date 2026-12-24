# Certified tangency point of the quotient case in the t-plane (5-dimensional Krawczyk test) and the derived constants.
# Unknowns X = (x, y, c, kappa, r), t_c = x + i y:
#   F(t_c) = 0 (2 real equations), F(r) = 0, log|t_c| = log r, Re phi(t_c) = phi(r)        [F = t phi', proof_quot.md]
# i.e. the complex saddle lies on the circle through the real saddle and has the same height (tangency, (c0, kappa*)).
# The unique solution in the Krawczyk box defines (c0, kappa*); every later script uses only the enclosures below.
# Also: F_c = log|1-t_c| - log(1-t_r),  c1^X = -L_X/F_c with L_X = log(2|A_X(t_c)|/sqrt|a_c|) - log(A_X(t_r)/sqrt(a_r)),
#   a = t F'(t), A_SI = A_I, A_SJ = 1;  theta_Q = arg(t_c)/(2 pi).   Cross-check with B-BC-3/qlib.py (w-plane Krawczyk).
# Replay: python qconst.py
import mpmath as mp
from mpmath import iv
from qxlib import parts, real_parts, lo, hi
mp.mp.dps = 50; iv.dps = 50

def Fc_(t, c, k):                         # F(t) complex (mp)
    s = mp.sqrt((1-t)*(1+3*t)); L = ((1-t)+s)/2; Lp = (-1+(1-3*t)/s)/2
    return t*Lp/L + (1-c)*t/(1-t) - k

def system(X, ctx):
    x, y, c, k, r = X
    t = ctx.mpc(x, y)
    if ctx is mp:
        P = None
        s = mp.sqrt((1-t)*(1+3*t)); L = ((1-t)+s)/2; Lp = (-1+(1-3*t)/s)/2
        F = t*Lp/L + (1-c)*t/(1-t) - k
        sr = mp.sqrt((1-r)*(1+3*r)); Lr = ((1-r)+sr)/2; Lpr = (-1+(1-3*r)/sr)/2
        Fr = r*Lpr/Lr + (1-c)*r/(1-r) - k
        f5 = mp.log(abs(L)) - mp.log(Lr) - (1-c)*(mp.log(abs(1-t)) - mp.log(1-r)) - k*(mp.log(abs(t)) - mp.log(r))
        return [F.real, F.imag, Fr, mp.log(abs(t)) - mp.log(r), f5]
    P = parts(t, c); Pr = real_parts(r, c)
    F = P['T0'] + (1-c)*P['T1'] - k; Fr = Pr['T0'] + (1-c)*Pr['T1'] - k
    f4 = iv.log(x*x + y*y)/2 - iv.log(r)
    f5 = iv.log(abs(P['L'])) - Pr['logL'] - (1-c)*(iv.log(abs(1-t)) - iv.log(1-r)) - k*(iv.log(abs(t)) - iv.log(r))
    return [F.real, F.imag, Fr, f4, f5]

def jac(X, ctx):
    x, y, c, k, r = X
    if ctx is mp:
        t = mp.mpc(x, y)
        Fp = mp.diff(lambda z: Fc_(z, c, k), t); F = Fc_(t, c, k)
        T1 = t/(1-t); Fr = Fc_(r, c, k).real; Fpr = mp.diff(lambda z: Fc_(z, c, k).real, r)
        Lr1 = mp.log(abs(1-t)) - mp.log(1-r); Lt = mp.log(abs(t)) - mp.log(r)
        a2 = x*x + y*y; Ft = F/t
    else:
        t = iv.mpc(x, y); P = parts(t, c); Pr = real_parts(r, c)
        Fp = P['Fp']; F = P['T0'] + (1-c)*P['T1'] - k; T1 = P['T1']
        Fr = Pr['T0'] + (1-c)*Pr['T1'] - k; Fpr = Pr['Fp']
        Lr1 = iv.log(abs(1-t)) - iv.log(1-r); Lt = iv.log(abs(t)) - iv.log(r)
        a2 = x*x + y*y; Ft = F/t
    T1r = r/(1-r)
    return [[Fp.real, -Fp.imag, -T1.real, -1, 0],
            [Fp.imag, Fp.real, -T1.imag, 0, 0],
            [0, 0, -T1r, -1, Fpr],
            [x/a2, y/a2, 0, 0, -1/r],
            [Ft.real, -Ft.imag, Lr1, -Lt, -Fr/r]]

def tangency(rad=mp.mpf(10)**-30):
    old = iv.dps; iv.dps = 50
    try:
        with mp.workdps(60):
            return _tangency(rad)
    finally:
        iv.dps = old

def _tangency(rad):
    with mp.workdps(60):
        X0 = [mp.mpf('0.634516670016023909325138127528'), mp.mpf('0.565009289901928465462465071124'),
              mp.mpf('0.4381986761017090639070927485016132116064'), mp.mpf('0.1647308492634546197424'),
              mp.mpf('0.849615737968468436599951580309')]
        for _ in range(6):
            Jm = mp.matrix(jac(X0, mp)); fx = mp.matrix(system(X0, mp))
            X0 = list(mp.matrix(X0) - Jm**-1*fx)
        Y = mp.matrix(jac(X0, mp))**-1
    xm = [iv.mpf(e) for e in X0]; X = [iv.mpf([e-rad, e+rad]) for e in X0]
    fx = system(xm, iv); JX = jac(X, iv)
    K = []
    for i in range(5):
        s = xm[i] - sum(iv.mpf(Y[i, j])*fx[j] for j in range(5))
        for j in range(5):
            m = (1 if i == j else 0) - sum(iv.mpf(Y[i, l])*(JX[l][j] if not isinstance(JX[l][j], int) else iv.mpf(JX[l][j])) for l in range(5))
            s += m*(X[j]-xm[j])
        K.append(s)
    ok = all(K[i].a > X[i].a and K[i].b < X[i].b for i in range(5))
    assert ok, 'Krawczyk test failed'
    x, y, c, k, r = K
    t = iv.mpc(x, y)
    P = parts(t, c); Pr = real_parts(r, c)
    ac = t*P['Fp']; ar = r*Pr['Fp']
    Fc = iv.log(abs(1-t)) - iv.log(1-r)
    LI = iv.log(2*abs(P['AI'])/iv.sqrt(abs(ac))) - iv.log(Pr['AI']/iv.sqrt(ar))
    LJ = iv.log(2/iv.sqrt(abs(ac))) - iv.log(1/iv.sqrt(ar))
    th = iv.atan2(y, x)/(2*iv.pi)
    return dict(tc=t, x=x, y=y, c0=c, ks=k, tr=r, ac=ac, ar=ar, Fc=Fc, c1I=-LI/Fc, c1J=-LJ/Fc, thQ=th, rad=rad)

if __name__ == '__main__':
    T = tangency()
    for nm in ('c0', 'ks', 'tr', 'x', 'y', 'Fc', 'c1I', 'c1J', 'thQ'):
        print('%-4s in [%s, %s]' % (nm, mp.nstr(lo(T[nm]), 32), mp.nstr(hi(T[nm]), 32)))
    print('a_c =', T['ac'], ' a_r =', T['ar'])
    # cross-check with the w-plane enclosures of B-BC-3/qlib.py
    QC0 = ('0.438198676101709063907092748501613211606352395', '0.438198676101709063907092748501613211606495888')
    QKS = ('0.164730849263454619742410513669591441427029499', '0.164730849263454619742410513669591441427675217')
    for X, Q in ((T['c0'], QC0), (T['ks'], QKS)):
        assert lo(X) <= mp.mpf(Q[1]) and mp.mpf(Q[0]) <= hi(X), 'disagrees with the w-plane enclosure'
    print('consistent with the w-plane enclosures of B-BC-3; qconst: OK')
