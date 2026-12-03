# Gurvits-weighted average on Parseval frames

**Nothing here is a proof.** Every number is floating point (Clarabel SOCP, column generation, CMA-ES). There is no exact `python3 -IS` certificate in this folder. Nothing outside this folder was modified.

Setting: `Σ c_i P_i = I_3`, weights `w_T = c_i c_j c_k D_T` (sum 1 by Cauchy–Binet), dual variables `Y_i ⪰ 0`, `Y_i P_i = 0`, `μ_i = tr Y_i`, normalised `Σ c_i μ_i = 1`.

- `r(frame, UB) = max_Y Σ_T w_T UB(T; Y)`. For F1, F4, G1, G1+ this is one SOCP (exact inner adversary). For Exact it is column generation to gap 1e-9.
- The inequality holds at visibility `v` iff `r ≤ (1 − v)/3`. So `v_crit = 1 − 3r`, and the margin at 3/4 is `ρ = 12r − 1` (negative means pass).

Short answers:

1. Only **G1+** and **Exact** survive at 3/4. F1, F4 and G1 are broken for every `n ≥ 5` (F1 for every `n`).
2. The worst frame found for G1+ is the **flagged tetrahedron** (`n = 5`), `v_crit = 0.76742`, `ρ = −6.97%`. G1+ holds at `v = 0.76` and fails at `v = 0.77`.
3. For Exact the worst frame found is **neither Hesse nor the flagged tetrahedron**: a ten-ray frame near Hesse gives `v_crit = 0.78858`, below `t_3 = 0.79313`. The Gurvits average is lossy there, so it cannot prove Hesse extremality. Its margin against 3/4 is large (`ρ ≤ −15.4%`).

## 1. Survival table

Joint adversary over the Parseval frame (CMA-ES on the Gram matrix, 8 seeds per `n`, 5,000 evaluations; seeds include Hesse, flagged tetrahedron, flagged trine, perturbed copies, random). Inner maximum over `Y` exact. Entries: largest `r` found, `v_crit`, `ρ` at 3/4.

| Bound | `n = 4` | `n = 5` | `n = 6` | `n = 7` | `n = 8` | `n = 9` | Verdict |
|---|---|---|---|---|---|---|---|
| F1 (polar) | 0.146393 / 0.56082 / +75.7% | 0.146326 / 0.56102 / +75.6% | 0.146187 / 0.56144 / +75.4% | 0.146183 / 0.56145 / +75.4% | 0.146084 / 0.56175 / +75.3% | 0.145885 / 0.56235 / +75.1% | **broken**, all `n` |
| F4 (polar + 3 anchored) | 0.070142 / 0.78957 / −15.8% | 0.094036 / 0.71789 / +12.8% | 0.097162 / 0.70851 / +16.6% | 0.099691 / 0.70093 / +19.6% | 0.100297 / 0.69911 / +20.4% | 0.100343 / 0.69897 / +20.4% | **broken**, `n ≥ 5` |
| G1 (one Givens from polar) | 0.062782 / 0.81165 / −24.7% | 0.084041 / 0.74788 / +0.85% | 0.084025 / 0.74792 / +0.83% | 0.085119 / 0.74464 / +2.1% | 0.085050 / 0.74485 / +2.1% | 0.085019 / 0.74494 / +2.0% | **broken**, `n ≥ 5` |
| G1+ (one Givens from 4 starts) | 0.059073 / 0.82278 / −29.1% | 0.077526 / 0.76742 / −6.97% | 0.077515 / 0.76745 / −6.98% | 0.077505 / 0.76749 / −6.99% | 0.077503 / 0.76749 / −7.00% | 0.077443 / 0.76767 / −7.07% | survives |
| Exact, at the G1+ maximisers | 0.051321 / 0.84604 | 0.067183 / 0.79845 | 0.067178 / 0.79847 | 0.067072 / 0.79878 | 0.067177 / 0.79847 | 0.067089 / 0.79873 | survives |

Notes on the table.

- G1+: all 48 runs pass. At `n = 6..9` the maximisers are the flagged tetrahedron plus rays of weight near 0; none exceeds the `n = 5` value. At `n = 9` three runs (Hesse seed, perturbed tetrahedron, one random) end at near-uniform weights with `r = 0.07021`, `v_crit = 0.78937`: below the Hesse value 0.79313, so Hesse is not a local maximiser for G1+ either.
- G1 at `n = 5` is broken exactly by the flagged tetrahedron (`ρ = +0.85%`).
- The Exact row is **not** a joint adversary for Exact. It evaluates Exact at the G1+ maximisers. The Exact adversary runs are below.

**Exact, dedicated searches** (`ex_local.py`, `ex_joint.py`; column generation inside CMA-ES, so short runs: 700 evaluations per seed, not converged).

