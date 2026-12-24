# r5_crosscheck.py -- consistency test (not part of the proof): at sample points (s, j) inside certified boxes, compare the
# certificate's per-beta bounds with values computed from the exact conditional moments of M | J = j (Newton recursion,
# float64, r5_proto.exact): the certified mean bound must lie below E_s M, the certified variance bound above Var_s M,
# and the certified gain bound below the Jensen gain at the exact mean.  Replay: python -I r5_crosscheck.py
import math, sys
sys.path.insert(0, '.')
sys.argv = ['x', '1e5', '1', '0.01', '16']
import r5_cert as R
from r5_proto import exact, l1, l2
C = math.pi*math.sqrt(2/3); c = C/2
def Ninv(s):
    lo, hi = 300.0, 1e15
    for it in range(200):
        mid = math.sqrt(lo*hi)
        if l1(mid) > s: lo = mid
        else: hi = mid
    return lo
bad = 0
for (NB, KD) in [(20000, 16), (100000, 16), (1000000, 16)]:
    col = R.column(NB); R.KD = KD
    for beta in [0.05, 0.15, 0.3, 0.45]:
        if beta > {20000: 0.38, 100000: 0.53, 1000000: 0.64}[NB]: continue
        b0, b1 = beta, beta*1.01
        ok, m, info = R.check(col, b0, b1)
        for sfac in [1.0, 0.7]:
            s = col['SB']*sfac; j = int(round(beta*1.005/s))
            if j < 21: continue
            bt = j*s
            if not (b0 <= bt <= b1): continue
            mu, var, rho = exact(s, j)
            Np = Ninv(s); kap = lambda y: -l2(y); ka = kap(Np)
            at_true = mu*s*s/bt; Vt_true = var*s**3/bt
            gain_true = (kap(Np) - kap(Np + mu))/(ka*bt)        # Jensen gain at the exact mean (d=0)
            flag = (info['at'][0] <= at_true <= info['at'][1]) and (Vt_true <= info['Vt']) and (info['gain'] <= gain_true)
            bad += (not flag)
            print("N'b=%g beta=%.4f s=%.5g j=%d: a/beta cert [%.4f,%.4f] exact %.4f | V/beta cert %.4f exact %.4f | gain cert %.4f jensen-exact %.4f | ok=%s"
                  % (NB, bt, s, j, info['at'][0], info['at'][1], at_true, info['Vt'], Vt_true, info['gain'], gain_true, flag))
print("inconsistencies:", bad)
