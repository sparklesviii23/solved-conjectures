# Pivot-conditioned Bochner–Bessel certificate

**float** — The strongest tested G1 formulation on the cost cut returned a finite LP dual objective of **0.1526291970**, exceeding 1/12 by **0.0692958637**. Core-4 returned **0.1364742604** on the cost cut and **0.1371438080** on the frame cut. A universal majorant using these same multipliers must pass the finite physical rows. The dual mixtures therefore give numerical obstructions to reaching 1/12 in this 40-variable family. They supply no frame with visibility equal to 1−3 times the LP objective.

| Status | Rule and cut | Frame/cost cases | Ordered rows | Ordered optimum | Permutation-summed rows | Permutation-summed optimum | Dual excess over 1/12 |
|---|---|---:|---:|---:|---:|---:|---:|
| float | G1, cost | 72 | 33,732 | 0.1590770890 | 9,027 | 0.1526291970 | +0.0692958637 |
| float | Core-4, cost | 72 | 33,732 | 0.1394311194 | 9,027 | 0.1364742604 | +0.0531409270 |
| float | Core-4, frame | 80 | 37,480 | 0.1410624672 | 10,030 | 0.1371438080 | +0.0538104747 |

**float** — On the residual domain after all contact-axis binary tests, the closest fit was Core-4 with the frame cut at **0.1148470564**, still **0.0315137231** above target. These LPs add three binary-surplus columns and evaluate only samples satisfying every ordered binary inequality. G1 with the cost cut reached **0.1293297522**. The different sample sets and domains matter when comparing the objectives.

| Status | Rule and cut after binary exclusions | Cases | Ordered rows | Ordered optimum | Summed rows | Summed optimum |
|---|---|---:|---:|---:|---:|---:|
| float | G1, cost | 70 | 32,764 | 0.1388463593 | 8,759 | 0.1293297522 |
| float | Core-4, frame | 57 | 26,488 | 0.1199948744 | 7,098 | 0.1148470564 |

## Pivot normalization

**exact** — For fixed k let νₖ put mass cᵢ on the phase-fixed projected vector φᵢ for every i ≠ k, with tᵢ = ‖φᵢ‖². The trace of the original Parseval identity gives mass m = 3−cₖ. Its plane block gives ∫φφ* dνₖ = I₂, hence ∫t dνₖ = 2. Its axial and off-diagonal blocks give ∫(1−t) dνₖ = 1−cₖ and ∫√(1−t)φ dνₖ = 0. Enforcing the proposed mass 2 would force cₖ = 1. The rational tetrahedral example has cₖ = 3/4 and mass 9/4. Tilting νₖ by t gives a different measure of mass 2 and changes the other constraints. The LP uses the pivot-excluded measure throughout. [Normalization verifier and four mutations](verify_mass.py)

## Fit and dual interpretation

**float** — Draw k with probability cₖ/3, and i,j independently with probabilities qᵢ = cᵢ/m on the pivot-excluded labels. Duplicate i,j pairs are retained with zero determinant. The conditional loss row is m²Dₖᵢⱼ times the actual triple cost divided by two. Integration restores the original Gurvits weights on unordered triples. G1 uses the least of the three exact-formula Givens losses evaluated in double precision. Core-4 uses the least of its polar loss and three compressed two-dimensional eigenvalue losses. Both preserve the cost eigendirections of the tuple.

**float** — With μᵢ = tr Yᵢ, let Bᵢ = √Yᵢ, gᵢⱼ = √(μᵢμⱼ), and Hᵢⱼ = tr(BᵢBⱼ). The row budget b is m(μᵢ+μⱼ)/2+cₖμₖ. Two alternative trace estimators give signed shifts with zero integral. Further signed shifts use the radial moment and the off-diagonal conservation against cost-dependent test functions. Each cost-cut row uses the conditional scalar m times the pair average of (1−tᵢ) tr(YᵢPₖ), minus τb. Its conditional expectation is J_Y(Pₖ)−τS. The frame variant uses the corresponding moment of tᵢ(1−tᵢ) minus δ, scaled by μₖ. Pair averages here express linear one-point moments inside the ordered-pair integral. The objective retains the adaptive minimum.

