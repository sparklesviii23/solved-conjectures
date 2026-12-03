# Conditional plane-Parseval LP on qutrit frames

**float — result.** All four masters exceeded the target after 25 rounds on Quadrillion's NVIDIA RTX PRO 6000 Blackwell Server Edition. The best was permutation-summed G1 at **0.096065959**, exceeding 1/12 by **0.012732626**. Permutation-summed Core-4 reached **0.100843342**. The Flag ⊕ Qubit gate passed with the archived theorem disabled. The GPU allocation was released. [CUDA log](cuda25.log) · [Round history](rtx25/results.json)

**exact — scope.** The 12 plane columns and three off-diagonal columns follow from Parseval. Four rational certificates also establish an obstruction on the saved LP coefficients interpreted as exact binary64 rationals. Certification of the underlying continuous physical problem would additionally require certified physical row values and G1 domain membership. [Identity verifier](verify_identities.py) · [Row verifier](verify_rows.py)

## float — old and new masters

| Master | Old named pool | Old RTX, round 20 | New named pool | New pool + old active rows, before separation | New RTX, round 25 | Round 25 maximum sampled residual¹ |
|---|---:|---:|---:|---:|---:|---:|
| Core-4 ordered | 0.121985918 | 0.151452447 | 0.102128823 | 0.107315558 | 0.125485414 | +0.001917427 |
| Core-4 permutation-summed | 0.109176765 | 0.139192199 | 0.092502423 | 0.093684341 | 0.100843342 | +0.000485643 |
| G1 ordered | 0.124395020 | 0.155986897 | 0.099257569 | 0.102433163 | 0.120984834 | +0.000140189 |
| G1 permutation-summed | 0.102036872 | 0.138584358 | 0.083934850 | 0.084714212 | 0.096065959 | −0.000939303 |

¹ **float.** Each residual was measured against the multipliers entering round 25. The objective in the preceding column comes from the refit after adding that round's cuts. A negative residual means every sampled row in that round had slack. The saved round history includes both quantities for every round. [Prior experiment](../qutrit-directional-pivot-lp/Result.md) · [New run](rtx25/results.json)

**float — initial drop.** With only the archived active rows, every upgraded master attained τ = 0. Including the 48 + 4 benchmark pool brought summed Core-4 to 0.093684341 and summed G1 to 0.084714212, drops of 0.045507858 and 0.053870146 from their respective old round-20 obstructions. The seed used 18, 17, 22 and 20 saved rows in table order. For seed replay, the old coefficients and loss came from the archived rows and the new coefficients were evaluated on the corresponding saved frames. This preserves the archived choice of polar factor at degenerate triples. [Seed data](seed20) · [Replay implementation](run.py)

**float — Flag ⊕ Qubit gate.** With the archived theorem column fixed to zero, the joint Core-4 fit over tetrahedron and trine examples and their two cost choices gave 0.077525541 ordered and 0.077525517 summed. With the theorem enabled the values were 0.077525545 and 0.077525516. The gate restricted signed multipliers to [−1,1] to handle near-zero columns. Each fit supplies a numerical feasible upper bound below 1/12. The separation masters use unrestricted signed multipliers. [Gate values](rtx25/gate.json)

**float — G1 membership.** The mathematical cut was the all-axis cost minimum
\(J_Y(F)/S=\min_{\|u\|=1}\sum_i c_i|\langle u,r_i\rangle|^2\langle u,Y_i u\rangle/S\ge43253/4759518\).
Core-4 used all 52 benchmark cases. The archived symmetric-tensor and partial-transpose bounds admitted 13 of the original 48 for G1. The other 35 and the four flag/cost cases had a numerical excluding axis. New GPU draws used a sufficient symmetric-subspace minimum-eigenvalue bound with a margin of 1e−7. This can skip eligible frames. The G1 membership decisions and cut coefficients have floating-point precision. [Membership data](membership.json) · [Cut and row construction](features.py)

**float — separation.** PyTorch 2.11.0+cu128 evaluated float64/complex128 frame and cost tensors. Each round drew 32 Gaussian QR frames at each of n = 4, 5, 6, 7, 8, 9, 10, 12. At each size, the worst start for each of the four masters received three two-sided simultaneous-perturbation steps in frame and cost parameters. The 25 rounds covered 6,400 fresh draws and 800 polished endpoints, counting endpoints that stayed at their start. Each Core-4 master scored all 7,200 proposals/endpoints and each G1 master scored 2,633 admitted ones. HiGHS dual simplex refit the finite masters after each round. All four objectives were already above target at initialization. The below-target validation and multiplier-rationalization branch therefore did not trigger. [Search implementation](run.py) · [CUDA results](rtx25/results.json)

