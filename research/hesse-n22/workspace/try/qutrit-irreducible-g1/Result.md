# Phase 1B — the two pinching cuts

**float** — G1 cleared the cost-dependent cut in this search, with a smallest visibility of **0.7544806**. It fell to **0.7491420** on the weaker frame-only cut. Tighter cost optimization took CAY to **0.7224238** on the cost cut. Core-4 cleared both cuts in the search. These are attained witness values over sampled frames. Global optimization over frames remains open.

**exact** — Normalize the costs by S = Σ cᵢ tr Yᵢ = 1. The aligned cost threshold is τ = 43253/4759518. The aligned geometric threshold is δ = (3/10)τ = 43253/15865060. Contact and positivity give tr(YᵢF) ≤ sᵢ(1−tr(PᵢF)), hence J_Y(F) ≤ s_max J_frame(F), with J_frame(F) = Σ cᵢ tr(PᵢF)(1−tr(PᵢF)). Testing a greatest-trace contact and assigning the other two columns to the least-trace label costs at most s_min against budget (s_max+2s_min)/12. Since s_min ≤ S/3, the condition s_max/S ≥ 10/3 suffices. Below that ratio, any axis with J_frame(F) ≤ δ meets the pinching threshold. The closed complements tested below include their equality boundaries. [Original pinching argument](../qutrit-075-direct/blocks/Blocks.md) · [Standalone arithmetic and three mutations](verify_thresholds.py)

## Cost-dependent cut on every axis

All values in this table are **float**. Each link contains the complete c, complex rays, normalized Pauli-basis costs, and axis checks at that size. The key in the file is `cost G1`, `cost CAY`, or `cost Core-4`.

| Rays | G1 | CAY | Core-4 | Full tuples |
|---:|---:|---:|---:|---|
| 4 | 0.8683940 | 0.8656536 | 0.8541472 | [JSON](final4.json) |
| 5 | 0.8119861 | 0.8040469 | 0.7990154 | [JSON](final5.json) |
| 6 | 0.7761062 | 0.7745684 | 0.7845443 | [G1](final6.json) · [CAY and Core-4](binary6.json) |
| 7 | 0.8025195 | 0.8041018 | 0.8015999 | [JSON](final7.json) |
| 8 | 0.7788498 | 0.7733423 | 0.7929504 | [JSON](final8.json) |
| 9 | 0.7794668 | 0.7601587 | 0.7910596 | [JSON](final9.json) |
| 10 | 0.7544806 | 0.7224238 | 0.7817904 | [JSON](final10.json) |
| 12 | 0.7700331 | 0.7330993 | 0.7871049 | [JSON](final12.json) |

## Frame-only cut on every axis

All values in this table are **float**. The keys are `frame G1` and `frame Core-4`. Costs were optimized freely on qualifying frames.

| Rays | G1 | Core-4 | Full tuples |
|---:|---:|---:|---|
| 4 | 0.8172899 | 0.8237904 | [JSON](final4.json) |
| 5 | 0.7549329 | 0.7688355 | [JSON](final5.json) |
| 6 | 0.7547261 | 0.7684094 | [JSON](final6.json) |
| 7 | 0.7546882 | 0.7684192 | [JSON](final7.json) |
| 8 | 0.7551211 | 0.7694938 | [JSON](final8.json) |
| 9 | 0.7544111 | 0.7703939 | [JSON](final9.json) |
| 10 | 0.7491420 | 0.7697033 | [JSON](final10.json) |
| 12 | 0.7545066 | 0.7690078 | [JSON](final12.json) |

## Hardest tuples and eligibility

All entries are **float**. The lower endpoint comes from a positive-semidefinite relaxation of the all-axis quartic. The upper endpoint comes from an explicit numerical axis search. The two endpoints are rounded for display.

| Cut and rule | Rays | Visibility | Axis lower | Axis upper | s_max/S | Saved tuple |
|---|---:|---:|---:|---:|---:|---|
| cost G1 | 10 | 0.7544806 | 0.009089646 | 0.009089646 | 5.07562 | [JSON](final10.json) |
| cost CAY | 10 | 0.7224238 | 0.009089173 | 0.009089174 | 6.79722 | [JSON](final10.json) |
| cost Core-4 | 10 | 0.7817904 | 0.009089680 | 0.009089680 | 5.09024 | [JSON](final10.json) |
| frame G1 | 10 | 0.7491420 | 0.003358551 | 0.003358551 | 0.48371 | [JSON](final10.json) |
| frame Core-4 | 6 | 0.7684094 | 0.002757190 | 0.002757190 | 0.53189 | [JSON](final6.json) |

