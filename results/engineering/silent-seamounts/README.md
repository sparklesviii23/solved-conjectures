# Seamounts that the tide cannot hear

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs, first part](PROOF.md) · [Proofs, second part](PROOF-GENERAL.md) · [Proofs, third part](PROOF-THIRD.md) · [Radius](radius/RADIUS.md) · [Nonlinear effects](nonlinear/NONLINEAR.md) · [Problem and sources](problem.md)

![An ordinary seamount and a silent seamount](silent_seamount.png)

**Question.** The tide moves the water of the ocean to and fro. When the water is stratified and flows over a seamount, it makes *internal tides*: large waves inside the ocean that carry energy away. Is there a seamount in three dimensions, on a rotating Earth, that makes none?

**Answer.** Yes, in the standard linear model. For each rotation rate and each ratio of the two depths there are round seamounts with a flat top that make exactly no internal tide, for every direction and every ellipse of the tidal current. They must be wide. A silent topography of any shape contains a disc with a diameter of one wavelength of the longest internal tide.

**Status:** the question has the answer yes in the linear model, with a complete written proof. The radius with a number has a computer-assisted proof. The entry has the mark *Solved* for the question in [problem.md](problem.md). Several extensions of the question are open (see Limits). Not peer reviewed. A search of the literature, Zenodo and GitHub did not find an earlier solution; no priority is claimed.

## Background

Maas (2011) found two-dimensional ridges that make no internal tide. His method uses functions of one horizontal variable, so it does not work in three dimensions. Computations by Le Dizes, Grisouard, Thual and Mercier (2025) showed very weak waves at some seamounts, and suggested that seamounts without waves are possible. The radiation in their examples is not exactly zero. We did not find an earlier exact example in three dimensions.

## Results

The seabed is measured in the scaled depth $`H=\text{depth}\times\sqrt{(N^2-\omega^2)/(\omega^2-f^2)}`$. Here $`\omega`$ is the tidal frequency, $`f`$ is the Coriolis parameter and $`N`$ is the buoyancy frequency. The mode-1 internal tide has the wavelength $`2H`$. The seabed is less steep than the internal wave rays.

1. **Size limit.** A silent topography contains a disc of the diameter $`2H`$ (holes in the topography are counted as filled). This holds for each shape and each tide. So a narrow ridge of finite length always makes internal tides. For an ocean of 4.5 km depth with $`N=10^{-3}\,\mathrm{s^{-1}}`$ at the latitude 29°, the limit is 73 km for the M$`_2`$ tide.
2. **Without rotation** there is a simple exact construction: one formula and one ordinary differential equation. The same construction works on a rotating Earth for tidal currents that turn in a circle.
3. **With rotation, for all tides.** For each top depth $`h`$ and floor depth $`H>h`$ there is a radius $`R_0`$. For each $`R\ge R_0`$ there is a silent round seamount with a flat top of about this radius. The shape of its flank tends to an explicit curve with a logarithm when $`R`$ is large. A second proof, with the help of a computer, gives numbers. For $`H\leq10h`$ and each rotation rate $`|f|< \omega`$ there is a silent seamount for each radius of the foot from $`11H`$ on. For $`f=\omega/2`$ and $`H=3h`$ the radius $`7H`$ is sufficient. For the ocean in item 1 this is 256 km. See [radius/RADIUS.md](radius/RADIUS.md).

The proofs are in [PROOF.md](PROOF.md). The next results remove the restrictions of this model one by one. Their proofs are in [PROOF-GENERAL.md](PROOF-GENERAL.md) and [nonlinear/NONLINEAR.md](nonlinear/NONLINEAR.md).

