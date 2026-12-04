"""FLOAT proposer of curve_certificates.json (checked exactly by verify_curve.py).
Reuses the bridge builder: Hesse kappa* duals and the failing-set certificate, applied to the polished
failing set F' (out/polish_fail.json, best record), plus minD_claim = 3/8.
Usage: python build_curve.py"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "qutrit-four-ray-bridge"))
import build_certs as BC  # noqa: E402

if __name__ == "__main__":
    recs = json.load(open(os.path.join(HERE, "out", "polish_fail.json")))
    best = [r for r in recs if r["minD"] >= 0.379 and r["kappa"] <= 3.71 and r["eps"] < 0]
    best.sort(key=lambda r: r["eps"]); r = best[0]
    print("F': eps %+.6f kappa %.5f minD %.5f" % (r["eps"], r["kappa"], r["minD"]))
    R0 = np.array(r["rays"][0]) + 1j * np.array(r["rays"][1])
    fail = BC.fail_part(R0); fail["minD_claim"] = "3/8"
    C = dict(hesse=BC.hesse_part(), fail4=fail, source=dict(eps=r["eps"], kappa=r["kappa"], minD=r["minD"]))
    json.dump(C, open(os.path.join(HERE, "curve_certificates.json"), "w"))
    print("wrote curve_certificates.json")
