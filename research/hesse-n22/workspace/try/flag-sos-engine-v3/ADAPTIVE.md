# Adaptive Flag-SOS search

`run_adaptive.py` builds the C++17 coordinator and the archived Apple Accelerate
interior-point solver on macOS. The coordinator defaults to 12 worker threads.
Each thread has a persistent Python process that reconstructs rational model
rows and calls the native solver. The workers cache the unchanged model
and its serialized solver rows.

The four axes are `m_c`, `m_s2`, `qbar`, and `m_1` in that order. A
numerical dual closes a box only after rationalization, exact Fraction
LDLᵀ tests, and a strictly positive net rational margin. For any other
box, the coordinator chooses the largest absolute self-product defect
`abs(E[g_0 g_1] - E[g]^2)`. When two defects tie, it chooses the axis
bisected fewer times. It bisects the chosen interval at its exact rational
midpoint. Unresolved leaves are retained when the search hits a budget.
The saved manifest includes the full split tree and every closed leaf's
exact dual. An incomplete search also saves the best numerical open-leaf
primal by maximum self-product defect under the reported solver status.

From this directory run:

```sh
python3 -B run_adaptive.py --mode polynomial-free --visibility 15777/25000 \
  --max-nodes 31 --output replay-pf
python3 -B run_adaptive.py --mode full --visibility 1677/2500 \
  --max-nodes 255 --max-depth 25 --stop-defect 1e-7 --output replay-full-6708
python3 -B pin_boundary.py replay-full-6708/boundary.json \
  --solver /absolute/path/to/compiled/flag_sos_engine --output replay-pin.json
python3 -B factorization_defects.py replay-pin.json
```

Use `--resume path/to/manifest.json` to reopen a search at the same
visibility and mode with a larger node or depth budget. The driver loads
the stored midpoint splits, keeps the existing certificates, and
dispatches the open leaves. The new run needs its own output directory.
The portable verifier rechecks both new and carried certificates.

A search exit code of zero means every leaf closed. Exit code 2 means
the partition has open leaves, and exit code 1 indicates a worker error.
A numerical residual or small defect is diagnostic. It does not close
a leaf or establish exact primal feasibility. `pin_boundary.py` fixes the
four means at rational values, reconstructs the exact equalities, and checks
every PSD block and moment bound before writing a rational primal witness.

## Verified runs

| Manifest | Visibility | Exact leaves | Numerical solves | Wall seconds |
| --- | ---: | ---: | ---: | ---: |
| `tree_polynomial_free.json` | 315541/500000 | 1 | 1 | 3.98 |
| `tree_polynomial_free_adaptive.json` | 15777/25000 | 3 | 5 | 4.98 |
| `tree_full.json` | 83799827/125000000 | 1 | 1 | 0.94 |
| `tree_full_adaptive.json` | 83799827/125000000 | 10 | 20 | 12.72 |

The 10-leaf run resumed a 15-probe search and completed with five new
solves. The continuation used the same archived solver in a temporary
build with its internal IPM target tightened from (10^{-10}) to
(10^{-13}) and the iteration cap raised from 80 to 120. The exact
checker is independent of those numerical settings. The archived solver
with the improved dual candidate threshold certifies the same visibility
at the root.

The strongest polynomial-free tree improves on 0.63017095 by
(18221/20000000 = 0.00091105). The full tree is below the prior
physical lower bound 0.6707351564. A full exact feasible pinned primal
exists at (33519931/50000000 = 0.67039862) at
((3073/8535,8037/3607,11159/7102,1251/4729)). A distinct full primal at
the physical benchmark (1676837891/2500000000 = 0.6707351564) uses
((1/2,118/65,131/98,4/15)). At 0.6708, the adaptive probe closed 62
boxes and left 66 unresolved after 255 solves. The exact rational point
((38/75,93/47,157/96,19/71)) is feasible for the four-coordinate
relaxation at that trial.
