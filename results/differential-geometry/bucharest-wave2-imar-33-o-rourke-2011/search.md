# WAVE2_IMAR-33: computational attack on O'Rourke–Vîlcu open problem 8.1 (slice curves)

Source: arXiv:1102.0823v2, §8.1. Question: does every slice curve C = P ∩ Π (P a convex polyhedron, Π a plane meeting int P) live on a cone to both sides?

**Outcome.** No counterexample exists in any family searched. Every slice side tested lives on its candidate cone and is visible from the apex. This includes the optimiser minima, which were re-checked exactly. The infimum of the visibility margin is 0, and it is approached only in degenerate limits (nearly flat polyhedra), never crossed. These results match the proof in `proof_attempt.md` (Lemma A) and confirm its hypotheses and conclusion independently. The proof was written by a sibling worker; this search did not depend on it.

## 1. Method

### Quantifiers

A side H of C lives on a cone if three conditions hold:
- C ∪ N_H embeds isometrically in some cone Λ (cone angle ≤ 2π, cylinder allowed);
- C encloses the apex;
- N_H is a vertex-free one-sided strip.

Visibility adds a fourth condition: every generator of Λ meets C exactly once. The paper's Lemma 3 says the cone is determined by the strip data alone, which are:
- the side lengths ℓ_j;
- the side angles θ_j at the corners. Corners are the crossings of edges of P with Π, plus any vertices of P on Π.

### Test (`slicecone.py: cone_test`)

1. Orient C with the strip on its left.
2. Develop the strip in ℂ: D_0 = 0, D_{k+1} = D_k + ℓ_k e^{iH_k}, with heading H_k = Σ_{j≤k}(π − θ_j).
3. The holonomy is z ↦ A + e^{iτ}(z − A), with τ = Σ(π − θ_j) = 2π − Ω_H by Gauss–Bonnet.
   - The candidate cone has angle |τ|.
   - The apex is A = D_m/(1 − e^{iτ}).
   - For τ = 0 the holonomy is a translation and the cone is a cylinder.
4. Visibility holds iff both of these hold:
   - A is strictly on the strip-normal side sign(τ) of every developed edge line;
   - the total polar angle swept around A equals τ exactly (winding check).
5. Margins:
   - `margin` = min over edges and endpoints of sign(τ)·sin∠(edge, A − endpoint).
   - `margin2` = signed distance of A to the edge line, divided by the distance of A to the segment. It is scale-free and has the same sign as `margin`, but does not go to 0 when the apex merely approaches a corner.
   - A winding failure is coded as −1 − |Δφ − τ|.
6. `embedding_test` is the weaker test: is C simple on the cone with the correct winding? It lifts C to (φ̃, log r) modulo the deck shift φ̃ ↦ φ̃ + τ.

### Two equivalent search spaces

- **`search.py`** uses P = conv(k points) and the plane z = 0, and scores the worse of the two sides. It has five modes:
  - Gaussian;
  - nearly flat (thickness 0.05, tilted);
  - very elongated (random rotation);
  - needle;
  - "few above" (2–3 vertices on one side).

  It runs Nelder–Mead with restarts.
- **`faceside.py` / `search2.py`** use the face-side form. Every side of a slice is R∖Q, where R = conv(Q ∪ {vertices of P on that side}) and Q = P ∩ Π is a planar face of R. Conversely, every pair (R, face Q) arises this way: take P = R ∪ pyramid(Q, p) with p just below Q.
  - Variables: the Q polygon (m = 3..8) and the upper points U (k = 1..6, z = e^s > 0).
  - Q shapes: round, long, Gaussian and "overhang" (U shifted off Q).
  - Objective: margin2.

  `check_faceside.py` confirms that the two formulations agree to 8e-15.

### Exact re-check (`exactcheck.py`)

1. Coordinates are converted to exact rationals (the exact value of each float).
2. Hull facets are found by brute force over all triples in exact arithmetic, and coplanar degeneracies are rejected.
3. Side membership uses exact signs, with no snapping.
4. Crossing points are exact rationals.
5. Angles, the development, the apex and the margins are computed with mpmath at 60 digits.

