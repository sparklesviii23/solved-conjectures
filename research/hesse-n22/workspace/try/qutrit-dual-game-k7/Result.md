# Dual game at k = 7: autopsy of the 56-basis failure, Y-adapted rules, and (k = 8, κ ≤ 1.5)

**Nothing here is a proof.** Every number in this folder is floating point (Clarabel SOCP/SDP, column generation, CMA-ES). There is no exact `python3 -IS` certificate in this folder. Nothing outside this folder was modified.

Short answers:

1. The bases that reach 0.79495 on the 0.71216 set are 41 slightly tilted polar triples, each with one column almost on its ray. None is a polar or pair basis.
2. Rule A (one geodesic step from the polar basis) was not beaten by any adversary found. Rule B loses, on Hesse seven-subsets.
3. `(k = 8, κ* ≤ 1.5)`: the unrestricted lock survives with its lowest value at Hesse (0.79309). The 84 explicit polar + pair bases survive only by 0.005 (0.75476) and the search was still descending, so that case is unsettled.

## 1. Autopsy of the four failing sets

The four seven-ray sets from `../qutrit-dstar-and-k7/lib56_adv_2.0.json` where the 56 polar + pair bases fail 3/4:

| 56-basis value | `κ*` | Unrestricted lock | Active bases in the unrestricted optimum |
|---:|---:|---:|---:|
| 0.71216 | 1.9943 | 0.79495 | 41 |
| 0.71785 | 1.9933 | 0.79698 | 60 |
| 0.72718 | 1.9917 | 0.80117 | 55 |
| 0.72888 | 1.9989 | 0.80289 | 51 |

**Geometry (all four alike).**

- Two clusters of three nearly coplanar rays: in-cluster overlaps `|<ψ_i|ψ_j>|` about 0.68 to 0.75, cluster triple determinants 0.000 to 0.003.
- A seventh ray with `κ*` weight 0, overlap 0.84 to 0.92 with cluster members.
- Weighted frame operator eigenvalues about (0.602, 1.198, 1.2).
- Unrestricted optimum: zero bias on every label, equal leakage on six rays (0.137, 0.135, 0.133, 0.131 on the four sets), seventh label unused.

**What achieves 0.79495** (column generation in `autopsy.py`, saved in `autopsy.json` with the rays, all generated bases and mixture weights).

- Every active basis carries three distinct labels with label purity 1. No repeated-label basis is used.
- None of the 56 library bases is active.
- Each active basis is a tilted polar triple: distance 0.01 to 0.09 from the polar basis of its triple, one column at fidelity 0.98 to 0.998 with its ray, the other two at 0.70 to 0.89.
- Weighted mean distance from the active bases to the nearest explicit basis (`autopsy2.py`):

| Family | Set 1 | Set 2 | Set 3 | Set 4 |
|---|---:|---:|---:|---:|
| anchored (`u_0 = ψ_i`, Löwdin pair of the other two in `ψ_i^⊥`) | 0.0135 | 0.0089 | 0.0089 | 0.0149 |
| polar | about 0.028 to 0.032 | | | |
| tilted pair | about 0.073 to 0.086 | | | |
| pair | about 0.118 to 0.142 | | | |

The anchored family is nearest for 97.8% to 100% of the mixture weight.

**Adding explicit bases to the 56.**

| Library | Set 1 | Set 2 | Set 3 | Set 4 | Hesse 7-subset |
|---|---:|---:|---:|---:|---:|
| polar + pair (56) | 0.71216 | 0.71785 | 0.72718 | 0.72888 | 0.79313 |
| + tilted pairs (4 angles × 4 phases) | 0.75351 | 0.75668 | 0.75986 | 0.76640 | 0.79313 |
| + anchored (105) | 0.77592 | 0.77964 | 0.78348 | 0.78056 | 0.79313 |
| anchored alone | 0.77309 | 0.77730 | 0.78248 | 0.77822 | 0.68118 |

- Tilted pairs rescue all four sets, with margin 0.004 to 0.016.
- Anchored bases rescue them with margin 0.026 to 0.033, but fail on Hesse when used alone.
- Adversarial search against polar + pair + anchored at `κ* ≤ 2.0` (`kill.py … anch`, 12 seeds, 2,000 evaluations): lowest 0.76514 (`κ*` 1.9969), range up to 0.78943. The short run (800 evaluations) gave 0.76709. The library survived, margin 0.015, floor not converged.
- Pair with overlap 0.606303 plus an orthogonal ray (unrestricted 0.75000): polar + pair 0.73486, + tilted pairs 0.73542, + anchored 0.73486. No static family tested reaches the unrestricted value there.

## 2. Y-adapted rules against the dual adversary

Payoff at `v = 3/4`: `Σ_a ((1/12) tr Y_{l_a} − <u_a|Y_{l_a}|u_a>)`. A rule beats the adversary when its best payoff over the 35 triples is non-negative. Game values are about +0.0062 to +0.0072 on the failing sets and +0.00616 on Hesse seven-subsets.

Rules (`game.py`):

