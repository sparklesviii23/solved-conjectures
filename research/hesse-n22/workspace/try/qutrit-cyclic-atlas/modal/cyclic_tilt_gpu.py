"""Cyclic-tilt sweep for four-ray sets in C^3 (PyTorch complex128). Floating-point exploration only.

Local smoke test (CPU, no Modal needed):
    python cyclic_tilt_gpu.py --smoke
Modal run (A100-80GB, 6-hour limit):
    modal run cyclic_tilt_gpu.py
    modal run cyclic_tilt_gpu.py --samples 500000 --cones 25000 --steps 300

Family. For rays psi_0..psi_3 and each triple T_d = {0,1,2,3} minus d, take the polar basis of the triple and a
sacrificed label s(d) in T_d (s a derangement). Tilt U_d = Pol_d exp(K_d), K_d = |v><p_s| - |p_s><v| with v in the
span of the other two polar columns (4 real parameters per triple). Mix the four tilted bases with weights w_d
(softmax of 4 logits; uniform weights are the special case used on Hesse). Lock value
    v = 1 - (3/2) max_i (s_i + |b_i|),   K_i N_i K_i = (t_i/2)(s_i I + b_i.sigma),  t_i = tr N_i.
All nine derangements are optimised in parallel and the best is kept.
"""
import argparse
import json
import math
import sys
import time
from itertools import combinations, permutations
from pathlib import Path

TRI = [tuple(k for k in range(4) if k != d) for d in range(4)]
DER = [p for p in permutations(range(4)) if all(p[d] != d for d in range(4))]


# ----------------------------------------------------------------------------------------------- core (torch)
def _torch():
    import torch
    return torch


def unit(x):
    torch = _torch()
    return x / torch.linalg.vector_norm(x, dim=-1, keepdim=True)


def hesse_rays(dev):
    torch = _torch()
    w = complex(-0.5, math.sqrt(3) / 2)
    rows = []
    for a in range(3):
        for b in range(3):
            base = [0, 1, -(w ** b)]
            rows.append([base[(c - a) % 3] / math.sqrt(2) for c in range(3)])
    return torch.tensor(rows, dtype=torch.complex128, device=dev)


def perp_bases(R):
    """R: (...,k,3) unit rays. Returns (...,k,3,2): orthonormal basis of each psi^perp."""
    torch = _torch()
    eye = torch.eye(3, dtype=R.dtype, device=R.device).expand(*R.shape[:-1], 3, 3)
    M = torch.cat([R.unsqueeze(-1), eye], dim=-1)                       # (...,k,3,4)
    Q, _ = torch.linalg.qr(M)
    return Q[..., 1:3]


def polar(X):
    torch = _torch()
    U, _, Vh = torch.linalg.svd(X)
    return U @ Vh


def bloch(M):
    """M: (...,2,2) Hermitian. Returns trace and Bloch vector norm."""
    torch = _torch()
    tr = (M[..., 0, 0] + M[..., 1, 1]).real
    bx = 2 * M[..., 0, 1].real
    by = -2 * M[..., 0, 1].imag
    bz = (M[..., 0, 0] - M[..., 1, 1]).real
    return tr, torch.sqrt(bx * bx + by * by + bz * bz + 1e-300)


def prep(R, dev):
    """Parameter-independent linear algebra, done once on CPU (batched 3x3 SVD/QR are slow on GPU):
    polar bases of the four triples (B,4,3,3) and tangent bases (B,4,3,2). Returned on dev."""
    torch = _torch()
    Rc = R.detach().cpu()
    X = torch.stack([Rc[:, list(T), :].transpose(-1, -2) for T in TRI], dim=1)
    return polar(X).to(dev), perp_bases(Rc).to(dev)


def tilt_bases(Pol, params, sidx):
    """Pol: (B,4,3,3) polar bases. params: (B,D,4,4) real = (Re v0, Re v1, Im v0, Im v1) per triple. sidx: (D,4) local
    index of the sacrificed column in each triple. Returns U: (B,D,4,3,3) with columns ordered as TRI[d]."""
    torch = _torch()
    B, D = params.shape[0], params.shape[1]
    v = torch.complex(params[..., 0:2], params[..., 2:4])                           # (B,D,4,2)
    K = torch.zeros(B, D, 4, 3, 3, dtype=Pol.dtype, device=Pol.device)
    for d in range(4):
        for j in range(D):
            s = int(sidx[j][d])
            oth = [k for k in range(3) if k != s]
            for n, o in enumerate(oth):
                K[:, j, d, o, s] = v[:, j, d, n]
                K[:, j, d, s, o] = -v[:, j, d, n].conj()
    return Pol.unsqueeze(1) @ torch.matrix_exp(K)


