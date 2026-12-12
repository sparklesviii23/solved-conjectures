"""EXACT verifier (python3 -IS, zero dependencies) for a D=2 three-draw simulator certificate CERT.json:
 (E1) exact depolarisation for every isotropic measure (moment_engine.py: the moment polynomial is identically I/3 + w[P_X]_0);
 (E2) F(X,Y,Z) >= 0 on every triple: exact Gram-SOS identity  F = sum_blocks g * Gen Q Gen^dag  (sos_blocks.py) with every Q
      Hermitian PSD (exact LDL^H over Q(i));
 (E3 data) the exact repeated-label cubic polynomials h, d, bX, bY, bZ, hstar and w (exact_star.py), written to STAR.json.
usage: python3 -IS verify_sos.py CERT.json [STAR_OUT.json]"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import moment_engine as ME, gram_engine as GE, sos_blocks as SB, exact_star as ES
if not __debug__: raise RuntimeError('run without -O')

def psd_hermitian(Q):
    """exact: Q (list of rows of (re, im) Fractions) Hermitian PSD?  LDL^H with zero-pivot handling"""
    n = len(Q); M = [[(Fr(a), Fr(b)) for a, b in row] for row in Q]
    for i in range(n):
        assert M[i][i][1] == 0
        for j in range(n): assert M[i][j] == (M[j][i][0], -M[j][i][1]), 'not Hermitian'
    for k in range(n):
        d = M[k][k][0]
        if d < 0: return False
        if d == 0:
            if any(M[k][j] != (0, 0) for j in range(k, n)): return False
            continue
        for i in range(k + 1, n):
            ar, ai = M[i][k]
            if not (ar or ai): continue
            for j in range(k + 1, n):
                br, bi = M[k][j]                                  # M[i][j] -= M[i][k] M[k][j] / d
                M[i][j] = (M[i][j][0] - (ar*br - ai*bi)/d, M[i][j][1] - (ar*bi + ai*br)/d)
        for i in range(k + 1, n): M[i][k] = (Fr(0), Fr(0))
    return True

def verify(cert, star_out=None):
    t0 = time.time()
    x = [Fr(s) for s in cert['x']]; DMAX = int(cert['DMAX']); assert int(cert['D']) == 2
    MON, cols = ME.build(2, verbose=False); assert len(x) == len(cols)
    assert not ME.residual(cols, x), 'depolarisation identity fails'
    print('E1 exact depolarisation identity: OK (w = %s ~ %.6f)' % (x[-1], float(x[-1])), flush=True)
    MONg, gN = GE.class_generators(2); K = len(gN)
    lhs = {}
    for xk, Nf in zip(x, gN):
        if xk:
            for PQ, p in Nf.items(): lhs[PQ] = GE.padd(lhs.get(PQ, {}), p, (xk, Fr(0)))
    BL = SB.blocks(DMAX); rhs = {}; nb = 0; npsd = 0
    for blk in cert['blocks']:
        kind, gname, g, items = BL[blk['index']]
        assert kind == blk['kind'] and gname == blk['mult'], 'block mismatch'
        Q = [[(Fr(a), Fr(b)) for a, b in row] for row in blk['Q']]; L = len(items); assert len(Q) == L
        assert psd_hermitian(Q), 'block %d not PSD' % blk['index']; npsd += 1
        for i in range(L):
            for j in range(L):
                if Q[i][j] != (0, 0):
                    Nf = SB.pair_N(kind, g, items[i], items[j])
                    for PQ, p in Nf.items(): rhs[PQ] = GE.padd(rhs.get(PQ, {}), p, Q[i][j])
        nb += 1
    for P in 'XYZ':
        for Q_ in 'XYZ':
            assert GE.padd(lhs.get((P, Q_), {}), rhs.get((P, Q_), {}), (-1, 0)) == {}, 'SOS identity fails at entry %s%s' % (P, Q_)
    print('E2 exact Gram-SOS identity on all 9 N-entries with %d Hermitian PSD blocks (DMAX %d): OK  (%.0fs)' % (npsd, DMAX, time.time() - t0), flush=True)
    R = ES.repeated_label_data(x)
    print('repeated-label data exact (cubic, symbolically verified): hstar = %.6f, h = %s' % (float(R['hstar']), [round(float(c), 6) for c in R['h']]), flush=True)
    if star_out:
        json.dump({k: ([str(c) for c in v] if isinstance(v, list) else str(v)) for k, v in R.items()}, open(star_out, 'w'), indent=1)
    return R

if __name__ == '__main__':
    verify(json.load(open(sys.argv[1])), sys.argv[2] if len(sys.argv) > 2 else None)
