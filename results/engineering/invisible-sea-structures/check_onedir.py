"""Checks for Theorem 5 (a bed that is exactly invisible to a wave from one direction).  Parts 1 to 5 can run at the same time:
  1 algebra  2 exact identity and comparison of two solvers  3 design of a bed from nothing  4 stored bed, second solver  5 stored bed with a post, second solver"""
import os, sys
import numpy as np
part = sys.argv[1] if len(sys.argv) > 1 else '1'; ok = True
def test(name, good, info=''):
    global ok; ok &= bool(good); print(('PASS ' if good else 'FAIL ') + name + (': ' + info if info else ''), flush=True)

if part == '1':
    import sympy as sp
    x, y, k, a, z, h, K = sp.symbols('x y k a z h K', positive=True); lap = lambda f: sp.diff(f, x, 2) + sp.diff(f, y, 2)
    c, s = sp.cos(k*x), sp.sin(k*x)
    # waves of all directions a (also complex a): phi = exp(ik(x cos a + y sin a)), and D_V0 phi for (phi, 0) and (0, phi)
    phi = sp.exp(sp.I*k*(x*sp.cos(a) + y*sp.sin(a))); L = lambda g: lap(lap(g)) + 4*k**2*sp.diff(g, x, 2)
    test('(10): (Lap^2 + 4k^2 d1^2) D_V0 phi = 0', all(sp.simplify(sp.expand(L(g)/phi)) == 0 for g in (sp.diff(c, x)*sp.diff(phi, x), sp.diff(s, x)*sp.diff(phi, x))))
    b1, b2 = sp.diff(c, x)/2, sp.diff(s, x)/2
    test('determinant in Lemma 6 is k^3/8', sp.simplify(b1*sp.diff(b2, x)/2 - b2*sp.diff(b1, x)/2 - k**3/8) == 0)
    # third-derivative relations of Lemma 6 for polynomial v and exponential phi: remainder must not contain third derivatives
    v = [sp.Function('v1')(x, y), sp.Function('v2')(x, y)]; p = [sp.Function('p1')(x, y), sp.Function('p2')(x, y)]
    d = lambda f: (sp.diff(f, x) - sp.I*sp.diff(f, y))/2; D = lambda f: (sp.diff(f, x) + sp.I*sp.diff(f, y))/2
    g = sum(sp.diff(q, x)*sp.diff(r, x) + sp.diff(q, y)*sp.diff(r, y) for q, r in zip(v, p))
    def reduce(e):
        e = sp.expand(e.doit())
        for q in p:
            for i in range(4):
                for j in range(4, 1, -1): e = e.subs(sp.Derivative(q, *( [(x, i)] if i else []), (y, j)), 0) if i + j > 4 else e
            # y-derivatives of order >= 2 are replaced with the Helmholtz equation
            X = lambda n, m: sp.diff(q, *([(x, n)] if n else []), *([(y, m)] if m else [])) if n + m else q
            for (n, m) in ((0, 4), (1, 3), (2, 2), (0, 3), (1, 2), (0, 2)):
                e = sp.expand(e.subs(X(n, m), -k**2*X(n, m - 2) - X(n + 2, m - 2)))
        return e
    def third(e): return [sp.simplify(e.coeff(sp.diff(q, x, 3 - m, y, m) if m else sp.diff(q, x, 3))) for q in p for m in (0, 1)]
    r1 = reduce(d(d(g))/2 - sum(D(q)*d(d(d(r))) for q, r in zip(v, p))); r2 = reduce(d(lap(g))/8 - sum(D(D(q))*d(d(d(r))) for q, r in zip(v, p)))
    test('Lemma 6: both relations for the third derivatives', third(r1) == [0]*4 and third(r2) == [0]*4 and not any(r2.has(sp.diff(q, x, 4)) or r2.has(sp.diff(q, x, 3, y)) for q in p))
    T = sp.Function('T')(x, y); P = sp.exp(sp.I*k*(x*sp.cos(a) + y*sp.sin(a))); T2 = -(lap(T)/2 + k**2*T)
    e = sp.diff(T*sp.diff(P, x), x) + sp.diff(T*sp.diff(P, y), y) - T2*P - (lap(T*P) + k**2*T*P)/2
    test('(4b): the right side of (4) can be zero for all incident waves', sp.simplify(sp.expand(e/P)) == 0)

    # a body above a trench with (4b): thickness b, depth s of the trench, lower side of the body 0.5 above the bed, k = h = 1, radius 6
    from scipy.optimize import brentq
    I = lambda p, q: (q - p)/2 + (np.sinh(2*q) - np.sinh(2*p))/4; r = np.linspace(0, 6, 301)[:-1]; q = 1 - r*r/36; t1 = -.05*q**4      # T1, T2 with T1 - T2 = b - s
    t2 = -(t1 - .5*.05*(48*r*r/1296*q**2 - 16/36*q**3)); b = np.array([brentq(lambda u: I(.5, .5 + u) - I(0, u - e) - f, max(0, e), 1.) for e, f in zip(t1 - t2, t1)]); S = b - t1 + t2
    test('(4b) has solutions with a body above a trench', b.min() >= 0 and S.min() >= 0 and abs(I(.5, .5 + b) - I(0, S) - t1).max() < 1e-12, 'thickness up to %.3f, trench up to %.3f' % (b.max(), S.max()))

