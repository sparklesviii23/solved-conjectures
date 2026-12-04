"""Stage 1 drivers (FLOAT).  Usage (from the bridge folder, ARCHIVE = path of try/):
  python stage1.py time
  python stage1.py seeds  ARCHIVE                 # best-4 slack + min kappa* on archived geometries
  python stage1.py q2 KAPPA STARTS BUDGET OUT      # min eps4 over single 4-ray sets with kappa* <= KAPPA
  python stage1.py q3 FAMILY STARTS BUDGET OUT [ARCHIVE]   # max min_{|F|=4} kappa*(F); FAMILY in 9p, 7k
  python stage1.py q1 FAMILY STARTS BUDGET OUT [ARCHIVE]   # min max_{|F|=4} eps4(F)
Each start appends one JSON line to OUT.  Workers = $WORKERS (default os.cpu_count()).
"""
import json, os, sys, time
from itertools import combinations
from multiprocessing import Pool
import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bridge as B  # noqa: E402

SQ3 = 3 ** 0.5


def fam(family):
    return {"9p": (9, 1.0), "7k": (7, 2.0)}[family]


def seed_geoms(family, archive):
    n, kap = fam(family); out = []
    H = B.hesse()
    if family == "9p":
        out.append(("hesse", H))
        out.append(("hesse-perturbed", H + 0.05 * np.random.default_rng(1).standard_normal(H.shape)))
    else:
        for drop in [(0, 1), (0, 4), (0, 8), (1, 5)]:
            out.append((f"hesse-minus-{drop}", np.delete(H, drop, axis=0)))
        out.append(("two-trine-0.2-e0", B.two_trine(0.2, [1, 0, 0])))
        out.append(("two-trine-0.2-e1", B.two_trine(0.2, [0, 1, 0])))
        out.append(("two-trine-0.2-rand", B.two_trine(0.2, [0.3, 0.5 + 0.2j, -0.4])))
        out.append(("icosahedron+e2", B.normalize(np.r_[B.icosahedron(), [[0, 0, 1]]])))
        if archive:
            arc = B.load_archive(archive)
            for k in ["box", "boundary-0", "triple-obstruction"]:
                out.append((k, arc[k]))
            names = [k for k in arc if k.startswith("selflock-")][:6] + [k for k in arc if k.startswith("two-axis-")][:6]
            out += [(k, arc[k]) for k in names]
    return out


def job(args):
    mode, family, kappa, idx, budget, seedname, z0, tl = args
    np.random.seed(idx)
    rng = np.random.default_rng(1000 + idx)
    SUB = int(os.environ.get("SUB", "4"))
    if mode == "q2":
        n, kap = SUB, kappa
        subsets = [tuple(range(n))]
        fn = lambda z, F: B.eps_lock(B.rays_from(z, n, kap))
        sign = 1
    else:
        n, kap = fam(family)
        subsets = list(combinations(range(n), SUB))
        if mode == "q1":
            fn = lambda z, F: B.eps_lock(B.rays_from(z, n, kap)[list(F)]); sign = 1
        else:
            fn = lambda z, F: B.kappa_star(B.rays_from(z, n, kap)[list(F)]); sign = -1
    if z0 is None:
        z0 = rng.standard_normal(B.dim_of(n, kap))
    z0 = np.asarray(z0, float)
    sigma0 = 0.02 if seedname.startswith("seed:") else 0.2
    r = B.es_minmax(fn, subsets, z0, sign, budget, sigma0=sigma0, seed=idx, time_limit=tl)
    Q = B.rays_from(np.array(r["z"]), n, kap)
    r.update(mode=mode, family=family, kappa=kappa, idx=idx, seed=seedname, sub=SUB,
             rays=[Q.real.tolist(), Q.imag.tolist()], value=r["g"] * r["sign"])
    return r


def run_pool(tasks, out):
    workers = int(os.environ.get("WORKERS", os.cpu_count()))
    with Pool(workers) as pool, open(out, "a") as fh:
        for r in pool.imap_unordered(job, tasks):
            fh.write(json.dumps(r) + "\n"); fh.flush()
            print(f"[{time.strftime('%H:%M:%S')}] {r['mode']} {r['family']} k={r['kappa']} #{r['idx']} "
                  f"{r['seed']}: value={r['value']:+.6f} nev={r['nev']} acc={r['acc']} {r['secs']:.0f}s", flush=True)


