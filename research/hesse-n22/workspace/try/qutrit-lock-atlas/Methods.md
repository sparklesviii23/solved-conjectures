# Atlas methods and replay

The corpus contains 755 labeled frames and the four paths contribute 100 additional samples. Rows represent samples, so Hesse appears more than once. A row in either NPZ stores up to ten row-wise complex vectors and their weights. Slice the first `n` entries before using either array. Each row vector supplies the components of a ket, with projector `r[:,None] * r.conj()[None,:]`. The weights sum to three. Frame IDs join the NPZ arrays, metadata, scalar tables, and witnesses.

## Two visibility problems

`v_true` fixes every effect of the POVM after depolarization. The finite-dimensional qutrit SDP uses one three-effect block for each unordered triple, one binary block for each ordered pair, and a single-label block for each label. Its primal objective, dual objective and residuals are recorded. `v_leakage_unrestricted` optimizes the kernel inequalities with free label masses. Every fixed-effect simulator gives a feasible leakage simulator at the same visibility. The archive proves equivalence for the universal statement quantified over all POVMs. A single frame can have two different thresholds. [Archived quantifiers and proof](../qutrit-three-quarters-nullstellensatz/System.md)

A simple eight-label example explains the distinction analytically. Mix the computational-basis measurement and a flagged planar qubit tetrahedron with equal probabilities. Use the same flag $e_3$ and rotate the tetrahedron within the plane so that none of its four rays is orthogonal to $e_1$ or $e_2$. The leakage simulator can use the computational ONB alone and attains one. At visibility one, every nonzero term reporting a rank-one effect must lie on its ray. The planar tetrahedral rays have no mutually orthogonal pair and no orthogonal partner among the two computational planar rays. None can occur in an ONB of supported rays. Their positive effects therefore rule out a fixed-effect simulator at one.

The subset calculations maximize the free-mass leakage visibility restricted to the selected labels. A subset need not itself support a resolution of the identity with positive cone weights. The simulator still uses qutrit ONBs and can leave labels inactive. `k_min_at_075` counts the fewest labels needed for this problem. The isotropic dual bounds any strategy with at most two labels by 1/2. For three or four labels the search ranks candidate subsets, prunes using fidelity dual bounds, and compares surviving margins with the current best via the unrestricted lock SDP. The value fields give the numerical lower endpoint. The accompanying upper fields record the remaining uncertainty. The target subset tolerance is 0.00002. The label lists identify witnesses.

## Geometry

* The centered matrix has eight real coordinates in a Frobenius-orthonormal Hermitian basis. Full-dimensional inradii come from the nearest supporting facet, and volumes from an eight-dimensional convex hull. All lower-dimensional hulls have zero ambient inradius and volume. A null condition number or polar radius denotes infinity on a rank-deficient span. The raw projector Gram rank uses a 1e−10 eigenvalue threshold. Entropies use natural logarithms. The centered vertex Gram determinant vanishes whenever the cone weights supply a dependence.
* The weight min/max and weighted potential use the supplied positive POVM decomposition. When the cone representation is nonunique these are properties of this decomposition. The unweighted excess always subtracts 27/2 as specified, including outside nine outcomes.
* The distance to Hesse uses a symmetric mean of squared chordal distances to the nearest ray in the other set, followed by a square root. Ordered triples with nonzero anchor products define rotation- and phase-equivariant axes. The smallest distance across the resulting registrations is an upper estimate of the optimal alignment distance. A separated plane and flag use ordered pairs within the plane. The phased reference uses seven starting parameters followed by bounded one-dimensional local refinement. Duplicate rays count with multiplicity in the means.
* The reducible defect is a finite global calculation. For every subset S, compute the smallest eigenvalue of Σᵢ (1−2·1ᵢ∈S)cᵢPᵢ and add Σᵢ∈S cᵢ. The minimum over S equals the requested CP² minimum since the two pointwise branches can be selected independently.
* Ramsey comparisons use the formula (√88−1)/24 on overlap **amplitudes**. Collision comparisons use squared overlaps. Bargmann phases omit triples with product modulus at or below 1e−12. Near-real means |sin(arg Δ)| < 0.001. Determinant and modulus summaries include zero triples. The triple determinant is the squared modulus of the three-ket determinant, equivalently the determinant of the complex amplitude Gram submatrix.
* Partition observables use all 280 unordered partitions of nine labels into triples. Z₁ and Z₂ are unnormalized sums. H₁ refers to the normalized weights. Other outcome counts have no such partition law. If the normalizer vanishes, its entropy and visibility are undefined. The weighted triple masses from the law determine an SDP with fixed label traces. The field `v_gurvits_D1` uses the leakage inequalities, and `v_gurvits_D1_matrix` uses full matrix matching for equal-weight frames.

## Local sensitivity

The coordinates are the real and imaginary components of a Parseval matrix with rows √cᵢ ψᵢ. Perturbed matrices retract to this manifold by right polar normalization. `local_grad_norm` centrally differences the supporting hyperplane from the full SDP dual in every ambient real coordinate at step 1e−5. This gives the norm of the envelope derivative at differentiable points. When multiple dual optimizers exist, it describes the particular optimizer returned. `local_fd_directional` separately differences **two new full SDP optima** along a deterministic unit tangent direction at steps ±0.0003. Their raw optima are stored beside the derivative.

## Reproduction

The calculations used Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1 and Clarabel 0.11.1. Execute from this atlas directory. To rebuild the environment, use `uv venv --python 3.13 .venv` followed by `uv pip install --python .venv/bin/python -r requirements.txt`. Archive modules are imported read-only with bytecode output disabled. Use `--force` to regenerate cached stage values after a code change.

```sh
.venv/bin/python -B generate_corpus.py
.venv/bin/python -B search_n8.py --jobs 5
.venv/bin/python -B extract_atlas.py --jobs 6
.venv/bin/python -B refine_paths.py
.venv/bin/python -B refine_lock_switches.py --jobs 3
.venv/bin/python -B sweep_zero_bias.py --jobs 2
.venv/bin/python -B verify_hesse_support.py
.venv/bin/python -B analyze_atlas.py
.venv/bin/python -B plot_atlas.py
.venv/bin/python -B verify_atlas.py --replay-archives
```

Scalar JSONL uses JSON null for undefined or unresolved fields. Empty CSV cells carry the same meaning. See the [corpus notes](Corpus.md), [lock solver notes](Lock-methods.md), [empirical results](Result.md), and [proof roadmap](Roadmap.md) for interpretation and coverage.

The [50-group coverage index](data/coverage_50.json) maps each numbered item to its fields and gives non-null counts. The [minimum-support refinements](data/geodesic_support_refinements.json) and [optimizer refinements](data/geodesic_lock_refinements.json) distinguish observable grid changes from numerical estimates of a crossing.
