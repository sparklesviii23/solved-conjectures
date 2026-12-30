# Σ-Net — Sub-Millisecond C++ Stack Partition, Fatgraph Dual-Cut Cohomology & 4-Sheet Rigid Cylinder Origami

**Vlad-Andrei Pomirleanu** · `(c) 2026 Vlad-Andrei Pomirleanu`

**Architecture Lineage:** [1. PlanarTriMul](../planar-trimul/README.md) → [2. GMT-v1 & BMH-Net](../gauge-multipole-tensor/README.md) → [3. KBC-Net](../kbc-net/README.md) → [4. Ω-Net](../omega-net/README.md) → [5. Ω²-Net](../omega2-net/README.md) → [6. Ξ-Net](../xi-net/README.md) → **[7. Σ-Net](README.md)** → [8. Θ-Net (v1.0)](../theta-net/README.md)

[Full Results & Decision Table (`11 PASS / 8 FAIL`)](RESULTS_SIGMA.md) · [Mathematical Specification](MATHEMATICS_SIGMA.md) · [Research & Contact Autopsy](research.md) · [Handoff](handoff.md) · [Pre-Run Lock (`190` files)](results/sigma_code_lock/sha256_before_runs.txt)

---

## 1. Role in the Architecture Progression

**Σ-Net** (`749,184` neural parameters) unified the numerical strengths of [`Ω-Net`](../omega-net/README.md), [`Ω²-Net`](../omega2-net/README.md), and [`Ξ-Net`](../xi-net/README.md) into a **100% local `$0.00` Apple M4 Pro** evaluation (`50` isolated jobs across `Benchmark A`, `10D Falsifier D`, `R1`, `R1-Scratch`, `R2`, and scaling to $N = 32,768$), while introducing the first explicit polymer topology and rigid-helix mechanics engine in the lineage:

1. **Sub-millisecond compiled C++ cooperative stack partition ([`src/sigma/partition.cpp`](src/sigma/partition.cpp), `native/partition.dylib`):** Computes base-stacking partition functions and planar skeletons in `0.66–0.80 ms` (`< 3.0 ms` gate), verified against exhaustive enumeration across `11` tests.
2. **Planar fatgraph boundary faces & unimodular dual-cut cohomology ([`src/sigma/ribbon.py`](src/sigma/ribbon.py)):** Decomposes secondary-structure skeletons into directed ribbon cycles and an exact dual-cut basis ($B R^\top = I_m$).
3. **Four-sheet rigid Cayley cylinder origami ([`src/sigma/origami.py`](src/sigma/origami.py)):** Fits rigid helical cylinders to duplex stems and relaxes `4` candidate contact sheets (`0..3` active disjoint tertiary constraints) using skew-symmetric Cayley rotations ($\det R = +1$, preserving internal cylinder distances to `< 7.73 × 10^-6 Å`).
4. **Four-frame shrunk covariance majorization (`Falsifier D`)** & **exact 30-bit dyadic common-grid arithmetic** (`16,777,214` signed nonzero `binary32` subnormals verified with `0` bit errors across `M4 Pro Metal`, `MLX CPU`, and `PyTorch CPU`).

---

## 2. Locked Apple M4 Pro Results (`11 PASS`, `8 FAIL`)