`recheck_exact.py` and `recheck_exact_face.py` apply this to every optimiser output.

## 2. Validation

| check | result |
|---|---|
| V1 synthetic curves drawn on cones of known angle and apex (2000) | apex recovered to 1e-7 relative; visibility verdict equals the truth in all cases |
| V1b non-monotone curve on a cone | correctly not visible; embedding simple |
| V2 Gauss–Bonnet, 400 generic slices: τ_H = 2π − Ω_H | max error 1e-14; α + β = total angle to 2e-15 |
| V2b planes through 1–2 vertices (317 slices) | GB error 8e-15 |
| V3 pyramid slice: \|A − D_k\| = 3-D distance from the pyramid apex to c_k | 4e-16, visible |
| V4 paper's positive classes: convex (540 sides), reflex (496), reflex loop with convex other side (44) | all visible (Thms 1, 2) |
| V5 paper Fig. 7: convex loop on a hip roof with ω(v1) = ω(v2) = π/2, cone angle π (`validate_fig7.py`) | spike crossing the ridge: winding −π ≠ τ = π, so it does **not** live on the cone; shortened spike: lives on the cone; shifted spike: lives but is **not visible**. All three match the paper's statements |
| float vs exact evaluator (100 sides) | 5e-15 |

Replay: `python validate.py; python validate_fig7.py`.

## 3. Results

No certified counterexample was found, and no side failed in exact arithmetic. Every optimiser output was re-checked exactly; all were visible, which is stronger than living on the cone.

| run | space | conditioning floor | optima | exactly non-visible | min exact margin (margin2 unless noted) |
|---|---|---|---|---|---|
| t1 | polyhedra, 5 modes, k=4..12, objective `margin` | none (float snapping, see §6) | 35 | 0 | margin 1.3e-8 (8-pt needle) |
| f1 | face side m=3..8, k=1..6, 4 modes | none | 100 | 0 | 2.2e-14 (very low pyramid, k=1) |
| c3 | polyhedra, objective margin2 | 1e-3 | 35 | 0 | margin 1.5e-3, margin2 1.5e-3 (k=4, "few above") |
| c3 | face side | 1e-3 | 100 | 0 | 3.4e-6 |
| x4 | face side, exact-hybrid objective (exact below 0.02), 'round' Q only (stride 4) | 1e-4 | X4F_N | 0 | X4F_MIN |
| x4 | polyhedra, exact-hybrid objective | 1e-4 | X4P_N | 0 | X4P_MIN |

The conditioning floor is a lower bound, relative to the diameter, on |z| of the vertices, on side lengths of C, and on |τ| and 2π − |τ|.

What the numbers show:
- The best (smallest) margin always sits at the conditioning floor. Lowering the floor from 1e-3 to 1e-4 lowers the minimum by about the same factor.
- The optima are nearly flat polyhedra with min|z|/diam equal to the floor. Their turn ratios τ_j/ε_j are close to ±1, for example (1, 1, 1, 0.998, −0.64, −1, −1, −1, −1, −0.997, 0.986) at k = 10 (`optimum_anatomy.py search_c3.json`). This is exactly the extremal pattern in Lemma A, where S → 0.
- So the visibility margin of slice curves has infimum 0, approached only by degenerating polyhedra. It is not crossed in any random, structured or optimised family.
- The weaker property, living on the cone (`embedding_test`), was never in danger: the winding check Δφ = τ never failed in exact arithmetic.

