# Seamounts that the tide cannot hear

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs, first part](PROOF.md) · [Proofs, second part](PROOF-GENERAL.md) · [Proofs, third part](PROOF-THIRD.md) · [Radius](radius/RADIUS.md) · [Nonlinear effects](nonlinear/NONLINEAR.md) · [Problem and sources](problem.md)

![An ordinary seamount and a silent seamount](silent_seamount.png)

**Question.** The tide moves the water of the ocean to and fro. When the water is stratified and flows over a seamount, it makes *internal tides*: large waves inside the ocean that carry energy away. Is there a seamount in three dimensions, on a rotating Earth, that makes none?

**Answer.** Yes, in the standard linear model. For each rotation rate below the tidal frequency ($`|f|< \omega`$) and each ratio of the two depths there are round seamounts with a flat top that make exactly no internal tide, for every direction and every ellipse of the tidal current. They must be wide. A silent topography of any shape contains a disc with a diameter of one wavelength of the longest internal tide.

**Status: Solved** for the question in [problem.md](problem.md). The answer is yes in the linear model, with a complete written proof. The radius with a number has a computer-assisted proof. Several extensions of the question are open (see Limits). Not peer reviewed. A search of the literature, Zenodo and GitHub did not find an earlier solution; no priority is claimed.

## Background

Maas (2011) found two-dimensional ridges that make no internal tide. His method uses functions of one horizontal variable, so it does not work in three dimensions. Llewellyn Smith (2011) asked if the effect is special to two dimensions. C. Wunsch and J. Wunsch (2022) discussed the two-dimensional case again. Computations by Le Dizes, Grisouard, Thual and Mercier (2025) showed very weak waves at some seamounts, and suggested that seamounts without waves are possible. The radiation in their examples is not exactly zero. We did not find an earlier exact example in three dimensions.

## Results

The seabed is measured in the scaled depth $`H=\text{depth}\times\sqrt{(N^2-\omega^2)/(\omega^2-f^2)}`$. Here $`\omega`$ is the tidal frequency, $`f`$ is the Coriolis parameter and $`N`$ is the buoyancy frequency. The mode-1 internal tide has the wavelength $`2H`$. In items 1 to 3 the seabed is less steep than the internal wave rays, and $`N`$ is constant.

1. **Size limit.** A silent topography that is not flat contains a disc of the diameter $`2H`$ (holes in the topography are counted as filled). This holds for each shape and each tide. So a narrow ridge of finite length always makes internal tides. For an ocean of 4.5 km depth with $`N=10^{-3}\,\mathrm{s^{-1}}`$ at the latitude 29°, the limit is 73 km for the M$`_2`$ tide.
2. **Without rotation** there is a simple exact construction: one formula and one ordinary differential equation. It gives low hills with a hollow around them. The same construction works on a rotating Earth for tidal currents that turn in a circle, for one sense of rotation at a time.
3. **With rotation, for all tides.** Let $`0<|f|< \omega`$. For each top depth $`h`$ and floor depth $`H>h`$ there is a radius $`R_0`$. For each $`R\ge R_0`$ there is a silent round seamount with a flat top of the radius $`R-h`$. Its surface can have any chosen finite number of continuous derivatives, and $`R_0`$ can depend on this number. The shape of its flank tends to an explicit curve with a logarithm when $`R`$ is large. A second proof, with the help of a computer, gives numbers. For $`H\leq10h`$ and each rotation rate $`|f|< \omega`$ there is a silent seamount for each radius of the foot from $`11H`$ on. For $`f=\omega/2`$ and $`H=3h`$ the radius $`7H`$ is sufficient. For the ocean in item 1 this is 256 km. See [radius/RADIUS.md](radius/RADIUS.md).

The other proofs for items 1 to 3 are in [PROOF.md](PROOF.md). The next results remove restrictions of this model one by one. Their proofs are in [PROOF-GENERAL.md](PROOF-GENERAL.md), [PROOF-THIRD.md](PROOF-THIRD.md) and [nonlinear/NONLINEAR.md](nonlinear/NONLINEAR.md).

