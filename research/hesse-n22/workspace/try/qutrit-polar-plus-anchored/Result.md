# Seven-ray mixtures of polar bases and anchored rotations

**float.** Pure polar mixtures passed all 184 survivor records. The 56-basis counterexample was more discriminating. Its 35 polar bases reached only **0.709769**, while the combined library reached **0.778397**. The combined library passed every requested group. The closest case came from the archived targeted finalists, at **0.76884034**, a visibility margin of **0.01884034** above three quarters. All computations ran on CPU.

**exact.** For that same worst geometry, four polar bases and nine anchored rotation blocks certify **$v\ge96/125=0.768$ for every admissible cost**, a margin of **$9/500=0.018$**. The standalone checker also verifies strict admissibility. This is a fixed-geometry certificate. The universal seven-ray claim remains open. [Standalone checker with embedded data](verify.pyz) · [Verification and mutation log](exact.log)

## Population and visibility

| float test | Records | Minimum visibility | Median visibility | Below $3/4$ |
|---|---:|---:|---:|---:|
| Pure polar, full-triple survivors | 184 | 0.785126 | 0.802783 | 0 |
| Combined, full-triple survivors | 184 | 0.793128 | 0.814374 | 0 |
| Combined, archived RTX finalists | 37 | 0.768840 | 0.771218 | 0 |
| Combined, 56-basis counterexample | 1 | 0.778397 | 0.778397 | 0 |
| Combined, lowest 100 by individual full-triple visibility, deduplicated | 100 | 0.793128 | 0.812587 | 0 |
| Combined, lowest 100 by combined visibility, deduplicated | 100 | 0.793128 | 0.810576 | 0 |
| Combined, distinct union of requested groups | 220 | 0.768840 | 0.813850 | 0 |
| Combined, all distinct endpoints | 2,958 | 0.793128 | 0.871994 | 0 |

**float.** The 184 survivor records represent 171 distinct endpoint coordinate lists. Repeated records count towards their requested median. To resolve “lowest margin,” we ranked endpoints both by their saved best individual full-triple visibility and by the newly computed combined visibility. The former 100 all belong to the survivor group. The 3,072 endpoint records had 2,958 distinct coordinate lists. Ranking all of them by the combined solve yielded 89 survivors and 11 additional geometries in the bottom 100, with cutoff 0.81473446. The finalist index identifies the 37th archived geometry as weighted-negative-candidate-0. The barrier file encodes coordinates in $\mathbb Q(\sqrt{-3})$; its second coordinate multiplies $i\sqrt3$. [Ranked endpoint results](ranking.json) · [Individual mixture coefficients](results.jsonl) · [Refined worst cases](refined.json)

**float method.** At each trial leakage $t$ we solve a Clarabel cone feasibility problem. A polar basis has one nonnegative mass. An anchored block has mass $a$ and three real coefficients $b$ with $\|b\|\le a$; the two plane effects are $(aQ\pm b\cdot\sigma)/2$ in an orthonormal basis of the anchor plane. All masses sum to one. Each label contributes a two-by-two positive-semidefinite constraint on $t\operatorname{tr}(E_i)Q_i-Q_iE_iQ_i$. Zero label mass is allowed. The ordinary visibility bisection grid width is $2.87\times10^{-6}$; we refined the ten hardest initial cases to $4.48\times10^{-8}$. These grid widths describe numerical resolution. A separate replay rebuilding positive masses and physical plane splits gave **0.76884034** on the worst case and **0.78512584** on the worst pure-polar survivor. The implementation uses the SVD polar completion for singular inputs and omits anchored starts with least singular value at most $10^{-10}$. [Solver](solve.py) · [Rebuilt mixtures](replay.json)

## Where each type of block helps

**float.** The table shows the polar fraction among returned near-optimal mixtures on the distinct union of the requested geometries, including the 100 lowest combined margins. The remaining mass goes to anchored blocks. There is no secondary optimization of this fraction, so other optimal decompositions may distribute the mass differently.

