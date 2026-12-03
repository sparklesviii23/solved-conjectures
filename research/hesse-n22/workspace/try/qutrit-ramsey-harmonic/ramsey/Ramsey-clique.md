# Ramsey squeeze on the single-triple test at visibility 3/4

Status labels used throughout: **[P]** proved in this note, **[X]** exact arithmetic check in `verify_ramsey.py` (rational / outward-rounded), **[F]** floating point only, **[C]** cited.

Short verdict: the Ramsey + Parseval squeeze gives **no contradiction, no forced bound on the largest or smallest overlap, and no reduction in dimension**. The frames that fail the single-triple test form an open, full-dimensional set which contains a neighbourhood of every SIC and also contains frames with exact collisions and exact orthogonalities. What the triple test does achieve is a reduction in *measure*: about 15.7 % of sampled tight frames survive the pair rule `|g| <= t0`, about 0.03 % survive the full phase-aware polar test [F].

## 0. Setting and standing assumption

Nine unit rays `psi_i` in `C^3`, `sum_i P_i = 3I`, `g_ij = <psi_i,psi_j>`, `x_ij = |g_ij|^2`. From `G^2 = 3G`:

* row identity `sum_{j != i} x_ij = 2` for every `i`, hence budget `sum_{i<j} x_ij = 9` [P];
* general weights `sum c_i P_i = I`: `sum_j c_j x_ij = 1` (with `x_ii = 1`), `sum c_i = 3`, `sum_{i<j} c_i c_j x_ij = (3 - sum c_i^2)/2` [P]. The triple test below does not see the weights.

For a triple with overlap amplitudes `t_1,t_2,t_3` (`t_i = |G_jk|`, opposite vertex `i`) and Bargmann phase `phi`, `d_i = (sqrt G)_ii` and the triple **passes** iff `min_i d_i^2 >= 11/12` (`V_polar = 3 min d_i^2 - 2 >= 3/4`). I take from `Clock-theory.md` / `Result.md` that a frame containing a passing triple is simulable at 3/4 (those files phrase this for the dual contact tuple); nothing here re-proves that implication.

Notation: `sigma = t_1^2+t_2^2+t_3^2`, `D = det G = 1 - sigma + 2 t_1 t_2 t_3 cos(phi)`, eigenvalues `lambda_1 <= m <= lambda_3` of the triple Gram matrix, `p = sqrt(lambda_1 lambda_3) = sqrt(D/m)`, `t0 = (sqrt(88)-1)/24 = 0.349201...`.

## 1. Task 1: the exact passing region of one triple

### 1.1 Integral formula, worst phase, monotonicity [P]

From `sqrt x = (1/pi) int_0^inf x/(x+l) l^{-1/2} dl` and the cofactor formula, with `mu = 1 + l`,

    d_i = (1/pi) int_0^inf ( 1 - l (mu^2 - t_i^2) / Delta(mu) ) l^{-1/2} dl,
    Delta(mu) = det(G + l) = mu^3 - mu*sigma + 2 t_1 t_2 t_3 cos(phi) > 0.

* **Phase.** The numerator does not depend on `phi` and `Delta` is strictly increasing in `cos(phi)` when `t_1 t_2 t_3 > 0`. So every `d_i` is strictly increasing in `cos(phi)`: the worst phase is `phi = pi`, the best is `phi = 0`.
* **Amplitudes at the worst phase.** At `cos(phi) = -1`, `dDelta/dt_j = -2 mu t_j - 2 t_i t_k < 0`, so `d_i` decreases in `t_j` (`j != i`). For `t_i` itself the derivative of `(mu^2-t_i^2)/Delta` has numerator `2 t_i mu (t_j^2+t_k^2) + 4 t_i^2 t_j t_k + 2 t_j t_k (mu^2 - t_i^2) >= 0`, so `d_i` decreases in `t_i` too. Hence at phase `pi` all three `d_i` are non-increasing in all three amplitudes.
* At a fixed phase with `cos(phi) > 0` monotonicity in the amplitudes is false in general (`dDelta/dt_j = 2 t_i t_k cos(phi) > 0` at `t_j = 0`).
* The minimum over `i` sits at the vertex opposite the smallest amplitude (stated in `Clock-theory.md`; re-checked [F], 0 violations in 21850 samples).
* **Singular triples never pass.** If `D = 0` the three rays lie in a plane `Pi`, and for any orthonormal basis `sum_i |<psi_i,u_i>|^2 <= sum_i |Pi u_i|^2 = 2 < 3 * 11/12`.