4. **Stratification that changes with depth.** The size limit stays true for each smooth profile $`N(z)>\omega`$. The length $`H`$ is then the horizontal distance that an internal wave ray travels between the surface and the sea floor. Silent seamounts exist too: each wide smooth round seamount with a flat top becomes exactly silent, for all tides of one frequency, after a very small correction of the sea floor around it. The correction is smaller than any power of the slope. It is infinitely smooth for constant $`N`$. For other $`N(z)`$ it has any chosen finite number of continuous derivatives, and the necessary width can depend on this number.
5. **Two tidal frequencies at once**, for example M$`_2`$ and S$`_2`$. With rotation and constant $`N`$ there are round seamounts that are silent for both frequencies and for all their tidal ellipses. The seabed can have any finite number of continuous derivatives. For three or more frequencies and constant $`N`$, a finite number of vertical modes can be made zero, if their wavenumbers are different. **When $`N`$ increases towards the surface** (and is analytic), there are round seamounts, with any chosen finite number of continuous derivatives, that are silent for *any* finite number of frequencies, with all modes exactly zero, with or without rotation (Theorem 10 in [PROOF-THIRD.md](PROOF-THIRD.md)).
6. **Steep seabeds.** The size limit is also true for seabeds that are steeper than the wave rays (with a small list of conditions). Without rotation, or for one circular tide, there are silent seabeds that are steeper than the rays by any factor. For constant $`N`$ this is also true with rotation and for all tides together, at a large radius (Theorem 11 in [PROOF-THIRD.md](PROOF-THIRD.md)). There are also silent hills without a moat.
7. **Friction.** With friction no seabed is exactly silent, except the flat one (proved for constant $`N`$ and for analytic $`N(z)`$). But the loss is small: for a linear drag, the power that a silent seabed takes from the tide is at most proportional to the drag. In the computed examples a drag of 0.1 % of the tidal frequency gives waves with 0.1 % to 0.3 % of the amplitude at an ordinary flank.
8. **Nonlinear effects.** In general a silent seamount still makes weak waves of the double frequency. To the leading order, their power grows with the fourth power of the tidal current. These waves are proved for one family of low seabeds and computed for four of the seamounts below. For constant $`N`$ and the wide seamounts of items 3 and 4 the wave problem at the double frequency has exactly one solution (Theorem 12 in [PROOF-THIRD.md](PROOF-THIRD.md)). In the example of case 4 (M$`_2`$, 5 cm/s, a straight tide) it is 3 kW, and the ordinary seamount sends out 4.7 MW.
9. **Is the size limit sharp?** Yes without rotation, and for one circular tide. For all tides together on a rotating Earth it is not sharp for round seamounts that grow from the flat sea floor in a family that depends analytically on a parameter: these need at least twice the radius.

## Why it works

- A tidal ellipse is the sum of two circular currents that turn in opposite senses. On a rotating Earth each of them needs its own silent seabed.
- For a very wide seamount the flank is almost a straight ridge. A straight ridge can be silent for both currents at once.
- The first correction for the curvature is different for the two currents. We computed it. It is a quadratic expression $`W`$ of the function that describes the flank.
- The flank can be chosen so that $`W`$ is constant. Then the correction makes no waves, and the remaining small error can be removed exactly.

## Numerical examples

The programs construct silent seamounts for radii that are not large. The radius of the flat top is 0.2 to 39 times the top depth in scaled units. So the condition "$`R`$ is large" in the theorem is not sharp in these examples. The proof with numbers covers the radius of case 3 (more than $`11H`$), but not the smaller radii of the other cases.

| case | top depth : floor depth | $`f/\omega`$ | radius of the top / $`h`$ | power of the internal tide relative to an ordinary flank |
|---|---|---|---|---|
| 0 | 1 : 3 | 0.5 | 4 | $`2\cdot10^{-7}`$ |
| 1 | 1 : 1.6 | 0.5 | 1 | $`1\cdot10^{-8}`$ |
| 2 | 1 : 1.6 | 0.9 | 4 | $`5\cdot10^{-9}`$ |
| 3 | 1 : 1.6 | 0.5 | 39 | $`1\cdot10^{-10}`$ |
| 4 | 1 : 3 | 0.5 | 0.2 | $`8\cdot10^{-8}`$ |

The ordinary flank has the same height and width. The power is the sum over the vertical modes 1 to 30. The computed seabeds are approximations: the design cancels the modes 1 to 18, and in these modes the relative power is below $`10^{-10}`$. The remaining power is in higher modes. It becomes smaller when the design cancels more modes: $`9\cdot10^{-7}`$, $`2\cdot10^{-8}`$, $`2\cdot10^{-10}`$ and $`2\cdot10^{-11}`$ of the tide for 4, 10, 18 and 24 modes in case 4.

Two solvers that were written separately give these results. They use different equations (characteristics and weak form) and agree to five digits for the ordinary flanks. For the silent flanks they give the same order of magnitude.

The figure shows case 4 for the M$`_2`$ tide with $`N=10^{-3}\,\mathrm{s^{-1}}`$, a depth of 4.5 km and the latitude 29°.

**Other frequencies.** A seamount is silent for one frequency. The seamount of case 1, made for M$`_2`$, sends out 2 % of the power of the ordinary flank for S$`_2`$.

**One seamount for M$`_2`$ and S$`_2`$.** Newton's method gives a seabed that cancels the first 8 modes of both frequencies, for all tidal ellipses. The top is at 1.5 km, the sea floor is at 4.5 km, and the radius of the foot is 310 km (constant $`N`$) or 340 km ($`N`$ decays with depth). The remaining power is below $`2\cdot10^{-6}`$ of the power of an ordinary flank, for both tides. The tables are `seabed_M2_S2_c.csv` and `seabed_M2_S2_e.csv`.