if part == '2':
    from bed3d import Sea; from volume3d import Volume
    k, R, N, cut = 1., 6., 160, 14.; L = 4.3*R; X = (np.arange(N) - N//2)*L/N; X, Y = np.meshgrid(X, X, indexing='ij'); q = np.hypot(X, Y)
    eta = .03*np.clip(1 - ((q - 3.5)/2.5)**2, 0, None)**10*(1 + .3*X + .1*X*Y + .1*Y)*(q < 6)  # a bed without symmetry, flat for r < 1
    th = np.arange(48)*2*np.pi/48; ang = .4
    for post in (0., .3):
        s = Sea(k, R, N, cut=cut, post=post, rin=.9); T = s.tests(5); w = []
        for ph in 'cs':
            sig, v, vx, vy = s.solve(eta, ph); m = np.sinh(k*eta)/k
            w += [abs((sig*f[0]).sum() + (m*(vx*f[1] + vy*f[2])).sum())*s.dx**2*f[3] for f in T]
        test('identity (7), post radius %g' % post, max(w) < 1e-8, 'largest difference %.1e' % max(w))
        o = Volume(k, R, eta, L, M=8, cut=cut, post=post, rin=.9); o.solve(ang); f = o.far(th); fw = o.far([ang])[0]; r1 = o.far([2. + np.pi])[0]
        o.solve(2.); r2 = o.far([ang + np.pi])[0]
        test('second solver: energy balance and reciprocity', abs(fw.imag - .25*(abs(f)**2).mean()) < 1e-8 and abs(r1 - r2) < 1e-7, '%.1e, %.1e, amplitude %.2f' % (abs(fw.imag - .25*(abs(f)**2).mean()), abs(r1 - r2), abs(f).max()))
        if post == 0:                                                                        # same problem in both solvers
            c, d = np.cos(ang), np.sin(ang); o.solve(ang); f = o.far(th); e = [np.exp(1j*k*(np.cos(t)*X + np.sin(t)*Y)) for t in th]; ph = np.exp(1j*k*(c*X + d*Y))
            U, Ux, Uy = (ph*A + .25j*sum(a*b*B for a, b, B in zip(f, e, C))/len(th) for A, C in ((1, 0*th + 1), (1j*k*c, 1j*k*np.cos(th)), (1j*k*d, 1j*k*np.sin(th))))
            a = s.solve(eta, (U.real, Ux.real, Uy.real))[0] + 1j*s.solve(eta, (U.imag, Ux.imag, Uy.imag))[0]
            g = -np.array([(a*b.conj()).sum()*s.dx**2 for b in e])/s.norm
            test('two solvers agree', abs(f - g).max() < 1e-7, 'difference %.1e of %.2f' % (abs(f - g).max(), abs(f).max()))

if part == '3':
    os.environ.update(RR='6', PW='6', PT='14', NM='18', NG='128', CUT='11')
    from design_bed import setup, design, field, k, R
    s = setup(); dx2 = s.dx**2; q2 = s.q
    def Q(e):
        o = np.fft.ifft2(s.D*np.fft.fft2(s.div(-k*np.sin(k*s.x)*e, 0*e))).real; return (e*s.grad(o)[1]*(-k*np.sin(k*s.y))).sum()*dx2
    born = max(abs((e*(-k*np.sin(k*s.x) if n % 2 == 0 else k*np.cos(k*s.x))*f[1]).sum()*dx2) for e in s.E for n, f in enumerate(s.T))
    test('beds (10) do not scatter at first order', born < 1e-7, '%.1e' % born)
    # formula (16) with a plain sum over the Fourier grid; the grid contains the shift d = k(e1 - e2) if k is a multiple of its step
    from numpy.fft import fft2, fftfreq; n, st = 256, 1/8.; L = 2*np.pi/st; X = np.arange(n)*L/n - L/2; X, Y = np.meshgrid(X, X, indexing='ij'); g = fftfreq(n, 1/n)*st; gx, gy = np.meshgrid(g, g, indexing='ij')
    rr = np.hypot(X, Y); Th = np.clip(1 - (rr/R)**2, 0, None)**14*(1 + .3*(X*X - Y*Y)); F = (fft2(np.fft.ifftshift(Th))*(L/n)**2).real; M = lambda a, b: (a*a + b*b)**2 - 4*k*k*a*a
    K = k*np.tanh(k); sh = int(round(k/st)); G = np.roll(F, (-sh, sh), (0, 1)); xi = np.hypot(gx + k, gy); xi = np.where(abs(xi - k) < 1e-9, k + 1e-6, np.maximum(xi, 1e-6)); D = (xi - K*np.tanh(xi))/(xi*(K - xi*np.tanh(xi)))
    A = M(xi*0 + gx, gy); A = np.where(abs(np.hypot(gx + k, gy) - k) < 1e-9, (xi**2 - k*k)*(xi**2 - 4*k*(gx + k) + 3*k*k), A); q16 = -k*k/(4*np.pi**2)*(D*(gx + k)*gy*A*M(gx + k, gy - k)*F*G)[abs(gx) + abs(gy) < 14].sum()*st**2
    th = np.clip(1 - (s.r/R)**2, 0, None)**14*(1 + .3*(s.x**2 - s.y**2)); e = np.fft.ifft2((s.q**4 - 4*k*k*s.kx**2)*np.fft.fft2(th)).real*(s.r < R); w = Q(e)
    test('formula (16) for Q', abs(q16/w - 1) < 1e-3, '%.6g and %.6g' % (q16, w))
    e = .01; r = [field(s, e*b)[2]/e**2 for b in s.E]; w = [Q(b) for b in s.E]
    test('90 degree wave = eps^2 Q(eta_0), and Q has both signs', all(abs(a + b) < .1*abs(b) for a, b in zip(r, w)) and w[0]*w[1] < 0, 'field %.3f %.3f, formula %.3f %.3f' % (-r[0], -r[1], w[0], w[1]))
    m, t, far = design(s, lambda t: .05*((1 - t)*s.E[0] + t*s.E[1]), .5, .52); test('iteration of Theorem 5 converges to an invisible bed', far < 1e-12, 'far field %.1e, height %.3f to %.3f' % (far, m.min(), m.max()))

if part in '45':
    from volume3d import Volume
    D = np.load('beds.npz'); th = np.arange(96)*2*np.pi/96
    for name, lab in ((('disc', 'uneven bed'),) if part == '4' else (('post', 'post and bed'),)):
        q = D[name]; n = q.shape[0]; N = 2*n - 2; ix = abs(np.arange(N) - N//2); eta = q[np.ix_(ix, ix)]; p = dict(zip(('k', 'R', 'L', 'cut', 'post', 'rin'), D[name + '_p']))
        o = Volume(p['k'], p['R'], eta, p['L'], M=8, cut=p['cut'], post=p['post'], rin=p['rin']); f = {}
        for a in (0, 180, 45, 90): o.solve(np.radians(a)); f[a] = abs(o.far(th)).max()
        ref = f[90]
        if part == '4': o = Volume(p['k'], p['R'], 1.01*eta, p['L'], M=8, cut=p['cut']); o.solve(0.); g = abs(o.far(th)).max(); test('the same bed with all heights times 1.01 is not invisible', g > 1e3*f[0], 'amplitude %.1e' % g)
        if p['post']: o = Volume(p['k'], p['R'], 0*eta, p['L'], M=8, cut=p['cut'], post=p['post'], rin=p['rin']); o.solve(0.); ref = abs(o.far(th)).max()
        test(lab + ', wave from 0 and 180 degrees', max(f[0], f[180]) < 2e-5*ref, 'amplitude %.1e and %.1e; other directions %.3f (45), %.3f (90)%s' % (f[0], f[180], f[45], f[90], '; post alone %.3f' % ref if p['post'] else ''))
sys.exit(0 if ok else 1)
