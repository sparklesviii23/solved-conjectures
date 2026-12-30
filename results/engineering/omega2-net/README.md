# Ω²-Net — Double-Sided Capped Sinkhorn Transport & Exact $10^{30}$ Integer Interval Proof

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → **[5. Ω²-Net](README.md)** → [6. Ξ-Net](../xi-net/README.md) → [7. Σ-Net](../sigma-net/README.md) → [8. Θ-Net (v1.0)](../theta-net/README.md)

[Complete Evaluation Report](RESULTS_OMEGA2_COMPLETE.md) · [Phase 1 Preflight Report](RESULTS_OMEGA2.md) · [Mathematical Proof & Interval Certificate](MATHEMATICS_OMEGA2.md) · [Research Log](research.md) · [Handoff](handoff.md)

---

## 1. Scientific Role and Key Mathematical Discovery

**Ω²-Net** tested two hypotheses following [`Ω-Net`](../omega-net/README.md):

1. Can **strict `< 10 ppm` cross-hardware parity** be achieved across *every* initialized and fitted comparison on all five execution paths (`PyTorch CPU`, `MLX CPU`, `M4 Pro Metal`, `NVIDIA L4`, and `NVIDIA A100 80 GB`), eliminating `Ω-Net`'s remaining `13.64 ppm` fitted CPU exceedance?
2. Can low-rank **4-round Sinkhorn valence scaling** enforce a `0.5` marginal pairing capacity per site to recover long-range `R1` contacts while keeping memory linear through $N = 65,536$?

### Discovery: Exact Integer Counterexample to 4-Step Sinkhorn Capacity Bounds

Before any benchmark run was allowed to launch, Phase 1 preflight discovered a mathematical contradiction in 4-round Sinkhorn scaling. On an explicit 16-site nonnegative rank-8 kernel $K = A B^\top$ with uniform target capacity $u_i = 0.5$, four alternating Sinkhorn updates followed by symmetrization $S = \tfrac{1}{2}(Z + Z^\top)$ **violate the capacity bound** at zero-based row `6`:

- **Exact $10^{30}$-scale integer interval proof ([`MATHEMATICS_OMEGA2.md`](MATHEMATICS_OMEGA2.md), [`tests/test_certificate.py`](tests/test_certificate.py)):** Using rational integer bounds with denominator $2 \times 10^{90}$ (zero floating-point rounding), row `6` is certified strictly above `0.51984365 > 0.5` across every execution path (`0.519844` in `FP32`).
- **Linear-time symmetric resolution:** Applying the double-sided diagonal projection

  $$S' = T S T, \qquad T = \operatorname{diag}(t), \qquad t_i = \min\left(1,\ \frac{u_i}{\sum_j S_{ij} + 10^{-8}}\right),$$

  acts directly on the low-rank factors ($T A$, $T B$) in $\Theta(N)$ time, preserves symmetry and nonnegativity, agrees with explicit dense projection within `4.66 × 10^-8`, and is certified via integer intervals at denominator $2 \times 10^{150}$ to obey $\sum_j S'_{ij} \le 0.48420436 \le 0.5$. This exact integer certificate became a permanent fixture of [`Ξ-Net`](../xi-net/README.md), [`Σ-Net`](../sigma-net/README.md), and [`Θ-Net`](../theta-net/README.md).

---

## 2. Locked Multi-Hardware Results (`M4 Pro`, `L4`, `A100 80 GB`)

