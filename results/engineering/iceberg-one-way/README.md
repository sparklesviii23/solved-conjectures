# Can an iceberg float in only one way?

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs](PROOF.md) · [Problem and sources](problem.md)

**Question.** Is there a solid, convex body of uniform material that floats with only one stable and one unstable position?

**Answer.** Yes for each relative density except 1/2, and no for 1/2. For ice in sea water an explicit convex polyhedron is given, with a computer-assisted proof.

**Status: Solved** for the question in [problem.md](problem.md) (three dimensions). A related question about long logs with a convex section stays open; two exact laws and partial results are proved for it. Not peer reviewed. A search of the literature, Zenodo and GitHub did not find an earlier solution; no priority is claimed.

## Background

Put a solid piece of ice in still water. It turns until it finds a stable position. Most shapes have more than one stable position. Is there a convex shape of uniform material, with no ballast and no hollow part, that always turns to the same position?

For a body on a table the answer is the Gömböc (Domokos and Várkonyi, 2006). For a floating body, Beig and Schmidt asked in 2021 (Proc. R. Soc. A 477, arXiv 2107.14332): "is there a body floating just in 2 configurations?" One of the two is stable and one is unstable. This is the smallest possible number.

## The answer

Let $`\rho`$ be the density of the body divided by the density of the liquid.

1. **$`\rho=1/2`$: no.** If a position has the least energy, the same body upside down has the least energy too. This is true for every shape.
2. **Every other $`\rho`$ between 0 and 1: yes.** There is a smooth convex body, near to a ball, that has exactly one stable and one unstable floating position. This includes ice in sea water ($`\rho\approx0.895`$).
3. **Small errors are permitted.** The property stays if the shape, the density or the centre of mass changes by a sufficiently small quantity.
4. **Explicit shapes.** Three convex polyhedra with integer coordinates (`body_ice.json`, `body_020.json`, `body_030.json`) have exactly two equilibria at the densities of ice in sea water, 0.8 and 0.7. The proof uses interval arithmetic for all orientations. For the ice body it covers all densities in the interval 0.8936 to 0.8957.

![Body in the stable and the unstable position](fig_body.png)

*A computed body for ice in sea water. Left: stable position. Right: unstable position. Top and bottom: two directions of view.*

![Energy of all orientations](fig_energy.png)

*Energy of all orientations of this body (equal-area map, dark = low). There is one lowest point (centre) and one highest point (the rim is a single point). There is no other rest position.*

## How the proof works

- The energy of a floating body depends only on the direction that points down. Rest positions are the critical points of this function on the sphere.
- For a small change of a ball, each spherical harmonic of the shape changes the energy by a known factor. For the degree $`n`$ this factor is proportional to $`P_n''(t)`$, where $`t`$ is the height of the water line and $`P_n`$ is a Legendre polynomial.
- So it is sufficient to find an energy function with only one minimum and one maximum, and to divide by the factors. Difficulty: a factor can be zero at special densities.
- Five explicit functions with short decimal coefficients are sufficient for all densities except 1/2. A program proves with exact fractions that each one has only two critical points, and that at each density at least one of the five avoids the zero factors.

- For a polyhedron, the centre of buoyancy is a finite sum. A program computes the righting arm at about 77 000 orientations with guaranteed error bounds. An explicit bound for its rate of change shows that the arm is not zero between these orientations.

The full proof is in [PROOF.md](PROOF.md).

## Long logs

A long log is a two-dimensional problem: the orientation is one angle $`\theta`$. Várkonyi (2009) asked if a convex section always has at least four equilibria. The following results are proved here.

- **Two exact laws.** Let $`\mathcal V'`$ be the righting moment, $`l`$ the half length of the water line, $`m`$ its midpoint (measured from the centroid), $`v`$ its unit normal, $`w=v'`$ and $`m'=\mu w`$. For each convex section with a $`C^2`$ boundary and each density,

```math
\oint\mathcal V'\mu\,d\theta=0,\qquad\oint\mathcal V'\Bigl[\mu\,m+\bigl(l^2+(l^2)''\bigr)v+\tfrac32(l^2)'w\Bigr]d\theta=0 .
```