**Theorem 1 (phase-blind region) [P].** The set of amplitude triples that pass for *every* realisable phase is

    P = { t : D_pi(t) := 1 - sigma - 2 t_1 t_2 t_3 > 0  and  min_i d_i(t; phi = pi)^2 >= 11/12 },

and `P` is a down-set (closed under decreasing any `t_i`). Its boundary is the surface `d_min(t; pi)^2 = 11/12`.

**Exact boundary equation of the phase-aware region.** `{V_polar >= 3/4}` is `{ d_min >= sqrt(11/12) }` where, with `e = 3 - sigma`, the numbers `q, s, r` solve `r^2 = D`, `s^2 = 3 + 2q`, `q^2 = e + 2 r s` (largest real root `q`), and `d_i = s - (s q - r)((1+q)^2 - t_i^2)/(D + q e + 3 q^2 + q^3)` evaluated at the smallest `t_i`. This is an algebraic hypersurface in `(t_1,t_2,t_3,cos phi)`; I did not eliminate `q,s,r` to a single polynomial. The formula was checked against a direct matrix square root [F]. Closed-form sections:

| section | boundary | status |
|---|---|---|
| `(t,t,t)`, `phi = pi` | `(24t+1)^2 = 88`, `t = t0 = 0.34920` | [P] (Result.md), identity [X] |
| `(t,t,t)`, `phi = 0` | `(24t-1)^2 = 88`, `t = 0.43253` | [P] same identity with `t -> -t`, [X] |
| `(a,b,0)` (two overlaps at one vertex, third zero) | `a^2 + b^2 = 11/36` (so `(t,0,0)`: `t = sqrt(11)/6 = 0.55277`; `(t,t,0)`: `t = 0.39087`) | [P]: eigenvalues `1, 1 +- sqrt(a^2+b^2)`, `d^2 = (1+sqrt(1-a^2-b^2))/2`; [X] |
| isosceles `g_12 = a, g_13 = -a, g_23 = c`, apex vertex | `(1+w)^2 = (11/12)(2 - c + 2w)`, `w = sqrt(1-c-2a^2)` | [P] (2x2 block) |

Float table of the phase dependence, largest allowed third amplitude when two amplitudes equal `a` [F]:

| `a` | `phi = pi` | `phi = pi/2` | `phi = 0` |
|---|---|---|---|
| 0.00 | 0.5528 | 0.5528 | 0.5528 |
| 0.10 | 0.5372 | 0.5426 | 0.5481 |
| 0.20 | 0.4894 | 0.5110 | 0.5333 |
| 0.30 | 0.4058 | 0.4532 | 0.5055 |
| 0.3492 | 0.3492 | 0.4119 | 0.4849 |
| 0.37 | 0.1853 | 0.3911 | 0.4743 |
| 0.39 | 0.0081 | 0.1105 | 0.4628 |

### 1.2 Sharp spectral test [P]

**Theorem 2.** For any unit-diagonal PSD `3x3` matrix with eigenvalues `lambda_1 <= m <= lambda_3`,

    min_i (sqrt G)_ii >= (1 + p) / sqrt(3 - m + 2p),      p = sqrt(lambda_1 lambda_3),

and for every admissible spectrum equality is attained by the isosceles triple `g_12 = a, g_13 = -a, g_23 = m - 1`, `a^2 = (2 - m - p^2)/2` (phase `pi` if `m > 1`, phase `0` if `m < 1`).

*Proof.* The spectral measure of `G` at `e_i` has weights `w_k >= 0`, `sum w_k = 1`, mean `sum w_k lambda_k = G_ii = 1`. On `[lambda_1, lambda_3]` the concave function `sqrt x` lies above its chord `l(x)`, so `d_i = sum w_k sqrt(lambda_k) >= l(1) = (1 + ab)/(a + b)` with `a = sqrt(lambda_1)`, `b = sqrt(lambda_3)`, and `(a+b)^2 = 3 - m + 2p`. For the isosceles matrix, `(0,1,1)` is an eigenvector with eigenvalue `m` orthogonal to `e_1`, so `e_1` is supported on the two extreme eigenvectors (block `[[1, sqrt2 a],[sqrt2 a, 2-m]]`, trace `3-m`, determinant `p^2`) and the chord bound is an equality. `a^2 >= 0` because `(lambda_1 - 1)(lambda_3 - 1) <= 0`. ∎