def main():
    mode = sys.argv[1]
    if mode == "time":
        H = B.hesse(); t = time.time()
        for F in [(0, 1, 3, 4), (0, 1, 2, 3), (0, 4, 8, 1)]:
            print(F, "eps4=%+.6f" % B.eps_lock(H[list(F)]), "kappa*=%.6f" % B.kappa_star(H[list(F)]))
        t1 = time.time(); [B.eps_lock(H[[0, 1, 3, 4]]) for _ in range(20)]; t2 = time.time()
        [B.kappa_star(H[[0, 1, 3, 4]]) for _ in range(50)]; t3 = time.time()
        print("eps4 %.1f ms  kappa* %.1f ms  cpus=%d" % ((t2 - t1) / 20e-3, (t3 - t2) / 50e-3, os.cpu_count()))
        print("hesse kappa*", B.kappa_star(H), "2+sqrt3=", 2 + SQ3)
        return
    if mode == "seeds":
        arc = B.load_archive(sys.argv[2])
        extra = {"two-trine-0.2+e0": B.two_trine(0.2, [1, 0, 0]), "hesse9": B.hesse(),
                 "icosahedron": B.icosahedron()}
        arc.update(extra)
        tasks = [("seeds", k, R) for k, R in arc.items()]
        workers = int(os.environ.get("WORKERS", os.cpu_count()))
        with Pool(workers) as pool, open(sys.argv[3], "w") as fh:
            for r in pool.imap_unordered(seed_eval, tasks):
                fh.write(json.dumps(r) + "\n"); fh.flush()
                print("%-40s n=%d k*=%.4f best4=%+.6f %s min4k=%.4f min5k=%.4f" % (
                    r["name"], r["n"], r["kappa"], r["best4"], r["best4F"], r["min4k"], r["min5k"]), flush=True)
        return
    if mode == "q2":
        kappa, starts, budget, out = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        tl = float(os.environ.get("TL", "1e9"))
        H = B.hesse(); tasks = []; SUB = int(os.environ.get("SUB", "4"))
        if SUB == 4:
            seeds = [("seed:hesse-2+2", H[[0, 1, 3, 4]]), ("seed:hesse-0124", H[[0, 1, 2, 4]]),
                     ("seed:trine-3+1", B.two_trine(0.2)[[0, 1, 2, 3]])]
        else:
            from itertools import combinations as _c
            best = sorted(_c(range(9), SUB), key=lambda F: B.kappa_star(H[list(F)]))[:3]
            seeds = [("seed:hesse-" + "".join(map(str, F)), H[list(F)]) for F in best]
        i = 0
        for name, R in seeds:
            try:
                if B.kappa_star(R) <= kappa + 1e-9:
                    tasks.append(("q2", "4", kappa, i, budget, name, B.z_from_rays(R, kappa).tolist(), tl)); i += 1
            except Exception as e:
                print("seed skip", name, e)
        while i < starts:
            tasks.append(("q2", "4", kappa, i, budget, "random", None, tl)); i += 1
        run_pool(tasks, out); return
    if mode in ("q1", "q3"):
        family, starts, budget, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        archive = sys.argv[6] if len(sys.argv) > 6 else None
        tl = float(os.environ.get("TL", "1e9"))
        n, kap = fam(family); tasks = []; i = 0
        for name, R in seed_geoms(family, archive):
            try:
                if B.kappa_star(R) <= kap + 1e-6:
                    tasks.append((mode, family, kap, i, budget, "seed:" + name, B.z_from_rays(R, kap).tolist(), tl)); i += 1
                else:
                    print("seed not admissible", name, B.kappa_star(R))
            except Exception as e:
                print("seed skip", name, e)
        while i < starts:
            tasks.append((mode, family, kap, i, budget, "random", None, tl)); i += 1
        run_pool(tasks, out); return
    if mode == "polish":   # polish FILE TOPN BUDGET OUT [KAPPA]: restart the best records with sigma0=0.02
        src, topn, budget, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        kf = float(sys.argv[6]) if len(sys.argv) > 6 else None
        R = [json.loads(l) for l in open(src)]
        if kf is not None:
            R = [r for r in R if abs(r["kappa"] - kf) < 1e-6]
        groups = {}
        for r in R:
            groups.setdefault((r["mode"], r["family"], r["kappa"], r.get("sub", 4)), []).append(r)
        tasks = []; tl = float(os.environ.get("TL", "1e9"))
        for (m, f, k, sub), rs in groups.items():
            os.environ["SUB"] = str(sub)
            for r in sorted(rs, key=lambda r: r["value"] if m != "q3" else -r["value"])[:topn]:
                tasks.append((m, f, k, 500 + r["idx"], budget, "seed:polish-%d" % r["idx"], r["z"], tl))
        run_pool(tasks, out); return
    raise SystemExit(__doc__)


def seed_eval(t):
    _, name, R = t
    R = B.normalize(R); n = len(R)
    k = B.kappa_star(R)
    best, bF = -np.inf, None
    if n >= 4:
        for F in combinations(range(n), 4):
            e = B.eps_lock(R[list(F)])
            if np.isfinite(e) and e > best:
                best, bF = e, F
    m4 = min(B.kappa_star(R[list(F)]) for F in combinations(range(n), 4)) if n >= 4 else np.inf
    m5 = min(B.kappa_star(R[list(F)]) for F in combinations(range(n), 5)) if n >= 5 else np.inf
    return dict(name=name, n=n, kappa=k, best4=best, best4F=bF, min4k=m4, min5k=m5)


if __name__ == "__main__":
    main()
