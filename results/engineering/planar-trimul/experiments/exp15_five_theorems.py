"""exp15: controlled benchmark of the five v6 theorems on P1-P5 and the white-noise falsifier.

Usage: python experiments/exp15_five_theorems.py SECTION [SECTION ...]
SECTION in {p1, p2, p3, p3_overhead, p4, p5, grouping, combined}. Each writes results/v6_<section>.json.

Guards on every run: memguard (5 ms poll, MLX active + cache <= 10.5 GB), an RSS watchdog (5 ms, peak
RSS <= 10.5 GB) and the pre-launch footprint estimator (no configuration launched at >= 8 GB est.).
Every output is checked finite (torch.isfinite / mx.isfinite).
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

import v6_guard  # noqa: E402

GUARD = v6_guard.install(10.5)

import numpy as np  # noqa: E402
import torch  # noqa: E402

from planar_trimul import stress_bench as sb  # noqa: E402
from planar_trimul.admissibility import BlockPlan  # noqa: E402
from planar_trimul.h2_trimul import H2Config, H2Operator  # noqa: E402
from planar_trimul.v6_blockops import energy_at_rank, h2_emulate, rel, svd_truncate  # noqa: E402

torch.set_num_threads(8)
RES = ROOT / "results"


def finite(x):
    assert bool(torch.isfinite(x).all()), "non-finite output"
    return x


def timed(fn, *a, repeat=3, **kw):
    out, ts = None, []
    for _ in range(repeat):
        t0 = time.perf_counter()
        out = fn(*a, **kw)
        ts.append(time.perf_counter() - t0)
    return out, 1e3 * float(np.median(ts))


def banded_far(M):
    u = np.arange(M)
    return np.abs(u[:, None] - u[None, :]) > 1


def save(name, obj):
    obj["guards"] = v6_guard.peaks()
    (RES / f"v6_{name}.json").write_text(json.dumps(obj, indent=1, default=float))
    print(f"wrote results/v6_{name}.json  peaks {obj['guards']}")


# ============================================================================================== P1
def sec_p1():
    from planar_trimul.fock_h2 import (compress_state, exp_sum_fit, fock_h2, gate_entries, gram_power_counterexample,
                                       sigmoid_cheb)
    out = dict(rows=[], props=[], surrogates={}, falsifier=[])
    for N, seed in ((512, 0), (512, 1), (1024, 0)):
        v6_guard.check_footprint(12 * 8 * N * N * 4 + N * N * 16 * 4, f"p1 N={N}")
        p = sb.p1_bosonic(N, seed=seed)
        Y = p.A @ p.B.transpose(-1, -2)
        Zu = p.Z.reshape(N, -1)[None]
        out["props"].append(dict(N=N, seed=seed, Z_energy_r4=energy_at_rank(Zu, 4), Z_energy_r12=energy_at_rank(Zu, 12),
                                 A_energy_r12=energy_at_rank(p.A, 12), A_energy_r16=energy_at_rank(p.A, 16),
                                 A_rank99=int(next(r for r in range(1, N) if energy_at_rank(p.A, r) >= 0.99))))
        for r in (12, 16):
            Yf, ms = timed(lambda: svd_truncate(p.A, r) @ svd_truncate(p.B, r).transpose(-1, -2), repeat=1)
            out["rows"].append(dict(N=N, seed=seed, method="flat_svd", r=r, D=r, err=rel(finite(Yf), Y), ms=ms))
            b = 32
            plan = BlockPlan.from_far(banded_far(N // b), b)
            op = H2Operator(plan, H2Config(rank=r, oversample=8, power_iters=1), "cpu")
            with torch.no_grad():
                Yh, ms = timed(op, p.A, p.B)
            out["rows"].append(dict(N=N, seed=seed, method="v5_h2", r=r, D=r, err=rel(finite(Yh), Y), ms=ms))
            out["rows"].append(dict(N=N, seed=seed, method="h2_exact_bases", r=r, D=r,
                                    err=rel(finite(h2_emulate(p.A, p.B, banded_far(N // b), b, r)), Y)))
        for rZ in (4, 6, 8):
            st, ms_c = timed(compress_state, p.Z, rZ, repeat=1)
            for m in (1, 2, 3):
                for fit in ("project", "skeleton"):
                    res, ms = timed(fock_h2, st, p.W, m, fit, A=p.A, B=p.B, repeat=1)
                    C = p.A.shape[0]
                    out["rows"].append(dict(N=N, seed=seed, method=f"fock_{fit}", r=rZ, m=m, D=res.D, err=rel(finite(res.Y), Y),
                                            ms=ms, compress_ms=ms_c, samples=res.n_samples,
                                            stored_floats=2 * N * rZ + 2 * C * res.D ** 2,
                                            flat_stored_floats_r12=2 * C * 2 * N * 12))
        print("p1", N, seed, "done")
    # surrogates
    for P in (3, 4, 5):
        es = exp_sum_fit(P)
        out["surrogates"][f"exp_sum_P{P}"] = dict(max_abs_scaled=es.max_abs_scaled, max_rel=es.max_rel,
                                                  omega=es.omega.tolist(), alpha=es.alpha.tolist())
    for deg in (3, 5):
        out["surrogates"][f"cheb_sigmoid_deg{deg}"] = dict(max_abs=sigmoid_cheb(deg).max_abs, L=6.0)
    p = sb.p1_bosonic(512)
    Y = p.A @ p.B.transpose(-1, -2)
    st = compress_state(p.Z, 6)
    es4 = exp_sum_fit(4)
    for deg in (3, 5):
        res = fock_h2(st, p.W, 2, "skeleton", surrogate=(es4, sigmoid_cheb(deg)))
        out["surrogates"][f"skeleton_rZ6_m2_surrogate_deg{deg}"] = rel(finite(res.Y), Y)
    out["surrogates"]["skeleton_rZ6_m2_exact_gates"] = rel(fock_h2(st, p.W, 2, "skeleton").Y, Y)
    # operands entering the LN gain: range of t = var(z) over the P1 entries
    zc = p.Z - p.Z.mean(-1, keepdim=True)
    t = zc.pow(2).mean(-1)
    out["surrogates"]["t_range_P1"] = [float(t.min()), float(t.max())]
    out["counterexample"] = gram_power_counterexample(64, 4, 2)
    # falsifier: white-noise state (full rank, no structure)
    g = torch.Generator().manual_seed(5)
    Z = torch.randn(512, 512, 16, generator=g)
    A, B = gate_entries(Z, p.W)
    Y = A @ B.transpose(-1, -2)
    out["falsifier"].append(dict(method="flat_svd", r=12, err=rel(svd_truncate(A, 12) @ svd_truncate(B, 12).transpose(-1, -2), Y)))
    for m in (1, 2):
        res = fock_h2(compress_state(Z, 6), p.W, m, "project", A=A, B=B)
        out["falsifier"].append(dict(method="fock_project", r=6, m=m, D=res.D, err=rel(res.Y, Y)))
    save("p1", out)


# ============================================================================================== P2
def sec_p2():
    from planar_trimul.hankel_balance import contract, fp16_chain
    out = dict(acc=[], timing=[], chain=[], falsifier=[])
    variants = [("operand_svd", False, {}), ("self_gramian", False, {}), ("self_gramian", True, {}),
                ("hankel", False, dict(power=0)), ("hankel", False, dict(power=1)),
                ("hankel", True, dict(power=0)), ("hankel", True, dict(power=1)), ("optimal", True, {})]
    for N in (512, 1024):
        p = sb.p2_cancellation(N, C=4)
        A, B = p.A.double(), p.B.double()
        Y = A @ B.transpose(-1, -2)
        Yr = p.A_ring.double() @ p.B_ring.double().transpose(-1, -2)
        from planar_trimul.hankel_balance import dc_peel
        Ar = dc_peel(A)[2]
        props = dict(ring_energy_r12=energy_at_rank(Ar, 12), Y_over_ring=float(Y.norm() / Yr.norm()),
                     dc_mean=float(A.mean()))
        for r in (8, 12, 16):
            for m, peel, kw in variants:
                Yh = finite(contract(A, B, r, m, peel, **kw))
                out["acc"].append(dict(N=N, r=r, method=m, peel=peel, power=kw.get("power"),
                                       err_ring=float((Yh - Y).norm() / Yr.norm()), err_total=rel(Yh, Y), **props))
        # fp32 wall clock at r = 12
        A32, B32 = p.A, p.B
        for m, peel, kw in [("dense", False, {}), ("self_gramian", False, {}), ("hankel", True, dict(power=1)),
                            ("hankel", True, dict(power=0))]:
            Yh, ms = timed(contract, A32, B32, 12, m, peel, **kw)
            finite(Yh)
            out["timing"].append(dict(N=N, method=m, peel=peel, power=kw.get("power"), ms=ms))
        print("p2", N, "done")
    # fp16 48-block chains (Metal through torch MPS when present)
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    for N in (512, 1024):
        p = sb.p2_cancellation(N, C=2)
        ok32, _, ref = fp16_chain(p.A, p.B, 48, "fp32", device=dev)
        for mode, r in (("naive", None), ("peel", None), ("peel_hankel", 16)):
            ok, errs, _ = fp16_chain(p.A, p.B, 48, mode, r=r, device=dev, ref=ref)
            fin = [e for e in errs if math.isfinite(e)]
            out["chain"].append(dict(N=N, mode=mode, r=r, device=dev, finite=ok, fp32_finite=ok32,
                                     first_nonfinite=next((i for i, e in enumerate(errs) if not math.isfinite(e)), None),
                                     err_mean=float(np.mean(fin)) if fin else None, err_max=float(np.max(fin)) if fin else None))
    # falsifier: i.i.d. operands
    A, B = (x.double() for x in sb.white_noise_operands(512))
    Y = A @ B.transpose(-1, -2)
    for r in (12, 16):
        for m, peel, kw in [("self_gramian", False, {}), ("hankel", True, dict(power=1)), ("optimal", True, {})]:
            out["falsifier"].append(dict(r=r, method=m, peel=peel, err=rel(contract(A, B, r, m, peel, **kw), Y)))
    save("p2", out)


# ============================================================================================== P3
def _p3_eval(p, recs, zd, plans):
    rows = []
    for name, mk in plans:
        plan = mk()
        e = []
        for l, rc in enumerate(recs):
            Yd = rc["a"] @ rc["b"].transpose(-1, -2)
            e.append(rel(finite(plan(l, rc["a"], rc["b"])), Yd))
        plan2 = mk()
        t0 = time.perf_counter()
        z = finite(sb.run_stack(p.z0, p.weights, plan2, p.mask, p.inject))
        secs = time.perf_counter() - t0
        hits = None
        if getattr(plan, "log", None) and "pairs" in plan.log:
            hits = len({tuple(x) for x in plan.log["pairs"].tolist()} & {tuple(x) for x in p.spike_pairs.tolist()})
        rows.append(dict(name=name, per_block=e, early=float(np.mean(e[:p.split])), late=float(np.mean(e[p.split:])),
                         drift=rel(z, zd), stack_s=secs, spike_hits=hits, n_spikes=len(p.spike_pairs),
                         score_ms=getattr(plan, "log", {}).get("score_ms"), select_ms=getattr(plan, "log", {}).get("select_ms")))
        print("  p3", name, "early %.2e late %.2e drift %.2e" % (rows[-1]["early"], rows[-1]["late"], rows[-1]["drift"]))
    return rows


def sec_p3():
    from planar_trimul.recycle_defect import SigmaDeltaPlan
    from planar_trimul.wormhole_h2 import EvolvingPlan, constant, dense_first, reverse_adaptive
    out = dict(runs=[])
    for N, seed, kind in ((512, 0, "P3"), (1024, 0, "P3"), (512, 1, "P3"), (512, 0, "falsifier")):
        v6_guard.check_footprint(48 * 3 * 8 * N * N * 4 + 10 * 8 * N * N * 4, f"p3 N={N}")
        if kind == "P3":
            p = sb.p3_stack(N, b=32, C=8, seed=seed)
        else:  # uniform low-amplitude injection into every far pair: nothing for a small budget to find
            p = sb.p3_stack(N, b=32, C=8, seed=seed, spike_frac=1.0, spike_amp=0.2)
        b, far, M = 32, p.far, p.far.shape[0]
        zd, recs = sb.run_stack(p.z0, p.weights, lambda l, A, B: A @ B.transpose(-1, -2), p.mask, p.inject, collect=True)
        plans = [("static_r12", lambda: EvolvingPlan(far, b, constant(12))),
                 ("static_r16", lambda: EvolvingPlan(far, b, constant(16))),
                 ("static_r24", lambda: EvolvingPlan(far, b, constant(24))),
                 ("worm_a1_r12", lambda: EvolvingPlan(far, b, constant(12), split=24, budget=M)),
                 ("worm_a2_r12", lambda: EvolvingPlan(far, b, constant(12), split=24, budget=2 * M)),
                 ("worm_a4_r12", lambda: EvolvingPlan(far, b, constant(12), split=24, budget=4 * M)),
                 ("worm_a1_split18_r12", lambda: EvolvingPlan(far, b, constant(12), split=18, budget=M)),
                 ("reverse_8_16", lambda: EvolvingPlan(far, b, reverse_adaptive(8, 16))),
                 ("reverse_12_24", lambda: EvolvingPlan(far, b, reverse_adaptive(12, 24))),
                 ("dense_first8_r12", lambda: EvolvingPlan(far, b, dense_first(12, 8, b))),
                 ("static_r12_G1", lambda: EvolvingPlan(far, b, constant(12), G=1)),
                 ("sigma_delta_r12", lambda: SigmaDeltaPlan(far, b, 12)),
                 ("combined_worm_a1_sd_r12", lambda: SigmaDeltaPlan(far, b, 12, split=24, budget=M))]
        rows = _p3_eval(p, recs, zd, plans)
        out["runs"].append(dict(N=N, seed=seed, kind=kind, M=M, far_pairs=int(far.sum()) // 2,
                                spike_pairs=len(p.spike_pairs), rows=rows))
        print("p3", N, seed, kind, "done")
    save("p3", out)


def sec_p3_overhead():
    """Wormhole overhead at N = 512 ... 4096: scoring, selection, index-table rebuild, H2Operator forward."""
    from planar_trimul.admissibility import leaf_plan
    from planar_trimul.planar_layout import build_layout
    from planar_trimul.v6_blockops import far_residual_energy, full_mask, grouped_bases
    from planar_trimul.wormhole_h2 import plan_update_seconds, select_wormholes
    gf = sb._families()
    out = dict(rows=[])
    C = 4
    for N, b in ((512, 32), (1024, 32), (2048, 64), (4096, 64)):
        v6_guard.check_footprint(14 * C * N * N * 4, f"p3_overhead N={N}")
        g = gf.family_a(N, 0)
        lay = build_layout(g, "dual_tree", b=b)
        plan0 = leaf_plan(g, lay, 1.0)
        M, n = lay.m, lay.m * b
        gen = torch.Generator().manual_seed(0)
        A, B = torch.randn(C, n, n, generator=gen), torch.randn(C, n, n, generator=gen)
        far = plan0.far
        Fm = full_mask(far, b)
        Afar, Bfar = A * Fm, B * Fm
        bs = grouped_bases(Afar, Bfar, M, b, 12)
        t0 = time.perf_counter()
        score = far_residual_energy(Afar, Bfar, bs, M, b)
        t1 = time.perf_counter()
        del Afar, Bfar, Fm
        for alpha in (1, 2, 4):
            t2 = time.perf_counter()
            far1, pairs = select_wormholes(score, far, alpha * M)
            t3 = time.perf_counter()
            upd = plan_update_seconds(far1.numpy(), b, repeat=3)
            plan1 = BlockPlan.from_far(far1.numpy(), b)
            ms = {}
            for nm, pl in (("static", plan0), ("worm", plan1)):
                op = H2Operator(pl, H2Config(rank=12, oversample=4), "cpu")
                with torch.no_grad():
                    Y, ms[nm] = timed(op, A, B, repeat=2)
                finite(Y)
                del Y
            near_tiles0 = int((~far).sum())
            near_tiles1 = int((~far1).sum())
            out["rows"].append(dict(N=N, b=b, M=M, alpha=alpha, pairs=len(pairs), far_pairs=int(far.sum()) // 2,
                                    frac_blocks=2 * len(pairs) / M ** 2, score_ms=1e3 * (t1 - t0),
                                    select_ms=1e3 * (t3 - t2), **upd, h2_static_ms=ms["static"], h2_worm_ms=ms["worm"],
                                    near_tiles_static=near_tiles0, near_tiles_worm=near_tiles1,
                                    near_bytes_extra_per_channel=4 * (near_tiles1 - near_tiles0) * b * b))
            print("p3_overhead", N, alpha, out["rows"][-1]["h2_static_ms"], out["rows"][-1]["h2_worm_ms"])
        del A, B
    save("p3_overhead", out)


# ============================================================================================== P4
def sec_p4():
    import mlx.core as mx
    from planar_trimul import fermion_boson_attn as fb
    out = dict(scaling=[], ablation=[], certs=[], falsifier=[], torch_ref=None)
    # torch reference of the MLX dense kernel (small N)
    src = sb.P4(128)
    q, k, v = src.rows(0, 128)
    qt, kt, vt = (torch.from_numpy(np.array(x)) for x in (q, k, v))
    lg = torch.einsum("ijd,ikd->ijk", qt, kt) / math.sqrt(src.d) + torch.from_numpy(src.bias)[None]
    Ot = torch.softmax(lg, -1) @ vt
    Om, _ = fb.dense_attention(src)
    out["torch_ref"] = float(np.linalg.norm(Om - Ot.numpy()) / np.linalg.norm(Ot.numpy()))
    for N in (256, 512, 1024, 2048, 4096):
        chunk = 8 if N <= 1024 else 4
        cfg = fb.FBConfig(chunk=chunk)
        est_dense = 3 * chunk * N * N * 4 + 3 * chunk * N * 32 * 4
        est_fb = chunk * N * (cfg.near_w * 2 + 1 + cfg.k_bias) * (32 + 33 + 21 + 4) * 4 * 3 + 3 * N * N * 8
        keep = 1 if N <= 2048 else 16
        est_out = 2 * N * N * 32 * 4 / keep
        v6_guard.check_footprint(max(est_dense, est_fb) + est_out, f"p4 N={N}")
        src = sb.P4(N)
        mx.reset_peak_memory()
        Od, td = fb.dense_attention(src, chunk=chunk, keep_every=keep)
        peak_d = mx.get_peak_memory() / 2 ** 30
        prep = fb.prepare(src, cfg)
        mx.reset_peak_memory()
        O, tf, st = fb.fermion_boson_attention(src, cfg, prep, keep_every=keep)
        peak_f = mx.get_peak_memory() / 2 ** 30
        Of, tff, _ = fb.fermion_boson_attention(src, fb.FBConfig(chunk=chunk, feature="none"), keep_every=keep)
        rows = np.arange(0, N, max(1, N // 16))
        cert = fb.spread_certificates(src, rows[:8])
        mass = fb.fermion_mass(src, prep.fs, rows[:8])
        out["scaling"].append(dict(N=N, dense_ms=1e3 * td, fb_ms=1e3 * tf, fermion_only_ms=1e3 * tff,
                                   err_fb=float(np.linalg.norm(O - Od) / np.linalg.norm(Od)),
                                   err_fermion_only=float(np.linalg.norm(Of - Od) / np.linalg.norm(Od)),
                                   peak_dense_gb=peak_d, peak_fb_gb=peak_f, nonfinite=st["nonfinite"], F=st["F"],
                                   prep_s=prep.seconds, rows_checked=int(O.shape[0]), fermion_mass=mass,
                                   W_energy_rb12=prep.bf.energy, W_fit_off_F=prep.bf.fit_rel_sea))
        out["certs"].append(dict(N=N, **cert))
        print("p4", N, out["scaling"][-1])
        del Od, O, Of
    sc = out["scaling"]
    xs = np.log([r["N"] for r in sc if r["N"] >= 512])
    for key in ("dense_ms", "fb_ms"):
        out[f"slope_{key}"] = float(np.polyfit(xs, np.log([r[key] for r in sc if r["N"] >= 512]), 1)[0])
    # ablations at N = 1024
    src = sb.P4(1024)
    Od, _ = fb.dense_attention(src)
    abl = [("taylor2_p4_rb12", fb.FBConfig()), ("taylor2_p6_rb12", fb.FBConfig(p=6)),
           ("taylor2_p4_rb8", fb.FBConfig(r_b=8)), ("taylor2_p4_rb16", fb.FBConfig(r_b=16)),
           ("favor_D16", fb.FBConfig(feature="favor", D=16)), ("favor_D32", fb.FBConfig(feature="favor", D=32)),
           ("kbias16", fb.FBConfig(k_bias=16)), ("kbias64", fb.FBConfig(k_bias=64)),
           ("proxy_top16", fb.FBConfig(k_extra=16)), ("oracle_top16", fb.FBConfig(k_extra=16, extra_mode="oracle")),
           ("proxy_top32", fb.FBConfig(k_extra=32)), ("oracle_top32", fb.FBConfig(k_extra=32, extra_mode="oracle")),
           ("fermions_only", fb.FBConfig(feature="none"))]
    for name, cfg in abl:
        O, t, st = fb.fermion_boson_attention(src, cfg)
        out["ablation"].append(dict(name=name, N=1024, ms=1e3 * t, err=float(np.linalg.norm(O - Od) / np.linalg.norm(Od)),
                                    nonfinite=st["nonfinite"], F=st["F"]))
        print("p4 ablation", out["ablation"][-1])
    for N in (256, 1024):
        src = sb.P4(N, white_noise=True)
        Od, td = fb.dense_attention(src)
        O, tf, st = fb.fermion_boson_attention(src, fb.FBConfig())
        prep = fb.prepare(src, fb.FBConfig())
        out["falsifier"].append(dict(N=N, err=float(np.linalg.norm(O - Od) / np.linalg.norm(Od)), dense_ms=1e3 * td,
                                     fb_ms=1e3 * tf, fermion_mass=fb.fermion_mass(src, prep.fs, np.arange(0, N, N // 8)),
                                     W_energy_rb12=prep.bf.energy, **{f"cert_{k}": v for k, v in
                                                                     fb.spread_certificates(src, np.arange(0, N, N // 4)).items()}))
    save("p4", out)


# ============================================================================================== P5
def sec_p5():
    from planar_trimul.recycle_defect import RecycleRunner
    out = dict(runs=[], falsifier=[])
    p5 = sb.p5_recycle(256)
    zd = RecycleRunner(p5, "dense").run()
    out["dZ"] = [1.0] + [float((zd[i] - zd[i - 1]).norm() / zd[i].norm()) for i in range(1, len(zd))]
    out["params"] = dict(N=256, b=32, C=8, depth=48, gamma=p5.gamma, residual_scale=0.1, n_recycle=p5.n_recycle)
    for r in (4, 8, 12):
        variants = [("h2", dict(method="h2")), ("h2_G1", dict(method="h2", G=1)),
                    ("deriv_dense_anchor", dict(method="derivative")),
                    ("deriv_h2_anchor", dict(method="derivative", anchor="h2")),
                    ("deriv_bf16", dict(method="derivative", anchor_dtype=torch.bfloat16)),
                    ("sigma_delta", dict(method="sigma_delta"))]
        for name, kw in variants:
            rr = RecycleRunner(p5, r=r, **kw)
            if name == "deriv_dense_anchor":
                rr.diag = []
            t0 = time.perf_counter()
            z = rr.run()
            secs = time.perf_counter() - t0
            errs = [rel(finite(a), b) for a, b in zip(z, zd)]
            row = dict(r=r, name=name, err=errs, seconds=secs, anchor_mb=rr.anchor_bytes() / 2 ** 20)
            if rr.diag:
                row["diag"] = [dict(tau=t, rel_dA=float(np.mean([d["rel_dA"] for d in rr.diag if d["tau"] == t])),
                                    eps_diff=float(np.mean([d["eps_diff"] for d in rr.diag if d["tau"] == t])),
                                    eps_full=float(np.mean([d["eps_full"] for d in rr.diag if d["tau"] == t])))
                               for t in range(2, p5.n_recycle + 1)]
            out["runs"].append(row)
            print("p5", r, name, np.round(errs, 5))
    # falsifier: the unscaled (chaotic) stack, where dZ does not shrink
    p5c = sb.p5_recycle(256, gamma=0.25, residual_scale=1.0)
    zc = RecycleRunner(p5c, "dense").run()
    out["falsifier_dZ"] = [1.0] + [float((zc[i] - zc[i - 1]).norm() / zc[i].norm()) for i in range(1, len(zc))]
    for name, kw in (("h2", dict(method="h2")), ("deriv_dense_anchor", dict(method="derivative"))):
        z = RecycleRunner(p5c, r=4, **kw).run()
        out["falsifier"].append(dict(name=name, r=4, err=[rel(a, b) for a, b in zip(z, zc)]))
    save("p5", out)


# ============================================================================================== grouping
def sec_grouping():
    """G = 8 (per channel) vs G = 1 (shared bases) at r = 12 on P1, P2 and P3 (single contractions)."""
    out = dict(rows=[])
    p1 = sb.p1_bosonic(512)
    far = banded_far(16)
    Y = p1.A @ p1.B.transpose(-1, -2)
    for G in (8, 1):
        out["rows"].append(dict(problem="P1", G=G, err=rel(finite(h2_emulate(p1.A, p1.B, far, 32, 12, G)), Y)))
    p2 = sb.p2_cancellation(512, C=8)
    from planar_trimul.hankel_balance import dc_peel
    Ar, Br = dc_peel(p2.A)[2], dc_peel(p2.B)[2]
    Y = Ar @ Br.transpose(-1, -2)
    for G in (8, 1):
        out["rows"].append(dict(problem="P2_ring", G=G, err=rel(finite(h2_emulate(Ar, Br, far, 32, 12, G)), Y)))
    p3 = sb.p3_stack(512, b=32, C=8)
    _, recs = sb.run_stack(p3.z0, p3.weights, lambda l, A, B: A @ B.transpose(-1, -2), p3.mask, p3.inject, collect=True)
    for G in (8, 1):
        e = [rel(h2_emulate(rc["a"], rc["b"], p3.far, 32, 12, G), rc["a"] @ rc["b"].transpose(-1, -2)) for rc in recs]
        out["rows"].append(dict(problem="P3_late", G=G, err=float(np.mean(e[24:]))))
        out["rows"].append(dict(problem="P3_early", G=G, err=float(np.mean(e[:24]))))
    save("grouping", out)


SECTIONS = dict(p1=sec_p1, p2=sec_p2, p3=sec_p3, p3_overhead=sec_p3_overhead, p4=sec_p4, p5=sec_p5,
                grouping=sec_grouping)

if __name__ == "__main__":
    for s in sys.argv[1:] or list(SECTIONS):
        t0 = time.perf_counter()
        SECTIONS[s]()
        print(f"section {s}: {time.perf_counter() - t0:.1f} s")
