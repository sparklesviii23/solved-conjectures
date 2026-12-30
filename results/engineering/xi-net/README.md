# Ξ-Net — Semidirect Nilpotent Jet Ring, Sub-Second $N = 32,768$ Scaling & Falsifier D Recovery

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → [5. Ω²-Net](../omega2-net/README.md) → **[6. Ξ-Net](README.md)** → [7. Σ-Net](../sigma-net/README.md) → [8. Θ-Net (v1.0)](../theta-net/README.md)

[Full Results & Closeout Report](RESULTS_XI.md) · [Mathematical Specification](MATHEMATICS_XI.md) · [Experimental Log](research.md) · [Handoff](handoff.md) · [Pre-Run Lock (`158` files)](results/xi_code_lock/sha256_before_runs.txt)

---

## 1. Role in the Architecture Progression

After [`Ω²-Net`](../omega2-net/README.md) regressed on `10D Falsifier D` (`0.3662`) while achieving `< 10 ppm` five-backend parity, **Ξ-Net** (`748,797` trainable parameters) introduced a rank-16 semidirect nilpotent jet pair algebra (`4` rank-16 input outer-product blocks, bidirectional sparse triangle contractions, and an observation-only orthogonal basis for rank-deficient inputs) together with the length-stratified `R1-Scratch` partition (`21` distinct test sequences across all four length strata, `<= 40%` cross-split identity).

Midway through remote `L4` training, cloud execution was intentionally halted to transition all subsequent research (`Σ-Net` and `Θ-Net`) to **100% local `$0.00` Apple M4 Pro execution**. Rather than discarding or altering partial runs, a dedicated [`closeout/verify_stopped.py`](closeout/verify_stopped.py) verifier sealed the completed Phase 1 five-backend checks and all completed local `M4 Pro` benchmarks (`Benchmark A`, `10D Falsifier D`, and full `N = 256 .. 32,768` forward + optimizer scaling) while marking unreturned remote jobs explicitly as `unexecuted (stopped by user)`.

### Summary of Completed Results

| Evaluation | Ξ-Net Result | Comparison / Verdict |
|---|---|---|
| **Phase 1 Unit & Algebra Suite** (`5` backends) | **`125 / 125 PASS` per backend** | **PASS** — `36 / 36` primary + `12 / 12` supplementary `< 10 ppm` parity cases |
| **Deliberate Record Corruptions Rejected** | **`29 / 29` rejected** | **PASS** — `663` historical + `487` `Ω²-Net` + `158` `Ξ-Net` lock hashes intact |
| **`M4 Pro` `10D Falsifier D`** (`3` seeds, `300 s` each) | **`0.23365 ± 0.00010`** | **PASS (`4 / 4` D gates)** — new best at the time (beat `KBC-Net` `0.24028` & `Ω²-Net` `0.36617`) |
| **`M4 Pro` Scaling at $N = 32,768$** | **`964.67 ms` forward** (`2.85 GB`) | **PASS** — first model in the lineage under `1.0 s` at $N = 32,768$ with `3.95 s` (`8.49 GB`) full optimizer updates |
| **`M4 Pro` Peak Training Memory on `A`** | **`267.93 MiB`** (`32.49 ms` / step) | **`11.2×` lower memory** and **`5.3×` faster updates** than `KBC-Net` (`3,000 MiB`, `171.1 ms`) |
| **`M4 Pro` `Benchmark A` Accuracy** (`3` seeds, `600 s` each) | `4.8452 ± 0.1326 Å` (`0.4242` agr) | **FAIL (`0 / 3` A gates)** — splitting `~749k` parameters across multi-component jet channels starved `A` |

---

## 2. Figures

![Ξ-Net Scaling to N = 32,768](figures/fig1_xi_scaling_light.png)
*Plate 1 — `M4 Pro` forward and full-step scaling through $N = 32,768$. Formats: [Light PNG](figures/fig1_xi_scaling_light.png) · [Dark PNG](figures/fig1_xi_scaling_dark.png) · [Vector PDF](figures/fig1_xi_scaling_light.pdf).*

![Ξ-Net Benchmark A and 10D Falsifier D](figures/fig2_xi_benchA_falsifier_light.png)
*Plate 2 — `Benchmark A` and `10D Falsifier D` evaluation across 9 architectures. Formats: [Light PNG](figures/fig2_xi_benchA_falsifier_light.png) · [Dark PNG](figures/fig2_xi_benchA_falsifier_dark.png) · [Vector PDF](figures/fig2_xi_benchA_falsifier_light.pdf).*

![Ξ-Net Public Split Audit](figures/fig3_xi_public_rna_qm9_light.png)
*Plate 3 — Public benchmark baselines and `R1-Scratch` length-stratified split audit (`unexecuted` cloud slots marked explicitly). Formats: [Light PNG](figures/fig3_xi_public_rna_qm9_light.png) · [Dark PNG](figures/fig3_xi_public_rna_qm9_dark.png) · [Vector PDF](figures/fig3_xi_public_rna_qm9_light.pdf).*

![Ξ-Net Parity and Ablation Diagnostics](figures/fig4_xi_ablations_parity_light.png)
*Plate 4 — Cross-backend numerical parity (`36 / 36` primary + `12 / 12` supplementary checks). Formats: [Light PNG](figures/fig4_xi_ablations_parity_light.png) · [Dark PNG](figures/fig4_xi_ablations_parity_dark.png) · [Vector PDF](figures/fig4_xi_ablations_parity_light.pdf).*

---

## 3. What Ξ-Net Taught Us for Σ-Net and Θ-Net

1. **Observation-derived shrunk covariance majorization solved `10D Falsifier D` (`0.23365`)**, and compact 32-slot reversible updates unlocked **full supervised Adam + EMA training at $N = 32,768$ on a 24 GB MacBook (`8.49 GB`, `3.95 s`)**.
2. **Parameter starvation on `Benchmark A` (`4.8452 Å`):** Partitioning a fixed `749k`-parameter budget into nilpotent jet derivatives left too little width per channel for noisy 3D ensemble triangulation. Consolidating all `64` channels back into one unified reversible sheaf immediately restored `4.4207 Å` in [`Σ-Net`](../sigma-net/README.md) and **`4.2661 Å` (`#1` of `11`)** in [`Θ-Net`](../theta-net/README.md).

---

## 4. Verification

```bash
cd results/engineering/xi-net
shasum -a 256 -c RELEASE.sha256

export PYTHONPATH="$PWD/scripts:$PWD/src:$PWD/base/src:$PWD/base/protocol:$PWD/controls:$PWD/analysis"
export OMEGA_INPUT="$PWD/../kbc-net/data/jobs"
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m pytest -p no:cacheprovider -q base/tests --engine cpu
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