| Frames | Largest `r` | `v_crit` | `ρ` at 3/4 |
|---|---:|---:|---:|
| Hesse (`n = 9`) | 0.068957 | 0.79313 | −17.25% |
| Hesse + noise 0.01, 0.03, 0.08 (8 each) | 0.068939, 0.068626, 0.066230 | 0.79318, 0.79412, 0.80131 | |
| Hesse + one small ray (`n = 10`, 6 frames, no search) | 0.069182 | 0.79245 | |
| adversary from Hesse + one small ray (`n = 10`) | **0.070475** | **0.78858** | −15.4% |
| adversary from atlas X01-01550 (`n = 9`) | 0.070115 | 0.78966 | −15.9% |
| flagged tetrahedron (`n = 5`) | 0.067183 | 0.79845 | −19.4% |
| flagged tetrahedron + noise / + small ray | at most 0.067099 / 0.066639 | 0.79870 / 0.80008 | |
| adversary from flagged tetrahedron + small ray (`n = 6`) | 0.067124 | 0.79863 | |
| random `n = 4..9` (8 each) | 0.048795 to 0.061546 | 0.81536 to 0.85362 | |

- Under noise on the nine Hesse rays the Exact value rises; adding a tenth ray lowers it. Hesse is not the global worst case of the averaged inequality.
- No dedicated Exact adversary was run from random seeds at each `n = 4..9`.

**Atlas, 1-in-10 sample of `atlas_10k` (966 nine-ray frames, used directly as Parseval frames).**

| Bound | Fail 3/4 | Worst `v_crit` | Median `v_crit` |
|---|---:|---:|---:|
| F1 | 401 | 0.58570 | |
| F4 | 2 (skewed zone) | 0.74095 | |
| G1 | 0 | 0.78740 (X03-01070) | |
| G1+ | 0 | 0.79019 (X01-01550, hostile_four, `v_true` 0.80590) | 0.80408 |
| Exact | 0 | 0.79021 (X01-01550) | 0.80560 |

- Exact `v_crit` is below the frame's `v_true` on 952 frames and above it by more than 1e-4 on 12 (9 skewed, 3 near_collision; up to +0.0042). So `v_crit` of one frame is not a bound on that frame's `v_true` in either direction. Per the archived reduction (`../qutrit-three-quarters-nullstellensatz/System.md`), only the universal statement transfers.

**Named frames, all bounds** (`named.log`).

| Frame | F1 | F4 | G1 | G1+ | Exact |
|---|---:|---:|---:|---:|---:|
| Hesse | 0.79313 | 0.79313 | 0.79313 | 0.79313 | 0.79313 |
| flagged tetrahedron, `c = (½,½,½,½,1)` | 0.72474 | 0.72474 | 0.74788 | 0.76742 | 0.79845 |
| flagged trine | 0.79904 | 0.79904 | 0.81165 | 0.82278 | 0.84604 |

Numerical identifications of `r` (matched to about 1e-9, not proved): flagged tetrahedron F1 = F4 `1/2 − √6/6`, G1 `7/25 − 2√6/25`, G1+ `(4 − √6)/20` (so `v_crit = (8 + 3√6)/20`); flagged trine F1 = F4 `1/2 − √3/4`, G1 `3/11 − 4√3/33`, G1+ `5/26 − √3/13`; Hesse `(1 − t_3)/3` for every bound.

## 2. Anatomy of the worst frame for G1+ (simplest surviving bound)

**Frame: flagged tetrahedron, `n = 5`.** Four rays of weight 1/2 and one flag ray of weight 1. Six triples carry weight, all with `D_T = 2/3`; the other four have weight 0.

Worst `Y` for G1+ (`anat_tet_G1p.log`):

| Rays | `μ_i` | Eigenvalues on `ψ_i^⊥` | `β_i` | Rank |
|---|---:|---|---:|---|
| four tetrahedron rays | 0.494 | (0.4225, 0.0715) | 0.710 | 2, strongly biased |
| flag ray | 0.012 | equal | 0 | 2, nearly switched off |

- All six weighted triples are individually tight.
- `r = 0.077526`, `ρ = −6.97%`, `v_crit = 0.76742`.
- Exact on the same frame (`anat_tet_EX.log`): tetrahedron rays `μ = 0.391`, `β = 0.896`; flag ray `μ = 0.219`, isotropic; `r = 0.067183`.

**Hesse for comparison** (`anat_hesse_G1p.log`): 72 weighted triples, all `D_T = 0.375`; worst `Y` isotropic and uniform (`β_i = 0`, equal `μ_i`); `r = 0.068957` for every bound, polar included.

**Hesse or flagged tetrahedron?**

- G1+: flagged tetrahedron (0.76742). Hesse is far from tight (0.79313).
- Exact: neither. Flagged tetrahedron gives 0.79845, Hesse 0.79313, and the ten-ray frame near Hesse gives 0.78858.

## 3. Support analysis and reduction tests

**Support of `Y` restricted to `s` rays** (`r` with the other `Y_i = 0`, G1+).

