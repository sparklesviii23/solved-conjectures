# Gibbs and power-law contact diagnostics

The evaluator covers the 28 archived qutrit contacts, the three exposing ququart benchmarks, and 934 additional contacts. The adversarial search screened random Parseval frames, equal-trace and rare-label families, mutually unbiased bases, Fourier and Weyl–Heisenberg orbits, and local contact perturbations. The two orthogonal tetrahedra use the unrestricted exposing cost. The other two ququart costs come from the supporting witnesses in the threshold and master-ladder notes.

Twelve C++17 workers evaluate the Haar expectation across fixtures. Apple Accelerate contracts the basis projectors against the cost and contact matrices and evaluates bulk exponentials. Scrambled Sobol coordinates generate a successive uniform complex direction in the orthogonal complement of the preceding columns, with the column phases omitted because the integrands depend only on column projectors. A normalized complex direction uses independent beta stick breaks and independent circle phases.

The `c` weights are \(c_i/d\). The `cs` weights are \(c_i s_i/d\) under mean-trace normalization. The `em` law updates a prior by the mean Gibbs posterior label counts at its current training partition root. The `target_em` law uses multiple starts to maximize the training partition at the dimension-specific trial visibility. Both training procedures keep full support and use a separate Sobol scramble. Neither provides a global optimality certificate. Dual powers use the maximum admissible \(\gamma=1/\max_i\|A_i\|\).

The screening run uses two test scrambles of 1,024 points each per fixture. The independent run uses eight test scrambles of 32,768 points each for the 31 original and benchmark cases and the selected adversarial finalists. Four exact rational needle fixtures were added directly to that run. The rare-label primal rerun uses eight independent scrambles of 262,144 points each. Reported standard errors are empirical estimates across scrambles. Rankings between similar rows can change upon replay.

For either power simulator the reported contact threshold is \(1-d\mathbb E[a]/\mathbb E[s]\), where both expectations are under the labeled basis law. Each integrand is evaluated with the label denominator canceled against its column factor. A contact threshold is witness-specific. It does not imply that an individual simulator returns the depolarized input effectwise on every frame. The primal \(k=1\) value is exact by the spherical second moment, which gives \(M_i=c_i(I+P_i)/(d+1)\). The other numerical results use integration samples. Gibbs partition roots use monotonicity in visibility. For unequal traces the derivative thresholds report an observed zero of the expected score starting at the partition root. Monotonicity in visibility for that second calculation is unnecessary for the fixed-target score columns and was not assumed.

## Held-out floors over the replayed fixtures

Each Gibbs entry takes the best of the four tested laws on each contact before the minimum across contacts. The selected prior may differ by column and fixture.

| β | d=3 partition | d=3 derivative | d=4 partition | d=4 derivative |
|---:|---:|---:|---:|---:|
| 1 | .021280 | .042990 | .008485 | .017126 |
| 2 | .043380 | .088313 | .017283 | .035186 |
| 4 | .089454 | .183392 | .035793 | .074009 |
| 8 | .183548 | .367318 | .076216 | .161106 |
| 16 | .339494 | .587678 | .165643 | .347564 |
| 32 | .498628 | .698169 | .324959 | .591741 |

The partition floors at these temperatures are below both prior milestones. The derivative reaches the prior milestones in the two tested dimensions at β=32, and stays below the targets .75 and .65.

The fixed-visibility objective below minimizes the observed best `log Z` over the four laws. All of the listed floors happen to be attained by the `c` law within the best-law comparison. The `cs` and fitted-law minima on their own appear in the full floor table.

| β | d=3 at v=.75 | log Z | d=4 at v=.65 | log Z |
|---:|---|---:|---|---:|
| 2 | `wh_d3_j19` | -1.413240 | `random_d4_n11_seed20261111` | -1.265433 |
| 4 | `hesse_sic_iso` | -2.642183 | `wh_d4_sic` | -2.456826 |
| 8 | `hesse_sic_iso` | -4.531615 | `wh_d4_sic` | -4.590272 |
| 16 | `hesse_sic_iso` | -6.568097 | `wh_d4_sic` | -7.749710 |

