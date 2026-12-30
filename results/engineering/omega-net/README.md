# Ω-Net — Dyadic Common-Grid Arithmetic, Reversible Integer Shears & Clifford Orientation

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → **[4. Ω-Net](README.md)** → [5. Ω²-Net](../omega2-net/README.md) → [6. Ξ-Net](../xi-net/README.md) → [7. Σ-Net](../sigma-net/README.md) → [8. Θ-Net (v1.0)](../theta-net/README.md)

[Full Results & 57 Verdicts (`47/57 PASS`)](RESULTS_OMEGA.md) · [Mathematical Specification](MATHEMATICS.md) · [Research Log](research.md) · [Handoff](handoff.md) · [Installable Wheel (`v0.1.2`)](dist/omega_net_geometry-0.1.2-py3-none-any.whl)

---

## 1. Why Ω-Net Was Built After KBC-Net

When [`KBC-Net`](../kbc-net/README.md) was ported from Apple Silicon (`MLX`) to NVIDIA GPUs (`PyTorch CUDA` on `L4` and `A100`), four concrete problems surfaced:

1. **Cross-device FP32 gradient drift (`0.202` relative error in `KBC-Net`):** Regularized $8 \times 8$ pivot matrix inversion via standard normal equations amplified `float32` rounding differences, and non-associative GPU thread reductions caused repeated runs to diverge.
2. **Small-graph memory & accuracy overhead:** On small molecules (`R2` `QM9`, $N = 16..24$) and medium graphs on `L4`, `KBC-Net` spent `4,951 MiB` of training memory and `412.48 ms` per `R2` step (`1.608 Å` RMSD vs. `1.198 Å` for `Dense`).
3. **Mirror-reflection ambiguity:** Pure pairwise distance losses are invariant under improper reflections ($\det R = -1$), causing ~50% mirror inversions on chiral 3D targets.
4. **Zero long-range `R1` chain contact recovery (`0 / 52`).**

**Ω-Net** introduced four mathematical components to address problems 1–3 across five execution paths (`PyTorch CPU`, `MLX CPU`, `M4 Pro Metal`, `NVIDIA L4`, and `NVIDIA A100 80 GB`), while exposing the remaining structural cause of problem 4:

| Metric | [`KBC-Net`](../kbc-net/README.md) | **Ω-Net** | Verdict / Notes |
|---|---:|---:|---|
| **Cross-GPU FP32 Parity** (`12` init + `12` fitted checks) | `0.20205` grad (**FAIL**) | **`2.35 ppm` out / `8.21 ppm` grad** | **PASS** (`1` fitted CPU check `13.64 ppm` > `10 ppm`) |
| **`Benchmark A` RMSD** (`M4 Pro` / `L4`, `3` seeds) | `4.5097` / `4.6040` | **`4.4199`** / **`4.4139`** | Beats `Pairmixer` (`4.4416`) on `M4 Pro`; trails `4.3025` on `L4` |
| **`L4` Peak Training Memory on `A`** | `4,951 MiB` | **`323.05 MiB`** | **`15.3×` memory reduction** |
| **`R1` Public 4-Symbol Chains** (`L4` proper RMSD) | `18.959 Å` | **`15.642 Å`** | **PASS** (`-3.32 Å` vs. `KBC-Net`, beats `Pairmixer` `16.705 Å`) |
| **`R2` Public `QM9` Molecules** (`L4` proper RMSD / step time) | `1.608 Å` / `412.48 ms` | **`1.150 Å`** / **`7.04 ms`** | **PASS** (`58.6×` faster step; beats `Dense` `1.198 Å`) |
| **`A100 80 GB` Forward Scaling** | `65,536` sites (`13.22 GB`) | **`65,536` sites (`2.887 s`, `14.53 GB`)** | **PASS** |
| **`R1` Long-Range Contacts** (`< 8.0 Å`, $\|i - j\| \ge 12$) | `0 / 52` | `0 / 52` (`47 / 57` primary criteria PASS) | **FAIL** — motivated [`Ω²-Net`](../omega2-net/README.md) & [`Σ-Net`](../sigma-net/README.md) |

---

## 2. Core Mathematical Components