**Corollary 2a (spectral test).** A triple passes if `p^2 + p/6 + 11m/12 >= 7/4`. This is the sharpest sufficient condition expressible through `(sigma, D)` alone (the spectrum is determined by `sigma` and `D`). Identity [X].

**Corollary 2b (Gram determinant).** `D >= D* = 7889/11264 = 0.700373` implies pass, and `D*` cannot be lowered. *Proof.* A spectral failure needs `p < p_b(m) = (s-1)/12`, `s = sqrt(253 - 132m) > 1`, so `D = m p^2 < (253 - s^2)(s-1)^2/19008`, whose derivative is `2(s-1)(23-2s)(s+11)/19008`; the maximum over `s in [1, sqrt 253]` is at `s = 23/2` and equals `7889/11264`. Sharpness: `m = 161/176`, `p = 7/8`, i.e. amplitudes `(15/176, 15/sqrt(1408), 15/sqrt(1408)) = (0.0852, 0.3998, 0.3998)` at phase `0`, has `D = D*` and `d_1^2 = 11/12` exactly; lowering `p` gives failing triples with `D` arbitrarily close to `D*`. All identities [X]. ∎

**Corollary 2c (sum of squares, any phase).** `sigma = t_1^2+t_2^2+t_3^2 <= sigma* = (39 - 6 sqrt 11)/64 = 0.298441` implies pass, and `sigma*` cannot be raised. *Proof.* `tr G^2 = 3 + 2 sigma` gives `sigma = m^2 - 3m + 3 - p^2`; a spectral failure gives `sigma > sigma_b(s) = m^2 - 3m + 3 - p_b^2`, `d sigma_b/ds = (s+11)(2s^2 - 22s + 11)/8712`, with unique minimum on `[1, sqrt 253]` at `s = (11 + 3 sqrt 11)/2`. Extremal triple: phase `pi`, amplitudes `(c, a, a)` with `c = (4 - sqrt 11)/8 = 0.08542`, `a^2 = (6 + sqrt 11)/64`, `a = 0.38154`. All identities in `Q(sqrt 11)` [X]. ∎

Remarks.
* `sigma* < 11/36 < 3 t0^2` [X]: the ball `sigma <= sigma*` and the cube `max t <= t0` are incomparable. The cube reaches `(t0,t0,t0)` (`sigma = 0.366`), the ball reaches a single overlap `0.5463` and `(0.386, 0.386, 0)`.
* `sigma <= 11/36` is **not** sufficient: the float minimum of `sigma` on the phase-`pi` boundary is `0.298441` at `(0.3815, 0.0854, 0.3815)`, matching Corollary 2c [F + P].
* Row version (Hölder): `d_i^2 >= 1/(1 + rho_i)`, `rho_i` = sum of the two squared overlaps at vertex `i`; sharp given `rho_i` alone (attained with a large third overlap `1 - rho_i`), threshold `rho_i <= 1/11` [P], [X]. It is contained in the cube and adds nothing as a pass test.
* Best pair rules. With a single symmetric threshold `t0` is optimal (Result.md sharpness). Since `P` is a down-set, any verified point `(a,a,tau)` of `P` gives a two-level rule "no triangle with two edges `<= a` and one edge `<= tau`"; the table's `phi = pi` column lists such points [F]. The complete obstruction is 3-uniform: a frame fails iff **none** of its 84 triples passes.

## 2. Task 2: the Ramsey squeeze

Colour `{i,j}` BLUE if `|g_ij| <= t0`, RED otherwise.

### 2.1 Combinatorics

* Failing frame ⇒ no blue triangle [P] (single-triple theorem).
* `R(3,4) = 9` [C]; the short proof is reproduced and its finite steps checked: a blue-triangle-free, red-`K_4`-free colouring has blue degree `<= 3` (blue neighbours are pairwise red) and red degree `<= 5` (`R(3,3) = 6`, exhaustion of `2^15` colourings [X]); on 9 vertices every blue degree would be 3, and `9*3` is odd [X]. Lower bound witness `C_8(1,4)` [X]. So a failing frame has a red `K_4`.
* Mantel on 9 vertices [P]: deleting the two ends of an edge removes at most `1 + (n-2)` edges, so `ex(n) <= ex(n-2) + n - 1`, giving `ex(9) <= 20`; `K_{4,5}` attains 20 [X]. So a failing frame has at least 16 red edges.

Both facts in the brief are correct.

### 2.2 What the budget adds: exact numbers

