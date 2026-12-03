# Fixed determinant partition witness search

An exact equal-weight qutrit frame has determinant-law threshold in
$[0.789921,0.789924)$, strictly below the Hesse benchmark
$v_H=(1+4\cos(\pi/9))/6$. The least numerical value was $0.789921905$,
from a Weyl–Heisenberg fiducial search. Every sampled determinant-law
value exceeded $3/4$. The finite search leaves the universal $3/4$
statement open.

## Exact Weyl–Heisenberg witness

Write $s=\sqrt{-3}$ and $\omega=(-1+s)/2$. The unnormalized fiducial is

$$
(-389-7592s,\quad 68431+5890s,\quad -70841+2684s).
$$

For $(p,q)\in\{0,1,2\}^2$, multiply the component at coordinate $j$
by $\omega^{qj}$ and shift it to coordinate $j+p\bmod 3$. Normalize
its rank-one projector by the common squared norm. The verifier checks
nine unit-trace projectors summing exactly to $3I$, and computes each
$D_T$ by the squared absolute determinant of the three unnormalized
rays divided by the cube of their squared norm. The frame is full
spark. Exactly, every $D_T$ exceeds $1/500$ and every unnormalized
partition weight exceeds $9/10^9$.

| Partition law | Certified visibility interval | Numerical optimum |
|---|---:|---:|
| Power $1/2$ | $[0.781525,0.781528)$ | 0.781526379 |
| Determinant | $[0.789921,0.789924)$ | 0.789922231 |
| Power $2$ | $[0.799041,0.799044)$ | 0.799042611 |
| Adaptive | $[0.813889,0.813892)$ | 0.813890054 |

Each interval is backed by a feasible primal point at its lower endpoint
and a strict dual upper certificate. The four exact traceless witness
tuples have affine rank eight. The determinant witness, after subtracting
its common mean, has a relative Frobenius distance between 9% and 9.5%
from the nearest scalar multiple of $(P_i-I/3)_i$. A tuple
$W_i=W_0'+s_iQ$ made from one fixed direction $Q$ has affine rank at
most one.

The upper certificate uses one Hermitian $H_T$ and three real shifts
$d_{iT}$ per triple. It verifies

$$
H_T+d_{iT}I-W_i\succeq0,\qquad
h_T=\operatorname{Tr}H_T+\sum_{i\in T}d_{iT}.
$$

For any admissible unit-trace triple of positive effects, summing the
three trace-pairing inequalities gives the upper support bound $h_T$.
For a fixed law the checker bounds $\sum_T m_T h_T$ against the witness
slope $\sum_i\operatorname{Tr}(W_iP_i)$. For an adaptive law it checks
all 280 partition sums against the same slope.

The primal certificate starts with two encoded traceless perturbations
of $m_TI/3$ per triple and uses the negative of their sum for the third.
It repairs each of the first eight matrix marginals by moving a
traceless residual between that label and label 8 through their
largest-mass shared triple. The total sum constraint then gives the
last marginal. The checker tests every Hermitian principal minor.
The square-root law uses rational outward bounds from an integer square
root. For its primal check the masses from normalized rational midpoint
weights differ from the actual masses by at most the certified error for
each triple. Adding the difference times $I/3$ to each effect restores
the exact masses and preserves the label matrix marginals, since both
sets of masses sum to one at each label. The principal-minor check
reserves the necessary eigenvalue margin. Decimal intervals in the table
are exact rationals.

The floating exporter is [build_exact_weyl.py](build_exact_weyl.py).
The independent verifier and compressed data are
[exact_weyl.py](exact_weyl.py) and [exact_weyl.json.gz](exact_weyl.json.gz).
The verifier uses only the Python standard library.

## Numerical search

A Clarabel real semidefinite program enforces all three matrix
constraints. Each local effect starts as $m_TI/3$ plus a full
eight-coordinate traceless Hermitian perturbation, with the third
perturbation eliminated by the triple sum. The program omits one
redundant label marginal and imposes positivity of the 252 realified
matrices. Adaptive runs add 280 nonnegative partition probabilities and
one normalization equality. The fixed solver reconstructs each local
dual matrix from the cone multipliers. The program solved all 1,010
scout cases with status `Solved`. The median solver time was 80 ms with
four concurrent one-thread workers. The largest absolute difference
between the reported primal objective and reconstructed numerical upper
objective was $2.0\times10^{-7}$.

The stress panel contains two controls, nine specifically archived
danger cases, 99 additional archived cases, and 900 seeded draws.
The 900 draws include 596 frames with all numerically evaluated
determinants above $10^{-14}$. The remaining families deliberately
include exact collisions and structural rank deficiencies. The
following entries are numerical results.

| Frame or family | Scout cases | Lowest determinant-law value |
|---|---:|---:|
| Hesse | 1 | 0.793128442 |
| Three copies of an orthonormal basis | 1 | 1.000000000 |
| Joined-library $0.77128$ frame | 1 | 0.829029321 |
| Reducible $(2,2,1,1)$ archive | 1 | 0.826634865 |
| Two-pair record, coupled frame, limit and four splitting scales | 7 | 0.827233676 |
| Additional archived cases | 99 | 0.793128442 |
| Complex | 100 | 0.808690519 |
| Real | 100 | 0.846654089 |
| Clustered | 100 | 0.826723094 |
| Exact three-pair collisions | 100 | 0.838048730 |
| Near-coplanar | 100 | 0.814262992 |
| Reducible | 100 | 0.821482061 |
| Weyl–Heisenberg | 100 | 0.790295251 |
| Phase-deformed SIC | 100 | 0.790706613 |
| General Hesse perturbations | 100 | 0.793127751 |

The reconstructed collision limit of the archived $0.7627$ two-pair
trajectory had numerical determinant visibility $0.828074359$.
The sub-Hesse region appears in both general and restricted descents.
Forty-six full-frame projected descents accepted 805 steps, reaching
$0.789922324$ from a Weyl–Heisenberg seed and $0.789922875$ from a
generic complex seed. Starting from the clustered panel gave
$0.789930224$. A general Hesse perturbation moved from $0.793127751$
to $0.789926163$. The descent differentiates the normalized partition
support score using the current full-matrix separating tuple.
It projects the resulting derivative onto the tangent space and uses
Newton retraction to restore the unit-ray tightness equations.
Separately, 24 Weyl–Heisenberg chart optimizations made 800 evaluations
and repeatedly reached $0.789921905$. The region is below Hesse,
and the low values occurred away from the reducible and collision
strata. The search provides no global covering argument.

## Replay

Run the exact certificate from an empty working directory with an
absolute path to the script. The certificate data must sit beside it.

```sh
python3 -IS /absolute/path/to/search/exact_weyl.py
```

The numerical replay used Python 3.13, NumPy 2.5.5, SciPy 1.18.1, and
Clarabel 0.11.1. From this directory run the following commands.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B stress.py scout scout-replay.jsonl --workers 4
python3 -B stress.py descend descent-replay.jsonl --input scout.jsonl.gz --workers 4 --steps 45 --starts 4
python3 -B stress.py refine-weyl weyl-replay.jsonl --input scout.jsonl.gz --workers 4 --steps 60 --starts 24
```

The compressed data are [scout.jsonl.gz](scout.jsonl.gz),
[descent.jsonl.gz](descent.jsonl.gz), and
[weyl-refinement.jsonl.gz](weyl-refinement.jsonl.gz).
The matching progress logs are [scout.log](scout.log),
[descent.log](descent.log), and [weyl-refinement.log](weyl-refinement.log).