4. **Stratification that changes with depth.** The size limit stays true for each smooth profile $`N(z)>\omega`$. The length $`H`$ is then the horizontal distance that an internal wave ray travels between the surface and the sea floor. Silent seamounts exist too: each wide smooth round seamount with a flat top becomes exactly silent, for all tides of one frequency, after a very small correction of the sea floor around it. The correction is smaller than any power of the slope. It is infinitely smooth for constant $`N`$. For other $`N(z)`$ it has any chosen finite number of continuous derivatives, and the necessary width can depend on this number.
5. **Several tidal frequencies at once.** With rotation and constant $`N`$ there are round seamounts that are silent for two frequencies, for example M$`_2`$ and S$`_2`$, and for all their tidal ellipses. The seabed can have any finite number of continuous derivatives. For three or more frequencies and constant $`N`$, a finite number of vertical modes can be made zero, if their wavenumbers are different. **When $`N`$ increases towards the surface** (and is analytic), there are round seamounts, with any chosen finite number of continuous derivatives, that are silent for *any* finite number of frequencies, with all modes exactly zero, with or without rotation (Theorem 10 in [PROOF-THIRD.md](PROOF-THIRD.md)).
6. **Steep seabeds.** The size limit is also true for seabeds that are steeper than the wave rays (with a small list of conditions). Without rotation, or for one circular tide, there are silent seabeds that are steeper than the rays by any factor. For constant $`N`$ this is also true with rotation and for all tides together, at a large radius (Theorem 11 in [PROOF-THIRD.md](PROOF-THIRD.md)). These steep seabeds are low, steep ripples on the sea floor, not tall seamounts. For constant $`N`$, without rotation or for one circular tide, there are also silent hills without a moat.
7. **Friction.** With friction no seabed is exactly silent, except the flat one (proved for constant $`N`$ and for analytic $`N(z)`$). But the loss is small: for a linear drag of the same strength in the momentum and buoyancy equations, the power that a silent seabed takes from the tide is at most proportional to the drag. In the computed examples a drag of 0.1 % of the tidal frequency gives waves with 0.1 % to 0.3 % of the amplitude at an ordinary flank.
8. **Nonlinear effects.** These results are for a formal expansion in the strength of the tide. In general a silent seamount still makes weak waves of the double frequency. To the leading order, their power grows with the fourth power of the tidal current. That these waves are not zero is proved for one family of low seabeds, and computed for four of the seamounts below. In the example of case 4 (M$`_2`$, 5 cm/s, a straight tide) the silent seamount sends out 3 kW at the double frequency, and the ordinary seamount sends out 4.7 MW at the tidal frequency. For constant $`N>2\omega`$ and the wide seamounts of items 3 and 4, the wave problem at the double frequency has exactly one solution (Theorem 12 in [PROOF-THIRD.md](PROOF-THIRD.md)).
9. **Is the size limit sharp?** Yes without rotation, and for one circular tide. For all tides together on a rotating Earth it is not sharp for round seamounts that grow from the flat sea floor in a family that depends analytically on a parameter: these need at least the radius $`2H`$, twice the limit in item 1. For other seamounts we do not know the smallest radius.

## Why it works

- A tidal ellipse is the sum of two circular currents that turn in opposite senses. On a rotating Earth each of them needs its own silent seabed.
- For a very wide seamount the flank is almost a straight ridge. A straight ridge can be silent for both currents at once.
- The first correction for the curvature is different for the two currents. We computed it. It is a quadratic expression $`W`$ of the function that describes the flank.
- The flank can be chosen so that $`W`$ is constant. Then the correction makes no waves, and the remaining small error can be removed exactly.

## Numerical examples

The programs construct silent seamounts for radii that are not large. The radius of the flat top is 0.2 to 39 times the top depth in scaled units. This suggests that the condition "$`R`$ is large" in the theorem is stronger than necessary. The proof with numbers covers the radius of case 3 (more than $`11H`$), but not the smaller radii of the other cases.