**float** — The tables enforce the stated axis predicates. Other certified branches can still cover those tuples. In particular, all three 10-ray cost-cut minima pass the 10/3 trace-ratio test. The 12-ray CAY witness at 0.7330993 passes the cost cut with s_max/S = 1.24480, and a direct binary test still covers it. The 10-ray frame-only G1 witness at 0.7491420 also passes a direct binary test. The computed binary surpluses and corresponding ordered label pairs are saved separately. [Binary checks](binary_check.json)

## Tuples surviving the binary test as well

**float** — To measure the actual residual problem, a second optimization required every ordered contact-axis binary test to exceed its budget. Each linear inequality was sⱼ − tr(YⱼPᵢ) − (sᵢ+2sⱼ)/12 ≥ 0.000001 at S=1. The conic solver and CAY SQP used these rows directly, and the final values below have positive recomputed binary surplus and numerical all-axis lower checks. Each size used the five dedicated axis-cut incumbents, additional ranked checkpoint frames, and local frame updates. These are finite-search results on the joint gates.

| Rays | Cost G1 | Cost CAY | Cost Core-4 | Frame G1 | Frame Core-4 | Full surviving tuples |
|---:|---:|---:|---:|---:|---:|---|
| 4 | 0.8715772 | 0.8735917 | 0.8638262 | 0.8243755 | 0.8251007 | [JSON](binary4.json) |
| 5 | 0.8174211 | 0.8241226 | 0.8089344 | 0.7579673 | 0.7689699 | [JSON](binary5.json) |
| 6 | 0.7788106 | 0.7745684 | 0.7845443 | 0.7578921 | 0.7685154 | [JSON](binary6.json) |
| 7 | 0.8087896 | 0.8078763 | 0.8028519 | 0.7577858 | 0.7684706 | [JSON](binary7.json) |
| 8 | 0.7970358 | 0.7923358 | 0.7975164 | 0.7582551 | 0.7697739 | [JSON](binary8.json) |
| 9 | 0.8009987 | 0.8015701 | 0.7944599 | 0.7573286 | 0.7705481 | [JSON](binary9.json) |
| 10 | 0.8018945 | 0.8029278 | 0.7982548 | 0.7575842 | 0.7700245 | [JSON](binary10.json) |
| 12 | 0.8001195 | 0.8002552 | 0.7959960 | 0.7577643 | 0.7690557 | [JSON](binary12.json) |

## Search and numerical checks

**float** — The CUDA scan used the original 353 Quadrillion checkpoint frames, all three stored costs per frame, and the geometric quartic. For each quartic it started at all contact rays plus 512 complex random axes. The GPU terminal identified an NVIDIA RTX PRO 6000 Blackwell Server Edition with 97,887 MiB. A separate GPU run optimized CAY using complex PSD factors, automatic differentiation, a minimum-axis penalty, and periodic fresh axis searches. Both GPU runs completed. The preemptible GPU was released. The fixed-frame conic solves, constrained SQP refinement, LPs, and final certificate-residual checks used the Mac CPU. [CUDA axis log](cuda/axes.log) · [CUDA CAY log](cuda/cay.log)

**float** — The local search ranked the full checkpoint, selected seeds for each rule, perturbed flagged tetrahedra (flagged trines at four rays), and updated frames around incumbents. It made 481 frame evaluations seeded from the original checkpoint and 212 from its independently saved rerun. A final refinement used five new perturbation directions and twenty incumbent updates per size, evaluating the geometric quartic directly. The search revisited all saved frames whose original rule values could improve a table entry during witness polishing. CAY’s stored costs are feasible starting points, so that comparison alone cannot discard an unoptimized frame. The random searches have finite budgets.

**float** — For fixed f, each exchange constraint is the Pauli-coefficient row of Σ cᵢ |⟨ψᵢ,f⟩|² ⟨f,Yᵢ f⟩. G1 and Core-4 maximize their Gurvits-weighted branch hypographs with PSD cost cones and S=1. Violating quartic minimizers supply new Clarabel rows. The preliminary searches added 6,391 separating rows. Two inner searches reached the 32-round cap and supplied no accepted tuple for that solve. For strict interior witnesses the inner master targeted τ+0.000002. Each final G1/Core-4 cost-cut frame also has a separate outer master at **τ itself**, with only valid axis rows. The largest numerical outer-minus-attained cost gap across the final conic entries was below 0.00000146. CAY used feasible line searches, constrained SQP, and the independent CUDA search. Its entries have no global fixed-frame cost upper certificate.