Random (non-optimised) sweeps gave the same picture:
- V4: 5632 sides in all classes, including 4552 sides in the "open" class (≥ 2 non-reflex corners, not covered by the paper's Theorems 1 and 2). All visible; minimum margin 4e-4.
- V6: 6792 sides, generic planes and planes through vertices. All visible.
- A float sweep of 20000 face-side configurations: minimum margin 2.7e-5, with τ near −2π. This is the "apex near a corner" limit, in which the sine-of-endpoint margin degenerates but margin2 does not. See the derivation in §4.


## 4. Relation to the proof (`proof_attempt.md`)

The proof needs only two facts:
- the angle bound |π − θ_j| < ε_j, where ε_j is the exterior angle of Q at c_j;
- the closure of Q.

Lemma A then gives S = Σ ℓ_k cos(H_k − τ/2) > 0, and Im A = S/(2 sin(τ/2)) in the frame of side 0. Numerical checks of each ingredient:

- **Angle bound on real slices** (`check_anglebound.py`): 6792 sides, generic planes and planes through 1–2 vertices. max |π − θ_j|/ε_j = 0.9999988 < 1, and there were 0 visibility failures.
- **Apex formula** Im A = S/(2 sin(τ/2)) (`intrinsic_test.py`): max relative error 3e-12.
- **Intrinsic version of the theorem** (`intrinsic_test.py`): any convex Q and any turns τ_j = r_j ε_j with |r_j| < 1, slice-realisable or not.
  - Random cases: 20000 curves, including the sharp ±1 patterns. 0 failures.
  - Adversarial Nelder–Mead over r ∈ (−1+10⁻⁶, 1−10⁻⁶)^m: minimum margin2 = 2.8e-7 > 0, reached at the extremal pattern r = (+1, −1, −1, −1, +1, +1), which is the sharp case of Lemma A.
- **Control: the bound is necessary.** Relaxing it to |τ_j| ≤ (1+δ)ε_j produces failures: 47/5000 for δ = 0.05, 441/5000 for δ = 0.2, and 1584/5000 for δ = 0.5. The test can therefore detect failures, and the angle bound is the operative property of slice curves.
- **Apex near a corner** (Q-vertex curvature concentrated at one corner, τ → −2π). To first order, the apex is A ≈ c_1 + e^{−iω_1/2}/(2 sin(ω_1/2)) · Σ_{i≠1} κ_i(c_i − c_1), where ω_1 is the curvature concentrated at c_1 and κ_i ≪ ω_1 are the small curvatures at the other corners. So A stays inside the apex-side wedge at c_1 (of angle q_1 + ω_1), at least ω_1/2 away from the wedge's edges. `margin` → 0 here only because A → c_1; margin2 stays of order 1.
- **Degenerate families** (`degenerate_family.py`): the oblique thin prism R = conv(Q, Q + (0.5, 0, h)) has τ = 0 (cylinder) and margin exactly 2h → 0, with τ_j/ε_j → ±1. The infimum 0 is therefore approached but not attained, as Lemma A's sharpness remark predicts.

## 5. Artefacts and replay

All files are in `state/jobs/bucharest-unsolved/solve/WAVE2_IMAR-33/`. Python is `python3`.

- `slicecone.py` — slicer, side angles, development, cone and visibility test, embedding test
- `faceside.py` — face-side formulation; `check_faceside.py` checks its equivalence
- `validate.py`, `validate_fig7.py` — validation V1–V5
- `check_anglebound.py`, `intrinsic_test.py`, `degenerate_family.py` — checks of the proof's ingredients
- `search.py N tag` — polyhedron search, output in `search_<tag>.json`
- `search2.py reps tag` — face-side search, output in `search2_<tag>.json`
- `exactcheck.py`, `recheck_exact.py search_<tag>.json`, `recheck_exact_face.py search2_<tag>.json` — exact re-checks; outputs are in `recheck_exact_*.txt`

## 6. Failed attempts and pitfalls

The first polyhedron search reported many "winding failures" (margin −7.28 = −1 − 2π). Every one was an artefact of float snapping. The code put vertices with |z| < 1e-11 onto Π, while the optimiser had driven the polyhedron to a thickness of about 1e-8. Two examples:
- the k = 4 optimum has z-coordinates (−1.2e-8, 2.0e-12, 1.3e-6, −1.28);
- several optima have τ = 2π exactly, which means no vertex is strictly on that side, so Π is effectively a supporting plane.

All 35 optima were re-checked exactly (rational coordinates, exact signs) and are visible on both sides. The minimum exact margin was 1.3e-8, at a nearly flat 8-point needle.

The search now uses exact signs (eps = 0) and margin2. Near-cylinder cases are evaluated with the apex formula down to |τ| = 1e-12, because the cylinder approximation has an O(τ) error.
