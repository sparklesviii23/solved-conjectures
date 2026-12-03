# Whole-frame qutrit search at visibility 3/4

**Floating-point result.** A mixture of weighted volume-polar measurements, conditional pairs and anchored triples passed on all 631 cloud-screened frames and all 1,812 additional geometry evaluations that directly minimized its conic margin. The smallest achieved margin was **0.01147349**, on a five-ray frame. A closed-form rule that prioritized the largest polar leakage deficits failed on **200 of 631** frames. No new universal lower bound follows from this search. [GPU scores and finalists](gpu.json) · [Conic refits](refit.json) · [CMA-ES winners and scores](adversary.json)

For each frame with weights $c_i$, projectors $P_i$ and complements $Q_i=I-P_i$, we held visibility at $3/4$. The reported margin is the minimum over labels of the smaller eigenvalue, on the two-dimensional complement, of

$$
\bigl(\operatorname{tr}(F_i) Q_i/12-Q_iF_iQ_i\bigr)/c_i.
$$

A positive margin means that one physical mixture $F$ passes the test simultaneously for every supported cost tuple on that frame. It is measured in normalized operator surplus units. The unrestricted certified visibility floor remains $35401/50000=0.70802$. [Fixed-frame criterion](../qutrit-075-direct/Fixed-frame.md) · [Unrestricted bound](../qutrit-unrestricted-lift/Result.md)

## Results by number of rays

| Rays | GPU frames | Explicit rule below zero | GPU search below zero | Lowest CPU refit of GPU frames | Lowest after CMA-ES |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 96 | 0 | 0 | 0.02912318 | 0.02451273 |
| 5 | 96 | 6 | 4 | 0.02880098 | **0.01147349** |
| 6 | 99 | 26 | 12 | 0.02547058 | 0.01289286 |
| 7 | 104 | 50 | 42 | 0.02439658 | 0.01506292 |
| 8 | 104 | 57 | 57 | 0.02827139 | 0.01404747 |
| 9 | 132 | 61 | 53 | 0.01391734 | 0.01275152 |

**Failure of the explicit rule.** On the nine-ray frame `round2-17-from-fixture-polar_failure`, weighted volume-polar alone gave −0.03779336. The frame-adaptive rule improved this to **−0.02907473**. The unrestricted mixture weights and plane splits within the three-branch library reached **+0.04160569** on those same rays. The returned mixture placed more than 99.99999% of its mass on anchored triples. A separate CPU evaluation of the explicit rule agreed with CUDA to within $3\times10^{-17}$. This failure concerns the weight rule specified below. [Frame and GPU scores](gpu.json) · [CPU refit](refit.json)

**Closest full-library case.** The five-ray CMA-ES winner used approximately 0.45% weighted volume-polar, 0.37% conditional pairs and 99.17% anchored triples. Rebuilding the six winning frames from their saved coordinates reproduced each reported margin within $10^{-6}$. [Winning geometries and branch weights](adversary.json)

## What ran