1. **Exact Identity Quotient at Small Order & Bipartite Sheaf Above Cutoff ([`src/omega/pairs.py`](src/omega/pairs.py)):** Eliminates pivot approximation overhead on small graphs (`R2` molecules) while preserving $\Theta(N)$ directional cross + reciprocal neighbor storage up to $N = 65,536$.
2. **Augmented Householder QR & $O(N)$ Tridiagonal-Woodbury Preconditioner ([`src/omega/linalg.py`](src/omega/linalg.py)):** Replaces normal-equation inversion $(W^\top W + \lambda I)^{-1} W^\top$ with explicit Householder reflectors on $\bigl(\begin{smallmatrix} W \\ \sqrt{\lambda} I \end{smallmatrix}\bigr)$, cutting condition-number squaring in `FP32`, paired with cyclic tridiagonal + low-rank Woodbury solves along chain backbones.
3. **30-Bit Dyadic Common-Grid Reductions & Reversible $\mathbb{Z}/2^{64}\mathbb{Z}$ Shears ([`src/omega/dyadic.py`](src/omega/dyadic.py), [`src/omega/flow.py`](src/omega/flow.py)):** Maps block values onto a shared dyadic integer lattice so thread reductions commute identically across `Metal` and `CUDA`, and executes algebraically invertible integer shear couplings. A separate post-benchmark full-exponent arithmetic revision (`v0.1.2` wheel in `dist/` and [`precision/`](precision/)) additionally resolves subnormal underflow across all **`85 / 85` tests on all `5` execution paths**.
4. **Oriented Clifford Volume & Covalent Stress Refinement ([`src/omega/conformal.py`](src/omega/conformal.py), [`src/omega/geometry.py`](src/omega/geometry.py)):** Evaluates signed tetrahedral volumes to distinguish proper $\mathrm{SO}(3)$ conformations from mirror reflections while excluding bonded pairs from steric repulsion.

![Ω-Net Benchmark Accuracy](figures/omega_benchmark_light.png)
*Plate 1 — `Benchmark A` and `10D Falsifier D` results. Formats: [Light PNG](figures/omega_benchmark_light.png) · [Dark PNG](figures/omega_benchmark_dark.png) · [Vector PDF](figures/omega_benchmark_light.pdf).*

![Ω-Net Public R1 and R2 Geometry](figures/omega_public_light.png)
*Plate 2 — Public `R1` and `R2` 3D geometry results. Formats: [Light PNG](figures/omega_public_light.png) · [Dark PNG](figures/omega_public_dark.png) · [Vector PDF](figures/omega_public_light.pdf).*

![Ω-Net Scaling to N = 65,536](figures/omega_scaling_light.png)
*Plate 3 — Cross-hardware scaling through $N = 65,536$. Formats: [Light PNG](figures/omega_scaling_light.png) · [Dark PNG](figures/omega_scaling_dark.png) · [Vector PDF](figures/omega_scaling_light.pdf).*

![Ω-Net Cross-Hardware Parity and Memory](figures/omega_systems_light.png)
*Plate 4 — Cross-device parity and training memory. Formats: [Light PNG](figures/omega_systems_light.png) · [Dark PNG](figures/omega_systems_dark.png) · [Vector PDF](figures/omega_systems_light.pdf).*

---

## 3. Limitations That Motivated Ω²-Net and Σ-Net

- **Zero `R1` tertiary contact hits (`0 / 52` per seed):** Even a separate post-run range study (`799 / 637 / 411` calls) recovered `0` hits because simple pairwise features without cooperative secondary-structure pairing or valence caps assigned noisy short-range affinities across incompatible strand sites.
- **One fitted CPU readout gradient (`13.64 ppm` vs. `10.0 ppm` gate)** and **`Falsifier D` drift (`0.25549` vs. `0.24028` for `KBC-Net`)**.

---

## 4. Verification and Standalone Replay

Verify all file digests and run the local CPU test, parity replay, and fitted example prediction without external cloud access or raw training `.pkl` archives:

```bash
cd results/engineering/omega-net
shasum -a 256 -c RELEASE.sha256

export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=src:protocol
export OMP_NUM_THREADS=2
export OPENBLAS_NUM_THREADS=1
python3 scripts/lock.py check
python3 -m pytest -q --engine cpu
python3 scripts/replay.py --engine cpu
python3 scripts/verify.py
python3 scripts/check_example.py
```

When verifying against the raw split archives in [`../kbc-net`](../kbc-net/README.md), set `export OMEGA_INPUT=../kbc-net/data/jobs`.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
