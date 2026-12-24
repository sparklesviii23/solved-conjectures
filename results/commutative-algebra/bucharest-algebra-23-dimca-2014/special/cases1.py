# Special hypersurfaces, batch 1: Singular script on stdout. Usage: python cases1.py CHAR > b1.sing
# CHAR = 0 (rational numbers) or a prime.
import sys
ch = sys.argv[1] if len(sys.argv) > 1 else '0'
V = {3: 'x,y,z,w', 4: 'x,y,z,w,u', 5: 'x,y,z,w,u,v'}
cases = []
def add(name, n, d, f, minpoly=None):
    cases.append((name, n, d, f, minpoly))

# Chebyshev polynomials, homogenised with h
def cheb(d, v, h):
    import sympy as sp
    X, H = sp.symbols('X H')
    p = sp.chebyshevt(d, X)
    q = sp.expand(sp.Poly(p, X).homogenize(H).as_expr())
    return str(q).replace('X', v).replace('H', h).replace('**', '^')

# (a) many nodes
add('cayley_4A1', 3, 3, 'x*y*z+x*y*w+x*z*w+y*z*w')
add('cubic_3A2', 3, 3, 'x*y*z-w^3')
add('cubic_E6', 3, 3, 'x*y^2+y*w^2+z^3')
add('cubic_A5A1', 3, 3, 'w*x^2+x*z^2+y^3-y*z^2')
add('kummer_mu2_2', 3, 4, '(x^2+y^2+z^2-2*w^2)^2-5*((w-z)^2-2*x^2)*((w+z)^2-2*y^2)')
add('kummer_mu2_4', 3, 4, '(x^2+y^2+z^2-4*w^2)^2+11*((w-z)^2-2*x^2)*((w+z)^2-2*y^2)')
add('dwork_quartic_16A1', 3, 4, 'x^4+y^4+z^4+w^4-4*x*y*z*w')
for d, c in [(3, '-1'), (4, '1'), (4, '3'), (5, '-1'), (5, '1'), (6, '1'), (6, '-1')]:
    f = '+'.join(cheb(d, v, 'w') for v in 'xyz') + f'+({c})*w^{d}'
    add(f'chmutov_d{d}_c{c}', 3, d, f)
# Barth sextic, phi^2 = phi + 1 (65 nodes)
add('barth_sextic', 3, 6,
    '4*(a^2*x^2-y^2)*(a^2*y^2-z^2)*(a^2*z^2-x^2)-(1+2*a)*(x^2+y^2+z^2-w^2)^2*w^2', 'a^2-a-1')
# (b) high Milnor number
for d in [3, 4, 5, 6]:
    add(f'xd1w_d{d}', 3, d, f'x^{d-1}*w+y^{d}+z^{d}')
for d, (p, q, r) in [(4, (2, 3, 4)), (5, (2, 3, 5)), (4, (2, 3, 3)), (5, (2, 2, 5)), (4, (2, 4, 4)), (5, (3, 4, 5)), (6, (2, 3, 6)), (5, (2, 4, 5))]:
    f = f'w^{d-p}*x^{p}+w^{d-q}*y^{q}+w^{d-r}*z^{r}+x^{d}+y^{d}+z^{d}'
    add(f'brieskorn_d{d}_{p}{q}{r}', 3, d, f)
add('D_k_quartic', 3, 4, 'w*x^2*y+w^2*z^2+y^3*w+x^4+y^4+z^4')
add('D_k_quintic', 3, 5, 'w^2*x^2*y+y^4*w+w^3*z^2+x^5+y^5+z^5')
# (c) Thom-Sebastiani g(x,y)+h(z,w)
for d in [3, 4, 5, 6]:
    add(f'TS_d{d}_zd1w', 3, d, f'x^{d}+y^{d}+z^{d-1}*w')
    if d >= 4:
        add(f'TS_d{d}_zd2w2', 3, d, f'x^{d}+y^{d}+z^{d-2}*w^2')
    if d >= 4:
        add(f'TS_d{d}_sq', 3, d, f'x^{d}+y^{d}+(z^2-w^2)^2*z^{d-4}*w^0+z^{d}')
add('TS_d4_double', 3, 4, 'x^4+y^4+(z^2-w^2)^2')
add('TS_d6_triple', 3, 6, 'x^6+y^6+(z^2-w^2)^3')
add('TS_d6_double', 3, 6, 'x^6+y^6+(z^3-w^3)^2')
add('TS_d4_xy_zw', 3, 4, 'x^3*y+x*y^3+z^3*w')
add('cone_d4', 3, 4, 'x^4+y^4+z^4')
add('cone_d5', 3, 5, 'x^5+y^5+z^5+x^2*y^3')
# (d) P^4 and P^5
add('segre_cubic_10A1', 4, 3, 'x^3+y^3+z^3+w^3+u^3-(x+y+z+w+u)^3')
add('burkhardt_45A1', 4, 4, 'x^4-x*(y^3+z^3+w^3+u^3)+3*y*z*w*u')
add('chmutov_P4_d3', 4, 3, '+'.join(cheb(3, v, 'u') for v in 'xyzw') + '+(-1)*u^3')
add('chmutov_P4_d4', 4, 4, '+'.join(cheb(4, v, 'u') for v in 'xyzw') + '+(1)*u^4')
add('TS_P4_d4', 4, 4, 'x^4+y^4+z^4+w^3*u')
add('xd1u_P4_d4', 4, 4, 'x^3*u+y^4+z^4+w^4')
add('cubic4_chmutov_P5', 5, 3, '+'.join(cheb(3, v, 'v') for v in 'xyzwu') + '+(-1)*v^3')
add('cubic4_15A1_P5', 5, 3, 'x*y*z+x*y*w+x*z*w+y*z*w+u^3+v^3')

print('LIB "' + sys.argv[2] + '";' if len(sys.argv) > 2 else 'LIB "ana.lib";')
for name, n, d, f, mp in cases:
    if mp:
        print(f'ring r = ({ch},a),({V[n]}),dp; minpoly = {mp};')
    else:
        print(f'ring r = {ch},({V[n]}),dp;')
    print(f'poly f = {f}; ana(f,{n},{d},"{name}"); kill r;')
print('quit;')