- **Near a circle.** At each density, a section that is sufficiently near to a circle has at least four equilibria, or it floats in every position.
- **Very low and very high density.** A section with a smooth boundary of positive curvature that is not a circle has at least four equilibria if the density is sufficiently near to 0 or 1.
- **Symmetric sections.** A section that is unchanged by a rotation of 360°/k (k ≥ 2) has at least 2k equilibria at each density, or it floats in every position. This includes rectangles, ellipses and all other centrally symmetric sections.
- **Densities near one half.** A convex section that does not float in every position at the density 1/2 has at least four equilibria in an interval of densities about 1/2, with an explicit size.
- **Without convexity** two equilibria are possible: a round log with a round hole beside the centre.

## Size of the effect

The computed ice body differs from a ball by about 4 %. Its largest righting arm is $`5\cdot10^{-4}`$ of its radius. This is 2.5 cm for an iceberg with a diameter of 100 m. The property needs a density that is correct to about 0.1 %. So a natural iceberg does not have it. The result is about what is possible, not about what is usual.

## Limits

- Long logs with a convex section that has no rotational symmetry and is not near a circle, at a density not near 0, 1/2 or 1: there is no proof here that four equilibria are always necessary. The numerical evidence is strong. The part of the energy that could cause a section with two equilibria is always too small, by a factor of about 2.9 at very low density, 6.4 at the density 0.2 and 20 at 0.4 (smallest values found over convex polygons, `search/gap.cpp`). This is not a proof. [PROOF.md](PROOF.md), section 8, says which step is missing.
- The proof for the three polyhedra uses a computer (C++ program with outward rounding). The general proof uses exact integer arithmetic for five functions.
- The model has still water, a flat surface and a uniform body. Surface tension, waves and melting are neglected.
- The 2009 paper has remarks on three dimensions that could not be read for this work.

## Files

| File | Contents |
|---|---|
| `PROOF.md` | statements and proofs |
| `coefs.json`, `certify.py` | the five functions, and the exact check (Python standard library only) |
| `body_ice.json`, `body_020.json`, `body_030.json`, `mesh.py`, `certify_shape.cpp`, `control_star.txt` | the three polyhedra, the interval proof for them, and a negative control |
| `test_bodies.py` | floats the bodies of the proof numerically, with negative controls |
| `shape_ice.json`, `shape_020.json`, `shape_030.json`, `test_shape.py`, `make_poly.py` | the smooth shapes behind the polyhedra, their tests, and the step from the shape to the polyhedron |
| `logs.py`, `test_logs.py`, `test_logs2.py` | tests of the exact laws for logs |
| `paper.pdf`, `paper.tex`, `paper_main.tex`, `build_paper.sh` | the paper |
| `notes/research-record.md` | steps, failed attempts and controls |
| `shape_ice.stl` | mesh of the ice body, unit = mean radius |
| `shape_opt.py`, `body.py`, `search/` | programs that found the functions and the bodies |
| `search2d.py`, `planar.py`, `search/gap.cpp`, `search/indifferent/` | two-dimensional searches |
| `verify.sh`, `verification.txt` | repeats all checks (about one minute), and its output |

Run the checks:

```bash
bash verify.sh
```

The checks need Python 3 with numpy and scipy, and a C++17 compiler.

## References

- R. Beig, B. G. Schmidt, Mechanics of floating bodies, Proc. R. Soc. A 477 (2255), 20210595 (2021). [doi:10.1098/rspa.2021.0595](https://doi.org/10.1098/rspa.2021.0595), [arXiv:2107.14332](https://arxiv.org/abs/2107.14332)
- P. L. Várkonyi, Floating body problems in two dimensions, Stud. Appl. Math. 122 (2), 195–218 (2009). [doi:10.1111/j.1467-9590.2008.00429.x](https://doi.org/10.1111/j.1467-9590.2008.00429.x)
- P. L. Várkonyi, G. Domokos, Mono-monostatic bodies, Math. Intelligencer 28 (4), 34–38 (2006). [doi:10.1007/bf02984701](https://doi.org/10.1007/bf02984701)
- P. L. Várkonyi, G. Domokos, Static equilibria of rigid bodies: dice, pebbles, and the Poincaré–Hopf theorem, J. Nonlinear Sci. 16 (3), 255–281 (2006). [doi:10.1007/s00332-005-0691-8](https://doi.org/10.1007/s00332-005-0691-8)
- G. Domokos, J. Papadopulos, A. Ruina, Static equilibria of planar, rigid bodies: is there anything new?, J. Elasticity 36 (1), 59–66 (1994). [doi:10.1007/bf00042491](https://doi.org/10.1007/bf00042491)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
