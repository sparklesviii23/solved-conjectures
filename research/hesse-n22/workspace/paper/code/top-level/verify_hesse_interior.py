"""Verify the constants in the Hesse interior certificate using exact arithmetic."""
from pathlib import Path
from runpy import run_path
from sympy import Rational as Q

seed = run_path(str(Path(__file__).resolve().parents[1] / "replays/certify_hesse_782.py"))
vb = seed["vb"]
s_error = seed["S"] - seed["S0"]
l_error = seed["L"] - seed["L0"]
t_bounds = [t - seed["T0"] for t in seed["enclose"](seed["T"])]
# Twirled SIC effects have eigenvalues T/9, (S-T)/18, L/9.
error = max([abs(l_error)/9] + [abs(t)/9 for t in t_bounds]
            + [abs(s_error-t)/18 for t in t_bounds])
r = Q(27, 1000)
assert r < Q(1, 12) and 9*r < Q(1, 4)
for v, radius in [(Q(3911649, 5000000), Q(1, 10**9)),
                  (Q(78232983, 10**8), 0)]:
    weight = v/vb
    assert weight*error + radius < (1-weight)*r
    print("Verified visibility", v, "per-SIC operator-norm radius", radius)
