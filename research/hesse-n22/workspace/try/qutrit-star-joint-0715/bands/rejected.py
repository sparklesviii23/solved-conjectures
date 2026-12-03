"""Replay two exact obstructions to unretuned endpoint continuations."""
import json
from fractions import Fraction as F
from pathlib import Path

from joint.inherited import inherited
from .continuation import candidate

PRIOR = Path(__file__).resolve().parents[2] / "qutrit-moment-profile"


def load(endpoints, lo, hi):
    raw = json.loads((PRIOR / f"coupling/high_143-200_{endpoints}.json").read_text())
    data = candidate(raw, lo, hi, pinched=False)
    ordinary = data["tables"]["ordinary"]
    rows = {tuple(node): [F(x, data["scale"]) for x in row]
            for node, row in zip(ordinary["nodes"], ordinary["values"], strict=True)}
    return [list(map(F, data[name])) for name in ("P", "S")], rows, list(map(F, data["multipliers"]))


def verify():
    from joint.joint_kernel import radical

    v = F(143,200)
    alpha = (1-v)/3
    (P,S), T, (_,_,charge,_) = load("3887-12500_8-25", F(3887,12500), F(32001,100000))
    u, p, s, t, x = P[0], P[0], S[1], S[10], F(373,500)
    y = z = 1-x
    A,B,C,D,la,*_ = T[0,1]
    E,G,H,J,lb,*_ = T[0,10]
    assert p == u == 0 and y > 1-2*alpha-alpha*t/s
    # STAR coefficients vanish since both weights are zero.
    affine = -A-E-D*t-J*s-(B+G)*x-C*y-H*z + alpha*(la*t+lb*s)*(1-x)/2
    leakage_low = (1-radical(1-x)[1])*(s*y+t*z)/2
    residual_upper = affine-(charge+(la+lb)/2)*leakage_low
    assert residual_upper <= -F(10553,500000000)
    print("Rejected low edge residual <=", -F(10553,500000000))

    ml, mh = F(13197,20000), F(69,100)
    (P,S), T, (mu,nu,charge,_) = load("33-50_69-100", ml, mh)
    with inherited():
        from pairs import polynomials
        raw, same, *_ = polynomials(v)
        p,s = F(195254965983,10**12),S[0]
        x = (p-P[10])/(P[11]-P[10])
        assert 0 <= x <= 1
        A,B,C,D,la,*_ = [(1-x)*a+x*b for a,b in zip(T[10,0],T[11,0],strict=True)]
        assert s*(1-v+3*v*p)<=1+2*v and s*v*(2-3*p)>=1-v and p*s+(1-p)*ml<=1
        bound = ((raw-v)*s+3*v*same*s*p*p + 3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                 + la*(alpha*s-(F(1,2)-alpha)*mh) + charge*(2*alpha-v*mh/3)
                 - nu*(s-1)-F(1,10**12))
        residual = p*bound-mu*(1-9*p)
        assert residual == F(-16547181585080122360690935988335437264967096549,10**54)
        print("Rejected untuned high row residual =", residual)


if __name__ == "__main__":
    verify()
