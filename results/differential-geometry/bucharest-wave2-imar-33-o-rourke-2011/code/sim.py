"""Numerical exploration: does the P_L-side strip of a slice curve live on a cone,
with visibility from the apex?

Model A (generic slice, trihedral corners): Q random convex polygon in plane z=0,
face F_j through edge j of Q with outward normal n_j of longitude phi_j (edge normal
of Q) and random latitude lam_j.  theta_L(c_j) computed from 3D geometry.
Model B (free angles): theta_j uniform in [q_j, 2pi - q_j].

Development: chain with edge lengths l_j, turning tau_j = pi - theta_j (strip on left).
Holonomy g(z) = p_m + e^{i tau}(z - p_0), center a = p_m/(1 - e^{i tau}).
Visibility test: a strictly left of every edge line if tau>0, strictly right if tau<0.
"""
import cmath, math, random, sys

def rand_convex(m, rng):
    angs = sorted(rng.uniform(0, 2*math.pi) for _ in range(m))
    pts = [complex(math.cos(t), math.sin(t)) * rng.uniform(0.3, 1.0) for t in angs]
    # convex hull to make sure convex
    P = sorted(pts, key=lambda z: (z.real, z.imag))
    def cross(o, a, b):
        return (a - o).real*(b - o).imag - (a - o).imag*(b - o).real
    lower, upper = [], []
    for p in P:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0: lower.pop()
        lower.append(p)
    for p in reversed(P):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0: upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]  # CCW

def v3(a): return list(a)
def sub(a, b): return [a[i]-b[i] for i in range(3)]
def dot(a, b): return sum(a[i]*b[i] for i in range(3))
def crs(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def ang(a, b):
    c = dot(a, b)/math.sqrt(dot(a, a)*dot(b, b))
    return math.acos(max(-1, min(1, c)))

def thetas_slice(Q, lams):
    m = len(Q)
    # edge j from Q[j] to Q[j+1]; outward normal direction (CCW polygon): rotate edge by -90
    normals = []
    for j in range(m):
        e = Q[(j+1) % m] - Q[j]
        nn = e * complex(0, -1); nn /= abs(nn)
        l = lams[j]
        normals.append([math.cos(l)*nn.real, math.cos(l)*nn.imag, math.sin(l)])
    th = []
    for j in range(m):
        d = crs(normals[j-1], normals[j])
        if d[2] < 0: d = [-x for x in d]
        c = [Q[j].real, Q[j].imag, 0.0]
        pm = [Q[j-1].real, Q[j-1].imag, 0.0]
        pp = [Q[(j+1) % m].real, Q[(j+1) % m].imag, 0.0]
        th.append(ang(sub(pm, c), d) + ang(d, sub(pp, c)))
    return th

def interior_angles(Q):
    m = len(Q); qs = []
    for j in range(m):
        a = Q[j-1] - Q[j]; b = Q[(j+1) % m] - Q[j]
        qs.append(abs(cmath.phase(b / a)))
    return qs

def develop(Q, th):
    """th[j] = strip-side angle at corner Q[j]. Edge j: Q[j]->Q[j+1]. Start at Q[0], heading 0."""
    m = len(Q)
    p = 0j; h = 0.0; pts = [p]; heads = []
    for j in range(m):
        l = abs(Q[(j+1) % m] - Q[j])
        heads.append(h)
        p = p + l*cmath.exp(1j*h); pts.append(p)
        h += math.pi - th[(j+1) % m]
    return pts, heads, h  # h = total turn tau_L

def visibility(Q, th, tol=1e-12):
    pts, heads, tau = develop(Q, th)
    m = len(Q)
    if abs(tau) < 1e-9:
        v = pts[-1] - pts[0]
        ok = all((cmath.exp(1j*hh) * v.conjugate()).real > tol for hh in heads)
        return ok, tau, None, min((cmath.exp(1j*hh) * v.conjugate()).real for hh in heads)
    a = pts[-1] / (1 - cmath.exp(1j*tau))
    sgn = 1 if tau > 0 else -1
    margins = []
    for k in range(m):
        u = cmath.exp(1j*heads[k]); w = a - pts[k]
        cr = u.real*w.imag - u.imag*w.real
        margins.append(sgn*cr)
    return min(margins) > tol, tau, a, min(margins)

def main(model, trials, seed):
    rng = random.Random(seed)
    fails = 0; worst = None
    for t in range(trials):
        m = rng.randint(3, 9)
        Q = rand_convex(m, rng)
        if len(Q) < 3: continue
        qs = interior_angles(Q)
        if model == 'A':
            lams = [rng.uniform(-1.5, 1.5) for _ in Q]
            th = thetas_slice(Q, lams)
            # sanity: q <= theta <= 2pi - q
            for q, x in zip(qs, th):
                assert q - 1e-9 <= x <= 2*math.pi - q + 1e-9, (q, x)
        else:
            th = [rng.uniform(q, 2*math.pi - q) for q in qs]
        ok, tau, a, mg = visibility(Q, th)
        if worst is None or mg < worst[0]:
            worst = (mg, Q, th, tau)
        if not ok:
            fails += 1
            if fails <= 3:
                print('FAIL', model, 'tau=', tau, 'margin=', mg)
                print('  Q=', [(round(z.real, 4), round(z.imag, 4)) for z in Q])
                print('  theta/pi=', [round(x/math.pi, 4) for x in th])
                print('  q/pi=', [round(x/math.pi, 4) for x in qs])
    print(model, 'trials', trials, 'fails', fails, 'worst margin', worst[0])

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