| statement | value | status |
|---|---|---|
| red mass forced by 16 red edges alone | `> 16 t0^2 = 1.951`, far below the budget 9 | [X] |
| red mass forced by budget, `b` blue edges | `>= 9 - b t0^2 >= 9 - 20 t0^2 = 6.5611` | [P], [X] |
| largest overlap | `x_max >= (9 - b t0^2)/(36 - b) >= 1/4`; equals 0.41 only if `b = 20`; with `b = 0` nothing beyond the universal `x_max >= 1/4` (equality iff SIC) | [P] |
| red degree of every vertex | `>= 2` in **every** tight frame (7 blue neighbours give row sum `<= 7 t0^2 + 1 < 2`); blue degree `<= 6` | [P], [X] |
| smallest overlap | no lower bound: exact zeros occur in failing frames (section 3) | [F] |
| contradiction | none | [P]: Hesse is all red |

### 2.3 Is a red `K_4` geometrically constrained? No. [P]

Four rays in `C^3` pairwise with `|g| > t0` are only subject to `det G_4 = 0`. Equiangular examples exist for every common amplitude `t in [1/3, 1]`: `G = I + t S` with `S` a Hermitian zero-diagonal unimodular matrix has rank `<= 3` iff `lambda_min(S) = -1/t`; `lambda_min` is continuous on the connected phase torus and takes the values `-3` (`S = I - J`, tetrahedral, `t = 1/3`) and `-1` (`S = J - I`, coincident, `t = 1`). So a red `K_4` ranges from "barely red" (`t` just above `t0`, and `t0 > 1/3` [X]) through Hesse (`t = 1/2`) to a full collision. It carries no usable information by itself.

### 2.4 The Mantel bound is attained by a tight frame [X]

`a_k = (sqrt3/2, i^k/2, 0)`, `k = 0..3`; `b_l = (0, sqrt(2/5) zeta^{2l}, sqrt(3/5))`, `zeta = e^{2 pi i/5}`, `l = 0..4`.

* Frame operator `diag(3,1,0) + diag(0,2,3) = 3I`.
* All 20 cross overlaps `x = 1/10 < t0^2` (blue). Inside `A`: `x in {1/4, 5/8}` (red). Inside `B`: `x = (10 +- 3 sqrt 5)/25`, smallest `0.13167 > t0^2 = 0.12194` (red).
* Budget `2 + 3 + 4 = 9`, row sums 2.

So the blue graph is exactly `K_{4,5}`: 20 blue edges, no blue triangle, 16 red edges. The pair rule cannot be improved by counting. This frame is *not* a counterexample to anything: 20 of its 84 triples pass the phase-aware polar test (`F = 0.9330 > 11/12`) [F].

### 2.5 What the squeeze does and does not exclude

Excluded (frame passes): any blue triangle; in particular any frame with `>= 21` pairs of amplitude `<= t0`; any frame without four rays pairwise `> t0` (non-vacuous: three mutually unbiased bases have red graph `K_{3,3,3}`); any triple with `sigma <= sigma*`, or `D >= D*`, or satisfying Corollary 2a.

Not excluded: every frame with `min |g_ij| > t0` (an open set containing all SICs); the `K_{4,5}` frame as far as the pair rule goes; frames with collisions and zeros (section 3). Compatible with Hesse as required: Hesse has 0 blue edges, and its best triple has `min d^2 = 0.8621 <= 8/9 < 11/12` ([F] value, bound [P] in Clock-theory.md).

## 3. Task 3: numerics (all [F])

Scripts: `framelib.py`, `frames_survey.py`, `frames_opt.py`, `frames_structure.py`, `task1_numeric.py`. `F(frame) := max over 84 triples of min_i d_i^2` with the actual phases; the frame fails the triple test ("T-free") iff `F < 11/12 = 0.91667`.

**Random tight frames** (Gaussian start, alternating projection onto unit rows / scaled isometries; this is a convenient sampler, not a canonical measure), `n = 100000`:

* no blue triangle under the `t0` rule: 15.72 %;
* T-free under the phase-aware polar test: 0.030 % (30 frames, about ±0.011 %).
* Blue-edge counts among blue-triangle-free samples (first run, 20000): 3 to 15, mode 10.

**Archived frames** (`qutrit-clock-84-test`, 100 frames with rays): 64 have no blue triangle, 24 are T-free. `record_frame.npy` has 4 blue triangles and `F = 0.9526` (`V_polar = 0.858`): it **passes** the single-triple test, so its 84-clock value 0.7646 is not in tension with anything here. The same holds for all archived frames with clock value below 0.78 (they have 12 blue triangles or `F >= 0.938`).

