# Master Research Log — Qutrit Hesse & Ququart Flagged-Hesse Conjectures (Open Quantum Problems N22)

**Last updated:** 2026-12-13
**Purpose:** Complete, ground-truth record of everything proved, discovered, tested, and falsified in this workspace so any new agent (Claude, Astra, Gemini, etc.) can resume immediately at the true research frontier without repeating dead ends.

**Hard Ground Rules for Any Agent Reading This Log:**
1. **Pure mathematical discovery** — do NOT package or draft papers for publication unless explicitly requested.
2. **Never modify archived folders** in `try/`. Always create a brand-new folder under `try/` for new work.
3. **Strict status separation:** Always label every claim **exact** (exact rational/algebraic or outward-rounded interval arithmetic verified via standalone zero-dependency `python3 -IS` from an empty directory) vs **float** (floating-point SDP, SOCP, LP, or CMA-ES output). Never present float evidence as a proof.
4. **Do NOT repeat any dead end in Section 5** unless you have a genuinely new mathematical mechanism that directly bypasses the recorded obstruction.

---

## 2026-12-13 — N22 stopping point and verification record

- **Unrestricted qutrit problem remains open.** The [certified lower bound](try/qutrit-residual-compression/Result.md) is 763/1000. The Hesse upper value is \((1+4\cos(\pi/9))/6\). The [uniform volume theorem](try/qutrit-uniform-volume-certificate/Result.md) covers arbitrary prices with isotropic complementary costs. The [reducible case](try/qutrit-flagged-jung/Result.md) and [SIC stability theorem](try/qutrit-sic-tangent-spectrum/Result.md) cover other cases.
- **Exact replay.** The [pure-anchor Python replay](try/qutrit-pure-anchor-python-replay/Result.md) passed 57,996,000 controls over 44,750 boxes. Visibility .79313 requires an available rank-one cost. The separate older subdivision run was stopped and supplies no additional certificate.
- **Analytic obstructions.** The [most-biased anchor](try/qutrit-min-bias-anchor/Result.md) fails on the entire interval [.09,.35]. [Column maxima](try/qutrit-d2-biased-master/Result.md) fail through .35. The [five-ray argument](try/qutrit-d2-local-majorant/Result.md) bounds geometry-only rules for the unnormalized sum by .780331 for all positive powers.
- **Floating results.** [Higher-floor tests](try/qutrit-d2-column-boundary/Result.md) found positive M scores at .38 for power 2 and .40 for power 1.5. [Larger fresh samples](try/qutrit-floored-iid-grams/Extended.md) missed 47/1779, 11/1773 and 2/1762 at six labels and 40/1582 at nine labels. Three extended fits are unfinished. The normalized and unnormalized sums survived 94 joint searches. A [quadratic multiplier](try/qutrit-d2-trace-multiplier/Result.md) survived 33 more, but both local fits fell short. There is no global proof of these sums.

[Research archive](https://github.com/sparklesviii23/solved-conjectures/commit/233fefb5891a9ea817e161f57c94fbf78247450c) · [Issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43).

## 2026-12-13 — A five-ray ceiling for geometry-only basis rules

- **Analytic negative.** Unnormalized determinant inequality E with a universal geometry-only rule forces visibility at most (1 + 3/√2)/4 even with isotropic costs. The optimized E and normalized N candidates remain open. **Floating.** No successful linear fit in five pilots. [Note, logs and replay](try/qutrit-d2-local-majorant/Result.md). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/f0252c818ecb77667e7685bcbefad00d44e563bc) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7668499291).

## 2026-12-13 — Floored three-draw sweep at .79313

- **Floating only.** First clean six-label sample at floor .30 with 0/511 violations, after 2/518 at .25. No margin for any of the sixteen nine-label floor pairs. No overlap with the prescribed anchor tests. [Note, logs and replay](try/qutrit-floored-iid-grams/Result.md). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/92fce10009181711b22558902c084f9c0a862528) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7668457955).

## 2026-12-13 — Most-biased anchor obstruction on a full interval

- **Analytic negative.** Every d in [.09,.35] admits a five-ray obstruction to the restricted ternaries. A flag split yields six distinct rays. Matrix bounds interpolate in d. **Floating.** Seven two-draw fits collapsed. The .05 case stays undecided. [Note, logs and replay](try/qutrit-min-bias-anchor/Result.md). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/d973fcfde76a913b7076f943e93e8e30385f5109) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7668420996).

## 2026-12-13 — Pure-anchor ceiling diagnostic

- **Exact from the archived proof.** Each active eigenvalue share of a strict separator must exceed (0.79313 − v_H)/(1 + 2·0.79313). **Floating.** Positive local refinements at .79318. Feasible negative fixed score at .79350. No certified increase. [Note, logs and replay](try/qutrit-pure-anchor-ceiling/Result.md). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/e23512baf2e9fe26c37ae39dd616de5e0f7f047f) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7668360038).

## 2026-12-13 — A seven-ray obstruction to column maxima and two surviving determinant sums

- **Analytic negative.** A double trine plus its shared axis refutes the column maximum for every determinant power in [1.5, 2.5] through floor .35. **Floating only.** No detected counterexample to the two compensated sums across 94 joint searches. Polar bias can scale as √ν or persist on phased SICs. [Proof, logs and replay](try/qutrit-d2-biased-master/Result.md). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/fc7b11b3b9ca3544d325e2feccee209518dd043f) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7668218437).

## 2026-12-13 — Price-corrected dual autopsy and real frame fits

- **Floating with an analytic identity.** 203 active rows. Marking by the squared local price gives ν=.069800, H=.189812. The D conditional mean on δ≤.20 is .256451 instead of 2/9. Genuine 6–9 ray fits to eight coarse moments all have negative all-assignment scores at v_H. [Support](try/qutrit-iid-dual-autopsy/support.csv) · [analysis](try/qutrit-iid-dual-autopsy/Result.md) · [game check](try/qutrit-iid-dual-autopsy/frames.log). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/31e26712e70d0e8f7b1120b8571d75a4aa87b3fb) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7667916036).

## 2026-12-13 — Independent triples and quadratic price Grams at six contacts

- **Floating negative.** At .79313 the dense and global-mean price fits respectively missed 43 and 119 of 1,138 fresh local triple tests. Both minima were coplanar. A refit fell to 1.27e−8 and was stopped during the next LP. The local rows need not extend to real six-contact frames. [Details](try/qutrit-iid-global-mean/Result.md) · [replay](try/qutrit-iid-global-mean/checks.log). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/5cff1ccdfda270d5bf3855cd3f095d51f63b925f) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7667734509).

## 2026-12-13 — Uniform transverse gap and a 40,000-fold SIC stability improvement

