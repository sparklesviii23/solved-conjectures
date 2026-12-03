# Cyclic atlas: three tracks

Nothing in `try/` outside this folder was modified. Everything below is floating point; there is no certified statement in this folder.

## Status

| Track | State |
|---|---|
| 1. Mine `atlas_50.csv` | Run locally. Findings in `mining/Atlas-laws.md`. |
| 2A. Cyclic-tilt theory | Run locally. Reproduces the Hesse optimum. Findings in `cyclic/Cyclic-theory.md`. |
| 2B. `modal/cyclic_tilt_gpu.py` | Smoke test passes on local CPU. **Not run on Modal.** |
| 3. `modal/expand_atlas_cpu.py` | Smoke test passes locally and matches five atlas rows. **Not run on Modal.** |

Modal is not installed on this machine and no Modal job was launched. With `modal` 1.6.4 fetched for a one-off import, both apps construct (decorators accept `gpu="H100"`, `cpu=2`, `memory=4096`, `timeout=1800`, `max_containers=100`). Remote execution, image build and GPU memory use are untested.

## Track 1 headline

- On the 747 nine-label rows, one triple with its best basis passes 3/4 everywhere except one regime of 111 rows: `min_triple_max_amp > 0.2368`, `D_* ≤ 0.6883`, `κ_K ≤ 1.8323`. There three labels pass on 8% of rows and four labels on all 111, minimum 0.78147.
- Best two-invariant envelope for the four-label lock: `v_best_4subset ≥ 3/4 − 0.3584 (a² − 1/4) + 0.1824 (D_*² − 9/64)`, mean slack 0.01347, bonus non-negative on every row.
- No comparably tight two-invariant law for `v_true`: the best with a non-negative bonus has mean slack 0.06317.
- Thin zones: only 10 rows with `D_*` in [0.40, 0.44); 80% of rows have `D_* ≥ 0.70`.

These are fits to 747 rows with zero violations by construction. They are not laws until tested on new data.

## Track 2A headline

- The optimal Hesse bases are polar bases followed by one Givens rotation of a sacrificed column toward a direction in the span of the other two: four real parameters per triple.
- With uniform weights and derangement `(3, 2, 1, 0)` the family reproduces the SDP optimum: 0.7814848558, largest `|b_i|` 1.4e-15, tilt angle 0.13090028, fidelities 0.79960 and 0.88168. Polar bases give 0.71472.
- The sacrifice map is a product of two transpositions, not a four-cycle.
- The family is not optimal in general: 0.041 below the SDP on the dodging-cone subset (still above 3/4), 0.101 below on the hostile-phase set.
- No closed form for the tilt in terms of the Gram matrix.

## Smoke tests

~~~sh
cd "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-cyclic-atlas/modal"
uv run --no-project --with numpy --with torch python3 cyclic_tilt_gpu.py --smoke
uv run --no-project --with numpy --with scipy --with clarabel --with pandas --with pyarrow python3 expand_atlas_cpu.py --smoke
~~~

| Check | Result |
|---|---|
| GPU script, tangent-Bloch identity `|v(u)| = s(u)` in complex128 | error 2.2e-16 |
| GPU script, Hesse polar | 0.71472 |
| GPU script, Hesse tilt by Adam (2,000 steps) | 0.781452, largest `|b_i|` 1.7e-5 |
| GPU script, smoke wall time | about 21 s on CPU (the brief asked for under 10 s) |
| CPU script, five atlas rows (`R01-000`, `R01-005`, `R02-004`, `R03-021`, `R05-020`) | `v_true`, `v_leakage_unrestricted`, `v_best_4subset` within 1.1e-4 of the CSV; `triple_det_max`, `x_std` within 1e-9 |
| CPU script, three new frames | evaluated without error |
| CPU script, time per frame | 19 to 27 s on one core, measured while other jobs were running |

Two honest gaps against the brief:

- **Hesse in the GPU script is matched to 3e-5, not exactly.** Adam stops at 0.781452 against 0.78148486. The exact reproduction to 1e-15 is the least-squares solve in `cyclic/hesse_polish.py`, not the GPU optimiser.
- **Four-subset values in the CPU script are bisected to about 1.2e-4**, which is the size of the largest difference from the atlas.

