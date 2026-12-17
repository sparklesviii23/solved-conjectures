"""EXP 11 (v4B): QTT bond dimension chi(N, eps) of pair matrices vs the H^2 state, and MPO x MPO exactness.

For each family (A outerplanar, B genus 1, C Delaunay, white noise) and N in {256, ..., 8192} (eps 1e-3 above N = 4096: family A only): one generator
channel z[:, :, 0] in dual-tree leaf order (no padding: N a power of two), TT-SVD at eps in {1e-2, 1e-3},
maximum bond chi and QTT bytes, vs the v3 H^2 state bytes per channel (rank 12, b = 64). Above N = 8192 the
dense input itself (N^2 floats) is the limit of building from dense; cross interpolation is not implemented.
Exactness: Y = A B^T through the MPO product at eps = 1e-9 vs dense at N = 32, 64, 128 (Gaussian matrices).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import memguard  # noqa: E402
import threading  # noqa: E402

GUARD = memguard.install(10.5)


def _rss_guard(limit_gb=10.5):  # this experiment runs on the CPU: watch resident memory as well
    import subprocess as sp
    pid = str(__import__("os").getpid())
    while True:
        kb = int(sp.run(["ps", "-o", "rss=", "-p", pid], capture_output=True, text=True).stdout.strip() or 0)
        if kb / 2 ** 20 > limit_gb:
            print(f"RSS guard: {kb / 2 ** 20:.2f} GB > {limit_gb} GB; terminating", flush=True)
            __import__("os")._exit(3)
        __import__("time").sleep(0.05)


threading.Thread(target=_rss_guard, daemon=True).start()
from graph_families import PairGenerator, family_a, family_b, family_c_delaunay  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.qtt_trimul import max_bond, qtt_trimul, tt_bytes, tt_dense, tt_svd  # noqa: E402

OUT = ROOT / "results" / "v4_qtt.json"
FAMS = {"A_outerplanar": (family_a, "dual_tree"), "B_genus1": (lambda n, s: family_b(n, s, 1), "dual_tree"),
        "C_delaunay": (family_c_delaunay, "planar_2d_spectral")}


def pair_matrix(fam, n, b=64):
    if fam == "noise":
        return np.random.default_rng(0).standard_normal((n, n)).astype(np.float32), None
    make, order = FAMS[fam]
    g = make(n, 0)
    lay = build_layout(g, order, b=b)
    gen = PairGenerator(g, seed=4, noise=1e-3)
    z = gen.channel(0, 0).numpy()
    P = lay.perm[lay.perm < lay.n]  # leaf order of the real vertices
    Z = z[np.ix_(P, P)]
    plan = leaf_plan(g, lay, 1.0)
    far = plan.far.numpy()
    nf, nn = int(far.sum()), int((~far).sum())
    h2_bytes = 4 * (nn * b * b + nf * 12 * 12 + 2 * lay.m * b * 12)  # near + cores + bases, one channel
    return Z.astype(np.float32), h2_bytes


def main():
    rows = json.loads(OUT.read_text())["rows"] if OUT.exists() else []
    done = {(r["family"], r["n"], r["eps"]) for r in rows}
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay", "noise"):
        for n in (256, 512, 1024, 2048, 4096, 8192, 16384):
            if (fam == "noise" and n > 2048) or (fam == "C_delaunay" and n > 4096) or n > 8192:  # RSS guard (chi ~ N / 2)
                continue  # N = 16384 from dense: the RSS guard stopped it at 11.15 GB (input + fold copy + Gram)
            if all((fam, n, e) in done or (n > 4096 and e < 1e-2 and fam != "A_outerplanar") for e in (1e-2, 1e-3)):
                continue
            Z, h2 = pair_matrix(fam, n)
            for eps in (1e-2, 1e-3):
                if (fam, n, eps) in done or (n > 4096 and eps < 1e-2 and fam != "A_outerplanar"):
                    continue  # eps 1e-3: chi ~ N / 2 from N = 4096 on (near-dense); measured for family A only
                t = time.perf_counter()
                cores = tt_svd(Z, eps=eps)
                sec = time.perf_counter() - t
                err = float(np.linalg.norm(tt_dense(cores) - Z) / np.linalg.norm(Z)) if n <= 4096 else None
                row = dict(family=fam, n=n, eps=eps, chi=max_bond(cores), bonds=[int(G.shape[2]) for G in cores[:-1]],
                           qtt_bytes=tt_bytes(cores), dense_bytes=4 * n * n, h2_bytes=h2, rel_err=err, seconds=sec)
                rows.append(row)
                print({k: v for k, v in row.items() if k != "bonds"}, flush=True)
                OUT.write_text(json.dumps(dict(rows=rows), indent=1))
            del Z
    exact = []
    rng = np.random.default_rng(0)
    for n in (32, 64, 128):
        A = rng.standard_normal((n, n)).astype(np.float32)
        B = rng.standard_normal((n, n)).astype(np.float32)
        ca, cb = tt_svd(A, eps=1e-9), tt_svd(B, eps=1e-9)
        Y = qtt_trimul(ca, cb, eps=1e-9)
        Yd = A.astype(np.float64) @ B.T.astype(np.float64)
        e = float(np.linalg.norm(tt_dense(Y) - Yd) / np.linalg.norm(Yd))
        exact.append(dict(n=n, rel_err=e, chi_a=max_bond(ca), chi_y=max_bond(Y)))
        print("exact", exact[-1])
    OUT.write_text(json.dumps(dict(rows=rows, exactness=exact, guard_max_gb=GUARD.max_seen_gb), indent=1))


if __name__ == "__main__":
    main()
