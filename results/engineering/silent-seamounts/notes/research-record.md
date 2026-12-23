# Research record: silent seamounts

**Goal.** Find an isolated three-dimensional topography on a rotating Earth without internal tide conversion, or prove that none exists. Linear model of section 1 in PROOF.md.

**Start.** 2026-12-23. Chosen from a search for open problems in ocean physics. The open question: see problem.md.

## Path

1. *No rotation.* With t = scaled depth the pressure solves the wave equation, and t acts like a time. For axisymmetric seabeds and F = 0 the seabed equation is an ordinary differential equation. So Theorem 2 is short.
2. *Rotation, small seamounts.* For F != 0 the two circular tides give two different seabeds. The first order in the height is the same, and the second order is different. The condition is an infinite set of quadratic equations (the integrals of Q Q_t J_1(k_n r) must vanish for all n >= 1). No solution of these was found at a finite radius. **Failed attempt:** a common pressure field for both tides (Q = 0 where the seabed slopes). It is impossible: at the outer front of the wave one of the two data must vanish, and then the field vanishes.
3. *Large radius.* The new idea: take the curvature 1/R as the small parameter, not the height. In the limit the seabed is a straight ridge, which is silent for both tides. The first difference is 2F W[rho]/R, with an explicit quadratic form W. The equation W = const has explicit solutions (a logarithmic flank; also a triangular ridge for equal depths). The derivative of W has a right inverse that gains one derivative. So the implicit function theorem gives exact solutions.
4. *Function spaces.* With the seabed as a function of x, a derivative is lost by composition. In the labels along chains of rays there is no composition with unknown functions, so there is no loss.
5. *Size limit.* Unique continuation in the cone below the surface gives a disc of diameter 2H inside every silent topography (holes filled). A first version had only the circumscribed disc; the same proof gives the stronger statement.

## Failed numerical attempts

- Newton's method for spline coefficients of the seabed, with minimal norm or minimal curvature. It did not converge for smooth seabeds, because the equations for the high modes are badly conditioned. The coordinates of the proof (right inverse of W plus a lift) repaired this: condition number about 2000, quadratic convergence.
- A test that expected a loud seamount after a change of F alone. The seamount stays nearly silent. The reason is remark 4 in section 7 of PROOF.md.

## Corrected claim

An earlier remark said that any silent topography can be put on the flat top of a silent seamount. This is false. A seamount of Theorem 3 leaves a pressure term c_2/r outside, and the outer flank is not silent for it. Test on case 3 (R = 40): with the top field r + 0.1 R^2/r the largest wave amplitude rises from 1e-8 to 1e-4. Remark 2 in section 7 of PROOF.md now has the correct statement.

## Numerical controls

- Units: lengths in units of the scaled top depth; amplitudes relative to the tide.
- march.py is spectral in depth and of order 4 in r. Two grids for each case (check_design.py).
- radiate.py solves the full radiation problem and does not assume a uniform tide over the flat top.
- galerkin.py was written separately (weak form, other variables, other integrator). Plain flanks: five equal digits. Silent flanks: the same order of magnitude; single modes near number 21 differ by a factor of up to 2 at the level 1e-5. The case 0 needs 56 vertical elements (ratio 2e-6, 4e-7, 2e-7 for 44, 56, 84 elements).
- The designs cancel 18 modes. The total power is dominated by the modes 19 to 30, which are not cancelled.
- A grid with 56 nodes in depth does not resolve 36 modes: it gave a false total power of 1e-6. 66 and 76 nodes agree for 30 modes.
- check_theory.py compares the prediction 2F W/R with the computed field: the error is of first order in 1/R.

## Second round (2026-12-23): the restrictions of the first model

Files: PROOF-GENERAL.md (Theorems 4 to 9, Proposition 1), nonlinear/NONLINEAR.md (results N1 to N7), radius/RADIUS.md.