| Evaluation | Result | Verdict & Takeaway |
|---|---|---|
| **Initialized Cross-Device Parity** (`5` backends vs. Metal) | **`18 / 18 PASS`** (`max 7.40 ppm`) | **PASS** — bit-identical repeats on all `5` paths |
| **Fitted Cross-Device Parity** (`5` backends vs. Metal) | **`18 / 18 PASS`** (`max 7.54 ppm`) | **PASS** — resolved `Ω-Net`'s fitted CPU parity miss |
| **Capped Sinkhorn Dense Agreement** | **`2.08–4.66 × 10^-8`** (`cap 0.484204`) | **PASS** — integer-certified `< 0.5` |
| **`L4` Peak Training Memory (`Benchmark A`)** | **`306.5 MiB`** (`501.1 MiB` on `M4 Pro`) | **PASS** — lowest `L4` memory in the lineage up to `Ω²-Net` |
| **`A100 80 GB` Scaling** | **`N = 65,536`** (`M4 Pro` `32,768` in `1.668 s`) | **PASS** — `3.58×` faster at `32,768` on `M4 Pro` than `Ω-Net` (`5.968 s`) |
| **Deliberate Record Corruptions Rejected** | **`11 / 11` rejected** (`663 / 663` protected files intact) | **PASS** |
| **`Benchmark A` RMSD** (`M4 Pro` / `L4`) | `4.6993 Å` / `4.640 Å` (vs. `Pairmixer` `4.442` / `4.303`) | **FAIL** — simplifying out triangle contractions hurt 3D accuracy |
| **`10D Falsifier D` Error** (`M4 Pro`) | `0.36617` (`D1` PASS, `D2` FAIL, `D3` PASS) | **FAIL** — dropping spectral eigen-initialization degraded 10D projection |
| **`R2` Public `QM9` Rigid RMSD** | `1.287 Å` | Regressed relative to `Ω-Net` (`1.150 Å`) |
| **`R1` Long-Range Contacts** (`3` seeds) | **`0 / 52` each seed** | **FAIL** — Sinkhorn valence transport alone cannot replace secondary-structure topology |

![Ω²-Net Benchmark A and Falsifier D](figures/omega2_benchmark_light.png)
*Plate 1 — `Benchmark A` and `10D Falsifier D` evaluation. Formats: [Light PNG](figures/omega2_benchmark_light.png) · [Dark PNG](figures/omega2_benchmark_dark.png) · [Vector PDF](figures/omega2_benchmark_light.pdf).*

![Ω²-Net Public R1 and R2 Geometry](figures/omega2_public_light.png)
*Plate 2 — Public `R1` and `R2` benchmarks. Formats: [Light PNG](figures/omega2_public_light.png) · [Dark PNG](figures/omega2_public_dark.png) · [Vector PDF](figures/omega2_public_light.pdf).*

![Ω²-Net Scaling to N = 65,536](figures/omega2_scaling_light.png)
*Plate 3 — Multi-device scaling through $N = 65,536$. Formats: [Light PNG](figures/omega2_scaling_light.png) · [Dark PNG](figures/omega2_scaling_dark.png) · [Vector PDF](figures/omega2_scaling_light.pdf).*

![Ω²-Net Parity and Systems Diagnostics](figures/omega2_systems_light.png)
*Plate 4 — Five-backend numerical parity and memory profile. Formats: [Light PNG](figures/omega2_systems_light.png) · [Dark PNG](figures/omega2_systems_dark.png) · [Vector PDF](figures/omega2_systems_light.pdf).*

---

## 3. What Ω²-Net Taught Us (Negative Results & Next Steps)

Ω²-Net permanently solved the **five-backend `< 10 ppm` fitted gradient parity problem** and the **exact capped Sinkhorn factorization**, while cutting `M4 Pro` $N = 32,768$ latency from `5.97 s` to `1.67 s`. Equally important, its negative results proved two clear lessons:

1. **You cannot drop restricted triangle contractions or spectral seeding** without losing `0.28 Å` on `Benchmark A` and `0.11` on `Falsifier D`.
2. **A fresh `R1-Holdout` split without historical overlap was impossible in the 257-chain archive** under the `<= 40%` sequence-identity rule (leading to the explicit stratified `R1-Scratch` design in [`Ξ-Net`](../xi-net/README.md), [`Σ-Net`](../sigma-net/README.md), and [`Θ-Net`](../theta-net/README.md)).

---

## 4. Verification

```bash
cd results/engineering/omega2-net
shasum -a 256 -c RELEASE.sha256
PYTHONPATH=scripts:src:base/src:base/protocol python3 -B -m pytest -p no:cacheprovider -q tests/test_certificate.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
