# Five-ray qutrits at 3/4

**Exact.** Near-flag case 63 has a projective simulator at visibility 79837/100000. At 3/4 the simulator extends to every physical POVM whose five effects differ from the archived effects by at most 1/60 of each respective archived trace in operator norm. A separate interior two-angle family passes at 79/100, with a 1/100 relative effect neighborhood at 3/4. These primal certificates apply to every admissible cost.

**Open.** The whole five-ray theorem remains unproved. Three uniform inequalities and an additional interior cell reduce the earlier phase-independent outstanding six-coordinate volume by approximately 3.75448%. The residual volume is positive. Other frame-specific certificates may cover individual frames inside it. Coordinate volume gives no probability or measure on physical POVMs.

## Case 63 and the full SDP

**Float.** The input is record 63 (zero-based, stored index 63) of ../wall4_five_search.json. The copy case63.json has SHA-256 f841649ceab563e7cb8745a5b90655f010d1a2dc7b60a9b058719ce9568bb2f4. The smallest and largest weights are approximately 0.49862211 and 0.99998064. On a Quadrillion NVIDIA RTX PRO 6000 Blackwell Server Edition, the full visibility program in float64/complex128 returned 0.7984587362598603 with maximum slot-coordinate agreement residual 1.14e-9. The cloud-host Clarabel solver returned 0.7984587419816633 (AlmostSolved, primal and dual residuals 5.79e-9 and 4.87e-9). The stored reference is 0.7984587451489296. None of these numbers is an exact upper bound.

Both implementations include all 35 unordered three-label multisets, with repetitions. For a multiset the three PSD slots have equal trace m and sum to mI. Their contributions sum over matching output labels to the target effects. The ternary qutrit characterization makes this the unrestricted projective simulator cone. In CUDA the cone step projects 3-by-3 Hermitian matrices onto PSD; the other step enforces all linear constraints including the free visibility. The orthonormal Hermitian coordinates give an ordinary Euclidean projection. Scalar and traceless coordinates have separate projections. The local case-63 certificate was fitted from the independent CPU solver.

**Exact.** In verify.py the six retained multiset blocks have rational masses. The checker normalizes their masses, reconstructs the third unit-trace slot as I minus the first two, and checks strict positivity by principal minors for all slots. They produce exact POVM effects M_i. Let A_i be the raw dyadic outer products in the archive and c_i their traces. With w=0.79845874 used only as a rational fitting parameter, the checker bounds ε_i=‖M_i−D_w(A_i)‖ by rational row sums. For target v put α=v/w and use the archived universal simulator at u=177/250. For any physical target E with ‖E_i−A_i‖≤ρc_i, the correction is D_(1/u)(D_v(E_i)−αM_i). It sums to (1−α)I. Each correction is positive because the checker verifies

    (1−α)c_i/3 > (2v/u−1)ρc_i + α(2/u−1)ε_i.

This gives v=0.79837 at ρ=1e−10 and v=3/4 at ρ=1/60. The archive stores approximate Parseval vectors. For V=Σ A_i the checker bounds ‖V−I‖ by 1e−12. Whitening by V^(−1/2) therefore produces an exact physical frame with relative effect displacement below 5e−12, inside both radii. All numerical solvers used the archived coordinates.

## Uniform cuts at 3/4

**Exact.** Write c_min and c_max for the extreme weights. Any one of these conditions suffices:

- c_min ≤ 13/100.
- 1−c_max ≤ (9/4000)c_min.
- A pair of unit rays has squared overlap at least 1799/1800.

For the first cut region.py adapts the small-effect construction in ../Five-outcome-global.md. For removed trace t and R=(1−t)^(-1/2), simulate the whitened four-ray measurement at b=0.82 with mass λ=(v/b)(1−0.90t). The flag/plane branch and inverse-noise correction are those of the archived proof. The code checks the positivity of the correction across every overlap z∈[0,1] and every t≤0.13 by exact Bernstein coefficients. The three polynomials after clearing denominators have bidegrees at most (6,1), (6,1), (12,2). The cut covers the lower-support limit.