| `s` | Flagged tetrahedron | Hesse |
|---:|---:|---:|
| 1 | 0 | 0 |
| 2 | 0.02584 | 0.01340 |
| 3 | 0.05168 | 0.02680 |
| 4 | 0.07753 | 0.03558 |
| 5 | 0.07753 | 0.04482 |
| 6 | | 0.05244 |
| 7 | | 0.05918 |
| 8 | | 0.06472 |
| 9 | | 0.06896 |

- One ray: `r = 0` on every frame tested, as predicted (an anchored basis kills a single `Y_i`).
- Flagged tetrahedron: the value is additive in the tetrahedron rays (0.02584 per ray after the first) and saturates at the four tetrahedron rays. The flag ray adds nothing.
- Hesse: increments shrink with `s`; full support is needed.
- No frame tested reaches 1/12 with any support under G1+. The smallest support that reaches the worst value is four rays (the tetrahedron rays).

**Single-triple ratio `R(T) = max_Y UB(T; Y)/(μ_i + μ_j + μ_k)`** (300 random triples, `single.log`).

| `D_T` bin | F4 | G1+ | Exact |
|---|---|---|---|
| [0.0, 0.1) | 0.247 to 0.468 | 0.231 to 0.323 | 0.212 to 0.320 |
| [0.3, 0.4) | 0.139 to 0.217 | 0.132 to 0.171 | 0.114 to 0.164 |
| [0.5, 0.6) | 0.090 to 0.138 | 0.077 to 0.115 | 0.074 to 0.110 |
| [0.6, 0.7) | 0.062 to 0.099 | 0.056 to 0.083 | 0.053 to 0.080 |
| [0.9, 1.0) | 0 to 0.022 | 0 to 0.019 | 0 to 0.018 |

- `R(T)` falls as `D_T` rises but is not a function of `D_T` alone.
- A triple passes alone (`R ≤ 1/12`) roughly for `D_T` above 0.58 to 0.62: G1+ smallest passing 0.5803, largest failing 0.5882; Exact 0.5513 and 0.5853; F4 0.6203 and 0.6667.
- Largest `R/(1 − D_T)`: F4 0.474, G1+ 0.324, Exact 0.321.

**Triple-by-triple reduction fails** (`decoupled.log`).

| Frame | `D_T` | `R(T)` G1+ / Exact | Triples passing alone | Coupled `r` G1+ / Exact |
|---|---:|---|---|---|
| Hesse | 0.375 | 0.1379 / 0.1267 | 0 of 72 | 0.0690 / 0.0690 |
| flagged tetrahedron | 0.667 | 0.0822 / 0.0774 | 6 of 6 | 0.0775 / 0.0672 |
| flagged trine | 0.750 | 0.0615 / 0.0580 | 3 of 3 | 0.0591 / 0.0513 |

- On Hesse every triple fails alone by a factor 1.65, and the average passes only because one `Y` must serve all 72 triples. Any proof that bounds each triple separately is dead on Hesse.
- On the flagged tetrahedron each triple passes alone with 1.4% to spare, and coupling gains another 5.6%.

**Cleanest analytic path (opinion, from the data above).**

1. Target G1+. It is the simplest bound that survives, and its worst case is a rigid five-ray frame with a candidate closed form `r = (4 − √6)/20`.
2. A per-triple bound `R(T) ≤ f(D_T)` cannot work: Hesse needs cross-triple cancellation. The inequality has to be proved in its summed form, ray by ray: for each ray `i`, collect the coefficient of `Y_i` over all triples containing `i`.
3. Two regimes appear in the data. Triples with `D_T ≳ 0.6` pass alone. Frames whose weighted triples all have small `D_T` (Hesse: 0.375) have near-uniform weights and isotropic worst `Y`, where the bound reduces to a trace inequality. A proof could split on these and interpolate, but no interpolating inequality was found here.
4. First exact step worth doing: certify `r = (4 − √6)/20` for G1+ on the flagged tetrahedron (a finite SOCP with a symmetric optimum), then local second-order optimality in the frame.

## Not done

- Any exact certificate; proof of any closed form above.
- Converged Exact adversary (700 evaluations per seed); Exact adversary from random seeds at each `n`; `n ≥ 10` for G1+.
- Full atlas (966 of 9,660 frames scanned).
- Any analytic bound on G1+.

## Files

- `pg.py`: frames, Gurvits weights, bound rows, SOCP, column generation
- `named.py`, `named.log`
- `joint.py`, `joint_{F1,F4,G1,G1p}.log`, `.json`
- `atlas_scan.py`, `atlas_scan_F1_F4_G1_G1p.json`, `atlas_scan_EX.json`, `atlas_scan_EX.log`
- `anat.py`, `anat_hesse_G1p.log`, `anat_tet_G1p.log`, `anat_tet_EX.log`, `anat_worst_G1p.log`
- `single.py`, `single.log`, `single_triples.npy`; `decoupled.py`, `decoupled.log`
- `ex_local.py`, `ex_local.log`, `.json`; `ex_joint.py`, `ex_joint.log`, `.json`
- `lock.py`, `kappa.py`, `game.py`, `atlas_frames.py`: copies from earlier folders
