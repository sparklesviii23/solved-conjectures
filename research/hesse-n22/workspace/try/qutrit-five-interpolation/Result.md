# A six-dimensional five-ray cell at visibility 3/4

**Exact.** All 144 center angle nodes admit a projective simulator at visibility 21/25. Every rank-one qutrit POVM represented by the following closed shape box and **arbitrary values of both fold angles** admits a projective simulator at 3/4. These are primal simulations, so the guarantees hold for every admissible cost.

| Coordinate | Lower | Upper |
|---|---:|---:|
| b₁ | 0.32 | 0.34 |
| b₂ | 0.35 | 0.37 |
| b₃ | 0.39 | 0.41 |
| b₄ | 0.42 | 0.44 |
| x | 0.47 | 0.49 |
| y | 0.50 | 0.52 |

Here b₅=2−Σ₁⁴ bᵢ and the effect traces are cᵢ=1−bᵢ. The whole box is in the ordered chamber, including a tie between b₄ and b₅ on its boundary. All triangle inequalities stay strict. The previous linear cuts hold strictly in their *remaining* direction at every vertex, and the box is disjoint from both formerly deducted dyadic cells. The resulting new six-coordinate volume is exactly (1/50)⁶ = **1/15,625,000,000**. Dividing by the exact previous remaining volume in ../qutrit-five-global-075/region.py gives approximately **0.0000287841816983%**. The denominator is the phase-independent shape partition. Some individual configurations may have other proofs; this percentage is neither a probability nor a count of physical POVMs.

## From 144 center certificates to the whole box

**Exact proof.** chart.py works in a single qutrit coordinate system over the entire box. In the two-dimensional Naimark complement, put the left pair sum on the z axis and the right pair sum in the xz plane. Their lengths are x,y and their included angle has cosine (b₃²−x²−y²)/(2xy). The singleton closes the weighted Bloch polygon. At zero folds diagonalize the left and right row pairs. Their squared singular values are p±=(b₁+b₂±x)/2 and q±=(b₄+b₅±y)/2. In this basis the 5-by-2 complement is W=[A;T] with A=diag(√p₊,√p₋) and T given in chart.py by the real spinors for the singleton and the two right-pair eigenstates. The Bloch closure and total trace two give T* T=I−A². Hence the 5-by-3 matrix

    V = [−T* ; I − T(I+A)⁻¹T*]

has V*V=I and W*V=0. Undo the two row rotations using their individual squared row norms bᵢ. The folds multiply the first row in each pair eigenbasis by an arbitrary unit phase before undoing the rotation. These are the rotations about the corresponding pair sums on the Bloch sphere. Independent row phases and a common change of output basis do not change the simulation claim. Each physical effect is the outer product of a row of the form a+z b. Within a pair a and b are orthogonal because the two eigenrows of the complementary projection are orthogonal. The singleton has no phase dependence.

**Center and vertices.** fit.py solves the full 35-label-multiset qutrit program and rounds the ternary block proposals. verify.py checks rational block positivity, unit traces and the exact slot sum, and normalizes the integer masses to form a projectively simulable measurement M. For each target E it checks positivity label by label of

    D_(1/u)(D_v(Eᵢ)−αMᵢ),   u=177/250,

for one common mixture weight α per measurement. The positive residuals sum to (1−α)I, so the archived universal simulator at u supplies that part. The ternary qutrit block characterization and universal u are the same inputs as in the previous five-ray proof.

The algebraic target effects are outward-enclosed with fixed-point interval arithmetic (72 fractional bits). The grid for the positivity test has spacing 10⁻¹⁰. Each real or imaginary coordinate of E is within two grid steps of its integer representation and each coordinate of the rational mixture M within one. Hermitian row sums give operator errors bounded by ten and five steps respectively. After the inverse-noise map, the checker subtracts 100 steps times I before checking Sylvester's criterion with integer arithmetic. This allowance also covers the trace approximation of M. No floating-point positivity test enters the proof.

The 144 center nodes pass at **0.84**. All 64 spatial corners times 144 phase pairs pass at **33/40 = 0.825**. The checker first attempts to reuse a center simulator with a new residual. The saved local certificate uses 7,361 separately fitted corner mixtures and 1,855 center reuses. The visibility for a whole box is established by the following two interpolation bounds.

**Angular interpolation.** The 12 rational phases in each variable have adjacent angular gaps with half-angle cosines greater than γ=0.965. Their convex hull contains the disk of radius γ. Choose phase pairs at each corner with means γz and γw for the desired folds z,w. For the row a+zb, interpolating its effects damps its off-diagonal term by γ, giving operator error at most (1−γ)‖a‖‖b‖ ≤ (1−γ)cᵢ/2, preserving its trace.

**Spatial interpolation.** At fixed phases, multilinear interpolation of the 64 corner effects has error bounded by the sum of h² sup‖∂²ₖEᵢ‖/8 over coordinates, with h=1/50. This follows by telescoping the six linear interpolation operators, which are contractions in the supremum norm, and applying the one-variable interpolation error bound. No mixed derivatives are required. enclose.py propagates outward intervals for the value, first derivative and pure second derivative of the common-gauge row expressions on the entire box. For a row r, curvature.py uses

    ‖∂²(rr*)‖ ≤ 2‖r‖‖r″‖ + 2‖r′‖².

The bound applies uniformly over phases by taking coordinatewise absolute-value bounds on the two row terms' derivatives. Dividing by the smallest possible cᵢ for each label gives a spatial error below **0.008761 cᵢ**. All traces cᵢ are affine in shape, so the interpolated effects and true effects have exactly the same traces. The angular bound also averages with the correct trace. The combined relative error e is at most 0.0175 plus the verified spatial bound.

Let F be the interpolated measurement. D_b(F) is simulable by convexity with b=33/40. For v=3/4 the normalized residual construction uses (v/b) of that simulator. Its remaining effects after inverse D_u have minimum eigenvalue at least cᵢ[(1−v/b)/3−(v/u)e]. The checker proves the bracket strictly positive in rational arithmetic. The remaining effects sum to (1−v/b)I. This proves ordinary projective simulability throughout the cell, including the unsampled angles and spatial interior.

## Numerical run and reproduction

**Float.** The cloud NVIDIA RTX PRO 6000 Blackwell Server Edition ran the unrestricted visibility program at the 144 center nodes in float64/complex128. The lowest GPU estimate was 0.8454612453, the highest 0.8708523999, and the maximum slot-coordinate residual was 1.03e−5. An independent cloud-host Clarabel solve gave a minimum rounded proposal of 0.8454959. The proof uses the checked lower bounds, independently of convergence to an exact optimum.

The proof data and all standard-library modules needed for the exact replay are in this directory. From the project root:

```sh
d="$PWD/try/qutrit-five-interpolation"
(cd /tmp && python3 -IS "$d/verify.py")
(cd /tmp && ! python3 -IS "$d/verify.py" omit && ! python3 -IS "$d/verify.py" flat)
```

The first mutation deletes a required center node. The second weakens the phase interpolation bound enough to fail the final residual check. To regenerate numerical proposals in a scratch copy of the checkout with NumPy, SciPy, Clarabel and CUDA PyTorch:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 "$d/gpu_nodes.py"
python3 "$d/fit.py"
python3 "$d/corners.py"
(cd /tmp && python3 -IS "$d/verify.py")
```

The achieved volume is a lower bound on what this method could cover. Optimizing the box size and proving coverage of the rest of the five-ray domain remain open.