| Benchmark | Σ-Net Result | Rank / Comparison | Verdict |
|---|---:|---|---|
| **`10D Falsifier D`** (rel. distance error) | **`0.232112 ± 0.000192`** | **`#1` of `10`** (`0` rank-5 floor violations; beat `Ξ-Net` `0.23365`) | **PASS** |
| **`Benchmark A`** (3D RMSD / agreement) | `4.420723 ± 0.025032 Å` / **`0.485638`** | **`#2` of `10`** on RMSD (missed `Ω-Net` `4.419874` by `+0.000849 Å`!) | **FAIL** RMSD / **PASS** agr |
| **`R1` Public 4-Symbol Chains** (proper RMSD / agr) | **`15.4395 ± 0.0492 Å`** / **`0.4791`** | **`#1` of `4`** (`15.69%` reflections; beat `Ω-Net` `15.678 Å` & `Pairmixer` `16.720 Å`) | **PASS** |
| **`R2` Public `QM9` Molecules** (proper RMSD / bond MAE) | **`1.17827 ± 0.0042 Å`** / **`0.01460 Å`** | **`#1` of `4`** (`19×` lower bond error than `Dense` `0.2785 Å`) | **PASS** |
| **Scaling at $N = 32,768$** (forward / full step) | **`713.27 ms`** / **`2,477.77 ms` (`7.395 GB`)** | Linear slopes `1.0565` (fwd) and `1.0001` (step) | **PASS** |
| **Cross-Backend Parity & Replay** | **`2.58 ppm` out / `7.78 ppm` grad** | **`492 / 492` tests**, `7,851 / 7,851` reproduced predictions, `65 / 65` corruptions rejected | **PASS** |
| **`R1` & `R1-Scratch` Long-Range Contacts** | **`0 / 52` on `R1`**; `5` vs. `9.31` uniform on `Scratch` | `10` true `R1` pairs reached shortlist per seed, `0` survived disjoint selection | **FAIL** |

![Σ-Net 10-Architecture Accuracy and Speed](figures/sigma_unified_light.png)
*Plate 1 — Ten-architecture `Benchmark A` and `10D Falsifier D` summary. Formats: [Light PNG](figures/sigma_unified_light.png) · [Dark PNG](figures/sigma_unified_dark.png) · [Vector PDF](figures/sigma_unified_light.pdf).*

![Σ-Net Ribbon Geometry and Contact Audit](figures/sigma_geometry_light.png)
*Plate 2 — Fatgraph ribbon cohomology, 4-sheet hinge test, and contact shortlist audit. Formats: [Light PNG](figures/sigma_geometry_light.png) · [Dark PNG](figures/sigma_geometry_dark.png) · [Vector PDF](figures/sigma_geometry_light.pdf).*

![Σ-Net Public R1, R1-Scratch, and R2 Benchmarks](figures/sigma_public_light.png)
*Plate 3 — Symmetric 60-second public 3D geometry benchmarks. Formats: [Light PNG](figures/sigma_public_light.png) · [Dark PNG](figures/sigma_public_dark.png) · [Vector PDF](figures/sigma_public_light.pdf).*

![Σ-Net Linear Scaling and Subnormal Parity](figures/sigma_scaling_light.png)
*Plate 4 — Linear scaling through $N = 32,768$ and `16,777,214`-subnormal cross-backend parity. Formats: [Light PNG](figures/sigma_scaling_light.png) · [Dark PNG](figures/sigma_scaling_dark.png) · [Vector PDF](figures/sigma_scaling_light.pdf).*

---

## 3. Exact Diagnostic Autopsy That Led to Θ-Net

Σ-Net came within `0.00085 Å` of simultaneous `#1` rank on `A` and `D`, and took `#1` on `R1` RMSD and `R2` RMSD/bond MAE. Auditing why `10` true `R1` contacts per seed entered Σ-Net's candidate shortlist yet `0` survived into the final 3D coordinates ([`research.md`](research.md)) uncovered four concrete mathematical bottlenecks, each resolved in [`../theta-net`](../theta-net/README.md):

1. **Planar (`genus = 0`) face filtering banned stem-to-stem contacts** (`~50%` of real 3D tertiary contacts).
2. **Pulling unshifted antiparallel duplex centers (`15.15 Å` wide) toward `5.8 Å`** fought helical geometry instead of targeting chiral $5'$ half-pitch major-groove crossings (`< 8.0 Å`) and flush $\mathrm{SE}(3)$ coaxial stem welds (`5.90 Å`).
3. **Disjoint single-edge selection** discarded shared-vertex 2D contact plaques.
4. **Sixty of the `64` sequence modes** were deterministic discrete-cosine waves rather than sequence-dependent thermodynamic fluctuations.

---

## 4. Verification

```bash
cd results/engineering/sigma-net
shasum -a 256 -c RELEASE.sha256

PYTHONPATH=scripts:src:core/src:core/protocol:controls:analysis python3 -B -m pytest -q core/tests tests/test_certificate.py tests/test_partition.py tests/test_ribbon.py tests/test_mechanics.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