- **Exact computer-assisted.** For ≤9 rays, ν≤1.6e−9 implies a single phased SIC within 67/5000 and thus nonpositive loss at exact v_H for arbitrary complementary costs. The derivative outside covariance and common rotations has a uniform spectral gap. Centering the normal part requires a determinant correction. [Proof and replay](try/qutrit-sic-tangent-spectrum/Result.md) · [coverage](try/qutrit-sic-tangent-spectrum/rough.log) · [audit](try/qutrit-sic-tangent-spectrum/audit.log). The unrestricted theorem remains open. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/f97b96ea0c0fd978a3352f27bdb810dc2d916945) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7667682016).

## 2026-12-13 — One rank-one cost excludes separation for any number of qutrit outcomes

- **Exact theorem at 0.79313.** If one rank-one cost is available, a winning basis exists with at most two other labels and strictly negative shifted loss. Every active effect of a separating optimizer at the Hesse visibility must therefore have rank one. This is a restriction on optimizers, not general simulability for higher-rank input effects. [Proof](try/qutrit-pure-anchor-polynomials/Result.md) · [complete exact log](try/qutrit-pure-anchor-polynomials/exact-all.log) · [audit](try/qutrit-pure-anchor-polynomials/audit.log).
- **Exact negative and repair.** [Original 435-term score falsified](try/qutrit-pure-anchor-polynomials/obstruction.log). A localized pair of Gram terms resolved the failure. Full clean fast replay and audit passed all 6,685,623 multipliers and 57,996,000 residual controls. The fast check uses a C++20 integer backend. A separate standard-library implementation is available. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/49ea46511724b4eced9a6d866e8840045db65838) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7667414419).

## 2026-12-13 — Limits of selecting a single qutrit label by its weight and cost spectrum

- **Exact negative result.** On six extreme effects no real power of weight times both ordered plane eigenvalues gives a universal anchor rule, even with all binary assignments retained. A strict maximum relative gap of 0.83 can fail too. An eight-effect example has a unique simultaneous maximum of weight, both eigenvalues and relative gap. Each admits an unrestricted winning basis. [Proof and numerical discovery](try/qutrit-spectral-anchor-tests/Result.md) · [replay](try/qutrit-spectral-anchor-tests/exact.log). [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/756d1c20221c269dc6e46a779ccc7a2b6edfd6da) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7667127018).

## 2026-12-13 — Two planes with arbitrary balanced phases at 0.797

- **Exact primal simulation.** Arbitrary balanced phase probabilities on two coordinate planes at one latitude per group, with axis remainders, reach 797/1000. The [pair lemma](try/qutrit-circular-jung/Result.md) passed 774 boxes and the [path theorem](try/qutrit-balanced-phase-paths/Result.md) passed two exact replays on 1,564 vertices.
- **Negative.** Zero tilt stopped numerically around 0.790. The distinct-pair rule at tilt 11/40 fails exactly at factor 979/1000. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/b46d3c97b1c34201c531d088568d9db3aef5b140) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7666724194).

## 2026-12-13 — Sharp Two-Trine visibility and failure of the best-purity choice

- **Exact.** Visibility of the actual Two-Trine measurement lies in (0.8286190090704513, 0.8286190090704514). For paired trines with squared common amplitude x in [1/5,1/2], contact sufficiency at v_H holds exactly between the roots 0.203122598649546… and 0.495149339608063…. [Proof and replay](try/qutrit-six-label-purity-failure/Result.md).
- **Exact negative.** The unique best six-set by weighted or uniform purity fails on a continuum of resolving arrays and on X01-00874 and X01-01981 in the finite atlas. Other six-sets pass on both archived cases. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/47450646769db79e8fb48531e78160e5c9dc714b) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7666581982).

## 2026-12-13 — All 10,515 finite atlas entries at the Hesse visibility

- **Exact.** For the additional 9,760 archived direction arrays, 9,756 have strict witnesses and four geodesic starts use Hesse stability. The full finite collection has a uniform independent per-ray radius of 949212/10^10, with 7,710 entries at 1/100 or larger. [Proof and replay](try/qutrit-six-label-atlas/Result.md).
- **Floating point.** 9,754 new cases used the first six-set by weighted purity, two needed a second. No unrestricted bound follows from counts. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/8a014718de21bebae05d06b5abe502b51bc1fa19) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7666483329).

## 2026-12-13 — Six-label certificates on all 755 corpus neighborhoods

- **Exact.** A uniform independent projector radius 949212/10^10 works throughout the finite corpus for all complementary costs at v_H. At least 689 neighborhoods admit radius 1/100 and 522 admit 1/20. The 753 fixed witnesses passed 4,461 additional ambient matrix checks. Two Hesse entries use the local theorem. [Proof and replay](try/qutrit-six-label-corpus/Result.md).
- **Floating point.** An initial residual cutoff missed R10-033, which passed exact verification after discovery. A finite covering does not settle the unrestricted theorem. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/81d4a972e3fb1919a85cd7c4575d13bcd1bdf4dc) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7666453116).

## 2026-12-13 — Seventeen ternary assignments across the phased SIC family

