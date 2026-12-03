# Eleven neighborhoods below 1/12

**Exact.** For each row, let the center be the archived dyadic weights and ray vectors. Every exact qutrit Parseval frame of that size within the stated radius satisfies G2 loss/S < 1/12 for every PSD contact cost with S positive. Match the labels and choose unit representatives so that each Euclidean ray-vector displacement and each absolute weight displacement is at most the radius. A common unitary or relabeling transports the construction. The radius is sufficient and can underestimate the available margin.

**Float.** The last column is the largest normalized compressed-matrix eigenvalue observed across 64 perturbed Parseval frames per case. The cloud NVIDIA RTX PRO 6000 Blackwell Server Edition used float64 and complex128. The rational checks ran in isolated Python processes on its host CPU. All 11 oversized-radius mutations failed the final label inequality. The GPU was released.

| support | rays | certified radius (exact) | sampled maximum (float) |
|---:|---:|---:|---:|
|26|5|0.000398207|0.058691140374|
|8|7|0.000087544|0.077439397421|
|15|7|0.000161743|0.071874756458|
|30|9|0.000089166|0.076403604111|
|11|9|0.000140163|0.072079579075|
|28|9|0.000188556|0.070280118995|
|9|9|0.000135980|0.073098527339|
|4|9|0.000131161|0.073958885260|
|22|6|0.000185297|0.071165177218|
|19|5|0.000229494|0.070446766504|
|14|5|0.000218109|0.071815099977|

## Exact perturbation argument

Replay the fixed-frame matrix certificate first. Write b for its bound and M_i for the determinant-weighted mixture of projectors assigned to label i. At the center Q_i M_i Q_i ≤ b c_i I. At a neighboring frame reuse the mixture weights and anchor test vectors and recompute each basis. G2 can choose each of those bases on its own triple, so the mixture still gives an upper bound.

For each triple let X be its three ray columns, d=|det X|, C the product of its weights, and m=C d². Write ρ for the radius and h=1/1000 for the maximum permitted radius. The column norms are at most 1.001, so multilinearity and Hadamard give |d′−d|≤3.01ρ. The product rule by telescoping bounds |C′−C| by ρ times the sum over the three pairs of (c_j+h)(c_k+h). Consequently |m′−m|≤ρ times this sum times (d+3.01h)², plus ρ C·3.01(2d+3.01h). The checker rounds d outwards.

Normalizing a center ray against its unit neighbor changes the representative by at most 2ρ. Its line projector and its complement therefore change in operator norm by at most 2ρ. Compressing a projector with the two outer Q_i factors costs at most 4ρ in addition to the projector's own change. For an anchor a with fixed test vector v, the vector Q_a v changes by at most 2ρ‖v‖. Normalization bounds the line-projector change by 4ρ‖v‖/‖Q_a v‖, and the complementary line adds at most 2ρ. If the neighbor projection vanishes the same bound permits any line in that plane, since the right side is then at least one. The anchor's own compressed projector is identically zero.

For a polar basis, σ_min(X)≥d/4 since the other two singular values have product at most ‖X‖_F²<4. With W=polar(X) and W′ any unitary polar factor at the neighbor, optimality gives σ_min(X)‖W′−W‖_F²/2 ≤ Re〈W′−W,X′−X〉. Since ‖X′−X‖_F≤√3ρ, every column projector changes by at most 32ρ/d. All center polar denominators were checked positive. A singular neighboring triple has zero determinant weight.

For each label the checker sums the mass-change bound plus the center mass times the compressed-projector change, with mixture weights and upward rounding. Call the resulting slope s_i. The final rational check is b c_i + s_i ρ < (c_i−ρ)/12. Pairing with PSD contact costs gives the claimed strict bound after division by S. The mutation increases the radius past the first limit certified by these inequalities. Rejection tests the verifier's sensitivity and does not imply a counterexample at the larger radius.