| case | top depth : floor depth | $`f/\omega`$ | radius of the top / $`h`$ | power of the internal tide relative to an ordinary flank |
|---|---|---|---|---|
| 0 | 1 : 3 | 0.5 | 4 | $`2\cdot10^{-7}`$ |
| 1 | 1 : 1.6 | 0.5 | 1 | $`1\cdot10^{-8}`$ |
| 2 | 1 : 1.6 | 0.9 | 4 | $`5\cdot10^{-9}`$ |
| 3 | 1 : 1.6 | 0.5 | 39 | $`1\cdot10^{-10}`$ |
| 4 | 1 : 3 | 0.5 | 0.2 | $`8\cdot10^{-8}`$ |

The ordinary flank has the same height and width. The power is the sum over the vertical modes 1 to 30. The computed seabeds are approximations: the design cancels the modes 1 to 18, and in these modes the relative power is below $`10^{-10}`$. The remaining power is in higher modes. It becomes smaller when the design cancels more modes: $`9\cdot10^{-7}`$, $`2\cdot10^{-8}`$, $`2\cdot10^{-10}`$ and $`2\cdot10^{-11}`$ of the tide for 4, 10, 18 and 24 modes in case 4. (With 24 modes, the modes 19 to 24 are zero only up to an amplitude of about $`2\cdot10^{-7}`$.)

Two solvers that were written separately give these results. They use different equations (characteristics and weak form) and agree to five digits for the ordinary flanks. For the silent flanks they give the same order of magnitude. The second solver was used for the cases 0, 1, 2 and 4.

The figure shows case 4 for the M$`_2`$ tide with $`N=10^{-3}\,\mathrm{s^{-1}}`$, a depth of 4.5 km and the latitude 29°.

**Other frequencies.** These five seamounts are designed for one frequency. The seamount of case 1, made for M$`_2`$, sends out 2 % of the power of the ordinary flank for S$`_2`$.

**One seamount for M$`_2`$ and S$`_2`$.** Newton's method gives a seabed that cancels the first 8 modes of both frequencies, for all tidal ellipses. The top is at 1.5 km, the sea floor is at 4.5 km, and the radius of the foot is 310 km (constant $`N`$) or 340 km ($`N`$ decays with depth). The remaining power in the modes 1 to 20 is below $`2\cdot10^{-6}`$ of the power of an ordinary flank, for both tides. For constant $`N`$ the second solver gives $`2\cdot10^{-6}`$ to $`5\cdot10^{-6}`$ with all its modes. For the other $`N`$ there is no check with a second method. The tables are `seabed_M2_S2_c.csv` and `seabed_M2_S2_e.csv`.

**One seamount for K$`_1`$, M$`_2`$ and S$`_2`$.** At the latitude 20°, with an $`N`$ that decays with depth, one seabed with a foot radius of 600 km cancels the first 9 modes of the three tides, for all tidal ellipses. The remaining power in the modes 1 to 20 is below $`10^{-6}`$ of the power of an ordinary flank for K$`_1`$ and M$`_2`$. For S$`_2`$ it is $`2\cdot10^{-4}`$ to $`5\cdot10^{-4}`$, because the ordinary flank of this width is already almost silent for S$`_2`$. Two grids agree; there is no check with a second method. The coefficients of the seabed are in `three_tides.npy`.

## Limits

- The proved radii ($`7H`$ and $`11H`$) are limits of the method. Computed seamounts exist at much smaller radii, but there we have no proof. The seabeds of the proof with numbers have a continuous slope and a bounded curvature, but not more.
- These cases are open: for constant $`N`$, all modes exactly zero for three or more frequencies, and for two frequencies without rotation; the same for an $`N(z)`$ that does not increase towards the surface or is not analytic; steep seabeds for all tides with rotation when $`N`$ changes with depth; the smallest possible radius for all tides on a rotating Earth; the size limit for a current on one line over a steep seabed.
- It is also open if a seabed with derivatives of all orders is possible in item 4 when $`N`$ changes with depth, and in item 5.
- The nonlinear result is a formal expansion for weak tides. The convergence is not proved. One condition of the theorem on the double frequency is proved for wide seamounts and constant $`N`$. For the computed seamounts it was checked only with the computer. It is not known if a seabed of finite height can be silent at $`\omega`$ and at $`2\omega`$.
- The theorems for $`N(z)`$, for two or more frequencies and for steep seabeds with rotation hold for seamounts that are wide enough. They give no useful value for this width. The computed seamounts are much narrower.
- The surface is rigid in the model. The Coriolis parameter is constant. Real seabeds are rough, and currents change the stratification. So the results do not say that a real seamount is silent.

