"""FLOAT (CUDA): batched adversary for the Q-free rank-1 dual theorem under Pinch 1.

Minimises over (v_1..v_n in C^3, s in simplex, w in simplex)
    F_tau(v, s) = max_U sum_a max_i s_i (tau - |<u_a, v_i>|^2)  +  PEN * relu(lambda_max(sum_i w_i v_i v_i^*) - 4/5)
Inner max over U: K unitaries per configuration, U = expm(iH), ascended with Adam on a log-sum-exp smoothing.
Outer descent: Adam on the configuration with the inner argmax fixed (Danskin).  The inner maximum is only
approximated, so reported F values are UPPER bounds on the adversary's progress; finalists are re-solved on
CPU by the exact-structure SDP (rank1.py) before anything is claimed.
Usage: python gpu_adversary.py TAU N BATCH OUTER OUT.json [seed]
"""
import json, sys, time
import torch

tau, n, Bt, outer, out = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
torch.manual_seed(seed)
dev = "cuda" if torch.cuda.is_available() else "cpu"
import os
if os.environ.get("DT", "32") == "64":
    cd, rd = torch.complex128, torch.float64
else:
    cd, rd = torch.complex64, torch.float32
K, INNER, PEN = int(os.environ.get("K", "32")), int(os.environ.get("INNER", "15")), 50.0

vr = torch.randn(Bt, n, 3, 2, dtype=rd, device=dev)
# seed a quarter of the batch near coplanar cone configurations (Bloch height ~3/5)
q = Bt // 4
phi = torch.rand(q, n, dtype=rd, device=dev) * 6.283185307
vr[:q, :, 0, :] = 1e-3 * torch.randn(q, n, 2, dtype=rd, device=dev)
vr[:q, :, 1, 0] = 2.0; vr[:q, :, 1, 1] = 0
vr[:q, :, 2, 0] = torch.cos(phi); vr[:q, :, 2, 1] = torch.sin(phi)
vr.requires_grad_(True)
sl = torch.zeros(Bt, n, dtype=rd, device=dev, requires_grad=True)
wl = torch.zeros(Bt, n, dtype=rd, device=dev, requires_grad=True)
H = (0.5 * torch.randn(Bt, K, 3, 3, 2, dtype=rd, device=dev)).requires_grad_(True)
opt_c = torch.optim.Adam([vr, sl, wl], lr=3e-3)
opt_u = torch.optim.Adam([H], lr=5e-2)


def config():
    v = torch.complex(vr[..., 0], vr[..., 1]); v = v / v.norm(dim=-1, keepdim=True)
    return v, torch.softmax(sl, -1), torch.softmax(wl, -1)


def unitaries():
    h = torch.complex(H[..., 0], H[..., 1]); h = (h + h.conj().transpose(-1, -2)) / 2
    return torch.linalg.matrix_exp(1j * h)


def payoff(U, v, s, smooth=None):
    o = torch.einsum("bkxa,bnx->bkan", U.conj(), v).abs() ** 2                    # |<u_a, v_i>|^2
    t = s[:, None, None, :] * (tau - o)                                            # (B,K,3,n)
    col = smooth * torch.logsumexp(t / smooth, -1) if smooth else t.max(-1).values
    return col.sum(-1)                                                             # (B,K)


def lmax(v, w):
    V = torch.einsum("bn,bnx,bny->bxy", w.to(cd), v, v.conj())
    out = []
    for c in range(0, V.shape[0], 16384):
        out.append(torch.linalg.eigvalsh(V[c:c + 16384])[:, -1])
    return torch.cat(out)


t0 = time.time()
for it in range(outer):
    v, s, w = config()
    vd, sd = v.detach(), s.detach()
    for _ in range(INNER):
        opt_u.zero_grad(); (-payoff(unitaries(), vd, sd, 1e-3).sum()).backward(); opt_u.step()
    U = unitaries().detach()
    P = payoff(U, v, s)
    Fb = P.max(1).values
    lm = lmax(v, w)
    loss = (Fb + PEN * torch.relu(lm - 0.8)).sum()
    opt_c.zero_grad(); loss.backward(); opt_c.step()
    if it % 50 == 0 or it == outer - 1:
        with torch.no_grad():
            feas = lm <= 0.8 + 1e-6
            best = Fb[feas].min().item() if feas.any() else float("nan")
        print(f"it {it} t={time.time()-t0:.0f}s feasible={int(feas.sum())} min F(feasible)={best:+.6f}", flush=True)

with torch.no_grad():
    v, s, w = config()
    # final heavier inner polish with fresh random restarts mixed in
    H.data[:, : K // 2] = 0.8 * torch.randn_like(H.data[:, : K // 2])
for _ in range(150):
    opt_u.zero_grad(); (-payoff(unitaries(), v.detach(), s.detach(), 5e-4).sum()).backward(); opt_u.step()
with torch.no_grad():
    Fb = payoff(unitaries(), v, s).max(1).values; lm = lmax(v, w)
    ok = (lm <= 0.8 + 1e-6).nonzero().flatten()
    order = ok[torch.argsort(Fb[ok])][:64]
    rec = [dict(F=Fb[i].item(), lmax=lm[i].item(), v=[v[i].real.tolist(), v[i].imag.tolist()],
                s=s[i].tolist(), w=w[i].tolist()) for i in order]
json.dump(dict(tau=tau, n=n, batch=Bt, outer=outer, seed=seed, device=dev,
               gpu=torch.cuda.get_device_name(0) if dev == "cuda" else None, torch=torch.__version__,
               secs=time.time() - t0, finalists=rec), open(out, "w"))
print("done", dev, "best F", rec[0]["F"] if rec else None, "secs", time.time() - t0)