The β=2 rankings are numerically close. The raw ray and cost matrices for these cases are archived in `results/fixtures.txt`. These are the leading sampled candidates in a finite search. The exact global minimization over contacts and weights remains open.

| k | d=3 primal | d=4 primal | d=3 dual | d=4 dual |
|---:|---:|---:|---:|---:|
| 1 | .250000 exact | .200000 exact | .000042 | .000017 |
| 2 | .35758 | .29521 | .000083 | .000033 |
| 3 | .40379 | .33017 | .000125 | .000050 |
| 4 | .42903 | .34057 | .000167 | .000067 |
| 6 | .46219 | .35733 | .000250 | .000100 |
| 8 | .48621 | .38563 | — | — |

The primal finalists in the table use the larger rare-label replay, with standard errors ranging from .000058 to .000168 in d=3 and .000190 to .00330 in d=4. The dual entries choose the better of `c` and `cs` for each contact and the lowest such result across contacts. Both dimensions attain the displayed dual minima on a rational needle fixture. The separate exact-rational module `canonical_dual.py` certifies a cap below .013 on those fixtures for both canonical weights, for every admissible γ and each listed finite order. For every fixed order the cap tends to zero as the needle weight goes to zero. Arbitrary fitted dual priors lie outside this obstruction.

## Data and replay

- `results/screen.csv` includes the full screening outcomes.
- `results/final.csv` has all held-out rows, learned priors, per-scramble roots, old- and new-target values, and empirical error estimates.
- `results/floors.csv` gives dimension-level minima for each law and for the best tested law. The floor table uses the main held-out run. The more precise rare-label rerun is recorded separately in `results/rare_primal.csv`.
- `results/fixtures.txt` contains machine-readable arrays. Its headers contain name, group, dimension, label count and γ. Each label row contains its frame weight, real ray coordinates, imaginary ray coordinates, real cost entries in row-major order, and imaginary cost entries in row-major order.
- `results/fixtures.json` identifies the family and generation parameters of each contact.

Run the following from this directory on macOS with C++17, Accelerate, and `uv`.

```sh
clang++ -std=c++17 -O3 -DNDEBUG -DACCELERATE_NEW_LAPACK evaluate.cpp -framework Accelerate -o /tmp/hesse-gibbs-eval
uv run --no-project --with scipy python points.py /tmp/hesse-gibbs-screen.bin --power 10
uv run --no-project --with numpy python fixtures.py /tmp/hesse-gibbs-initial.txt --all
VECLIB_MAXIMUM_THREADS=1 /tmp/hesse-gibbs-eval /tmp/hesse-gibbs-initial.txt /tmp/hesse-gibbs-screen.bin /tmp/hesse-gibbs-initial.csv 12 screen
uv run --no-project --with numpy python fixtures.py /tmp/hesse-gibbs-screen.txt --all --refine /tmp/hesse-gibbs-initial.csv
VECLIB_MAXIMUM_THREADS=1 /tmp/hesse-gibbs-eval /tmp/hesse-gibbs-screen.txt /tmp/hesse-gibbs-screen.bin /tmp/hesse-gibbs-screen.csv 12 screen
uv run --no-project --with numpy python fixtures.py /tmp/hesse-gibbs-final.txt --refine /tmp/hesse-gibbs-initial.csv --with-needles --select results/finalists.txt
uv run --no-project --with scipy python points.py /tmp/hesse-gibbs-final.bin --power 15 --seed 32110929
VECLIB_MAXIMUM_THREADS=1 /tmp/hesse-gibbs-eval /tmp/hesse-gibbs-final.txt /tmp/hesse-gibbs-final.bin /tmp/hesse-gibbs-final.csv 12
python3 -IS summarize.py table /tmp/hesse-gibbs-final.csv /tmp/hesse-gibbs-floors.csv
python3 -IS canonical_dual.py
```