def lock_terms(V, U, logits):
    """V: (B,4,3,2) tangent bases. Returns s_i + |b_i| per label: (B,D,4), plus s_i, |b_i|, t_i."""
    torch = _torch()
    w = torch.softmax(logits, dim=-1)                                               # (B,D,4)
    tot, sb, bn, tt = [], [], [], []
    for i in range(4):
        N = 0
        t = 0
        for d in range(4):
            if i in TRI[d]:
                col = U[:, :, d, :, TRI[d].index(i)]                                # (B,D,3)
                N = N + w[:, :, d, None, None] * (col.unsqueeze(-1) * col.conj().unsqueeze(-2))
                t = t + w[:, :, d]
        Vi = V[:, None, i]                                                          # (B,1,3,2)
        M = Vi.conj().transpose(-1, -2) @ N @ Vi
        tr, b = bloch(M)
        sb.append(tr / t); bn.append(b / t); tt.append(t); tot.append((tr + b) / t)
    st = lambda z: torch.stack(z, dim=-1)
    return st(tot), st(sb), st(bn), st(tt)


def optimise(R, steps, lr=0.05, free_weights=True, seed=0):
    """Adam over all nine derangements in parallel. Returns best value (B,), derangement index, params, logits, stats."""
    torch = _torch()
    B = R.shape[0]; D = len(DER)
    sidx = [[TRI[d].index(s[d]) for d in range(4)] for s in DER]
    Pol, V = prep(R, R.device)
    g = torch.Generator(device="cpu").manual_seed(seed)
    params = (0.02 * torch.randn(B, D, 4, 4, generator=g, dtype=torch.float64)).to(R.device).requires_grad_(True)
    logits = torch.zeros(B, D, 4, dtype=torch.float64, device=R.device, requires_grad=free_weights)
    opt = torch.optim.Adam([params] + ([logits] if free_weights else []), lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=steps, eta_min=lr * 0.01)
    for k in range(steps):
        opt.zero_grad()
        tot, _, _, _ = lock_terms(V, tilt_bases(Pol, params, sidx), logits)
        p = 16 if k < steps // 3 else (64 if k < 2 * steps // 3 else 256)           # sharpen the smooth max over labels
        m = tot.max(dim=-1, keepdim=True).values.detach()
        loss = m.squeeze(-1) * ((tot / m).clamp_min(1e-12) ** p).sum(dim=-1) ** (1 / p)
        loss.sum().backward()
        opt.step(); sched.step()
    with torch.no_grad():
        tot, sb, bn, tt = lock_terms(V, tilt_bases(Pol, params, sidx), logits)
        val = 1 - 1.5 * tot.max(dim=-1).values                                      # (B,D)
        best, arg = val.max(dim=-1)
        pick = lambda z: z[torch.arange(B), arg]
        return best, arg, pick(params.detach()), pick(logits.detach()), pick(sb), pick(bn), pick(tt)


def polar_value(R):
    """Untilted polar bases, uniform weights: best over derangements is the same (no tilt), so D = 1."""
    torch = _torch()
    B = R.shape[0]
    z = torch.zeros(B, 1, 4, 4, dtype=torch.float64, device=R.device)
    Pol, V = prep(R, R.device)
    tot, _, _, _ = lock_terms(V, tilt_bases(Pol, z, [[0, 0, 0, 0]]), torch.zeros(B, 1, 4, dtype=torch.float64, device=R.device))
    return 1 - 1.5 * tot.max(dim=-1).values[:, 0]


def invariants(R):
    """Six overlap amplitudes, four triple Gram determinants, four triple-product phases, kappa_1."""
    torch = _torch()
    R = R.detach().cpu()
    G = R.conj() @ R.transpose(-1, -2)                                             # (B,4,4)
    amp = torch.stack([G[:, a, b].abs() for a, b in combinations(range(4), 2)], dim=-1)
    dets, phases = [], []
    for T in TRI:
        a, b, c = T
        tp = G[:, a, b] * G[:, b, c] * G[:, c, a]
        dets.append(1 - G[:, a, b].abs() ** 2 - G[:, a, c].abs() ** 2 - G[:, b, c].abs() ** 2 + 2 * tp.real)
        phases.append(torch.angle(tp))
    S = (R.unsqueeze(-1) * R.conj().unsqueeze(-2)).sum(dim=1)
    ev = torch.linalg.eigvalsh(S)
    return amp, torch.stack(dets, -1), torch.stack(phases, -1), ev[:, -1] / ev[:, 0].clamp_min(1e-12)