**float** — For z = ⟨φᵢ,φⱼ⟩/√(tᵢtⱼ), take real parts of zʰ times the Jacobi polynomial of orders (0,h) evaluated at 2|z|²−1. Use (degree,h) in {(0,1),(1,0),(0,2),(1,1),(2,0),(2,2),(3,0)}. Each disk harmonic has radial powers (tᵢtⱼ)ᵃ for a = 1,2. Its Gram kernel is paired separately with gᵢⱼ and Hᵢⱼ. The radial factors resolve zero-radius pairs. The nonnegative Bessel slack is 2S−‖Σ cᵢBᵢ‖²_HS, using the sharp dimension-three constant from the archived Theorem 2 and restoring the excluded pivot in the expansion. [Theorems 2 and 3](../qutrit-reducible-core4-proof/Result.md) · [Menegatto and Peron, disk-polynomial characterization](https://www.sciencedirect.com/science/article/pii/S0022247X00972640)

**float** — For the positive low mode hᵢ = √(1−tᵢ)φᵢ, its q-weighted Gram operator annihilates √q and has norm at most 1/m by the plane Parseval identity. Projecting √(qᵢμᵢ) orthogonally to √q pays for its contribution with Var_q(√μ)/m. Applying the same split componentwise to Bᵢ gives the second payment (E_q μ−‖E_q B‖²_HS)/m. Both retain the geometric cross terms. Here √q is proportional to the pivot-excluded √c vector.

**float** — Writing F for the zero-integral terms and P for the nonnegative-integral terms, the majorant constraints are L ≤ τ_fit b + Fλ − Pη with η ≥ 0. The ordered formulation enforces each row. The second enforces its probability-weighted sum over permutations of each label multiset within the same frame and cost. The code checks the moments and the signs of the integrated slacks. It saves the active dual rows, weights, costs, physical case and label indices, and primal multipliers. Each final primal row residual is below 1.5×10⁻¹³ and each reported dual objective agrees with the primal optimum within 10⁻⁷. The 9 active G1 permutation-summed rows already force its reported objective. [G1 run](G1_cost.log) · [G1 active dual](G1_cost_permutation_sum_witness.npz) · [Core-4 cost run](Core-4_cost.log) · [Core-4 frame run](Core-4_frame.log)

**exact** — A coarse feasible continuum dual coefficient for this formulation is 2/3. For triple column matrix X with Gram G, the polar basis U satisfies U*X = √G and tr G = 3. Spectral calculus gives √G ≥ G/√3, so each matching polar column has squared contact overlap at least 1/3. A supported PSD cost of trace μᵢ therefore charges that column at most (2/3)μᵢ. Both rules admit the polar value, G1 via the identity Givens rotation. Thus the loss row is bounded by 2/3 times the included-trace estimator. Set the multiplier of its difference from b to 2/3 and the others to zero. This supplies a continuum upper bound alongside the finite numerical lower obstructions. The 1/12 certificate remains open. [Standalone coefficient verifier and three mutations](verify_budget.py)

## Reproduction

Run from the checkout root after the final Phase 1B witness files are available. The first two commands are **exact** and run independently of the archived proof scripts. The LP commands are **float**.

~~~sh
root="$PWD"
p=try/qutrit-pivot-bochner-bessel
(cd /tmp && python3 -IS "$root/$p/verify_mass.py")
(cd /tmp && python3 -IS "$root/$p/verify_budget.py")
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=try/qutrit-lock-atlas/.venv/bin/python
"$py" "$p/pivot.py" --rule G1 --cut cost
"$py" "$p/pivot.py" --rule Core-4 --cut cost
"$py" "$p/pivot.py" --rule Core-4 --cut frame
"$py" "$p/pivot.py" --rule G1 --cut cost --binary
"$py" "$p/pivot.py" --rule Core-4 --cut frame --binary
~~~