- **Exact fixed-direction game.** For p = tan(t/2)/√3, one fixed six-set suffices at v_H + p/8 − p²/5 along 0 ≤ t ≤ π/9. Per-ray operator perturbations up to 1/25000 allow a common six-set at v_H. [Proof and replay](try/qutrit-six-label-phased-sic/Result.md).
- **Floating point.** The first steeper slope missed an exact node check. The revised 14-interval field passed 714 effect and 672 Bernstein matrix tests. [Commit](https://github.com/sparklesviii23/solved-conjectures/commit/55e382e5e402be351e996b6d3683eded83df7a49) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7666375563).

## 1. Executive Scoreboard — Open Quantum Problems N22

Reference: [Open Quantum Problems N22](https://openquantumproblems.com/p/N22) (also Cobucci et al., PRL 136, 060201 (2026); Oszmaniec et al., PRL 2017; Hirsch et al., Quantum 2017).

| Target | Exact Statement | Status | Best Certified Result |
|---|---|---|---|
| **N22 Main ($d = 3$)** | Global unrestricted $v_3 = t_3 = \frac{1 + 4\cos(\pi/9)}{6} \approx 0.7931284139$ | **OPEN** | No counterexample found across >10,500 frames & global CMA-ES |
| **N22 Main ($d = 4$)** | Global unrestricted $v_4 = t_4 \approx 0.7823300228$ (Flagged Hesse) | **OPEN** | No counterexample found across 293 global/structured starts |
| **N22 Sub-target 1** | WH-covariant global extremality in $d = 3$ and flagged $d = 4$ | **PROVED (exact)** | Certified in `python3 -IS` |
| **N22 Sub-target 2** | Explicit analytical lower bound on $v_3$ (*"such as $v_3 \ge 0.75$"*) | **PARTIAL (exact)** | **$v_3 \ge 177/250 = 0.708$** (`35401/50000`), $v_4 \ge 3/5 = 0.600$; **`0.75` still OPEN** |
| **N22 Sub-target 3** | All 9-outcome rank-1 qutrit POVMs at $t_3$ | **OPEN** | Proved in `1/12000` tube around phased SICs, not globally |

---

## 2. Exact Mathematical Landmarks & Verified Constants

| Object / Constant | Exact Form / Value | Status | Source Folder |
|---|---|---|---|
| **Qutrit Hesse ($t_3$)** | $\frac{1 + 4\cos(\pi/9)}{6} = 0.79312841385727\ldots$ | Exact | Baseline / `try/qutrit-gurvits-core/` |
| **Ququart Flagged Hesse ($t_4$)** | $(0.78233002283305, 0.78233002283306)$ | Exact enclosure | Baseline / `try/ququart-refutation-hunt/` |
| **Flagged Qubit Tetrahedron ($d = 3$, $n = 5$)** | $0.79845220447136\ldots$ | Exact | Baseline |
| **Doubly-Flagged Tetrahedron / $\mathrm{SIC}_2 \oplus \mathrm{SIC}_2$ ($d = 4$)** | $0.78558330492978\ldots$ | Exact | `try/ququart-refutation-hunt/` |
| **Ququart SIC ($d = 4$, $n = 16$)** | $[0.825489, 0.825496]$ | Certified | `try/ququart-refutation-hunt/` |
| **Hesse 4-label lock optimum** | $0.7814848558\ldots$ (certified $\ge 39/50 = 0.78$) | Exact lower / float opt | `try/qutrit-lock-atlas/`, `qutrit-cyclic-atlas/` |
| **Core-4 / G1+ on Flagged Tetrahedron ($n = 5$)** | $r = \frac{4 - \sqrt{6}}{20} = 0.0775255\ldots$, $v_{\text{crit}} = \frac{8 + 3\sqrt{6}}{20} = 0.76742346\ldots$ | **Exact (`python3 -IS`)** | `try/qutrit-gurvits-core/verify_extremals.py` |
| **Core-4 / G1+ on Flagged Trine ($n = 4$)** | $r = \frac{5 - 2\sqrt{3}}{26} = 0.059073\ldots$, $v_{\text{crit}} = \frac{11 + 6\sqrt{3}}{26} = 0.82278\ldots$ | **Exact (`python3 -IS`)** | `try/qutrit-gurvits-core/verify_extremals.py` |
| **Pair-plus-One 3-label crossing ($t_0$)** | $63 - 3t_0 = (8 + 12\sqrt{33})\sqrt{1 - t_0^2}$, $t_0 = 0.6063033229\ldots$, $D_0 = 1 - t_0^2 = 0.63239628\ldots$ | **Exact lower (`python3 -IS`)** / float opt | `try/qutrit-dual-anatomy/verify_ppo.py` |
| **Volume-Polar isotropic landmark** | $v = \frac{1 + \sqrt{3}}{4} = 0.6830127\ldots$ ($\kappa^* = \frac{3 - \sqrt{3}}{12} = 0.105662$) | Exact | `try/Dual-weighted-polar.md` |
| **Single-triple polar determinant cutoff** | $D_T \ge 7889/11264 = 0.700373\ldots$ | Exact | `try/qutrit-ramsey-harmonic/ramsey/` |
| **Single-triple max-overlap cutoff** | $t \le (\sqrt{88} - 1)/24 \approx 0.3492$ ($t \le 1/3 \implies 7/9$) | Exact | `try/qutrit-clock-rounding/` |

---

## 3. Complete Inventory of Certified Exact Theorems (`python3 -IS`)

Every item below has a standalone zero-dependency exact rational/algebraic or outward-rounded interval verifier runnable under `python3 -IS` from an empty directory:

1. **Baseline Unrestricted & Restricted Records (`try/verify_*.pyz`):**
   - Unrestricted $v_3 \ge 177/250 = 0.708$ (`35401/50000`), $v_4 \ge 3/5 = 0.600$.
   - Real-valued $v_3^{\mathbb{R}} \ge 29/40 = 0.725$, $v_4^{\mathbb{R}} \ge 61/100 = 0.610$.
   - Low-outcome rank-1: $n = 4$ in $d = 3$ has $v_3 \ge 0.82 > t_3$; $n = 5$ in $d = 4$ has $v_4 \ge 0.80 > t_4$.
   - WH global extremality in $d = 3, 4$; global reducible / quaternionic / rank-1 exclusions above $t_3, t_4$; strict local extremality at Hesse.
2. **Equal-Weight & Near-Equal-Weight 9-Contact Qutrit Frames (`try/qutrit-moment-profile/`):**
   - $v^* \ge 29/40 = 0.725$ on $c_i \in [991/3000, 1009/3000]$ (covers all equal-weight 9-contact frames).
   - $v^* \ge 143/200 = 0.715$ on $c_i \in [437/1500, 563/1500]$.
3. **Fivefold Trace-Gap Theorem & Physical High-Group Overlap Cut (`try/qutrit-star-joint-0715/`):**
   - Any adjacent sorted trace ratio $s_{k+1} \ge 5 s_k$ clears $0.715$ for arbitrary weights/geometries/ranks.
   - Physical low/high overlap cut: $\sum_{j,k \in B} w_j w_k (1 - x_{jk}) \le 2b\epsilon \max\{2, a/(1/3 - \epsilon)\}$.
4. **Sharp Single-Triple Overlap Theorem (`try/qutrit-clock-rounding/`):**
   - Any 3 rays with max pairwise overlap amplitude $t \le (\sqrt{88}-1)/24 \approx 0.3492$ pass $v \ge 3/4$ for arbitrary costs and traces ($t \le 1/3 \implies 7/9$).
5. **Continuous Phased 9-Ray SIC Tube (`try/qutrit-clock-84-test/`):**
   - Exact 84-clock visibility curve (min = Hesse $t_3$, max $\approx 0.801244$) + uniform `1/12000` operator-norm tube clearing `3/4`.
6. **Ququart ($d = 4$) Continuous Irreducible Bridges (`try/ququart-refutation-hunt/`):**
   - Hesse-ray/flag mixing $v^*(E_t) \ge t_4 + t^2/25$ ($10^{-4} \le \tan(\theta/2) \le \sqrt{2}-1$).
   - $\mathrm{SIC}_2 \oplus \mathrm{SIC}_2$ coupling $v^* \ge 0.7851$ + `1/4000` tube.
7. **Gurvits Disjoint-Triple Partition Framework (`try/qutrit-pair-library/`, `qutrit-partition-lemma/`, `qutrit-d2-global/`):**
   - Universal lower bound $\sum_\pi \prod_{T \in \pi} D_T \ge 4096/729$ via Gurvits' theorem.
   - Exact reducible $1 \oplus 2$ matching collapse (90 of 280 partitions = 15 planar matchings $\times 6$).
   - **Exact Refutation of $D_T^2$ ($\alpha \ge 2$):** `try/qutrit-d2-global/verify_d2_global.pyz` rigorously refutes $D_T^2$-weighted partitions at $\le 0.623243 < 3/4$; Strong Rayleigh for $\alpha = 1$ triple indicators disproved (exact covariance `+5/324`).
8. **Exact Kernel-Leakage / Tangent-Bloch-Sphere Lock Equivalence (`try/qutrit-three-quarters-nullstellensatz/`, `qutrit-tangent-key/`):**
   - Unrestricted $v_3 \ge v \iff$ for every 9 rays $\{P_i\} \subset \mathbb{C}P^2$ with $0 \in \mathrm{conv}\{P_i - I_3/3\}$, $\exists$ projective-simulable $\{M_i\}$ ($\sum M_i = I_3$, $t_i = \operatorname{tr} M_i \ge 0$, $t_i = 0$ allowed!) such that at every active label $i$:
     $$P_i^\perp M_i P_i^\perp \preceq \frac{1 - v}{3} \operatorname{tr}(M_i)\, P_i^\perp \quad \Longleftrightarrow \quad \bar{s}_i + \|\vec{b}_i\|_{\mathbb{R}^3} \le \frac{2(1 - v)}{3}$$
     ($\le 1/6$ at $v = 3/4$; $\le 0.137914$ at $v = t_3$).
   - **Exact Minimax Dual Game:** $\{P_i\}_{i=0}^{k-1}$ passes the $k$-label lock at $v = 3/4$ iff for every tuple of $2\times 2$ PSD matrices $Y_i \succeq 0$ ($Y_i P_i = 0$, not all zero), $\exists U = (|u_0\rangle, |u_1\rangle, |u_2\rangle) \in U(3)$ and labels $(i_0, i_1, i_2)$ with $\sum_{a=0}^2 \langle u_a | Y_{i_a} | u_a \rangle \le \frac{1}{12} \sum_{a=0}^2 \operatorname{tr}(Y_{i_a})$.
   - **Important nuance:** Only the *universal* statement over all frames transfers to $v_3 \ge v$; on an individual frame, the lock value can differ from $v_{\text{true}}$.
9. **Exact 4-Label Hesse Theorem & `1/200` Ball (`try/qutrit-lock-atlas/verify_hesse_support.py`, `try/qutrit-four-label-theorem/verify_four_label.pyz`):**
   - Certified exact 4-label Hesse witness on `{0, 3, 5, 8}` at $39/50 = 0.78 > 3/4$; exact 3-label impossibility proof on Hesse; certified `1/200` operator-norm ball around `{0, 3, 5, 8}`.
10. **Four Certified Mechanism Refutations (`try/qutrit-four-mechanisms/verify_four_mechanisms.pyz`):**
    - Fixed positive $\mathbb{C}P^2$ harmonic kernel ($\le 5/12$); hyperplane polarization (non-monotone, connects `1` and $\le 622/625$); naive unquantified $d = 3$ NPA (picks losing basis on Hesse).
11. **Elementary 4-Line Spectral-Sparsification Theorem for $k = 7$ (`try/qutrit-dstar-and-k7/verify_k7_statement1.pyz`, SHA-256 `38bc2119…`):**
    - For ANY 9 rank-1 PSD matrices $A_i = c_i P_i$ on $\mathbb{C}^3$ with $\sum A_i = I_3$, some pair has $\lambda_{\max}(A_i + A_j) \le 1/2$, so the remaining **7 rays with inherited weights** satisfy $\frac{1}{2} I_3 \preceq I_3 - A_i - A_j \preceq I_3$ ($\kappa \le 2.0$). Elementary 4-line proof, works over $\mathbb{C}$, sharp on Hesse (every Hesse pair has eigenvalues $1/2, 1/6$).
    - *(Also proved for $k = 6$ in `try/qutrit-k6-bridge-proof/verify_k6_bridge.pyz`: expected char poly $\mathbb{E}_{|T|=3}[\det(xI_3 - S_T)] = x^3 - x^2 + x/4 - 1/84$, largest root $\tau^* \approx 0.63674 \implies \kappa \le 2.753$, conditional on complex extension of MSS Interlacing Families III Theorems 5.4/2.7. For $k = 8$: 1-line proof gives $\kappa \le 3/2$.)*
12. **Exact Named Extremals of Parseval–Gurvits `Core-4` / `G1+` (`try/qutrit-gurvits-core/verify_extremals.py`, SHA-256 `a25d7313…`, 934 checks, 6 mutations rejected):**
    - **Flagged Tetrahedron ($n = 5$):** exact $r = (4 - \sqrt{6})/20$, $v_{\text{crit}} = (8 + 3\sqrt{6})/20 = 0.767423$ for `G1+`, `Core-3`, `Core-4`, `Core-6`, `Core-9`.
    - **Flagged Trine ($n = 4$):** exact $r = (5 - 2\sqrt{3})/26$, $v_{\text{crit}} = (11 + 6\sqrt{3})/26 = 0.82278$. Both satisfy $r = s/(2(1+s))$, $s = 1 - \sqrt{1 - t^2}$.
    - **Hesse ($n = 9$):** exact $r = (1 - t_3)/3$ for `F1`, `F4`, `G1`, `G1+`, `Core-4`, `Core-6`, and `Exact`; plain polar `F1` sum is identically constant in $Y$ on Hesse.
13. **Exact Global Proof of `Core-3` / `Core-4` for ALL `n = 4` Parseval Frames (`try/qutrit-core4-proof/verify_n4.py`, SHA-256 `b451499f…`, 5.5 min, 69,217 certified octree leaves, 3 mutations rejected):**
    - For EVERY 4-ray Parseval frame in $\mathbb{C}^3$ and all $Y_i \succeq 0$ ($Y_i P_i = 0$): $\sum_T c_i c_j c_k D_T \min(L_i, L_j, L_k) \le \frac{1}{12} \sum_i c_i \operatorname{tr}(Y_i)$.
14. **Exact Ray-Splitting Invariance of `Core-4` (`try/qutrit-core4-proof/Result.md`):**
    - Splitting $c_0 P_0 \to s c_0 P_0 + (1-s) c_0 P_0$ leaves `r` identically invariant for any concave-in-$Y$ upper bound (`D_T = 0` on double-copy triples + concavity in $Y$). Proves `Core-4` is an isotropic-measure inequality on $\mathcal{M}_{\mathrm{iso}}(\mathbb{C}P^2)$.
15. **Exact Pair-plus-One Threshold Lower Bound (`try/qutrit-dual-anatomy/verify_ppo.py`, SHA-256 `d9eadab8…`):**
    - Optimal mixture on $\{\psi_1, \psi_2, e_3\}$ is tilted bases ($\sin^2\alpha = \tau$) + repeated-label bases (weight $\tau/(1-2\tau)$), giving $63 - 3t_0 = (8 + 12\sqrt{33})\sqrt{1 - t_0^2}$ and exact feasibility just below $t_0$.

---

## 4. Detailed Chronology of All 12 Research Programs Tried

### Program 1: Pair-LP / Bernstein Band & Trace-Profile Pushes (`qutrit-075/`, `qutrit-moment-profile/`, `qutrit-star-joint-0715/`)
- Pushed unrestricted $v_3$ from baseline to `0.708`, equal-weight to `0.725`, near-equal-weight to `0.715`, and proved the fivefold trace-gap theorem.
- **Why it stalled:** Bernstein $m$-band pair-LPs stalled at `(0.3204, 0.634)` for `0.715` because the pair-LP allows non-physical Gram ghosts that no true $\mathbb{C}^3$ frame can realize.

### Program 2: Fixed Discrete Basis Libraries (`qutrit-clock-84-test/`, `qutrit-pair-library/`, `qutrit-dstar-and-k7/`, `qutrit-dual-game-k7/`)
- **84 clocks:** certified floor $\le 0.763248$ on a two-pair frame (fixed-only drops to `0.7375`).
- **36 pair bases alone:** $\le (1 + \sqrt{3})/4 \approx 0.6830$ on Hesse.
- **120 clock+pair:** $\le 0.77128$ (on a frame with true $v^* \ge 0.79690$).
- **56 polar+pair at `(k = 7, κ* ≤ 2.0)`:** **FAILS** at `0.71216` (`κ* = 1.9943`, Clarabel + SCS confirmed; unrestricted lock there is `0.79495`).
- **84 polar+pair at `(k = 8, κ* ≤ 1.5)`:** drifted from `0.76526` down to `0.75476` on longer runs (margin `0.005`, unconverged, too fragile; unrestricted lock there is `0.805–0.835`).
- **56 + 105 Anchored-Löwdin at `(k = 7, κ* ≤ 2.0)`:** survived long attack at `0.76514` (first static library to survive `(7, 2.0)`, though floor unconverged and no analytic weight rule).

### Program 3: Continuous Haar Power Laws & Finite-$\beta$ Gibbs (`try/gibbs-weingarten/`)
- Low-degree Haar power laws ($k \le 8$) cap below `0.665`; finite-$\beta$ Gibbs ($\beta \le 32$) caps below `0.699`. Too diffuse on $U(3)$.

### Program 4: Gurvits Disjoint-Triple Partitions (`qutrit-partition-lemma/`, `qutrit-partition-proof/`, `qutrit-d2-global/`)
- Proved universal $\sum_\pi \prod D_T \ge 4096/729$; matrix-weighted affine-scaling 2-step formula went `2,514 / 2,514` numerically; $\alpha = 1$ Gurvits hit `0.8616` on the $D_T^2$ counterexample.
- **Why it stalled:** $D_T^2$ rigorously refuted at $\le 0.623243$; 1-step affine-scaling norm chains failed on 21–131 of 1,056 frames; operator-norm chain ~100× too loose.

### Program 5: Four Refuted Frontier Mechanisms (`qutrit-four-mechanisms/`, `qutrit-three-quarters-nullstellensatz/`)
- Refuted: fixed positive $\mathbb{C}P^2$ harmonic kernel ($\le 5/12$), hyperplane polarization (non-monotone), naive unquantified $d = 3$ NPA, and dense Positivstellensatz SOS (7,257 unknowns $\implies$ 26.3M monomials, 2.8 PB RAM).

### Program 6: Global Refutation / Disproof Hunts (`qutrit-disproof-hunt/`, `ququart-refutation-hunt/`)
- **$d = 3$:** 16 CMA-ES exact-SDP searches ($n = 5\text{--}12$ rank-1, $n = 6,7,9$ rank-2) + 821 $n = 8$ census solves: **0 counterexamples**; all collapsed to Hesse (`0.79313`) or Flagged Tetrahedron (`0.79845`).
- **$d = 4$:** 176 unrestricted + 117 structured starts (including mixed-rank extremals): **0 counterexamples** to Flagged Hesse (`0.78233`).

### Program 7: Lock Atlas (`atlas_50.csv` & `atlas_10k.csv`), 4-Label Lock & Cyclic-Tilt GPU Sweep (`qutrit-lock-atlas/`, `qutrit-four-label-theorem/`, `qutrit-cyclic-atlas/`)
- **Datasets built & saved on disk:**
  - `try/qutrit-lock-atlas/data/atlas_50.csv`: 755 frames + 100 geodesics $\times$ 153 observables.
  - `try/qutrit-cyclic-atlas/data/atlas_10k.csv` (and `.parquet`): **9,660** nine-ray frames across 7 zones (Modal CPU run; 340 slow near-collision/skewed frames timed out).
  - `try/qutrit-cyclic-atlas/data/cyclic_gpu_results.npz` (245 MB, Modal A100-80GB, 32 min): 500,000 four-ray cyclic-tilt optimizations + 25,000 random 9-ray cones.
- **Empirical laws across all 10,515 frames (`855 + 9,660`):**
  - **Min `v_true` = `0.793317`** (zero frames below Hesse `0.793128`).
  - **4 labels pass `3/4` on 100% (`10,515 / 10,515`)**, min `0.781473`.
  - **3 labels pass `3/4` on 100%** of near-collision, skewed-weight, 8-label, and random frames! The *only* 3-label-failing island (3,139 / 9,660 rows) has `D_* ∈ [0.3920, 0.5638]`, `min_triple_max_amp ∈ [0.3997, 0.5009]`, `e_3(c) ∈ [2.972, 3.111]` (near uniform weights).
  - **Zero-bias ($\vec{b}_i = \vec{0}$)** passed all 855 atlas rows at `0.75001` (corpus min `0.76742` at Flagged Tetrahedron).
- **Why the 4-label geometric box route stalled:**
  - Exact Hesse 4-label mechanism: polar bases + one Givens rotation of angle `0.13090028` ($\approx \pi/24$) sacrificing 1 column per triple under paired transposition `0↔3, 1↔2` (`0.71472 -> 0.78148486`).
  - Linear closed-form tilt law failed (7.0% pass rate on GPU sweep).
  - Simple 4-ray `(max overlap, min det)` boxes fail (`0.71208` inside `≤ 0.50, ≥ 0.20` due to hostile Bargmann phases) AND cones dodge them (`dodging_cone.npy`, true 4-label value `0.82343`).

### Program 8: Spectral-Sparsification $\kappa^*$ Bridge ($k = 4, 5, 6, 7, 8$) & Polar Pullback (`qutrit-kappa-bridge/`, `qutrit-k6-bridge-proof/`, `qutrit-dstar-and-k7/`, `qutrit-dual-game-k7/`)
- **$k = 4$:** Falsified ($\kappa_0 \le 2.98$, $\kappa_{\text{worst}} \ge 3.7321$).
- **$k = 5$:** Falsified ($\kappa_0 \le 2.6564$, $\kappa_{\text{worst}} \ge 2.7289$).
- **$k = 6$:** Statement 1 proved via MSS at `2.753` (numerical `2.1142`), but Statement 2 **FAILS** at `2.7529` (`0.74131 < 3/4`). Passes numerically at `κ* ≤ 2.2` (`0.78445`), so proved and numerical halves do not meet.
- **Polar-Pullback Whitening Mechanism:** **DEAD.** Sharp angle distortion `tan(φ/2) ≤ √κ · tan(θ/2)` requires whitened 6-ray Parseval frames to hit `0.8808` at `κ = 2.2` (they dip to `≤ 0.8315`), and explicit polar pullback fails on Hesse (`0.7272`) and 2 of 3 other minimisers.
- **$k = 7$:** **Statement 1 PROVED outright in 4 elementary lines (`κ ≤ 2.0`, complex rays, sharp on Hesse)!** Unrestricted Statement 2 survives (`0.79309` at Hesse, `0.76758` at cap `2.5`, crossing $\kappa_0(7) \in (2.475, 2.966)$).
- **$k = 8$:** Statement 1 is 1 line (`κ ≤ 1.5`); unrestricted Statement 2 holds at Hesse (`0.79309`).

### Program 9: Minimax Dual Game, Dual Anatomy & Gurvits Averaging at `κ* ≤ 2.0` (`qutrit-dual-game-k7/`, `qutrit-dual-anatomy/`)
- **Autopsy of `lib56` `0.71216` vs `0.79495`:** Optimal bases are **Anchored-Löwdin** (anchor 1 ray with fidelity `0.98–0.997`, symmetrically Löwdin-split the other 2 in $P_i^\perp$).
- **Anatomy of worst-case adversary `{Y_i}` (13 hard sets, gap `< 1e-10`, Clarabel + SCS):**
  - All 7 `Y_i` nonzero (even rays with `κ*` weight `0` carry `μ = 0.09–0.25`; `μ` anti-correlated with `w_i`, `-0.40` to `-0.98`).
  - Hesse: purely isotropic (`β ≈ 0.001`). Off Hesse: strongly biased (`β = 0.14–0.73`), top eigenvector points straight at a same-cluster neighbour (alignment `0.95–1.00`). Isotropic-only adversary is 50–65% weaker off Hesse.
- **Closed-form $Y$-adapted rules (`min_T`):**
  - `Rule A` (1 geodesic step from polar) and `Rule J1` kept `98.4–99.5%` of optimal on `κ* ≤ 2`, **BUT** `pair_plus_one` caught a hidden blind spot: polar $U_0$ is a symmetric saddle point ($\nabla L(U_0) = 0$), so gradient-only rules get trapped there (`−0.000307`).
  - `DESC` (trace-polynomial descent) broken (`−0.00047`). `CAY` (Cayley–Newton) kept `+0.00565`.
  - **`G1+`** (best single exact 2D Givens step from 4 starts: polar + 3 anchored-Löwdin; concave in $Y$, exact SOCP, immune to saddles) + Gurvits weight `w_i w_j w_k D_T` survived **every** attack at `κ* ≤ 2.0`: `k = 4 (−3.23%)`, `k = 5 (−1.77%)`, `k = 6 (−1.78%)`, `k = 7 (−1.79%)`, and `0 / 8,003` atlas 7-subsets (`−13.1%`).
- **Killed averaging weights at `κ* ≤ 2.0`:** `w = 1`, `w_i w_j w_k`, `D_T`, `D_T²` (broken even with exact per-triple optimum), `μ_i μ_j μ_k D_T^p` (up to `+0.13`), and `w_i w_j w_k D_T` with `G1` only (`+0.0022`).

### Program 10: Exact Parseval-Frame Gurvits Master Inequality (`κ = 1.0`) & `Core-4` (`qutrit-parseval-gurvits/`, `qutrit-gurvits-core/`, `qutrit-core4-proof/`)
- **Key breakthrough:** Dropping the `k = 7, κ ≤ 2` reduction and applying the Gurvits average **directly on exact Parseval frames** ($\sum_{i=1}^n c_i P_i = I_3$, `w_T = c_i c_j c_k D_T`, no SDP weights!) quadrupled the margin (`−1.79% -> −6.97%`) and stripped `G1+` (12 branches) down to **4 branches (`Core-4`)** with zero Löwdin bases and zero polar Givens:
  $$\sum_{1 \le i < j < k \le n} c_i c_j c_k D_{ijk}\, \min\!\big(F_1(T; Y),\; L_i(T; Y),\; L_j(T; Y),\; L_k(T; Y)\big) \;\le\; \frac{1}{12} \sum_{i=1}^n c_i \operatorname{tr}(Y_i)$$
  where $L_a(T; Y) = \frac{1}{2}\operatorname{tr}(P_a^\perp(Y_b + Y_c)) - \frac{1}{2}(\lambda_{\max} - \lambda_{\min})(P_a^\perp(Y_b - Y_c)P_a^\perp)$.
- **Survival across all `n = 4..12` + 966 atlas frames:**
  - `Core-4`: `n = 4` (`0.82278`, **PROVED `python3 -IS` at `0.75`**), `n = 5` (`0.76742`, exact Flagged Tetrahedron `(8+3√6)/20`), `n = 6..12` (`0.76745–0.76762`), atlas 1-in-10 (`0 / 966` failures, worst `0.78723`).
  - **Broken variants:** `F1` (`0.561`), `F4` (`0.699`), `G1` (`0.745`), `Core-3` (`0.680` at `n = 9`), `Core-9` (`0.736` at `n = 9`), `Lin-7s` (`0.727`), `Lin-13` (`0.7505`, unsettled 0.2% margin), and **every no-`min` fixed combination** (symmetric `0.682`, asymmetric ray-aware `s_a`/`σ_a` `0.660`).
  - **Exact per-triple optimum (`Exact`):** dipped to `0.78858 < t_3` on a 10-ray perturbation of Hesse—so Gurvits averaging is a **`v_3 ≥ 3/4` engine** (`ρ ≤ −15.4%`), not a `t_3` engine.
  - **Structural facts:** Triple-by-triple reduction is dead (on Hesse every triple hits `R(T) = 0.1379 > 1/12`; coupling cuts it in half to `0.0690`). Ray-splitting invariance is exact (proved), so `Core-4` is an isotropic-measure inequality on $\mathcal{M}_{\mathrm{iso}}(\mathbb{C}P^2)$.

### Program 11: Pointwise 3-Point Zero-Sum + Delsarte Zonal PSD Kernels (`try/qutrit-zerosum-kernel/`)
- Tested whether adding exact Parseval zero-sum shifts (`Φ_ℓ`, up to 142 terms at `--xdeg 6`) + $\mathbb{C}P^2$ zonal-harmonic PSD kernels (`β_m ≥ 0`, 36 terms at `--psd 6`) makes the single-triple `Core-4` kernel $\le 0$ pointwise (including diagonals $P_1 = P_2$).
- **Result: KILLED cleanly.** `--xdeg 2 + psd 6` went infeasible at round 3 (`t = +0.00569`); `--xdeg 4 + psd 6` at round 7 (`t = +0.00464`).
- **Exact mathematical reason:** Every zonal PSD kernel $Z_m(x)$ has $Z_m(1) > 0$ on the diagonal $P_1 = P_2$ where `Core-4` is `0`, so forcing pointwise $\le 0$ on pair-diagonals forces $\beta_m = 0$.

### Program 12: Per-Ray Two-Point Ball Reduction (`try/qutrit-two-point-lock/`)
- **Gate 0 (Exact per-ray reduction, verified to `1e-15`):** For any Parseval frame and fixed ray $j$, projecting $\phi_a = P_j^\perp \psi_a$ (phase-fixed $\langle \psi_j | \psi_a \rangle \ge 0$) puts $\phi_a$ in the unit ball of $\mathbb{C}^2$ with $\sum_a c_a \phi_a \phi_a^* = I_2$, $\sum_a c_a |\phi_a|^2 = 2$, total mass $\le 3$, and $D_{jab} = \det \operatorname{Gram}(\phi_a, \phi_b)$. Ray $j$'s lock is a **2-point quadratic form** in a measure $\nu$ on the unit ball of $\mathbb{C}^2$!
- **Gate 1 (Calibration — PASSED!):** With 1st moment + mass $\le 3$ + disk-polynomial PSD kernels (keeping phase $\theta = \arg\langle\phi, \phi'\rangle$), the 2-point LP reproduced the sharp volume-polar landmark `(1+√3)/4 = 0.683013` to **0.05%** (`0.683345`). Unlike the 3-point attempt, PSD kernels **do** work here!
- **Gate 2a (Triple-local law, isotropic costs — CAPPED AT `0.7200`):** Co-optimizing a triple-local basis law (polar + 72 anchored bases) with the 1st-moment + mass + disk-PSD certificate jumped from `0.683` to **`0.7200`** (confirmed identically on both machines: `0.720062` local, `0.720020` remote) and stopped dead below `3/4`.
- **What Gate 2a points to:** A 1st-moment + mass two-point certificate cannot see the **2nd moment / 2-design defect** ($\sum c_i c_j (x_{ij}^2 - 1/6)$ or local $\int (1-t)^2 d\nu$), which separates Hesse (`0.7931`, polar) from Flagged Tetrahedron (`0.7674`, anchored).

---

## 5. Master "DO NOT REPEAT" Dead-End Registry

| Dead End | Failure Mode / Exact Number | Folder |
|---|---|---|
| Bernstein $m$-band pair-LPs for `0.715+` | Non-physical pair-LP ghosts stall at `(0.3204, 0.634)` | `qutrit-moment-profile/` |
| Fixed 84 clocks / 36 pairs / 120 clock+pair | `0.7375` / `0.6830` / `0.7713` | `qutrit-clock-84-test/`, `qutrit-pair-library/` |
| Fixed 56 polar+pair at `(k = 7, κ ≤ 2)` | `0.71216 < 3/4` (Clarabel + SCS) | `qutrit-dstar-and-k7/` |
| Fixed 84 polar+pair at `(k = 8, κ ≤ 1.5)` | `0.75476` and still sliding (unconverged, too fragile) | `qutrit-dual-game-k7/` |
| Low-degree Haar ($k \le 8$) / finite-$\beta$ Gibbs ($\beta \le 32$) | `< 0.665` / `< 0.699` | `gibbs-weingarten/` |
| Higher-power Gurvits partitions ($D_T^2$, $\alpha \ge 2$) | Rigorously refuted at $\le 0.623243$ (`python3 -IS`) | `qutrit-d2-global/` |
| 1-step affine-scaling norm chains for Gurvits | Fails on 21–131 / 1,056 frames; ~100× too loose | `qutrit-partition-proof/` |
| Harmonic kernel / Hyperplane polarization / Naive NPA / Dense SOS | $\le 5/12$ / non-monotone / loses Hesse / 2.8 PB RAM | `qutrit-four-mechanisms/` |
| Simple 4-ray `(max overlap, min det)` boxes & linear cyclic-tilt law | `0.71208` inside `≤ 0.50, ≥ 0.20`; 7.0% linear pass rate | `qutrit-four-label-theorem/`, `qutrit-cyclic-atlas/` |
| $\kappa^*$ bridge at $k = 4, 5$, and $k = 6$ at proved `2.753` | Gaps $\ge 0.75$, $\ge 0.07$, and `0.74131` at `κ* = 2.7529` | `qutrit-kappa-bridge/`, `qutrit-k6-bridge-proof/` |
| $\mathrm{GL}(3, \mathbb{C})$ Polar-Pullback whitening | Sharp $\tan(\phi/2) \le \sqrt{\kappa}\tan(\theta/2)$ too loose; fails Hesse at `0.7272` | `qutrit-k6-bridge-proof/` |
| Polar-started gradient-only dual rules (`Rule A`, `J1`, `DESC`) | `DESC` broken (`−0.00047`); `A`/`J1` trapped at symmetric saddles (`pair_plus_one`) | `qutrit-dual-anatomy/` |
| Averaging weights `1`, `w_i w_j w_k`, `D_T`, `D_T²`, `μ_i μ_j μ_k D_T^p` | All broken under joint adversary (even with exact per-triple optimum) | `qutrit-dual-anatomy/` |
| Parseval–Gurvits without `min` (symmetric or asymmetric `s_a`/`σ_a`) | All fail on 195-frame pool (`≤ 0.682` sym, `≤ 0.660` asym) | `qutrit-gurvits-core/`, `qutrit-core4-proof/` |
| Parseval–Gurvits `F1`, `F4`, `G1`, `Core-3`, `Core-9`, `Lin-7s` | All broken for $n \ge 5$ or $n \ge 6$ (`Lin-13` unsettled at `0.7505`) | `qutrit-parseval-gurvits/`, `qutrit-gurvits-core/` |
| Triple-by-triple reduction of `Core-4` (raw or + 3-pt zero-sum + zonal PSD) | Raw fails Hesse (`0.1379`); 3-pt zero-sum + PSD infeasible (`Z_m(1) > 0` on diagonal) | `qutrit-zerosum-kernel/` |
| 2-point Gate 2a with 1st moment + mass + disk PSD only | Caps at `v_iso = 0.7200 < 3/4` | `qutrit-two-point-lock/` |

---

## 6. Active Live Frontiers (Where the Real Gold Is)

1. **Frontier A (Immediate Next Test): 2nd-Moment / 2-Design Defect Upgrade to the Two-Point Lock (`qutrit-two-point-lock/`)**
   - Gate 0 + Gate 1 proved the per-ray 2-point ball reduction works AND PSD disk kernels work cleanly on it (reproducing `0.6833` vs `0.6830`).
   - Gate 2a stalled at `0.7200` ONLY because it lacked 2nd-moment / 2-design information (`M_2 = ∫(1-t)² dν` or global `Δ_2 = ∑ c_i c_j (x_ij² - 1/6)`).
   - **Immediate action:** (i) Extract the dual worst-case measure $\nu^*$ at `0.7200` (ghost vs real frame?); (ii) condition Gate 2a on `M_2 = ∫(1-t)² dν` (and/or 2-regime split in $\Delta_2$) to see if `v_iso(m_2)` clears `0.75` for all physical `m_2`; (iii) if yes, test Gate 2b (full anisotropic operator lock).
2. **Frontier B (Cleanest Unbroken Global Target): Analytic / Structural Proof of `Core-4` on Parseval Frames**
   - $\sum_{|T|=3} c_i c_j c_k D_T \min(F_1, L_i, L_j, L_k) \le \frac{1}{12} \sum_i c_i \operatorname{tr}(Y_i)$.
   - Unbroken across ALL `n = 4..12` + 966 atlas frames (`v_crit = (8+3√6)/20 = 0.76742`, exact `python3 -IS` at `n = 4`, Flagged Tetrahedron, Flagged Trine, Hesse).
   - **Open analytic sub-targets:** (i) Prove `Core-4` on the `flag ⊕ qubit Parseval frame` family (reduces to Bloch vectors with qubit SIC as extremal); (ii) attack `n = 5` (8 real moduli on $\mathrm{Gr}(2, \mathbb{C}^5)$ modulo phases); (iii) find a global two-regime interpolation (large $D_T$ via $L_a$, small $D_T$ via polar $F_1$).
3. **Frontier C (Unrestricted Bridge with Proved Half 1): `(k = 7, κ ≤ 2.0)`**
   - Half 1 is **already proved** (`verify_k7_statement1.pyz`, 4 lines, exact).
   - Half 2 unrestricted holds at Hesse (`0.79309`, margin `+0.043`, crossing `κ_0(7) ∈ (2.475, 2.966)`), and `56 + 105 Anchored-Löwdin` survived at `0.76514`.
4. **Frontier D (Pure Combinatorial / Geometric Mystery): The 4-Label Lock Conjecture**
   - Passed `10,515 / 10,515` atlas frames + 16 adversarial CMA-ES runs (min `0.781473`), with 3 labels passing 100% of wild/colliding/skewed frames and failing only on a rigid near-Hesse island (`D_* ≤ 0.5638`, `e_3(c) ≥ 2.972`).

---

## 7. Key Datasets & Compute / GPU Lessons Learned

- **Saved Datasets on Disk:**
  - `try/qutrit-lock-atlas/data/atlas_50.csv` (755 frames + 100 geodesics, 153 columns)
  - `try/qutrit-cyclic-atlas/data/atlas_10k.csv` / `.parquet` (9,660 nine-ray frames; IDs + observables; generator in `atlas_frames.py`)
  - `try/qutrit-cyclic-atlas/data/cyclic_gpu_results.npz` (245 MB, 500k 4-ray cyclic-tilt GPU sweep)
  - `try/qutrit-dual-anatomy/anatomy.json` (13 high-precision Clarabel+SCS dual saddles `{Y_i}`)
- **Compute / Cloud GPU Lessons (Modal & Quadrillion RTX PRO 6000):**
  1. **NEVER run CPU linear programming (HiGHS / Clarabel / SCS) on an on-demand GPU instance** — the GPU sits idle while billing GPU rates. Only spin up a GPU for **pure batched PyTorch/JAX CUDA tensor math** (e.g., evaluating 500k–1M triples/sec or batched Adam ascent across thousands of parallel starts).
  2. **Chunk CUDA `torch.linalg.eigh` / `svd` at `chunk = 16,384`** — passing 300,000 small $3\times 3$ matrices in a single CUDA call causes cuSOLVER to reject the batch and silently fall back to CPU.
  3. **Always checkpoint incrementally** (per batch to a Modal Volume or per round to JSON) and include per-item timeouts so a slow frame or network drop never loses an entire run.

## 2026-12-02 — Seven-ray construction checkpoint, stopped

- **float.** The optimized 35-polar plus 105-anchored library stayed above three quarters in 41 direct CPU searches. Lowest visibility **0.76884034**. All three explicit balancing formulas tested had failures.
- **exact.** Two archived counterexamples rule out the tested trace-and-volume-weighted average. On one geometry both component averages give visibility **below 0.73 for every admissible conditioning witness**, while every repeated label loses on the same cost. Statement 2 remains open.
- Searches stopped at the user's request. [Checkpoint, data and standalone verifier commands](try/qutrit-close-k7/Result.md)

## 2026-12-03 — Four-ray bridge: no counterexample, conditioning-only extraction refuted

- **exact.** `try/qutrit-four-ray-bridge/verify_bridge.py` (`python3 -IS`, 8/8 mutations rejected):
  - all 126 Hesse quartets have κ* ≥ 3.73205;
  - all 36 Hesse 7-subsets are admissible;
  - R(0.46) (one ray e0 plus three coplanar qubit rays with symmetric cone Bloch vectors) has κ* ≤ 338/125 and fails the 4-label lock at 3/4.
  - So no "quartet with κ* ≤ K" extraction rule works.
- **float.**
  - Every adversarial quartet optimum is the R(h) family; the lock fails for κ > 2.5791.
  - Universal 4-subset conjecture: no counterexample. Floors are +0.003723 (7-ray κ ≤ 2, Two-Trine x = 0.2) and +0.007871 (9-ray Parseval, Hesse).
  - Extraction bound for quartets is 2+√3 (Hesse); for 5-subsets it is 2.8167 on 7-ray κ ≤ 2 sets, while the five-ray lock threshold lies in (8/3, 3).
  - Box condition κ* ≤ 2+√3 with min D_T ≥ 3/8 locks, but is absent from 219 of 348 admissible geometries.
- **Next.** A tradeoff curve κ* ≤ K(min D_T) plus an extraction check; the reducible stratum reduces to "κ* ≤ 2 quartets lock" (pen-and-paper sketch). [Result](try/qutrit-four-ray-bridge/Result.md) · [issue 43 comment](https://github.com/sparklesviii23/solved-conjectures/issues/43#issuecomment-7395768896)
- **Compute.** Quadrillion CPU workspace, 8 cores, about 3 h of runs. Results were brought back as `bridge_results.zip` (SHA-256 prefix b4317717a1001c7f).

## 2026-12-04 — Four-ray curve closed; Q-free rank-1 claim at 4/5 refuted

- **exact.** `try/qutrit-four-ray-curve/verify_curve.py` (10/10 mutations rejected): a failing quartet with every D_T ≥ 3/8 and κ* ≤ 3.701 dominates every Hesse quartet. So 4-ray (κ*, min D_T) extraction is closed.
- **exact.** `try/qutrit-rank1-dual-proof/verify_rank1_dual.py` (8/8 mutations rejected): a coplanar triple at Bloch height 3/5 satisfies Pinch 1 yet loses at v = 4/5 (−2.535e-3·Σs). The pair lemmas hold at 4/5 for overlap ≤ 9/25 and at 3/4 for overlap ≤ 7/16.
- **float.** Rank-1 visibility minimum is 0.79335. The τ = 1/12 margin stays ≥ +0.00742 on 72 GPU finalists (L4, 46 min). G* status at 3/4 is open.
- [Curve](try/qutrit-four-ray-curve/Result.md) · [Rank-1](try/qutrit-rank1-dual-proof/Result.md) · [issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43)