| float maximum triple determinant | Distinct geometries | Median polar mass | Middle 50% polar mass |
|---|---:|---:|---:|
| [0.00, 0.45) | 1 | 100.0% | 100.0%–100.0% |
| [0.45, 0.55) | 136 | 90.8% | 88.3%–93.0% |
| [0.55, 0.65) | 46 | 89.1% | 86.3%–90.2% |
| [0.65, 1.00] | 37 | 52.9% | 30.6%–61.3% |

**float.** On the Hesse-derived endpoint ($\max D_T=0.37500009$), the solver used effectively 100% polar mass. On the hardest combined case ($\max D_T=0.66666914$) it used **33.40% polar, 66.60% anchored**. On the old barrier ($\max D_T=0.48910478$) it used **5.62% polar**. Determinant alone gives a poor prediction of the preferred mixture for an individual geometry.

## Does volume weighting explain the polar mixtures?

**float.** On the 12 distinct survivors with lowest optimized pure-polar visibility, we also solved for a minimum-condition-number weight vector by minimizing $k$ subject to $I\preceq\sum w_iP_i\preceq kI$, $w_i\ge0$, then normalized the returned weights. We evaluated $p_T\propto(\prod_{i\in T}w_i)D_T^\alpha$ against the full all-cost leakage objective.

| float polar rule | Reached $3/4$ | Median visibility | Median deficit from optimized polar visibility |
|---|---:|---:|---:|
| Volume weighting, $\alpha=1$ | 1/12 | 0.735864 | 0.054259 |
| Exponent fitted separately to each geometry | 1/12 | 0.739058 | 0.050205 |

**float.** Even after fitting the exponent, the median total-variation distance from the optimized 35 masses was **0.380**. The search used a grid on $[-12,32]$ followed by scalar refinement, on triples of positive numerical weight and volume. This tests one returned conditioning witness per geometry; it leaves room for other choices when a witness is nonunique. The observed weights favor optimizing each label's worst transverse direction directly. [Per-case witnesses, exponents, payoffs and weight distances](formula.json)

## What the exact checker proves

**exact.** The center is the normalized projector geometry of the original binary64 ray coordinates of cloud-targeted-weighted-3-weighted. Rational conditioning weights verify $mI\prec\sum w_iP_i\prec2mI$. For each anchored block the checker projects its encoded split into the exact plane, corrects the trace, and checks positivity of both pieces. Their spectral decomposition is a mixture of allowed plane rotations.

**exact.** For a polar block, let $L$ contain the three normalized input rays. The checker uses rational matrices $B,H$ with $H\succ hI$ to enclose the true polar factor. Setting $V=\operatorname{polar}(B)$ gives $\|V-B\|_F\le\|B^*B-I\|_F$ and $\|\operatorname{polar}(L)-V\|_F\le2\|L-VH\|_F/h$ by polar optimality. The checker includes the input normalization error. A column error $e$ inflates its projector upper bound by $e(2+e)I$. For every used label it verifies that the inflated compressed sum is bounded by $(1-0.768)\operatorname{tr}(E_i)Q_i/3$. Multiplication by any admissible supported cost and summation proves the all-cost claim. Four injected mutations independently violate a polar factor, an anchor label, the conditioning sandwich and the target visibility. [Checker source](verify.py) · [Rational certificate](certificate.json)

## Reproduction

From the experiment directory, use Python with NumPy, SciPy, Clarabel and CVXPY for the numerical stages. The exact archive needs only standard-library Python.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 run.py
python3 endpoints.py
python3 certificate.py
python3 analyze.py
python3 rank.py
python3 replay.py
exp="$PWD"
(cd /tmp && python3 -IS "$exp/verify.pyz")
(cd /tmp && python3 -IS "$exp/verify.pyz" --mutations)
# To check a fresh numerical refit, use the unbundled checker and its adjacent JSON.
(cd /tmp && python3 -IS "$exp/verify.py" --mutations)
~~~
