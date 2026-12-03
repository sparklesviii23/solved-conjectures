"""Optional exact switched-column inequalities in minimum-trace normalization."""

from fractions import Fraction as F

from model_v3 import trace_ratio


def affine_pieces(v, m_lo):
    """Return (intercept, slope) for both exact upper pieces of f(r)."""
    v, m_lo = F(v), F(m_lo)
    R = trace_ratio(v)
    if not 0 < v < 1 or not 1 <= m_lo <= R:
        raise ValueError("invalid visibility or lower endpoint for maximum trace ratio")
    t = (1-v)/3
    L = 1-2*t
    multiplier = 1/R
    binary = (t*(1+multiplier*v)*R, -t*(1+multiplier*v))
    switched = ((1+multiplier)*(4*t*(R-m_lo)-2*L), 2*(1+multiplier)*L)
    return binary, switched


def switched_upper(v, m_lo, r):
    """Rational pointwise bound on b(r)+e(r)/R for a minimum-trace anchor."""
    return min(y+slope*F(r) for y,slope in affine_pieces(v,m_lo))


def localize_switch_box(model, v, interval):
    """Add the averaged two-piece necessary condition for a ratio box.

    The normalized trace r_i equals s_i/min(s). The new scalar kappa is E_pi[r_i].
    With A_min rescaled to trace 1, E_pi[b_i]=1/3 and E_pi[e_i]=Tr(A_min^2)/3.
    The two affine inequalities are exactly the two bounds on b_i+e_i/R,
    averaged over the independent contact draw. Their slopes each multiply
    kappa. The existing model's mean-normalized moments keep their meanings.
    """
    lo,hi = map(F,interval)
    R = trace_ratio(v)
    if not 1 <= lo <= hi <= R:
        raise ValueError("invalid maximum trace ratio interval")
    kappa = "switch-mintrace-mean"
    e = "switch-mintrace-purity"
    blocks = {
        "switch-kappa-lower": [[{kappa:F(1), "const":-F(1)}]],
        "switch-kappa-upper": [[{kappa:-F(1), "const":hi}]],
        "switch-purity-lower": [[{e:F(1), "const":-F(1,6)}]],
        "switch-purity-upper": [[{e:-F(1), "const":F(1,3)}]],
        "switch-dispersion": [[{"const":(hi+1)**2/(4*hi), "s0*s0":-F(1)}]],
    }
    for kind, (intercept,slope) in zip(("binary","switched"),affine_pieces(v,lo)):
        blocks[f"switch-anchor-{kind}"] = [[
            {"const":intercept-F(1,3), kappa:slope, e:-1/R}
        ]]
    return {
        **model,
        "bounds":dict(sorted({**model["bounds"], kappa:hi, e:F(1,3)}.items())),
        "blocks":{**model["blocks"], **blocks},
        "failure_blocks": model["failure_blocks"] | blocks.keys(),
    }
