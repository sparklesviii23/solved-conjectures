# Full BNA Theorem Audit & Repair Log (2026-12-24)

This document records the complete mathematical, software, and formal-verification audit across the BNA crystal research workspace, every broken/weak/unformalized theorem identified, and the exact repairs verified in **Lean 4** (zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`) and **certified Arb ball arithmetic (`python-flint`)**.

---

## 1. Baseline Verification Status (Before Repairs)

| Suite / Package | Status | Notes |
|---|---|---|
| All 6 existing Lean 4 projects (`BNA_Final_Package/lean`, `universal_thz_limit/lean`, `cross_material/lean`, `constrained_passivity/lean`, `isolated_bna/lean`, `lean`) | **PASS** | Zero `sorry`, standard axioms only |
| `BNA_Complete_Handoff_2026-12-03/verify_handoff.py` (with venv) | **10/10 PASS** | 1,099 numbers matched; LaTeX builds cleanly |
| `theory_chi2_bounds/verify_controls.py` | **PASS** | All controls 1–3 pass (107.4 s); `strip_sup` box-constraint verified (`0.2079002079` at `(1, 1)`) |
| Root verification scripts (`verify_dg_identifiability.py`, `verify_endpoints_and_dg.py`, `verify_referee.py`, `verify_spectral_heat_bound.py`, `verify_bna_frontier.py`, `verify_frontier_audit.py`) | **PASS** | All assertions pass |
| `BNA_Final_Package/code/check_paper_numbers.py` | **PASS** | 788 macros, 47 quoted values, 40 register values, 75 answer-sheet values |

---

## 2. Broken, Weak, or Unformalized Theorems Found & Fixed

### Fix 1: Disproved Continuous Out-of-Band Lower Bound & Wrong Static Permittivity Formula (`constrained_passivity/`)
* **What was broken:**
  1. The fixed-grid LP (`3.0144` for 300 K $c$-axis at $\gamma = 0.05\text{ THz}$) was **disproved** by the 72-pole continuous passive counterexample (`BNA_Handoff_Verification_2026-12-03/check_bound_witness.py`: `3.011852060494 < 3.0144`, max residual `2.499995 < 2.5`). The Dec 3 handoff downgraded the claim to `[M]` and wrote *"A certified bound needs a dual certificate that holds for all pole frequencies. This certificate is not available `[U]`."*
  2. `calibrated_diagnostic.py` computed `total_static_eps = 1.0 + np.sum(w)`, which omits the exact finite-$\gamma$ zero-frequency Lorentz factor $K(0; t) = t^2 / (t^2 + \gamma^2)$ (overestimating $\varepsilon(0)$ by ~`0.0012`).
* **How we fixed it (now rock-solid `[P]`):**
  1. Built **`constrained_passivity/certify_oob_continuous.py`**: solves the semi-infinite dual LP via cutting-plane exchange and **certifies the dual response $\Psi(s)$ over the entire compactified continuum $s = t^2 / (1 + t^2) \in [0, 1]$** (covering ALL $t \in [0, \infty]$ with zero tail truncation!) using centered-form Arb ball arithmetic (`python-flint`).
  2. Fixed `total_static_eps` in `constrained_passivity/calibrated_diagnostic.py` to use the exact static kernel $t^2 / (t^2 + \gamma^2)$.
  3. **Formalized the semi-infinite weak-duality theorem and compactification identity in Lean 4** (`constrained_passivity/lean/AuditFixes.lean`: `compactification_identity`, `dual_box_lower`, `continuous_passivity_weak_duality`).
* **Certified Continuous Bounds ($\gamma = 0.05\text{ THz}$, $z_{\mathrm{tol}} = 2.5$, valid for ALL nonnegative Borel measures $\mu$ on $[0, \infty)$ and ALL $\varepsilon_\infty \ge 1$):**
  * **BNA $c$-axis 300 K:** $\Delta\varepsilon_{\mathrm{out}}(>1.9\text{ THz}) \in [\mathbf{3.011741}, 3.011941]$ (gap $1.99\times 10^{-4}$; rigorously $\le$ 72-pole witness `3.011852`!), $\varepsilon(0) \in [\mathbf{4.246966}, 4.247035]$ (gap $6.91\times 10^{-5}$; rigorously $\le$ static witness `4.247987`!).
  * **BNA $c$-axis 80 K:** $\Delta\varepsilon_{\mathrm{out}}(>1.9\text{ THz}) \in [\mathbf{3.301774}, 3.301860]$ (gap $8.59\times 10^{-5}$), $\varepsilon(0) \in [\mathbf{4.466620}, 4.466686]$ (gap $6.61\times 10^{-5}$).
  * **BNA $a$-axis 300 K:** $\Delta\varepsilon_{\mathrm{out}}(>1.9\text{ THz}) \in [\mathbf{1.744330}, 1.744397]$ (gap $6.72\times 10^{-5}$), $\varepsilon(0) \in [\mathbf{3.015845}, 3.015888]$ (gap $4.25\times 10^{-5}$).

### Fix 2: Heuristic Nelder–Mead Global Supremum in Theorem A (`tightness/m_const.py`)
* **What was weak:** Theorem A was tagged `[P]`, yet `tightness/m_const.py` only ran local Nelder–Mead from 24 starting points—providing no proof of the global supremum over $(x, \Lambda) \in (0, \infty)^2$.
* **How we fixed it (now rock-solid `[P]`):**
  * Built **`tightness/certify_global_constants.py`** using exact 133-bit Arb ball arithmetic (`arb.ei()` for $G(x, L) = \frac{e^{-(L+1/x)}}{x}(\operatorname{Ei}(L+1/x) - \operatorname{Ei}(1/x))$ + centered-form gradients + 4 analytic tail exclusions covering $x \le 0.20$, $L \le 0.25$, $L \ge 5.0$, and $x \ge 260$):
    * **Theorem A:** $m \in [\mathbf{0.2054008397367}, \mathbf{0.2054008397370}]$ (width $2.40\times 10^{-13}$, 15,718 Arb boxes) globally over ALL $(x, L) \in (0, \infty)^2$.
    * **Theorem $A_N$:** $L^* \in [1.256431208626, 1.256431208626]$, $\Phi_\infty \in [\mathbf{0.407264377589}, \mathbf{0.407264377589}]$ globally for all $L > 0$.
    * **Single-pass Cavity ($\beta = 0$):** $y^* \in [3.9215536346, 3.9215536346]$, $C_{\mathrm{cav}} \in [\mathbf{0.323805118946}, \mathbf{0.323805118946}]$ globally for all $y > 0$.

### Fix 3: Broken JAX Dependency & Rounding Margin in Theorem C Verifier (`tightness/dual_verify.py`, `tightness/dual_split_verify.py`)
* **What was broken:** `dual_split_verify.py` (a pure-NumPy verifier) crashed with `ModuleNotFoundError: No module named 'jax'` due to importing constants from `dual_cert.py` and `dual_split.py`; line 62 also lacked `*UP` on the `extra` term before adding inside `Dmax`.
* **How we fixed it:** Decoupled pure-NumPy grid/range constants in `dual_verify.py` and `dual_split_verify.py`, added `*UP` on line 62, and independently re-verified all 65 cells × 11 ranges (`THEOREM C (tightened) constant: Phi <= 0.248893`).

### Fix 4: Missing Lean 4 Formalizations (`constrained_passivity/lean/AuditFixes.lean`)
* Closed the Lean formalization gaps noted in Section 8.2 of the Dec 3 report by proving **11 new theorems** (zero `sorry`, standard axioms only, `lake build` exit 0):
  1. `compactification_identity` — exact rational compactification $s = t^2 / (1 + t^2)$
  2. `dual_box_lower` — pointwise box-duality lower bound
  3. `continuous_passivity_weak_duality` — semi-infinite weak duality for any nonnegative Borel measure $\mu$ on $\mathbb{R}$
  4. `theoremC_endpoint_max` — exact endpoint maximum of $2(\alpha E + \beta)^2 / E$ on $[a, b]$
  5. `theoremC_bootstrap_tail` — large-$E_0$ bootstrap tail bound $\Phi \le (1/\sqrt{E_m} + \sqrt{2}D_m/\sqrt{E_0})^2$
  6. `theoremC_weak_duality` — integration-by-parts weak duality for $E' = -q$
  7. `theoremAN_optimal_value` — $(1 - e^{-L^*})^2/L^* = 4L^*/(1 + 2L^*)^2$ at $e^{L^*} = 1 + 2L^*$
  8. `theoremAN_stage_bound` — Chebyshev + Cauchy–Schwarz stage bound
  9. `agler_exact_relaxation` — exact Schur–Agler relaxation lemma via Mathlib's Schur product theorem (`Matrix.PosSemidef.hadamard`)
  10. `agler_dual_lower_bound` — certified Schur–Agler dual lower bound
  11. `general_pPA_floor` — general $p$-photon loss interpolation floor $\alpha I + g I^p \ge b_p I^2$ for arbitrary real $p > 2$