**One seamount for K$`_1`$, M$`_2`$ and S$`_2`$.** At the latitude 20°, with an $`N`$ that decays with depth, one seabed with a foot radius of 600 km cancels the first 9 modes of the three tides, for all tidal ellipses. The remaining power is below $`10^{-6}`$ of the power of an ordinary flank for K$`_1`$ and M$`_2`$. For S$`_2`$ it is $`2\cdot10^{-4}`$ to $`5\cdot10^{-4}`$, because the ordinary flank of this width is already almost silent for S$`_2`$. Two grids agree; there is no check with a second method. The coefficients of the seabed are in `three_tides.npy`.

## Limits

- The proved radii ($`7H`$ and $`11H`$) are limits of the method. Computed seamounts exist at much smaller radii, but there we have no proof. The seabeds of the proof with numbers have a continuous slope and a bounded curvature, but not more.
- These cases are open: for constant $`N`$, all modes exactly zero for three or more frequencies, and for two frequencies without rotation; the same for an $`N(z)`$ that does not increase towards the surface or is not analytic; steep seabeds for all tides with rotation when $`N`$ changes with depth; the smallest possible radius for all tides on a rotating Earth.
- The nonlinear result is a formal expansion for weak tides. The convergence is not proved. One condition of the theorem on the double frequency is proved for wide seamounts. For the computed seamounts it was checked only with the computer.
- The theorems for $`N(z)`$, for two or more frequencies and for steep seabeds with rotation hold for seamounts that are wide enough. They give no useful value for this width. The computed seamounts are much narrower.
- The surface is rigid in the model. The Coriolis parameter is constant.

**Correction (23 December 2026).** The first version claimed that the correction of the sea floor in Theorem 7 is infinitely smooth for every $`N(z)`$. The proof gives this only for constant $`N`$. For other $`N(z)`$ it gives any chosen finite number of continuous derivatives. The silence is exact in both cases.

## Files

| file | content |
|---|---|
| `paper.pdf`, `paper.tex` | paper with all proofs as appendices; `build_paper.sh` builds it from `paper_main.tex` and the proof files |
| `verify.sh`, `verification.txt` | runs all 117 checks: `sh verify.sh python3` (about four minutes; needs numpy, scipy, sympy, mpmath) |
| `PROOF.md` | model, theorems, proofs |
| `flank.py` | flank profiles of the proof, right inverse |
| `march.py` | wave field, computed outwards from the top |
| `radiate.py` | full radiation problem with outgoing waves |
| `galerkin.py` | second solver for the same problem |
| `design.py`, `build_mountains.py` | construction of the seamounts |
| `mountain_*.npz`, `seabed_*.csv` | the five seamounts |
| `check_*.py`, `verify_first.sh` | 34 checks for `PROOF.md` (about one minute) |
| `PROOF-GENERAL.md` | the same questions with $`N(z)`$, steep seabeds, friction and two frequencies |
| `PROOF-THIRD.md`, `check_third.py` | any number of frequencies, steep seabeds with rotation, the condition for the double frequency |
| `check_three_tides.py`, `three_tides.npy` | one seabed for K$`_1`$, M$`_2`$ and S$`_2`$ |
| `verify_third.sh` | 17 checks for the third part (about one minute) |
| `nonlinear/` | second order in the tidal current: text, two solvers, checks |
| `radius/` | proof with explicit radii: text and program (interval arithmetic) |
| `ocean.py`, `build_two_tides.py`, `two_tides_*.npy`, `seabed_M2_S2_*.csv` | one seabed for M$`_2`$ and S$`_2`$ |
| `verify_general.sh` | 66 checks for the general results (about three minutes) |
| `notes/research-record.md` | how the result was found, failed attempts, corrected claims |
| `figure.py`, `silent_seamount.png` | figure |

## References

- L. R. M. Maas, Topographies lacking tidal conversion, J. Fluid Mech. 684, 5–24 (2011). https://doi.org/10.1017/jfm.2011.245
- S. G. Llewellyn Smith, A conundrum in conversion, J. Fluid Mech. 684, 1–4 (2011). https://doi.org/10.1017/jfm.2011.301
- C. Wunsch and J. Wunsch, Baroclinic tidal conversion: note on a paper of L.R.M. Maas, J. Fluid Mech. 946, A47 (2022). https://doi.org/10.1017/jfm.2022.637
- C. Le Dizes, N. Grisouard, O. Thual and M. J. Mercier, Three-dimensional modelling of internal tide generation over isolated seamounts in a rotating ocean, J. Fluid Mech. 1022, A5 (2025). https://doi.org/10.1017/jfm.2025.10647