1. *Changing stratification, steep seabeds.* In the coordinate t = int c dz the equation is a wave equation with speed 1 and a weight. An energy estimate with the radius as the time replaces the theorem of Holmgren and John. For steep seabeds a cone from the flat floor touches the seabed only if the current is tangent to one line, and an analytic function excludes this.
2. *Friction.* The equation becomes elliptic, so analytic continuation excludes exact silence.
3. *All tides, one frequency, any N(z).* A wide smooth seamount is silent up to every power of 1/L. Two rings on the sea floor remove the rest, because the ratio of the radial currents of the two circular tides is different at different radii. This replaces the logarithmic flank of Theorem 3 when L is large.
4. *Two frequencies.* The moduli of the wave functions are transported by the bounce maps, for each wavenumber. Four radial currents on four flat levels are independent enough (Lemma 9). **Failed attempts:** a packet argument of second order (the formula failed its own numerical test); a seamount with one terrace (rank 5 of 6).
5. *Explicit radius.* The flank problem of Theorem 3 is written on one interval with the curvature as a parameter. The fixed-point theorem of Schauder and Tychonoff needs only that a box is mapped into itself. Interval arithmetic checks this on 293 tiles (radius/check_radius.py). Result: foot radius 11H for all |F| < 1 and H/h <= 10, and 7H for F = 1/2, H/h = 3. A second implementation of the flank map (radius/second_map.py, radius/check_parts.py) tests each part of the bound alone. In a trial, eighteen single errors were put into the proof program; the tests found all of them. The first version of the tests did not find seven of them.
6. *Small seamounts with rotation.* The infinite set of quadratic equations of the first round has no solution for a radius below 2H. The proof uses two analytic continuations in the radius.

**Corrected claims of the second round.** (a) The first text of Theorem 8 claimed a seabed in C^infinity. The proof gives C^k for each k when the seamount is wide enough for this k: the coupling of two bounce maps costs a term that grows with the number of derivatives. (b) Theorem 6 (b) needed an explicit form of the flow outside the seamount. (c) The program for N(z) had a wrong sign in one term; the comparison with formula (30) found it, and all designs were computed again.

**Numerical controls of the second round.** `sh verify_general.sh python3` (three minutes). Two solvers for the seabed for M2 and S2, two solvers for the nonlinear part, a third solver for friction.

## Open

- An explicit radius for seabeds with more than a bounded curvature, and any proof for radii below 7H (F = 1/2, H/h = 3) or 11H (all F, H/h <= 10).
- All modes exactly zero for three or more frequencies, for two frequencies with f = 0, and for two frequencies with N(z). A seabed in C^infinity for two frequencies.
- Steep seabeds that are silent for all tides with rotation. The smallest radius for all tides with rotation.
- Nonlinear: convergence of the expansion; condition (E) of Theorem N3 without a computer; a seabed of finite height that is silent at omega and at 2 omega.

## Third round (2026-12-23): the list of limits

**Question.** Remove the limits that the published entry lists.

**What worked.** (1) Several frequencies: one terrace per frequency. The quotients H_j(d)/H_k(d) change with the depth when N does, so in a norm with many derivatives the unwanted waves are small after the way to the sea floor. This removes the comparison of moduli in Theorem 8, which cannot work for three frequencies. (2) Steep seabeds with rotation: the condition W = const is a condition on a curve and does not depend on its parameter, so the label of the points can go back for a short time. (3) Condition (E): the bilinear flux form of the regular solution and of a decaying solution gives alpha * gamma = 0.

**What did not work.** Constant N with three frequencies: all wavenumbers depend on the depth in the same way, and phases of three waves can cancel in every ring. One small-divisor idea (ripples (1 - shift) for each frequency, Diophantine quotients) fails because the bounce maps of two frequencies do not commute over a perturbed seabed. Smaller radius: only sketches, nothing proved. Convergence of the nonlinear expansion: not attempted.

**Numbers.** Three-tide designs with foot radius 500 km and 5 or 9 modes failed: 2 % to 140 % of the ordinary power stays in the other modes. 600 km with 9 modes passes (check_three_tides.py). No second method for N(z).

**Correction.** The first argument for the uniformity in m and L in Theorem 10 (a conjugation lemma for all m) was wrong: for N that changes with depth the terms of lower order add up over a length L. The same gap was in the first published version of Theorem 7. Both theorems now claim C^k with L_0(k), which needs only a finite number of norms. Theorem 7 keeps C^infinity for constant N. Not peer reviewed.