**float** — For the all-axis lower check, H = Σ cᵢ Pᵢ ⊗ Yᵢ, or use Yᵢ = I−Pᵢ for the geometric cut. With B the isometric symmetric-square embedding, the SDP fits Q ≥ 0 so that B*(H−Q^Γ)B has a large smallest eigenvalue, where Γ transposes the second factor. Product squares have nonnegative expectation on Q^Γ. The check clips negative eigenvalues of the returned Q and recomputes the smallest eigenvalue on the corrected matrix. All 40 final tuples exceed their cut by this numerical lower check. Some Clarabel SDP fits reported reduced accuracy; the reported lower estimates use the recomputed matrices. The witnesses and residuals use double precision.

## Reproduction from the checkout root

The first command is **exact**. All later search commands are **float**. The original checkpoint JSONs and both CUDA outputs are included. Phase 1B starts directly at that checkpoint.

~~~sh
root="$PWD"
(cd /tmp && python3 -IS "$root/try/qutrit-irreducible-g1/verify_thresholds.py")
p=try/qutrit-irreducible-g1
py=try/qutrit-lock-atlas/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1
"$py" "$p/alignment.py" --rerun-seeds --workers 6
"$py" "$p/polish_cut.py" --rerun-seeds
"$py" "$p/alignment.py" --workers 6
"$py" "$p/polish_cut.py"
"$py" "$p/close_boundary.py"
"$py" "$p/binary_check.py"
"$py" "$p/binary_survivors.py"
~~~

**float** — To reproduce the two CUDA runs from the Quadrillion terminal at the workspace root, with the original checkpoint under n22-dec02, use the commands below. The executed copies of both Python files are also included under cuda/ in this checkout.

~~~sh
export PYTHONPATH="$PWD/n22-dec02/deps" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python3 phase1b-gpu/checkpoint_cuda.py
python3 phase1b-gpu/cay_cuda.py
~~~

---

## Historical Phase 1 checkpoint (original report)

Both baseline replays exited successfully on the Mac and on the Quadrillion Hesse workspace. The reducible Core-4 replay passed 40 exact checks and rejected 5/5 mutations. The direct replay verified its conditional results and the 45,045-node reducing-line floor.

The Phase 1 job completed 353 frame evaluations across n = 4, 5, 6, 7, 8, 9, 10, 12. Quadrillion retained each frame, weight vector, six symmetric-tensor eigenvalues, axis estimate and Pauli-basis costs in n22-dec02/try/qutrit-irreducible-g1/n{n}.json. The following minima use the geometric cut 43253/1586506.

| Rule | Lowest observed visibility | n | Margin above 0.75 | Status |
|---|---:|---:|---:|---|
| F1 | 0.632151 | 10 | −0.117849 | float |
| G1 | 0.765594 | 9 | +0.015594 | float |
| CAY | 0.751947 | 9 | +0.001947 | float |
| Core-4 | 0.777339 | 6 | +0.027339 | float |

The first, second and fourth rules use fixed-frame Clarabel optimization. CAY uses a feasible-cost heuristic and can have lower visibility at other costs on these frames. All frame extrema are sampled. The geometric cut uses lower bounds on the minimum frame defect, with a separate multistart upper estimate. The two lower bounds use the largest eigenvalues of the symmetric tensor moment and the traceless-projector covariance. For the latter, the traceless part of a pure state has squared Hilbert–Schmidt norm 2/3. Cut zero includes every frame.

The archived direct pinching theorem controls a cost-dependent functional. Establishing a frame-only implication on the near-reducible side is an open step in the proposed split. G1 merits the analytic complement test. Phases 2 and 3 are pending at mobile handoff.

### Historical reproduction

From the checkout on the Mac, or the extracted n22-dec02 directory on Quadrillion, run the following. On Quadrillion the isolated solver dependencies were installed with python3 -m pip install --target deps --no-deps clarabel cffi pycparser. NumPy 2.5.5, SciPy 1.18.1 and Clarabel 0.11.1 were used.

~~~sh
root="$PWD"
(cd /tmp && python3 -IS "$root/try/qutrit-reducible-core4-proof/verify_reducible_core4.py" && python3 -IS "$root/try/qutrit-075-direct/verify_075_direct.pyz")
PYTHONPATH="$root/deps" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 try/qutrit-irreducible-g1/sweep.py --workers 6
~~~

On the Mac substitute try/qutrit-lock-atlas/.venv/bin/python for python3 in the sweep command. Remote files are in the [Quadrillion workspace](https://app.quadrillion.ai/w/workspace-3968572a-41c5-497f-ac38-84c6a7facb3c).
