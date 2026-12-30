# Two dark matter halos with the same complete line-of-sight data

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs](PROOF.md) · [Problem and sources](problem.md)

**Question.** Astronomers measure dark matter in dwarf galaxies from the positions and line-of-sight velocities of stars. The same data can fit different halos, because the shape of the star orbits is unknown. This is the mass-anisotropy degeneracy. Does the degeneracy go away if the data are perfect: infinitely many stars, no errors, and the full velocity distribution at each projected radius? Dejonghe & Merritt (1992), Merritt & Saha (1993), Gerhard (1993), Merritt (1995) and Vasiliev & Valluri (2020) left this question open.

**Answer.** No, not in general. There is an explicit pair of spherical halos, each with its own star population, that give exactly the same complete line-of-sight data.

![The halo densities, the common data and the velocity anisotropies for c = 2](twin.png)

## The pair

Lengths are in units of the largest star radius. The number $`c`$ is between $`0`$ and $`3`$.

| | halo 1 | halo 2 |
|---|---|---|
| potential | $`\tfrac12r^2`$ | $`-\dfrac{1+c}{2c(1+cr^2)}`$ |
| density | constant | falls outward; the central value is $`1+c`$ times that of halo 1 |
| stars | radially biased orbits outside the centre, more so for larger $`c`$; equation (1) of `PROOF.md` | isotropic, constant up to a largest energy |

Both densities are positive and do not increase with radius. Both star distributions are stationary and not negative. For $`c=2`$, the density slope at the radius that contains half of the stars is $`0`$ in halo 1 and about $`-2.5`$ in halo 2.

## What is proved

1. **Theorem 1.** The two models have the same density $`P(R,v)`$ of projected radius and line-of-sight velocity, for all $`R`$ and $`v`$.
2. **Theorem 2.** For these data, halo 1 and halo 2 are the only two solutions among models with a regular edge.
3. **Theorem 3.** Let the true stars have a constant largest energy $`E_0`$, and let $`f`$ go to zero there like a power $`(E_0-E)^k`$, $`k>0`$. Let the true halo have positive density and a mean density that does not increase outward. Then no other regular-edge model whose mean density does not increase outward has the same data.
4. For each regular-edge model, the data fix the mass inside one radius $`R_c`$, the radius of the outermost circular orbit.

If both models have a constant largest energy, uniqueness was known (Dejonghe & Merritt 1992, who credit Dejonghe 1987; Gerhard 1993). Theorem 3 lets the second model have any cut-off.

"Regular edge" is defined in `PROOF.md`, section 2. In short: the stars stop at a largest energy, which can depend on the angular momentum.

## Why it works

In a uniform halo, a quarter of a period exchanges position and velocity. So the data of a uniform halo do not change when these two are exchanged. The stars of halo 2 fill the region $`r^2+v^2+c\,r^2v^2<1`$, which has the same symmetry. Halo 2 thus passes all symmetry and virial tests for a uniform halo. That the matching star density in halo 1 is also positive is the main step of Theorem 1.

## What separates the pair

Proper motions separate the two models. For $`c=2`$, about 180 stars with exact projected radii and all three velocity components are enough to choose between these two known models with a mean error probability below 0.00135 (equal priors). With proper motions only, the number is about 290. With line-of-sight velocities only, no number of stars is enough.

## Limits

- The result is about one star population in each halo. Other populations, or two populations in the same halo, can separate the two halos.
- The stars stop at a sharp edge, and the star density has a jump there. Numerical fits suggest that pairs without a jump exist (`exploration.txt`), but there is no proof for them.
- Both halos have a finite central density. If a core and a cusp can have the same complete data is still open.
- The halos are spherical, and the stars are tracers without mass. No measured data were used.
- Two automated reviewers derived the formulas again and tested them with their own code. They found no wrong theorem. They found small gaps and statements that were too strong, which are corrected; they did not read the corrected text. No human expert has reviewed the proof.
- The search for earlier work did not include the ADS citation index.

## Files

| file | content |
|---|---|
| `paper.pdf`, `paper.tex` | the paper: introduction, results, proofs, checks and limits |
| `PROOF.md` | statements and proofs |
| `problem.md`, `notes/research-record.md` | question and sources; path, failed attempts and review |
| `twin.py` | formulas |
| `check_identity.py` | equality of the two data sets by quadrature, positive $`f_1`$ |
| `check_steps.py` | each step of the proof of Theorem 1 at random points |
| `check_edges.py` | edge law, Theorems 2 and 3 |
| `check_orbits.py` | 1.2 million simulated stars in each halo, one third of them moved along their orbits |
| `check_control.py` | proper motions |
| `explore_continuous.py`, `exploration.txt`, `explore_other_stars.py` | numerical tests without proof |
| `figure.py`, `twin.png` | the figure |
| `verify.sh`, `verification.txt` | all checks in one command, and the last output |
| `meta.json` | catalog data |

Run `PYTHON=python3 ./verify.sh`. It needs numpy, scipy, sympy and mpmath (`figure.py` also needs matplotlib), and takes about 10 to 30 seconds.

## Related work

- H. Dejonghe, D. Merritt, ApJ 391, 531 (1992): $`f`$ is unique for a given potential; the question for the potential is open.
- D. Merritt, P. Saha, ApJ 409, 75 (1993); O. Gerhard, MNRAS 265, 213 (1993); D. Merritt, astro-ph/9510150; E. Vasiliev, M. Valluri, ApJ 889, 39 (2020), arXiv:1912.04288.
- D. Goel, Zenodo 10.5281/zenodo.25349084 (December 2026, not refereed): pairs that agree for finitely many velocity moments. Its Open Question 8.1 asks if pairs with the same complete distribution exist when the cut-off depends on angular momentum. Theorem 1 answers this with yes.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