**T-free frames far from Hesse.** Penalty optimisation (L-BFGS, 60 runs, all T-free with margin 0.003, tightness residual `< 1e-13`):

| objective | F | blue edges | clusters (`x > 0.9`) | `x_min` | `x_max` | comment |
|---|---|---|---|---|---|---|
| Hesse | 0.8621 | 0 | none | 0.25 | 0.25 | reference |
| minimise `F` | 0.8568 | 5 | none | 0.000 | 0.468 | 55 of 60 runs end below Hesse: Hesse is not the minimiser of `F` |
| maximise `x_max` | 0.9058 | 9 | (2,2,1,1,1,1,1) | 0.004 | 1.000 | two exact collisions |
| maximise spread | 0.9089 | 16 | (2,2,2,2,1) | 0.038 | 1.000 | four coincident pairs + one ray; blue graph 4-regular on 8 vertices, bipartite |
| maximise blue edges | 0.9109 | 16 | (2,1,...) | 0.032 | 0.990 | 16 was the largest count found (bound 20) |
| minimise `x_min` | 0.9120 | 9 | (2,1,...) | 0.000 | 1.000 | nine exact zeros |

Archived T-free frames show the same spread: `partitions-partition-2_2_2_2_1-real` (four exact collisions, `F = 0.9094`), `panel-projected-complex` (`x` from 0.002 to 0.89), `adversarial-icosahedral-subset-complex` and `main-cyclic-orbits` (moderate, `x` in 0.07–0.46), and the near-SIC family.

Observed regularities, not proved: every T-free frame found has a bipartite blue graph and at most 16 blue edges; none has a cluster of three coincident rays.

So T-free frames are **not** confined to a recognisable region. They include the SIC neighbourhood, doubled-ray (2,2,2,2,1) frames, frames with many exact orthogonalities, and generic-looking frames with `max |x - 1/4|` up to 0.75.

## 4. Task 4: verdict

* **Dimension.** Equal-weight tight frames modulo unitaries have 36 − 8 − 8 = 20 real parameters (generic count). The failing set `{F < 11/12}` is open and nonempty (`F` is continuous and `F(SIC) <= 8/9`), so it is 20-dimensional. Ramsey + Parseval gives no reduction in dimension and no closed-form family.
* **Measure.** Under the sampler above the pair rule leaves about 15.7 % of frames; the full polar triple test leaves about 0.03 %. This is a real but purely quantitative gain, and it comes from the triple test itself, not from the Ramsey argument.
* **Ramsey content.** The red `K_4`, the 16 red edges and the budget are all true and all slack: red mass forced by counting is 1.95 against a budget of 9; a red `K_4` can be anything from nearly blue to a collision; the edge bound is attained by an explicit tight frame. No bound on the maximum or minimum overlap follows.
* **What is left.** The open problem is untouched on (i) a neighbourhood of the SIC family (covered separately only within projector distance 1/50 of the specific frame in Result.md), and (ii) a thin but structurally diverse set of collision / orthogonality frames. Progress there needs ensembles over several triples or cost-dependent selection, as Result.md already states. A possibly useful by-product is the trio of sharp one-triple criteria (`sigma <= (39 - 6 sqrt 11)/64`, `D >= 7889/11264`, spectral test), which are cheap to apply inside any future case analysis.

## 5. Limits

* The implication "passing triple ⇒ frame simulable at 3/4" is imported, not re-proved.
* Monotonicity in the amplitudes is proved only at `phi = pi`; the general boundary is given as an algebraic system, not a single polynomial.
* All of section 3, the phase table in 1.1, the count "20 of 84 triples pass" for the `K_{4,5}` frame and the Hesse value 0.8621 are floating point. Optimisation results are local optima; "largest blue count 16 among T-free frames" and "bipartite blue graph" are observations.
* The random-frame percentages depend on the sampler.

## 6. Files and replay

    python3 -IS verify_ramsey.py                                  # 49 exact checks
    uv run --no-project --with numpy --with scipy python3 task1_numeric.py
    uv run --no-project --with numpy --with scipy python3 frames_survey.py
    uv run --no-project --with numpy --with scipy python3 frames_opt.py minF 11 60
    uv run --no-project --with numpy --with scipy python3 frames_opt.py far 12 15
    uv run --no-project --with numpy --with scipy python3 frames_structure.py

Outputs kept: `opt_minF_11.json`, `opt_far_12.json` (rays of all optimised frames), `log_minF.txt`, `log_far.txt`, `log_structure.txt`.
