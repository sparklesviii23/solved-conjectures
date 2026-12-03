"""Float proposal for verify_120: 120-basis LP dual, clock rows via the archived generator, pair vectors.
argv: source rays (.npy 9x3 complex, or search JSON), output .json.gz, visibility fraction, expected ceiling."""
import gzip, json, subprocess, sys
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
arch = here.parents[1] / "qutrit-clock-84-test"
sys.path[:0] = [str(arch / "search"), str(arch / "cert"), str(here)]
import adversarial as adv
from verify_120 import verify_120
src, out, vis, ceil = sys.argv[1:5]
if src.endswith(".npy"):
    rays = np.load(src)
    if rays.ndim == 1: rays = (rays[:27] + 1j*rays[27:]).reshape(9, 3)
else:
    r = np.array(json.load(open(src))["rays"]); rays = (r[..., 0] + 1j*r[..., 1]).reshape(9, 3)
rays = adv.project(rays)
P = adv.outer(rays)
bases, singular, gaps = adv.clock_bases(P)
pair = np.linalg.eigh(P[adv.PAIRS[:, 0]] - P[adv.PAIRS[:, 1]])[1]
v84 = adv.lp(P, bases)[0]
v120, cost, _ = adv.lp(P, np.concatenate((bases, pair)))
print("float v84", v84, "v120", v120, "min contrast sv", singular.min(), "min gap", gaps.min())
tmp = Path(out).with_suffix(".source.json")
tmp.write_text(json.dumps(dict(rays=adv.complex_data(rays), dual_cost=adv.complex_data(cost))))
subprocess.run([sys.executable, "-B", str(arch / "search" / "generate_sub_hesse.py"), str(tmp), "--output", out,
                "--visibility", vis, "--expected-ceiling", ceil, "--refine-center"], check=True)
data = json.load(gzip.open(out, "rt"))
tok = np.array(data["rays"], dtype=object)
nom = np.array([[complex(int(a)/data["rays_denom"], int(b)/data["rays_denom"]) for a, b in row] for row in tok])
nom /= np.linalg.norm(nom, axis=1)[:, None]
Pn = adv.outer(nom); D = data["denom"]; rows = []
for i, j in adv.PAIRS:
    w, V = np.linalg.eigh(Pn[i] - Pn[j])
    vec = lambda x: [[int(round(z.real*D)), int(round(z.imag*D))] for z in x]
    rows.append(dict(pair=[int(i), int(j)], vectors=[vec(V[:, 2]), vec(V[:, 0])]))
data["pairs"] = rows
for margin in ("1/100", "1/200", "1/500", "1/2000", "1/10000", "1/100000"):
    data["margin"] = margin
    try:
        verify_120(data); break
    except AssertionError:
        if margin == "1/100000": raise
with gzip.open(out, "wt") as f: json.dump(data, f, separators=(",", ":"))
tmp.unlink()