- **A**: polar basis, then one geodesic step along minus the Riemannian gradient, exact line search.
- **J1**: polar basis, then one Jacobi sweep (three exact two-plane steps).
- **B**: anchored, `u_0 = ψ_i`, eigenbasis of the compression of `Y_j − Y_k`. **B+**: B plus one exact two-plane step.
- **C**: Jacobi-converged optimum on each triple (iterative; reference only).

**Self-consistent adversary** (`rules.py`: add the rule's responses to the library, re-solve the adversary, repeat). Lowest rule payoff met:

| Sets | A | J1 | B | B+ | C |
|---|---:|---:|---:|---:|---:|
| 4 failing sets | +0.00629 to +0.00704 | about the same | not beaten | not beaten | game value |
| Hesse 7-subsets | +0.00616 | +0.00616 | **−0.00983** | **−0.00194** | +0.00616 |
| 12 kill-test minimisers at `κ* ≤ 2.0` | +0.00561 to +0.00921 | +0.00567 and up | **−0.00098** on one random set, −0.00983 on Hesse | −0.00193 on Hesse | game value |

- On the second failing set Rule A's iteration did not converge in 40 rounds; lowest payoff met +0.00629.
- Rule C on distinct triples equals the unrestricted game value on every set. Repeated labels are never needed on these sets.

**Direct attack on Y** (`rule_adv.py`, CMA-ES, 3,000 evaluations, 4 starts × 5 sets): lowest payoff for Rule A +0.00621 to +0.00779, for J1 +0.00625 to +0.00803. Never negative.

**Limits of this evidence.**

- The adversary's problem against a Y-adapted rule is not convex. These are searches, not bounds.
- Rules A and J1 were tested on fixed ray sets (the hard sets and the kill-test minimisers). No outer adversarial search over the rays was run against the rules.
- Rule A uses a line search, so it is not a closed formula.

## 3. Kill-tests

`kill.py`, 12 seeds: Hesse subsets (×4), the four failing sets, two `k = 6` minimisers plus rays, two random. Each seed is evaluated before optimisation.

**`k = 7`, unrestricted seven-label lock.**

| Cap on `κ*` | Lowest value | Where | Other seeds |
|---|---:|---|---|
| 2.0 | 0.79309 | Hesse 7-subsets, `κ* = 2.0000` | 0.79419, 0.79492, 0.79553, 0.79773, 0.80530, 0.80872, 0.81470, 0.81665 |
| 3.0 | **0.74280** | `κ* = 2.9663` | 0.74316, 0.74341, 0.74731, 0.74976 below 3/4; rest 0.76160 to 0.82410 |

- At cap 2.0 (800 evaluations × 2 restarts) no start went below the Hesse value.
- The crossing `κ_0(7)` lies between 2.475 (0.76758, previous folder) and 2.966.
- Cap 3.0 used 500 evaluations × 1 restart.

**`k = 8`, `κ* ≤ 1.5`.** Hesse 8-subsets have `κ* = 1.5000`.

| Lock | Run | Lowest value | `κ*` there | Other seeds |
|---|---|---:|---:|---|
| unrestricted eight-label | 600 × 1 | 0.79309 | 1.5000 (Hesse) | 0.82092 to 0.84802 |
| 84 polar + pair bases | 800 × 1 | 0.76526 | 1.4758 | 0.77075, then 0.79309 and up |
| 84 polar + pair bases | 3,000 × 2 | **0.75476** | 1.4978 | 0.75854, 0.76501, 0.76941, 0.77283, 0.78748 to 0.79248 |

- Unrestricted: survives, lowest value at Hesse. The unrestricted lock at the 84-basis minimisers is 0.80475 to 0.83539.
- 84 bases: above 3/4 in every run, but the floor fell by 0.0105 when the budget rose and the margin is now 0.005. Treat as unsettled. At `k = 7` the same kind of library failed at `κ* ≤ 2.0`.

## Not done

- Any exact certificate.
- Outer adversarial search over rays against Rule A or J1.
- A converged floor for the 84-basis library at `(8, 1.5)`.
- A closed formula replacing Rule A's line search.

## Files

- `game.py`: master and primal SOCP, oracle, column generation, rules A, B, B+, J1, C
- `autopsy.py`, `autopsy2.py`, `autopsy.json`
- `rules.py`, `rules_fail_0.75.json`, `rules_hesse_0.75.json`, `rules_kill_k7_2.0_lock_0.75.json`, `rules_kill.log`
- `rule_adv.py`, `rule_adv_A.log`, `rule_adv_A.json`, `rule_adv_J1.log`, `rule_adv_J1.json`
- `kill.py`, `kill_k7_2.0_lock.*`, `kill_k7_3.0_lock.*`, `kill_k8_1.5_lock.*`, `kill_k8_1.5_lib.*`, `kill_k8_1.5_lib_short.*`, `kill_k7_2.0_anch.*`, `kill_k7_2.0_anch_short.*`
- `hesse_ref.py`; `lock.py`, `kappa.py`, `pullback.py`, `lib56.py`: copies from earlier folders