## What the Modal jobs do

`cyclic_tilt_gpu.py` (one H100, 30-minute limit):

1. samples four-ray sets in five families (Haar, near Hesse, phased SIC, one big overlap, near Parseval) and optimises tilt vectors and triple weights for all nine derangements in parallel;
2. fits a linear least-squares law for the tilt vectors and weight logits from the fourth ray's coordinates in each triple's polar basis, per derangement, and measures how often that law passes 3/4;
3. applies the fitted law to all 126 four-subsets of random nine-ray cones (20% of rows down-weighted) and the polar criterion to all 84 triples.

Limits to know before reading its output: the fitted law is a first candidate (in the 200-sample smoke run it passed on few sets); the cones in job 3 are random, not adversarially optimised; `kappa_star` there is an Adam upper bound, not the SDP value.

`expand_atlas_cpu.py` (up to 100 containers, 2 CPUs each): generates frames in seven zones (25% near Hesse with `D_*` in [0.38, 0.44], 20% phased-SIC neighbourhoods, 15% near-collisions, 12% skewed weights, 8% eight labels, 15% reweighted Hesse, 5% random) and writes rows with column names matching `atlas_50.csv`. It does not compute every atlas column: it writes the 23 listed in its docstring.

## Commands

One-time setup, yours to run: `pip install modal` (or use `uv run --with modal` as below) and `modal setup` to authenticate.

~~~sh
cd "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-cyclic-atlas"
uv run --no-project --with modal modal run modal/cyclic_tilt_gpu.py --samples 50000 --cones 2500 --steps 300
~~~

~~~sh
uv run --no-project --with modal modal run modal/cyclic_tilt_gpu.py --samples 500000 --cones 25000 --steps 300
~~~

~~~sh
uv run --no-project --with modal --with numpy --with scipy --with clarabel --with pandas --with pyarrow modal run modal/expand_atlas_cpu.py --frames 200 --batch 10
~~~

~~~sh
uv run --no-project --with modal --with numpy --with scipy --with clarabel --with pandas --with pyarrow modal run modal/expand_atlas_cpu.py --frames 10000 --batch 20
~~~

Then re-mine:

~~~sh
uv run --no-project --with numpy --with scipy --with pandas --with scikit-learn python3 mining/mine_atlas.py data/atlas_10k.csv
~~~

`mine_atlas.py` reads the columns it needs by name. The expansion CSV lacks `inradius_K`, `vol8_K` and `reducible_defect`; those invariants are skipped automatically, and the Hesse reference row falls back to the column median unless a row with `frame_id` `R01-000` is present.

## Cost

I have not verified Modal's current prices, so these are resource estimates, not dollar figures.

| Job | Estimate | Basis |
|---|---|---|
| GPU, 500,000 samples | at most 0.5 H100-hours (the function times out at 30 minutes) | Not measured on GPU. Run the 50,000-sample command first and scale by ten; if that takes more than 3 minutes, the full run will not finish inside the limit and `--samples` or `--steps` must come down |
| CPU, 10,000 frames | about 55 to 75 CPU-core-hours; 35 to 60 minutes of wall time at 100 containers | 19 to 27 s per frame on one local core |
| CPU, 200-frame trial | about 1.5 CPU-core-hours | same |

Multiply by the rates on Modal's pricing page. Both runs spend your credits, so I did not start them.

## Files

- `mining/mine_atlas.py`, `mining/mine_results.json`, `mining/Atlas-laws.md`
- `cyclic/cyclic_tilt.py`, `cyclic/gen_structure.py`, `cyclic/verify_cyclic.py`, `cyclic/hesse_polish.py`, `cyclic/hesse_tilt_exact.json`, `cyclic/verify_cyclic.json`, `cyclic/lock.py`, `cyclic/Cyclic-theory.md`
- `modal/cyclic_tilt_gpu.py`, `modal/expand_atlas_cpu.py`
- `data/smoke/`: outputs of the two smoke runs