The neighborhoods contain exact physical frames. With V=Σ c_i r_i r_i*, the verifier checks ‖V−I‖ and every squared-norm defect below e=10⁻¹⁰. Whitening by V⁻¹/² changes each ray by less than 3e. Renormalizing each whitened ray and absorbing its squared norm into its weight changes rays and weights by less than 10e from the archive. Every certified radius exceeds 10⁻⁸.

## Coverage and the rare-weight boundary

**Exact.** These eleven certificates have centers of sizes 5, 6, 7 and 9. They assume the same support size throughout each neighborhood. They supply no covering argument on any full support-size stratum. For the qutrit POVM simulability question, splitting effects into rank-one pieces and using convexity reduces the geometry search to at most nine positive weights. Indeed, more than nine Hermitian ray projectors are real-linearly dependent. A dependence has coefficients of both signs by taking the trace. Slide weights along that dependence to both nonnegative endpoints, preserving the frame identity. Each endpoint loses a label and the original frame is their convex combination. Repeat and coarse-grain after simulation. This reduction applies to the simulability conclusion and does not assert convexity of the specific G2 loss.

**Exact.** For a positive-weight label i in an exact frame, its normalized triple mass equals
m_ijk/c_i = c_j c_k |det(r_i,r_j,r_k)|².
The sum over unordered j,k different from i is exactly one. To see this, project the other weighted columns onto the plane perpendicular to r_i, where their frame operator is I₂. Cauchy–Binet evaluates its determinant as that sum. This formula extends to a trial unit direction of weight zero at a smaller exact frame. The normalized costs for a rare label can therefore have a finite, nonzero limit. Bounding the raw mass of triples meeting a rare set alone cannot bound the normalized matrix for each rare label.

### Exact extension to arbitrarily many additional rays

Use half of any tabulated radius for the matched original labels. Allow any number of extra labels in arbitrary directions with total weight ε ≤ 1/2000. Require the complete frame to be exactly Parseval. The same strict all-cost G2 conclusion holds.

On core-only triples use the old mixture. The perturbation estimate for that sub-sum used only norms, weights and determinant products, so it remains valid when the core by itself is incomplete. At half radius, its gap from c′_i/12 is greater than c_i(1/12−b)/2, by the full-radius check. Also ρ<c_i from that check and nonnegative slope, so c′_i≤3c_i/2. The normalized gap therefore exceeds (1/12−b)/3.

On every triple containing an extra label choose an extra label as anchor and use an orthogonal completion. Its own compressed contribution is zero. For any core label, the newly assigned normalized matrix has norm at most the sum of c′_j c′_k over pairs containing an extra label: the unit-column determinant has magnitude at most one. This sum is at most ε times the total frame weight, hence at most 3ε. For any extra label i, a nonzero compressed contribution requires a *second* extra label in its triple, since otherwise i was the anchor. Cancel c′_i in the determinant weight and obtain exactly the same bound 3ε, independently of the size of c′_i. Double-counting some pairs in this estimate only enlarges the bound.

Across all eleven certificates b≤97/1250, and 3/2000 < (1/12−97/1250)/3. Every core label therefore remains strictly below its normalized budget. Each extra label has normalized loss at most 3/2000 < 1/12. Pairing these matrix inequalities with the costs proves the extension, including any number of simultaneous rare labels. This corollary follows algebraically from the verified radii. The CUDA perturbations in the table used fixed support size.

**Open.** The next uncovered regime consists of backgrounds outside the certified regions, including frames with several moderate-weight rays. A useful next experiment is to search there for the smallest remaining margin and develop a bound uniform over a whole family of backgrounds. The rare-ray extension does not establish a global covering. N22 remains open.

## Reproduction

Run from the project root with the archived sibling directories in place. The GPU script checks the exact device family before sampling and prints all per-case outputs.

```sh
v="$PWD/try/qutrit-neighborhood-proof/verify_tube.py"
(cd /tmp && for id in 26 8 15 30 11 28 9 4 22 19 14; do
    python3 -IS "$v" "$id" || exit 1
    if python3 -IS "$v" "$id" mutate; then exit 1; fi
done)
python3 try/qutrit-neighborhood-proof/cloud.py
```
