# Research record

## Goal
Decide if a homogeneous convex body can float in only one stable position.

## Result
Three dimensions: yes for each relative density except 1/2, no for 1/2 (PROOF.md, Theorems 1 to 3). Three explicit polyhedra, one for ice in sea water, with an interval-arithmetic proof (Theorem 4). Two dimensions, convex: two exact laws (Theorem 5), at least four equilibria near a circle at each density (Theorem 6) and at very low or very high density (Proposition 2). The general convex case in two dimensions is open; a search found no exception.

## Steps
1. Energy: $`U(v)=(B-G)\cdot v`$, minima are the stable positions. Duality between $`\rho`$ and $`1-\rho`$ gives the case 1/2.
2. First-order change near a ball: factor $`\lambda_n(t)\propto(1-t^2)^2P_n''(t)`$.
3. Functions with two critical points and few harmonics: start from the Domokos–Várkonyi function, then linear programs with a fixed direction field in the symmetry class cos(m phi), m even, n + m/2 odd (`search/`).
4. Exact certificate with Bernstein coefficients (`certify.py`).
5. Larger bodies with a gauge function and linear programs (`shape_opt.py`).
6. Polyhedra near these bodies, with a local correction of the volume defect of the facets (`make_poly.py`). Interval proof with an explicit Lipschitz constant of the Hessian (`certify_shape.cpp`).
7. Logs: the sections that float in every orientation (chords of constant length) were computed by continuation (`search/indifferent/wegner.py`). The left null vectors of the linearised map from shape to moment were computed and then identified in closed form: $`\mu`$ and $`\mu T`$, where $`T`$ is the meeting point of the tangents at the ends of the waterline. The nonlinear form of these laws was found by a fit on 32 random sections (residual 4e-15) and then proved.

## Attempts that failed, and lessons
- Harmonics of degree 2 and 3 only: the best function keeps a remainder of 22 % of the range. Degrees 2, 3, 4 without symmetry: 2 %, not zero.
- One function for all densities: not possible with this method, because degrees 4 to 7 are invisible at special densities.
- The first function without degree 5 (degrees up to 15) had a hidden pair of critical points between the points of the grid. The exact check found it. The final function uses degrees up to 17 and has a large margin.
- The first optimised body (surface integrals with fixed nodes, orientation grid of 4 degrees) had more than two equilibria on a finer grid. Reason: the kink at the water line gives errors of 1e-5. The caps are now integrated in coordinates about the vertical.
- Two dimensions: the condition "U(v) - U(-v) has one sign on a half circle" was tested as a possible obstruction. For some convex polygons it seems to be satisfied, so it cannot give a proof (`search/odd.py`).
- Two dimensions: at the density 0.247 the comparison of $`U`$ on two half circles is not sufficient either, also near a section that floats in every orientation (`search/indifferent/nc.py`).
- Two dimensions: the null vectors of the two translations alone seem to permit a section with two equilibria, because the curve that they form is not convex. The rotation gives one more condition. With all conditions, each sign pattern with two changes is excluded for the eight tested sections (`search/indifferent/scan.py`, `margin.py`).
- Two dimensions: just off the density 1/2, the equilibria of a section with halving chords of constant length are the critical points of one explicit function. For convex sections the term that could give two critical points is about 3000 times too small.
- Interval proof: the first version of the error term did not decrease near the poles and did not pass there for an interval of densities. The arm is zero at the poles for each density by symmetry, and this gives a sufficient bound.
- Two dimensions, third round. The area centroid of the curve of buoyancy centres is almost at the centroid of the section (offset about 1000 times smaller than the variation of the energy). If it were exact, the proof for a table would apply. It is not exact: the offset is of second order near a circle, and only a numerical bound for it was found (ratio 0.18 or less at densities from 0.06 to 0.48, where less than 1 is necessary; at 0.01 and 0.03 thin shapes gave 0.6 to 1.0, but the program did not resolve these shapes well).
- Two dimensions: the law with the pole T has the correct sign structure for each line through the section (Lemma 7), but its right side is not controlled. Forms of the law without a right side lose the sign structure at corners.
- Two dimensions: the smallest factor for the first harmonic (`search/gap.cpp`) is 2.9 at very low density and grows to infinity at 1/2. About 28 000 runs, also from near-round starts with up to 32 points, gave no value near 1.
- Two dimensions, heuristic: near a disc, second-order terms can give a first harmonic, but this needs two neighbouring degrees that are almost invisible. This does not occur for convex shapes.

## Independent checks
A second derivation of sections 2 to 6 and separate programs (resultants for Lemma 4, subdivision with Lipschitz bounds from the Cartesian form for Lemma 5, own quadrature for formula (16)) confirmed the statements. They gave one missing line in the corollary and some corrections of wording, which are included.

## Numbers and controls
Ice 917 kg/m³, sea water 1025 kg/m³, $`\rho=0.8946`$, dual 0.1054. Negative controls: too large epsilon gives extra equilibria; density 0.3 breaks the symmetry of the case 1/2; densities outside the window break the ice body, and the interval program does not accept it at 0.1037.
