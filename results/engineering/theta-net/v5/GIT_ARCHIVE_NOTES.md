# GitHub Archive Notes (`Θ-Net v5.0` Three-Stage Zero-Solver Release)

`(c) 2026 Vlad-Andrei Pomirleanu`

This directory (`results/engineering/theta-net/v5/`) archives the complete three-stage **`Θ-Net v5`** zero-solver 3D operator study inside the `theta-net` package:

1. **`v5/` (Primary `Θ-Net v5.0`, code package `schur-operator-v3`):** Conservative softened scalar-energy operator (`base = 0`, `controls = 0`, `dense_threshold = 0`, `750,657` parameters, `4,000` matched AdamW updates). Passed `--precheck`, `./verify_release.py --replay` (`414 / 414` identical prediction digests, `0` score discrepancies), and `./verify_published.py` (`297 / 297` verified release files).
   - **`RELEASE.sha256` digest:** `22b05ff5063e5c9415428766ee55a1b28e253c755a3e3736988b1464af8fb053`
2. **`v5/stage2-multipole/` (`Θ-Net v5-Stage2`, code package `schur-operator-v2`):** Pure pivot-only $O(N)$ hierarchical multipole operator fixing the 0-hop trunk, missing all-$N$ gather, and scalar-only dipole loss (`3.107 s` forward and `16.510 s` supervised update at `1,048,576` sites in `258.8 MB` active Metal RAM). Passed `./verify_release.py --replay` (`813 / 813` identical prediction digests) and `./verify_published.py` (`487 / 487` verified files).
   - **`RELEASE.sha256` digest:** `bed013c1baa7749931d9693a4acf3d73748eff4f2e82498e027959fd89368227`
3. **`v5/stage1-bench/` (`Θ-Net v5-Stage1`, code package `schur-operator-bench`):** Initial zero-solver `N2` 3D screened-Coulomb benchmark (`53` double-precision direct-sum targets totaling `1.22 trillion` pair interactions from `N = 256` to `N = 1,048,576`), matched `36`-fit baseline checkpoints (`Dense-TriMul`, `Pairmixer`, `Point-FNO-3D`, `PaiNN`, `GeoLinAttn`, and `v5-Stage1` `SchurOp-v1`), and 8 GB guarded Metal heap probes.
   - **`protocol/inputs.json` digest:** `9221f28ecf96d562009badbc398838fd55688141947fc220c0b4da08483f562c`
   - **`protocol/criteria.json` digest:** `084d9e39a039bac448c4f7a35f7e94d0011643d4ae5efa46acf60464cbe0b832`

---

## Omitted Heavy Binary Artifacts

To keep GitHub repository clones fast (`~22 MB` across all three `v5` stages) while preserving complete mathematical, source-level, and measurement auditability, the following binary blobs are excluded from Git tracking:

- Scratch virtual environments and build directories (`.work/`).
- Binary checkpoint weight arrays, reference target arrays, and held-out prediction dumps (`*.npz` under `checkpoints/`, `targets/`, and `predictions/`).
- Raw binary custody snapshot blobs (`protocol/custody.bin`).

All Python, C++20, and Metal shader sources (`src/`, `native/`, `scripts/`, `tests/`, `presentation/`), pre-run SHA-256 locks and custody manifests (`protocol/*.json`, `RELEASE.sha256`), per-seed fit logs (`results/fits/*/*/*/fit.json`), CSV and JSON evaluation tables (`results/*.csv`, `results/*.json`), pure-vector PDF and 300-DPI PNG plates (`presentation/plates/`), and reports (`README.md`, `RESULTS.md`, `COMPARISONS.md`, `MATHEMATICS.md`, `research.md`, `handoff.md`) are committed in full.

---

## Mandatory Scientific Scope & Limitations

1. **3D coordinate physics vs. 1D sequence folding:** `Θ-Net v5.0` predicts 3D scalar potentials and conservative 3D forces given 3D site positions $\mathbf{x}_i \in \mathbb{R}^3$. It does **not** fold 1D RNA or protein sequences into 3D structures (`R1` zero-MSA RNA tertiary contacts remain `0 / 42` in `v2–v4`).
2. **Streamed `40 Å` spatial ball work vs. pure-pivot `v5-Stage2`:** `v5.0` keeps active Metal memory flat at `642.3 MB` (`0` stored pair matrix) up to `1,048,576` sites, but streams `8` compact ball-overlap spatial channels ($R \le 40\text{ Å}$) across `3×3×3` spatial cells (`30,474` mean candidates/row on `7K00` `142,090` and `58,689` = `5.597%` of $N^2$, `61.54B` directed candidates on `scan_1048576`), taking `18.67–27.20 s` forward at `1.05M` versus `3.107 s` (`258.8 MB` active) for pure pivot-only `v5-Stage2`.
3. **Middle `1,024`-site tier not required:** Controlled ablation `TwoLevelNoMeso-v3-16` (`12` global + `4` leaf pivots, `0` mesoscopic pivots) matched or outperformed 3-tier `v5.0-32` (`0.052393` vs. `0.052494` 16-case potential error; `0.053274` vs. `0.053513` 1M scan force error) in `31%` less scan forward time (`18.67 s` vs. `27.20 s`). Increasing global pivots from `6` to `12` drove the `0.1234 → 0.0533` 1M-scan gain, and development component decomposition (`v5/research.md`) showed the `8` localized spatial channels dominate early readout amplitude.
4. **Approximate finite-step conservation:** Exact $-\nabla_{(\mathbf{x},\boldsymbol{\kappa})}\widehat{E}$ cut mean 16-case finite-difference conservation residual `19×` (`0.86610 → 0.04453` for `v5.0-32`), but discrete `16`-neighbor / deterministic pivot selection and the estimated adjugate $\widehat{\nabla\kappa}_i$ leave small step-wise residuals (`0.050–0.188` on `6 / 16` large cases).