For the second, pinch the whole measurement along the line of its largest effect. The reference measurement has a common reducing line and hence the archived simulator at h=793253/1000000. Mix it with probability α=0.72. If a target ray has squared overlap z with the distinguished line, the residual after inverse D_u, divided by its effect trace, has an unused scalar direction of value a=(1−α−(v−αh)/u)/3. In the two occupied directions its diagonals are a+kz and a+k(1−z), where k=(v−αh)/u, and its off-diagonal magnitude is (v/u)√(z(1−z)). The determinant is a(a+k)−[(v/u)²−k²]z(1−z). Parseval bounds z for every other ray by (1−c_max)/c_min. The distinguished ray has z=1. The rational inequalities prove positivity for the entire slab, independent of both fold angles. In particular this covers the whole weight class of the physical case-63 frame.

For the third cut, use the archived pair-merging and whitening construction. A squared fidelity defect of δ or less incurs relative radius at most (√δ+2δ)/(1−2δ). The verifier proves this fits the residual budget starting from the 0.82 four-ray simulator at δ=1/1800.

## Interior and remaining set

**Exact.** fibre.py constructs a separate Gaussian-real rational isometry by rational rotations and folds two disjoint row pairs about their pair Gram eigenprojectors. The 144 rounded primal proposals in fibre.json.gz are checked by verify_fibre.py, adapted from the archived five_node_check.py. At every node, trace-one PSD slots, aggregate effects and rational residuals certify b=0.845. The 12 phases enclose a disk of radius 0.965. A folded row is a+zb with orthogonal pieces. Interpolation displaces the effect by at most (1−0.965) times half its trace, preserving trace. The inverse-noise inequality therefore certifies the entire two-angle family at 0.79. It also covers relative perturbations of 1/100 at 3/4. The archived interval map from shape coordinates to effects certifies the new six-dimensional cell with lower numerators (3875846,4203293,7405904,8415480,1840754,8644384) and common denominator 16777216. It is disjoint from the previously certified interior cell.

**Float.** The independent CUDA solve at the 144 interior nodes reported minimum 0.85234204 and largest slot residual 2.66e−5 after 640 iterations. The minimum rounded Clarabel proposal visibility was 0.8523527. Across a separate 64 random and 64 near-flag perturbed isometries, the smallest 320-iteration CUDA estimate was 0.80031974. Its sweep-wide maximum slot residual was 3.87e−4. The latter sweep was exploratory and included no filter for the prior coverage.

**Exact.** region.py clips the archived six-coordinate domain with the small-effect, flag and two ordered-pair collision halfspaces, then subtracts the old and new closed cells (boundaries have zero coordinate volume). It verifies all corners lie in the clipped domain and the cells are disjoint. The remaining coordinate volume is

    51847166391571926795755863957442687162550331010042333978407669389727846805475991879350279772157 / 233184102805738653684333554231574664061425995283062995071119296299008000000000000000000000000000000.

This is approximately 96.24552% of the earlier outstanding phase-independent volume, or 96.05276% of the original coordinate volume. The shape coordinates (0.33,0.36,0.40,0.43,0.48,0.51) satisfy every retained halfspace strictly and are outside both checked cells. They identify a remaining shape of this partition. Its visibility is undetermined by this coverage test.

## Replay

From the checkout root, all exact replays use only the standard library, the local data, and the existing sibling archive try/verify_five_global.pyz. Mathematical inputs are the four-ray 0.82 theorem, the unrestricted 0.708 theorem, the reducing-line theorem and the archived shape and angular bounds. The stricter bounds use the standalone code in this folder. The clean cloud replay also rejected a negative ternary slot, an overclaimed visibility and a deleted phase node. The GPU allocation was released.

```sh
d="$PWD/try/qutrit-five-global-075"
(cd /tmp && python3 -IS "$d/verify.py" && python3 -IS "$d/verify_fibre.py" && python3 -IS "$d/region.py" volume)
(cd /tmp && ! python3 -IS "$d/verify.py" badslot && ! python3 -IS "$d/verify.py" overreach && ! python3 -IS "$d/verify_fibre.py" omit)
```

To repeat the numerical work in a scratch copy of the checkout with NumPy, SciPy, Clarabel and CUDA PyTorch installed:

```sh
export PYTHONPATH="$PWD/try/qutrit-disproof-hunt"
python3 "$d/cloud.py"
python3 "$d/pack.py"
python3 "$d/replay_cloud.py"
```

The cloud workspace stores the original case-63 run log in n22-five-global-075/run.log and the completed exact output in n22-five-global-075/replay/qutrit-five-global-075/exact-replay.log.
