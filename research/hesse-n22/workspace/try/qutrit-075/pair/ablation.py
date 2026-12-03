"""Find rational counterexamples to two fixed-profile polar pair inequalities."""
from fractions import Fraction as F
import json
from pathlib import Path

from optimal import X, ONE, polygon, domain_vertices
from pairs import plus, polynomials

HERE = Path(__file__).resolve().parent


def evaluate(poly, point):
    return sum(coef * point**i for i, coef in enumerate(poly))


def witness(path):
    data = json.loads(path.read_text())
    v = F(data['v'])
    alpha = (1-v)/3
    table = {
        tuple(node): [F(k, data['scale']) for k in row]
        for node, row in zip(data['nodes'],data['values'],strict=True)
    }
    P, S = (list(map(F,data[key])) for key in ('P', 'S'))
    _, _, bx, by, U, V = polynomials(v)
    first, second = (0, 0), (0, 5)
    p, s, u, t = P[first[0]], S[first[1]], P[second[0]], S[second[1]]
    A, B, C, D, la = table[first]
    E, G, H, J, lb = table[second]
    charge = F(data['multipliers'][2])+(la+lb)/2
    good = alpha*(la*t+lb*s)/2
    base = plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s+good,ONE),(-B-G-good,X))
    one = plus((s*u,by),(-s*p,bx),(-C,ONE))
    two = plus((t*p,by),(-t*u,bx),(-H,ONE))
    sl, sh, tl, th = S[0], S[1], S[4], S[6]
    c1, c2 = 1-2*alpha-alpha*tl/sh, 1-2*alpha-alpha*sl/th
    domain = polygon(c1,c2,sl/th,tl/sh,v)
    worst = None
    for y_line,z_line,(lo,hi) in domain_vertices(domain,(F(0),F(1)),()):
        for k in range(101):
            root = F(k,100)
            x = 1-root**2
            if not lo<=x<=hi:
                continue
            y,z = evaluate(y_line,x),evaluate(z_line,x)
            score = evaluate(base,x) + evaluate(one,x)*y + evaluate(two,x)*z
            score -= charge*(1-root)*(s*y+t*z)/2
            candidate = score,x,y,z
            worst = candidate if worst is None else min(worst,candidate)
    assert worst is not None and worst[0]<0
    print(path.stem, 'polar witness (score, x, y, z)', *map(str,worst))


if __name__ == '__main__':
    for name in ('707-1000_53-125_447-1000', '177-250_479-1000_491-1000'):
        witness(HERE/'profiles'/f'{name}.json')