1. **Cloud GPU.** The Quadrillion NVIDIA RTX PRO 6000 Blackwell Server Edition ran PyTorch 2.11.0+cu128 with complex128 matrices. For each of six frame sizes it tested 48 random frames and two rounds of 24 perturbations around the four lowest achieved margins. The seeds also included 49 distinct geometries from the 69 stored arsenal support tuples, five archived fixed-frame fixtures and Hesse. The search took 11.12 seconds after setup. The allocation was released. The downloaded JSON and log matched their cloud SHA-256 digests. [GPU transcript](gpu.log) · [GPU runner](search.py) · [Pinned code actually launched](https://github.com/sparklesviii23/solved-conjectures/tree/05a8b3aa2bf79025f91b3a6dd1bae5398ba2d03d/research/hesse-n22/workspace/try/qutrit-frame-adaptive-rtx)
2. **CPU refits.** For every GPU frame, Clarabel maximized the common margin over nonnegative strategy weights. The variables included one volume mass, one mass per pivot/default pair, a trace-one plane split scaled by total pivot mass for each ordered pair, and an independent mass and split for every anchored triple. A four-dimensional Lorentz cone represents each two-dimensional Hermitian split. We clipped roundoff in the masses, projected each split into its physical ball, renormalized the mixture, rebuilt all effects and reevaluated every eigenvalue. The largest normalization residual was $2.7\times10^{-15}$. Two solves returned `AlmostSolved`. All 631 rebuilt margins agreed with the respective numerical primal objectives within $2.9\times10^{-7}$. [Conic program and reconstruction](refit.py) · [CPU transcript](refit.log)
3. **Geometry search against the conic objective.** Starting at the lowest conic refit for each size, bounded line searches made 60 evaluations in total. CMA-ES then made 1,752 evaluations over 24 generations per size in a full local complex Grassmannian chart of real dimension $6(n-3)$. Every candidate was retracted to a Parseval frame and evaluated with the full conic program. These are finite searches. [CMA-ES runner](adversary.py) · [CMA-ES transcript](adversary.log)

## The explicit frame-adaptive proposal

Let $V_i$ be the weighted volume-polar effect and $K_i=Q_iV_iQ_i/c_i$. For each ray we projected the traceless part of $K_i$ onto the real span of the projected, traceless neighbor projectors. In orthonormal Bloch coordinates the neighbor rows form $S$, and $g_t=\operatorname{tr}(W_tK_i)$. The pseudoinverse $S^+g$ implements the Hilbert–Schmidt row reconstruction and retains the spanned component when rank drops. Let $B_i$ be the resulting traceless block, $r_i=\|B_i\|_{\rm op}$ and $d_i=[\operatorname{tr}(K_i)/2+r_i-1/12]_+$. [Row inversion](../qutrit-075-direct/coupling/Coupling.md) · [Implementation](search.py)

Each triple kept its determinant sampling probability. Its three possible anchors received shares proportional to $d_a+0.001$. Conditional on anchor $a$, the two other labels $j,k$ split its plane using the top eigendirection of the compression of $Z_j-Z_k$, with $Z_i=-Q_i-[d_i/(d_i+0.001)]B_i/\max(r_i,10^{-14})$. Ties admit the equal split. We kept the largest achieved margin among blends with anchored mass $0,1/8,1/4,1/2,3/4,1$. This defines one explicit cost-free proposal for each frame. It left all 200 volume-polar failures below zero. An additional 96 conditional-gradient steps over all three branches reduced that count to 168. The CPU refit found positive margins for every one of them. [Algorithm](search.py) · [Per-frame comparison](gpu.json)

**Numerical cross-check against an existing exact certificate.** With anchors disabled on the archived `belt` fixture, the rebuilt surplus $3\gamma=0.00571269$ falls inside its previously certified interval $[0.005706378,0.00571280]$. With anchors included this frame achieved $\gamma=0.03180212$. The new measurements and search results in this record use floating-point arithmetic. [Existing exact interval](../qutrit-075-direct/Result.md) · [Baseline and refits](refit.json)

## Replay

Run in the experiment directory. The first command requires CUDA-enabled PyTorch, NumPy and an RTX PRO 6000. The archive includes the frozen inputs. The GPU runner checkpoints after each frame size. Running the following commands overwrites the corresponding output JSON files, so use a scratch copy to retain the archived run.

```sh
python -u search.py
# CPU, after copying gpu.json back from the cloud
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
uv run --with numpy==2.5.5 --with scipy==1.18.1 --with torch==2.15.0 --with clarabel==0.11.1 python refit.py
uv run --with numpy==2.5.5 --with scipy==1.18.1 --with torch==2.15.0 --with clarabel==0.11.1 --with cma==4.6.0 python adversary.py
```

CUDA and BLAS versions can affect nearly tied ranks, mixture weights and search trajectories. `refit.py` uses the recorded parent names to reconstruct the cloud search and compares every stored finalist to its reconstructed coordinates. [Seed assembly](prepare.py) · [Frozen seeds](seeds.json)