def kappa_star(R, steps=150):
    """min over weights of lambda_max/lambda_min of sum w_a P_a, by Adam on log-ratio (approximate upper bound)."""
    torch = _torch()
    R = R.detach().cpu()                                                            # small eigenproblems: CPU
    P = R.unsqueeze(-1) * R.conj().unsqueeze(-2)                                    # (B,4,3,3)
    z = torch.zeros(R.shape[0], 4, dtype=torch.float64, requires_grad=True)
    opt = torch.optim.Adam([z], lr=0.1)
    for _ in range(steps):
        opt.zero_grad()
        ev = torch.linalg.eigvalsh((torch.softmax(z, -1)[:, :, None, None] * P).sum(1))
        (torch.log(ev[:, -1]) - torch.log(ev[:, 0].clamp_min(1e-12))).sum().backward()
        opt.step()
    with torch.no_grad():
        ev = torch.linalg.eigvalsh((torch.softmax(z, -1)[:, :, None, None] * P).sum(1))
        return ev[:, -1] / ev[:, 0].clamp_min(1e-12)


def sample_sets(n, dev, seed):
    """Five families of four-ray sets, n/5 each."""
    torch = _torch()
    g = torch.Generator(device="cpu").manual_seed(seed)
    cg = lambda *s: torch.complex(torch.randn(*s, generator=g, dtype=torch.float64), torch.randn(*s, generator=g, dtype=torch.float64))
    m = max(1, n // 5); H = hesse_rays("cpu")
    fam = []
    fam.append(unit(cg(m, 4, 3)))                                                   # 0 Haar
    sub = torch.tensor([[0, 3, 5, 8]]).expand(m, 4)
    fam.append(unit(H[sub] + torch.rand(m, 1, 1, generator=g, dtype=torch.float64) * 0.4 * cg(m, 4, 3)))   # 1 near Hesse
    t = torch.rand(m, generator=g, dtype=torch.float64) * 2 * math.pi               # 2 phased SIC fiducials
    f = torch.stack([torch.zeros(m, dtype=torch.complex128), torch.ones(m, dtype=torch.complex128), -torch.exp(1j * t)], -1) / math.sqrt(2)
    w = complex(-0.5, math.sqrt(3) / 2)
    Z = torch.tensor([[1, 0, 0], [0, w, 0], [0, 0, w * w]], dtype=torch.complex128); Xs = torch.roll(torch.eye(3, dtype=torch.complex128), 1, 0)
    ops = [torch.linalg.matrix_power(Xs, a) @ torch.linalg.matrix_power(Z, b) for a, b in ((0, 0), (1, 0), (1, 2), (2, 2))]
    fam.append(unit(torch.stack([f @ o.T for o in ops], 1) + 0.05 * cg(m, 4, 3)))
    base = unit(cg(m, 4, 3)); base[:, 1] = unit(base[:, 0] + torch.rand(m, 1, generator=g, dtype=torch.float64) * 1.2 * base[:, 1])
    fam.append(base)                                                                # 3 one big overlap
    Gm = cg(m, 4, 3); ev, Vv = torch.linalg.eigh(Gm.conj().transpose(-1, -2) @ Gm)   # 4 near Parseval four-frames
    iso = Gm @ (Vv * ev.unsqueeze(-2) ** -0.5) @ Vv.conj().transpose(-1, -2)
    fam.append(unit(iso + torch.rand(m, 1, 1, generator=g, dtype=torch.float64) * 0.3 * cg(m, 4, 3)))
    R = torch.cat(fam, 0); label = torch.arange(5).repeat_interleave(m)
    return R.to(dev), label


def features(R, sidx_row, Pol=None):
    """Equivariant features for a closed-form tilt law: coordinates of the fourth ray in each triple's polar basis,
    ordered (sacrificed, other0, other1). Returns (B,4,F) real features and nothing else."""
    torch = _torch()
    X = torch.stack([R[:, list(T), :].transpose(-1, -2) for T in TRI], dim=1)
    Pol = polar(X) if Pol is None else Pol                                          # (B,4,3,3)
    c = (Pol.conj().transpose(-1, -2) @ torch.stack([R[:, d] for d in range(4)], 1).unsqueeze(-1)).squeeze(-1)   # (B,4,3)
    out = []
    for d in range(4):
        s = int(sidx_row[d]); oth = [k for k in range(3) if k != s]
        cs, c0, c1 = c[:, d, s], c[:, d, oth[0]], c[:, d, oth[1]]
        z = [cs.conj() * c0, cs.conj() * c1, c0, c1, cs * c0, cs * c1]
        feats = [torch.ones_like(cs.real)] + [q.real for q in z] + [q.imag for q in z] + [cs.abs() ** 2, c0.abs() ** 2, c1.abs() ** 2]
        out.append(torch.stack(feats, -1))
    return torch.stack(out, 1)


# ----------------------------------------------------------------------------------------------- jobs
def run_all(samples, cones, steps, dev, chunk, seed=0, verbose=True):
    torch = _torch()
    t0 = time.time(); log = lambda *a: print(*a, flush=True) if verbose else None
    summary = {"device": str(dev), "samples": samples, "cones": cones, "steps": steps, "torch": str(torch.__version__)}
    # identity check: one column, |v(u)| = s(u)
    g = torch.Generator(device="cpu").manual_seed(1)
    u = unit(torch.complex(torch.randn(4096, 3, generator=g, dtype=torch.float64), torch.randn(4096, 3, generator=g, dtype=torch.float64))).to(dev)
    p = unit(torch.complex(torch.randn(4096, 3, generator=g, dtype=torch.float64), torch.randn(4096, 3, generator=g, dtype=torch.float64))).to(dev)
    V = perp_bases(p.cpu().unsqueeze(1))[:, 0].to(dev); c = (V.conj().transpose(-1, -2) @ u.unsqueeze(-1)).squeeze(-1)
    tr, b = bloch(c.unsqueeze(-1) * c.conj().unsqueeze(-2))
    summary["tangent_bloch_identity_max_error"] = float((tr - b).abs().max())
    # Hesse check
    H = hesse_rays(dev)[[0, 3, 5, 8]].unsqueeze(0)
    hv = optimise(H, max(steps, 2000), lr=0.03, free_weights=False)
    summary["hesse_polar"] = float(polar_value(H)[0]); summary["hesse_cyclic_tilt"] = float(hv[0][0]); summary["hesse_derangement"] = list(DER[int(hv[1][0])])
    summary["hesse_max_bias"] = float(hv[5].max())
    log("identity error %.2e | Hesse polar %.5f, cyclic tilt %.8f, max |b| %.1e" % (summary["tangent_bloch_identity_max_error"], summary["hesse_polar"], summary["hesse_cyclic_tilt"], summary["hesse_max_bias"]))
    # Job 1
    R, fam = sample_sets(samples, dev, seed); n = R.shape[0]
    rec = {k: [] for k in ("v_tilt", "v_polar", "der", "params", "logits", "bias", "amp", "det", "phase", "kappa1", "kappa_star")}
    for a in range(0, n, chunk):
        Rc = R[a:a + chunk]
        best, arg, par, lg, sb, bn, tt = optimise(Rc, steps, seed=seed + a)
        amp, det, ph, k1 = invariants(Rc)
        for k, v in (("v_tilt", best), ("v_polar", polar_value(Rc)), ("der", arg), ("params", par), ("logits", lg), ("bias", bn.max(-1).values),
                     ("amp", amp), ("det", det), ("phase", ph), ("kappa1", k1), ("kappa_star", kappa_star(Rc))):
            rec[k].append(v.detach().cpu())
        log("job 1: %d / %d  (%.0fs)" % (min(a + chunk, n), n, time.time() - t0))
    rec = {k: torch.cat(v, 0) for k, v in rec.items()}
    vt = rec["v_tilt"]
    summary["job1"] = {"n": int(n), "pass_3_4": float((vt >= 0.75).double().mean()), "v_tilt_quantiles": [float(q) for q in torch.quantile(vt, torch.tensor([0.0, 0.05, 0.5, 0.95, 1.0], dtype=torch.float64))],
                       "by_family": {str(f): {"pass": float((vt[fam == f] >= 0.75).double().mean()), "median": float(vt[fam == f].median())} for f in range(5)},
                       "mean_gain_over_polar": float((vt - rec["v_polar"]).mean())}
    # Job 2: least-squares tilt law per derangement, v_d = W . features
    laws = {}; law_val = torch.zeros(n, dtype=torch.float64)
    Rcpu = R.cpu()
    for j, s in enumerate(DER):
        m = rec["der"] == j
        if int(m.sum()) < 40: continue
        sidx = [TRI[d].index(s[d]) for d in range(4)]
        Fm = features(Rcpu[m], sidx).reshape(-1, 16)                                 # (m*4, F)
        Y = rec["params"][m].reshape(-1, 4)
        Wm = torch.linalg.lstsq(Fm, Y).solution                                      # (F,4): tilt vector per triple
        Fall = features(Rcpu[m], sidx).reshape(int(m.sum()), 64)
        Wl = torch.linalg.lstsq(Fall, rec["logits"][m]).solution                     # (64,4): weight logits
        laws[j] = (Wm, Wl)
        pred = (features(Rcpu[m], sidx) @ Wm).unsqueeze(1)                           # (m,1,4,4)
        Polm, Vm = prep(Rcpu[m], "cpu")
        tot, _, _, _ = lock_terms(Vm, tilt_bases(Polm, pred, [sidx]), (Fall @ Wl).unsqueeze(1))
        law_val[m] = 1 - 1.5 * tot.max(-1).values[:, 0]
    covered = torch.zeros(n, dtype=torch.bool)
    for j in laws: covered |= rec["der"] == j
    summary["job2"] = {"derangements_fitted": [list(DER[j]) for j in laws], "law_pass_3_4": float((law_val[covered] >= 0.75).double().mean()) if covered.any() else None,
                       "law_minus_optimised_mean": float((law_val[covered] - vt[covered]).mean()) if covered.any() else None,
                       "law_minus_optimised_worst": float((law_val[covered] - vt[covered]).min()) if covered.any() else None,
                       "note": "linear least squares for tilt vectors and weight logits on fourth-ray polar coordinates; a first candidate law, not a theorem"}
    # Job 3: nine-ray cones, closed-form law on all 126 four-subsets and polar criterion on all 84 triples
    cone_stats = None
    if cones > 0 and laws:
        g = torch.Generator(device="cpu").manual_seed(seed + 7)
        subs = torch.tensor(list(combinations(range(9), 4))); tris = torch.tensor(list(combinations(range(9), 3)))
        best4, best3 = [], []
        for a in range(0, cones, max(1, chunk // 126)):
            m = min(max(1, chunk // 126), cones - a)
            Gm = torch.complex(torch.randn(m, 9, 3, generator=g, dtype=torch.float64), torch.randn(m, 9, 3, generator=g, dtype=torch.float64))
            scale = torch.where(torch.rand(m, 9, 1, generator=g, dtype=torch.float64) < 0.2, torch.full((m, 9, 1), 0.05, dtype=torch.float64), torch.ones(m, 9, 1, dtype=torch.float64))
            Gm = Gm * scale
            ev, Vv = torch.linalg.eigh(Gm.conj().transpose(-1, -2) @ Gm)
            C = unit(Gm @ (Vv * ev.unsqueeze(-2) ** -0.5) @ Vv.conj().transpose(-1, -2))            # rows of an isometry: a cone (CPU)
            Q = C[:, subs].reshape(-1, 4, 3).cpu()                                   # (m*126,4,3)
            PolQ, VQ = prep(Q, dev)
            vals = []
            for j, (Wm, Wl) in laws.items():
                sidx = [TRI[d].index(DER[j][d]) for d in range(4)]
                Fq = features(Q, sidx, PolQ.cpu()).to(dev)
                pred = (Fq @ Wm.to(dev)).unsqueeze(1)
                tot, _, _, _ = lock_terms(VQ, tilt_bases(PolQ, pred, [sidx]), (Fq.reshape(Q.shape[0], 64) @ Wl.to(dev)).unsqueeze(1))
                vals.append(1 - 1.5 * tot.max(-1).values[:, 0])
            best4.append(torch.stack(vals, -1).max(-1).values.reshape(m, 126).max(-1).values.cpu())
            T3 = C[:, tris].cpu()                                                    # (m,84,3,3) rows = rays
            Pol = polar(T3.transpose(-1, -2)); fid = (T3.conj() * Pol.transpose(-1, -2)).sum(-1).abs() ** 2
            best3.append((3 * fid.min(-1).values - 2).max(-1).values.cpu())
        b4 = torch.cat(best4); b3 = torch.cat(best3); both = torch.maximum(b3, b4)
        cone_stats = {"cones": int(cones), "pass_by_triple": float((b3 >= 0.75).double().mean()), "pass_by_law_four_subset": float((b4 >= 0.75).double().mean()),
                      "pass_by_either": float((both >= 0.75).double().mean()), "worst_either": float(both.min())}
    summary["job3"] = cone_stats
    summary["seconds"] = time.time() - t0
    arrays = {k: v.numpy() for k, v in rec.items()}; arrays["family"] = fam.numpy(); arrays["v_law"] = law_val.numpy()
    arrays["rays_re"] = Rcpu.real.numpy(); arrays["rays_im"] = Rcpu.imag.numpy()
    for j, (Wm, Wl) in laws.items(): arrays["law_tilt_%d" % j] = Wm.numpy(); arrays["law_logits_%d" % j] = Wl.numpy()
    return summary, arrays


def save(summary, arrays, outdir):
    import numpy as np
    outdir.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(outdir / "cyclic_gpu_results.npz", **arrays)
    (outdir / "cyclic_gpu_summary.json").write_text(json.dumps(summary, indent=1))


def smoke():
    torch = _torch()
    t0 = time.time()
    summary, arrays = run_all(samples=200, cones=40, steps=60, dev=torch.device("cpu"), chunk=200, verbose=True)
    assert summary["tangent_bloch_identity_max_error"] < 1e-13, summary["tangent_bloch_identity_max_error"]
    assert abs(summary["hesse_polar"] - 0.7147154) < 1e-5, summary["hesse_polar"]
    assert summary["hesse_cyclic_tilt"] > 0.78140, summary["hesse_cyclic_tilt"]
    assert summary["hesse_cyclic_tilt"] < 0.78148486 + 1e-6
    out = Path(__file__).resolve().parents[1] / "data" / "smoke"
    save(summary, arrays, out)
    print("SMOKE OK in %.1fs (job time %.1fs): Hesse polar %.5f -> cyclic tilt %.6f; identity error %.1e; job1 pass %.3f; job3 %s"
          % (time.time() - t0, summary["seconds"], summary["hesse_polar"], summary["hesse_cyclic_tilt"], summary["tangent_bloch_identity_max_error"],
             summary["job1"]["pass_3_4"], summary["job3"]))


if "--smoke" in sys.argv:
    if __name__ == "__main__":
        smoke()
else:
    import modal

    app = modal.App("qutrit-cyclic-tilt")
    image = modal.Image.debian_slim(python_version="3.12").pip_install("torch==2.5.1", "numpy")

    vol = modal.Volume.from_name("qutrit-cyclic-tilt", create_if_missing=True)

    @app.function(image=image, gpu="A100-80GB", timeout=6*3600, cpu=8, memory=32768, volumes={"/out": vol})
    def sweep(samples: int, cones: int, steps: int):
        import numpy as np
        import torch
        dev = torch.device("cuda")
        summary, arrays = run_all(samples, cones, steps, dev, chunk=20000)
        summary["gpu"] = torch.cuda.get_device_name(0)
        text = json.dumps(summary, default=float, indent=1)
        # results go to a persistent volume first, so a failed transfer cannot lose the run
        Path("/out/cyclic_gpu_summary.json").write_text(text)
        np.savez_compressed("/out/cyclic_gpu_results.npz", **arrays)
        vol.commit()
        print(text, flush=True)
        return text                                                            # plain str only

    @app.local_entrypoint()
    def main(samples: int = 500000, cones: int = 25000, steps: int = 300):
        text = sweep.remote(samples, cones, steps)
        out = Path(__file__).resolve().parents[1] / "data"
        out.mkdir(parents=True, exist_ok=True)
        (out / "cyclic_gpu_summary.json").write_text(text)
        try:
            with open(out / "cyclic_gpu_results.npz", "wb") as f:
                for chunk in vol.read_file("cyclic_gpu_results.npz"): f.write(chunk)
            print("results downloaded to", out / "cyclic_gpu_results.npz")
        except Exception as e:
            print("summary saved; array download failed (%r). Fetch with: modal volume get qutrit-cyclic-tilt cyclic_gpu_results.npz" % e)
        summary = json.loads(text)
        print(json.dumps({k: summary[k] for k in ("hesse_cyclic_tilt", "job1", "job2", "job3", "seconds")}, indent=1))
