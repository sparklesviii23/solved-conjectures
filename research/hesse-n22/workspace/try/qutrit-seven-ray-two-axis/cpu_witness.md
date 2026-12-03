# Conditioning weights can reverse the weighted rotation test

**Exact.** There is a seven-ray configuration, one supported normalized tuple of positive costs, and two strictly admissible conditioning witnesses on the same rays with the following properties. Scores use visibility $3/4$ and $\sum_i\operatorname{tr}Y_i=1$.

| Test on the specified cost | Rigorous score |
|---|---:|
| Best repeated-label assignment using two distinct labels | $< -1/20000$ |
| Full rotation score averaged by the first witness's triple weights | $< -1/4000$ |
| Full rotation score averaged by the second witness's triple weights | $>1/75$ |
| Best individual rotation | $>1/75$ |

Every one-label choice also loses since every cost in this example has strictly positive trace. Each triple score means the maximum over its four prescribed starts and three choices of rotated column pair, with the three original labels attached to the triple. The stronger averaged test using the full complex Hermitian eigenvalue gain fails on the first witness. Its quadratic lower bound therefore fails as well. This refutes the proposed inequality quantified over every admissible conditioning witness. The same example admits a successful choice of conditioning witness, and the maximum-over-triples rule succeeds.

**Exact all-cost rescue.** The second witness can be fixed in advance of the costs. For *every* supported tuple of costs its weighted rotation score is at least $\sum_{i:w_i>0}s_i/2000$. The explicit simulator only uses bases that keep one of the triple's three rays as its unchanged axis. The masses of the triples are prescribed by that same witness. This verifies the order “there exists a conditioning witness, then for every cost” on this configuration. Existence for all admissible configurations remains open. [Rational certificate](cpu_witness.json) · [Standalone verifier](cpu_witness.pyz)

## How the certificate works

**Exact construction.** The rays are rational complex representatives divided by their exact lengths. Their projectors are rational. Each Hermitian cost is the compression of an encoded rational matrix onto its required ray complement, with one common positive trace normalization. The verifier checks the support identities and positivity on each plane. For each of the 42 ordered pairs it checks positive definiteness of $((10s_i-s_j)/12-1/20000)I-Y_i+Y_j$. This bounds the exact optimized repeated-label payoff. Both rational weight tuples have an explicit sandwich $mI\prec S\prec2mI$.

**Exact rotation enclosure.** The determinant weights use $w_iw_jw_k|\det[q_i,q_j,q_k]|^2/\det S$; the program checks their sum equals one before dividing. For every triple of positive volume under either witness, write its true start as $U=\operatorname{polar}(A)$. The three anchored starts use one original normalized column and the other two normalized after projecting them into its plane. Their full three-dimensional polar decomposition fixes the anchor. All four starts of every required triple are checked. Given a rational approximate unitary $M$ and a positive rational approximate polar factor $H\succ hI$, let $V=\operatorname{polar}(M)$. The singular-value bound $\|V-M\|_F\le\|M^*M-I\|_F$ and Procrustes optimality yield
$$
 \|U-M\|_F\le\|V-M\|_F + 2\|A-VH\|_F/h .
$$
For the second inequality, $\operatorname{Re}\operatorname{tr}(U^*A)\ge\operatorname{Re}\operatorname{tr}(V^*A)$ and $\operatorname{Re}\operatorname{tr}((V-U)^*VH)\ge (h/2)\|V-U\|_F^2$. The computation bounds $A$'s column-normalization error using rational outward square roots. The certified error $\epsilon$ from the approximate basis changes the payoff on any common two-axis rotation by at most $\epsilon(2+\epsilon)\sum_{i\in T}s_i$. The optimum for the approximate columns is computed from the exact Hermitian $2\times2$ discriminant, with an outward square-root enclosure. These bounds enclose the true maximum for each triple before the rational determinant-weighted sum.