## exact — why the 15 columns sum to zero

**exact.** Put \(P_k=r_kr_k^*,\ Q=I-P_k,\ m=3-c_k\). Choose phases relative to the pivot so that \(r_j'=\sqrt{1-t_j}\,r_k+\phi_j\), with \(\phi_j\in Q\), \(D_j=\phi_j\phi_j^*=QP_jQ\), and \(t_j=\|\phi_j\|^2\). Draw i and j independently from the nonpivot indices with probabilities \(c_j/m\), allowing i = j. Projecting \(\sum_{j\ne k}c_jP_j=I-c_kP_k\) onto the plane on both sides gives \(\sum c_jD_j=Q\). Its plane-to-pivot block gives \(\sum c_j\sqrt{1-t_j}\,\phi_j=0\). For any supported Hermitian \(H_i\), taking a trace against the first identity or contracting the second with \(H_i\phi_i\) proves the respective zero means.

**exact — conditioning.** The unsymmetrized column has zero j-mean at fixed (k,i). The symmetrized column has zero mean at fixed k over the independent pair (i,j), by exchangeability. Its j-mean at fixed (k,i) can be nonzero. The rational fixture checks both the joint cancellation and an instance of this distinction. Permutation summation groups the ordered terms with their original probability weights, preserving their total expectation. [Standalone checks](verify_identities.py)

| exact family | Operators entering the contraction |
|---|---|
| Plane cost | \(B_i,\ B_i^2/p_i,\ \sqrt{p_i}B_i^{1/2},\ t_iB_i,\ (1-t_i)B_i\) |
| Projected ray | \(p_iD_i,\ q_iD_i\) |
| Mixed cost and ray | \((B_iD_i+D_iB_i)/2,\ B_i^{1/2}D_iB_i^{1/2}\) |
| Pivot cost | \(p_iY_k,\ q_iY_k,\ t_iY_k\) |
| Off-diagonal vector | \(B_i,\ B_i^2/p_i,\ \sqrt{p_i}B_i^{1/2}\) |

**exact.** Here \(B_i=QY_iQ,\ p_i=\operatorname{tr} B_i,\ q_i=\operatorname{tr}(Y_iP_k)\). Positivity gives \(B_i=0\) if \(p_i=0\), and the quotient block is then defined as zero. For \(p_i>0\), Cayley–Hamilton gives \(B_i^{1/2}=(B_i+\sqrt{\det_QB_i}\,Q)/\sqrt{p_i+2\sqrt{\det_QB_i}}\). The verifier checks the radical expansion through its component matrices. It checks the projection identities coefficientwise in the pivot weight, then exercises the operator families on all pivots of an unequal-weight rational frame. The standalone run rejected all six injected mutations, including correlating the two draws. [Verifier](verify_identities.py) · [Standalone output](rtx25/identities-verified-locally.txt)

**float — implementation.** All 15 new columns are evaluated in the 146-column masters, counting τ. One multiplier is fixed at zero because the column for (1−t)B is exactly the difference of the columns for B and tB. This chooses a basis before row rounding. Costs use the inherited normalization S = 1, including the two quadratic-in-cost pivot blocks. The named-pool weighted zero-sum checks used a 2e−7 tolerance. [Features](features.py) · [Master bounds](run.py)

## exact — inclusion-minimal obstructions on the exported rows

| Master | Full positive support | Exact floor of 10⁹τ on full support | Inclusion-minimal rows for τ > 1/12 | Minimal-support τ, float rendering |
|---|---:|---:|---:|---:|
| Core-4 ordered | 30 | 125485413 | 29 | 0.125485342 |
| Core-4 summed | 31 | 100843342 | 28 | 0.100722918 |
| G1 ordered | 36 | 120984834 | 27 | 0.119128376 |
| G1 summed | 31 | 96065958 | 28 | 0.095889330 |

**exact.** For each row set, the checker reconstructs a rational primal and positive dual, verifies every coefficient constraint, and checks equality of the objectives. For each row in the threshold support, deleting that row admits a separately supplied rational primal strictly below 1/12. This proves inclusion-minimality within the exported set. The verifier rejects changed losses, duplicated rows, a reversed dual weight and an invalid deletion primal for each master. The exact input consists of the stored binary64 coefficients and the stated master bounds. [Row certificates](rtx25/exact_rows.json) · [Verification output](rtx25/verified.txt)

## Next physical identity and decision

**exact — tensor identity.** Conditional independence gives \(m^2\mathbb E[D_i\otimes D_j\mid k]=Q\otimes Q\). Contract with \(Y_k\otimes Y_k\), first with a tensor swap and then without one. Writing \(s_k=\operatorname{tr}Y_k\), the resulting zero-mean tests are
\[
 X=\frac{m^2|\phi_i^*Y_k\phi_j|^2-\operatorname{tr}(Y_k^2)}{s_k},
 \qquad Z=\frac{m^2(\phi_i^*Y_k\phi_i)(\phi_j^*Y_k\phi_j)-s_k^2}{s_k}.
\]
At zero pivot cost set both tests to zero. The rational fixture evaluates the two pair sums directly. [Identity checker](verify_identities.py)

| float diagnostic | Dual mean X | Dual mean Z | τ with X and Z on active rows | Frames / all triples¹ | τ with X and Z on all triples |
|---|---:|---:|---:|---:|---:|
| Core-4 ordered | +0.0090885 | +0.0104476 | 0 | 29 / 27,508 | 0.125296905 |
| Core-4 summed | +0.0032864 | +0.0200940 | 0 | 31 / 7,276 | 0.097661167 |
| G1 ordered | −0.0290451 | −0.0241876 | 0 | 35 / 34,250 | 0.119390489 |
| G1 summed | +0.0013113 | +0.0228435 | 0 | 28 / 7,323 | 0.093381939 |

¹ **float.** For each master the last two columns use all of its ordered or permutation-summed rows from every frame represented in its full positive support. The code rebuilds these rows from the physical frame and cost arrays on CPU. The dual means use the saved CUDA weights; each original physical frame separately passes the per-pivot weighted moment check. Either X or Z alone gives τ = 0 on each isolated support. In summed G1, for example, the largest contribution to the dual objective comes from the twelve-ray case pool10, triple (3,4,10), with weight 0.247510. Other triples from the same collection of frames supply a replacement obstruction after both tests are added. [Numerical diagnosis and single-column refits](rtx25/diagnosis.json) · [Diagnostic code](diagnose.py)

**Verdict from the float comparison.** Prioritize finite-dimensional certification at \(k=7,\ \kappa\le2.0\). The two tensor contractions expose an actual missing constraint, yet even the best complete-frame refit remains 0.010048606 above target. A GPU round adding just these two columns already faces a finite sampled obstruction. The broader tensor hierarchy and the scoped finite-dimensional certification remain open.

## Reproduction

From the experiment directory, use Python with NumPy, SciPy and PyTorch for the numerical commands. The saved CPU smoke run used NumPy 2.5.5, SciPy 1.18.1 and PyTorch 2.15.0. CUDA used PyTorch 2.11.0+cu128. CPU and CUDA generate different seeded draws. The exact commands use only the Python standard library.

**float — CPU gate, initial pool and one separation round.**

```sh
D="$PWD"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 run.py --device cpu --gate-only --output cpu-gate-replay
python3 run.py --device cpu --batch 32 --rounds 1 --output cpu-replay
```

**float — Quadrillion CUDA replay.** Place the experiment's Python files, cases.npz, membership.json and seed20/ in the working directory on an attached RTX PRO 6000. The output name below preserves the delivered run.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -c 'import torch; print(torch.__version__, torch.cuda.get_device_name(0)); assert "RTX PRO 6000" in torch.cuda.get_device_name(0)'
python3 run.py --device cuda --rounds 25 --batch 32 --output rtx25-replay >cuda25-replay.log 2>&1
```

**float — candidate selection and physical diagnosis.** These commands replay against the delivered RTX rows. Substitute rtx25-replay to analyze a fresh run.

```sh
python3 export_rows.py rtx25
python3 diagnose.py rtx25 >rtx25/diagnosis.json
```

**exact — standalone mutation checks.** Start in the experiment directory.

```sh
D="$PWD"
cd /tmp
python3 -IS "$D/verify_identities.py"
python3 -IS "$D/verify_rows.py" "$D/rtx25/exact_rows.json"
python3 -IS "$D/verify_rows.py" "$D/cpu-check/exact_rows.json"
```

The cloud result archive was retrieved and checked against SHA-256 `025d8e13e087dcae51dd589f859e6f436a598b760f2609af70f12e823b3ba9f2` before local extraction. The witness export, expanded exact checks and held-out diagnostic were run locally against those outputs. The cloud workspace retains the notebook and run archive. [Quadrillion workspace](https://app.quadrillion.ai/w/workspace-3968572a-41c5-497f-ac38-84c6a7facb3c)
