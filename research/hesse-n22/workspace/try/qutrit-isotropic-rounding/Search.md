# Searching for a simultaneous amplitude certificate

**Floating point only.** The proof and all exact acceptance tests are [in the sibling directory](../qutrit-uniform-columns/Result.md).

The simultaneous objective maximizes the smallest assigned amplitude over orthonormal bases and triples. For each triple it can be evaluated by minimizing the sum of singular values of the matrix of columns scaled by simplex weights. The search uses the scalar necessary condition (1) of the proof and finite weight grids. The grids can miss bad weights.

The [atlas scan](scan.log) screened 9,660 Parseval frames and found no violation. The original seed ranges and the omitted seed indices are specified in [indices.txt](indices.txt), one line per zone. The [adversary](adversary.py) used SLSQP on complex isometries, with 60 starts for each size from four through nine. The [record log](a.log) includes a return to the Hesse value at nine labels. This is exploratory evidence. Individual runs are local.

The linear combination of expectation identities and conditional harmonic kernels was fitted on triple data. Positive semidefinite coefficient matrices select sums of squares in the radial features. A [first fit](early.log) with no explicit slack penalty failed at 758 points in a fresh stress test. See the [solver warning](earlywarning.log). The revised fit uses extra samples, drops the sectors 30, 31 and 40, and asks for a margin proportional to the squared overlap deviations with separate treatment of repetitions. The [fit log](fit.log) and [solver warning](warnings.log) are retained. The discovery code tries to stress the candidate. A sampled point is never required to pass the exact proof.

The top eigendirection of each fitted block, scaled by the square root of its eigenvalue and rounded at scale 10000, supplied one row of the exact test. Other eigendirections were dropped. Five scalar coefficients were then recomputed by exact equality conditions. Verification uses none of the fitted floating-point arrays.

Run in this directory with NumPy, SciPy, CVXPY and Clarabel. The atlas generator is in the existing sibling directory.

~~~sh
export PYTHONPATH=../qutrit-parseval-gurvits
export OPENBLAS_NUM_THREADS=1
python scan.py
python adversary.py 60
SAVE=earlyfit python zones.py 3 2 4
python stress.py earlyfit
MARGIN=1 OMIT=30,31,40 SAVE=finalfit python fast.py 3 2 4
~~~

Optimization logs may vary across machines. The [exact verifier](../qutrit-uniform-columns/verify.py) needs only the Python standard library.