**Exact weighted mixture.** In each positive-volume triple, mix the three possible anchors with the stored rational masses normalized *within that triple*. With anchor $f$, the other two effects are $X$ and $I-P_f-X$, both positive of trace one on $f^\perp$. Diagonalizing $X$ shows the pair is a mixture of two oppositely labeled orthonormal bases on $f^\perp$, each a permitted rotation of the anchored start. The verifier constructs $X$ by exact projection and trace correction, and checks both effects. It accumulates the triple mixtures with exactly the second witness's determinant probabilities into effects $E_i$. They sum to $I$, vanish on unused labels, and satisfy
$$
 (I-P_i) E_i(I-P_i)\preceq
 (\operatorname{tr}(E_i)/12-1/2000)(I-P_i)
$$
on the active labels. Testing against each $Y_i$ proves the all-cost lower bound.

## Search and replay

**Float.** The discovery search jointly varied complex rays, supported costs and the conditioning witness. It separately minimized the quadratic bound and the full rotated weighted payoff under all 42 repeated-label constraints. Across 23 descent endpoints the worst absolute quadratic score was $-0.0016690$ and the worst full weighted score was $-0.00036090$. The rounded certificate uses a slightly interior conditioning ratio and mixes in a small positive isotropic cost for strict arithmetic margins. The two weighted scores on that rounded data are approximately $-0.00030162$ and $+0.01398270$. [Joint adversaries](cpu_weighted_descent.json) · [Cost minimization](cpu_weighted.py)

**Float independent maximum test.** On each fixed geometry, the nonlinear search selects a feasible geometry and a separate convex solver minimizes its maximum rotation response. The SOCP has seven supported positive-semidefinite cost cones, a trace normalization and 420 Lorentz epigraphs for the optimized complex $2\times2$ rotations. Eigenvector cuts enforce each of the 42 repeated-label inequalities. A final small mixture with a strictly feasible isotropic tuple ensures each saved test cost has a strictly negative repeated-label score. A separate direct Hermitian eigensolve checks all 420 responses. At exact duplicate rays a singular start uses the archived SVD completion, so such floating rows only test that choice. The exact weighted obstruction uses nonsingular positive-volume triples.

| Replayed geometries | Count | Lowest normalized full rotation payoff |
|---|---:|---:|
| Prior GPU geometry archive | 426 | $+0.0053722660$ |
| New independent local descents, two batches | 60 endpoints | $+0.0025305159$ |
| Distinct main cloud finalists | 23 | $+0.0025533754$ |
| Distinct targeted cloud finalists | 14 | $+0.0025305599$ |

The weakest rotation across the 60 local endpoints has unrestricted visibility about 0.79118252. Within the targeted cloud finalists the lowest unrestricted visibility is 0.79118195. These values are numerical. [All 426](cpu_archive.json) · [35 descents](cpu_multistart.json) · [25 family refinements](cpu_family.json) · [Main cloud finalists](cpu_gpu_finalists.json) · [Targeted cloud finalists](cpu_gpu_targeted.json)

For independent verification from this folder, run the following. Both portable archives use only the standard library. The weighted obstruction tests seven deliberate changes and the flag theorem tests three. [Witness replay](cpu_witness_replay.log) · [Witness mutations](cpu_witness_mutations.log) · [Flag proof](cpu_flag.md)

~~~sh
here="$PWD"
(cd /tmp && python3 -IS "$here/cpu_witness.pyz")
(cd /tmp && python3 -IS "$here/cpu_witness.pyz" --mutations)
(cd /tmp && python3 -IS "$here/cpu_flag.pyz")
(cd /tmp && python3 -IS "$here/cpu_flag.pyz" --mutations)
~~~

The obstruction archive SHA-256 is `df28aed6868a3ae7e9804bf52c5e70e1deddbbf1759eaae1e51ec0f113695c3f`. To replay the discovery with NumPy, SciPy, CVXPY and Clarabel, run these from the experiment folder. Independent workers may finish in a different order. The exact archives replay their saved records without solver dependencies.

~~~sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 cpu_replay.py
python3 cpu_multistart.py --iters 180 --workers 3
python3 cpu_family.py
python3 cpu_weighted.py
python3 cpu_weighted_descent.py
python3 cpu_witness_fit.py
python3 cpu_witness_mixture.py
python3 cpu_witness_bundle.py
python3 cpu_flag_bundle.py
python3 cpu_finalists.py cpu_gpu_finalists.json rotation-results.json
python3 cpu_finalists.py cpu_gpu_targeted.json targeted-results.json
~~~
