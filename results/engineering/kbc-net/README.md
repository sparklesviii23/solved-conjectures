# KBC-Net

**Vlad-Andrei Pomirleanu** · 18 December 2026

[Read the monograph](paper/KBC-Net.pdf) · [Cross-hardware evaluation](RESULTS_NEURIPS.md) · [Locked KBC gates](RESULTS_KBC.md) · [BMH record](RESULTS_BMH.md) · [GMT v1 record](RESULTS_GMT_V1.md)

KBC-Net represents a pair tensor with shared pivot rows, pivot columns and selected residuals. The representation gives access to any pair. Storage grows linearly at fixed widths. Materialization of every pair requires quadratic space.

## Measured results

| Test | M4 Pro | L4 | Interpretation |
|---|---:|---:|---|
| A agreement | 0.4951 | 0.4874 | Highest mean across three seeds |
| A RMSD | 4.5097 | 4.6040 | Pairmixer gives lower values |
| A Dense overlap divided by KBC overlap | 40,339× | 140,848× | Ratios of mean rates |
| D relative distance error | 0.2403 | 0.2418 | SMACOF reference 0.2219 |
| R1 RNA agreement | — | 0.2895 | No long-range recovery out of 52 eligible pairs |
| R2 QM9 bond MAE | — | 0.2231 Å | Dense gives lower global RMSD |

[Seed summaries](results/benchmarks.json) · [Measurement design](results/design.json) · [Scaling rows](results/scaling.json) · [Billing ledger](results/modal_ledger.json)

The matched A100 PCIe FP32 forward pass at 4,096 sites takes 2.461 s for KBC-Net and 60.477 s for Dense. The speed ratio is 24.58×. Peak memory falls by 98.04%. Both paired optimizer steps exhaust memory. The separate KBC-Net forward sweep reaches 65,536 sites in 13.22 GB. The largest step hits its limit. The sweep uses SXM4 for the Dense rerun at 4,096 sites.

![Forward time and memory across devices](figures/fig1_cross_hardware_scaling_light.png)
![Agreement and overlap on the synthetic test](figures/fig2_symmetric_baselines_benchA_light.png)
![Rigid errors on public tests](figures/fig3_real_public_benchmarks_light.png)
![Rank control and cost comparisons](figures/fig4_falsifier_and_pareto_light.png)

## Scope and negative results

The original reports record 20/24 GMT, 13/24 BMH and 22/24 KBC passes. The later comparison changes the Dense reference. The original KBC gates fail for RMSD and training memory. The L4 peak also exceeds the other models. The five removals use one seed each.

The MLX and final L4 suites each pass 13 checks. The original FP32 gradient gate fails at every size. The revised gate follows inspection. It accepts pair errors below 0.0002 and coordinate and full distance errors below 0.005 with full gradient disclosure. [Repeated references](results/sensitivity.json) constrain any common gradient. [CPU controls](results/solver_control.json) show pivot sensitivity.

R1 uses synthetic graph fields and a length shift. R2 samples a restricted scaffold population. The short budgets give no evidence of convergence. See the [RNA split](data/pdb_rna_splits.json), [QM9 split](data/mol3d_splits.json) and [split audit](results/split_check.json).

## CPU verification

Run the following commands from this directory. The build uses Python with NumPy 2.5.5, Tectonic and Poppler. The inventory applies to the downloaded bytes before regeneration.

```bash
shasum -a 256 -c SHA256SUMS
python3 scripts/verify_tex_numbers.py
python3 scripts/make_neurips_report.py
bash paper/build.sh
```

The [verifier](scripts/verify_tex_numbers.py) rebuilds the aggregates in a temporary directory. It compares all generated numerical tables, the abstract values, seed statistics, fitted slopes, billing sum and split hashes. The historical gate index transcribes the report verdicts. The written proofs require separate review. The [code lock](results/kbc_code_lock/sha256_before_runs.txt) covers the original KBC implementation. The protected manifest and verification snapshot refer to the full historical workspace. Earlier reports call the [GMT scaling file](results/gmt_scaling.json) scaling.json.

Matplotlib and the packages in [requirements.txt](requirements.txt) support local plots on the original platform. Run regeneration in a disposable copy.

```bash
source env.sh
python3 scripts/figures.py
python3 -m benchmarks.make_kbc_figures
```

## Device replay

Each suite writes results. Use separate disposable copies. The following commands target Apple silicon.

```bash
source env.sh
python3 -m pip install -r requirements.txt
python3 -c "from benchmarks.data import load; load('val')"
python3 -m pytest -q tests --ignore=tests/test_cuda.py
```

Copy the matching validation file to the same data directory on CUDA. Check its digest against [the original protocol](results/protocol.json). The L4 environment uses Python 3.12.

```bash
source env.sh
python3 -m pip install torch==2.8.0 cupy-cuda12x==13.6.0 pytest==8.4.2 numpy==2.3.3
python3 -m pytest -q tests/test_cuda.py
```

The historical training scripts require the complete reference workspace, original checkpoints and saved validation arrays. The package excludes these large inputs and raw public archives. The original replay commands appear in the [evaluation report](RESULTS_NEURIPS.md). The reference variable R must point to the full reference tree for scripts that check protected snapshots. Cloud commands incur charges.

The [saved query](data/raw/pdb/query.json) fixes the accession list. The [public metadata](results/public.json) records the QM9 archive URL and digest. Public preparation uses Requests, Gemmi, Biopython, SciPy, RDKit and OR-Tools. Place the verified archive at data/raw/qm9.tar.gz. Use a disposable copy for new splits. Solver choices and source updates can change membership. Compare the resulting manifests with the frozen digests before comparison.

```bash
source env.sh
mkdir -p data/jobs
python3 scripts/rcsb.py
PYTHONPATH=scripts:src python3 -c "import public_data as p; p.rna(); p.qm()"
python3 scripts/partition.py
python3 scripts/assemble.py
python3 scripts/check_public.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