**Correction (23 December 2026).** The first version claimed that the correction of the sea floor in Theorem 7 is infinitely smooth for every $`N(z)`$. The proof gives this only for constant $`N`$. For other $`N(z)`$ it gives any chosen finite number of continuous derivatives. The silence is exact in both cases.

## Files

| file | content |
|---|---|
| `paper.pdf`, `paper.tex` | paper with all proofs as appendices; `build_paper.sh` builds it from `paper_main.tex` and the proof files |
| `problem.md`, `meta.json` | the question and its sources; data of the entry |
| `verify.sh`, `verification.txt` | runs all 117 checks: `sh verify.sh python3` (about five minutes; needs numpy, scipy, sympy, mpmath), and the result |
| **First part** | |
| `PROOF.md` | model, Theorems 1 to 3, proofs |
| `flank.py` | flank profiles of the proof, right inverse |
| `march.py`, `radiate.py` | wave field, computed outwards from the top; full radiation problem with outgoing waves |
| `galerkin.py` | second solver for the same problem (constant $`N`$) |
| `design.py`, `build_mountains.py`, `export_tables.py` | construction of the five seamounts, tables |
| `mountain_0.npz` to `mountain_4.npz`, `seabed_0.csv` to `seabed_4.csv` | the five seamounts |
| `check_theory.py`, `check_design.py`, `check_radiation.py`, `check_modes.py`, `check_galerkin.py` | 34 checks, run by `verify_first.sh` |
| **Second part** | |
| `PROOF-GENERAL.md` | Theorems 4 to 9: $`N(z)`$, steep seabeds, friction, two frequencies |
| `radius/` | proof with explicit radii: text and programs (interval arithmetic) |
| `nonlinear/` | second order in the tidal current: text, two solvers, checks |
| `ocean.py`, `build_two_tides.py`, `export_two_tides.py`, `two_tides_*.npy`, `seabed_M2_S2_*.csv` | solver for $`N(z)`$; one seabed for M$`_2`$ and S$`_2`$ |
| `check_shapes.py`, `check_control.py`, `check_friction.py`, `check_two_tides.py`, `check_two_tides_galerkin.py` | with the checks in `radius/` and `nonlinear/`: 66 checks, run by `verify_general.sh` |
| **Third part** | |
| `PROOF-THIRD.md` | Theorems 10 to 12: any number of frequencies, steep seabeds with rotation, the condition for the double frequency |
| `check_third.py`, `check_three_tides.py`, `three_tides.npy` | 17 checks, run by `verify_third.sh`; one seabed for K$`_1`$, M$`_2`$ and S$`_2`$ |
| **Other** | |
| `notes/research-record.md` | how the result was found, failed attempts, corrected claims |
| `figure.py`, `silent_seamount.png` | figure |

## References

- L. R. M. Maas, Topographies lacking tidal conversion, J. Fluid Mech. 684, 5–24 (2011). https://doi.org/10.1017/jfm.2011.245
- S. G. Llewellyn Smith, A conundrum in conversion, J. Fluid Mech. 684, 1–4 (2011). https://doi.org/10.1017/jfm.2011.301
- C. Wunsch and J. Wunsch, Baroclinic tidal conversion: note on a paper of L.R.M. Maas, J. Fluid Mech. 946, A47 (2022). https://doi.org/10.1017/jfm.2022.637
- C. Le Dizes, N. Grisouard, O. Thual and M. J. Mercier, Three-dimensional modelling of internal tide generation over isolated seamounts in a rotating ocean, J. Fluid Mech. 1022, A5 (2025). https://doi.org/10.1017/jfm.2025.10647

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
