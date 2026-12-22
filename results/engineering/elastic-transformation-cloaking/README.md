# Can an elastic cloak hide a cavity of any shape?

**Status: proved.** Exact transformation cloaking is not possible in the two solid models below, for a cavity of any shape in three dimensions. The entry also finds what is possible if one of the assumptions is removed. This entry proves Conjecture 5.11 of [Yavari and Golgoon, arXiv:1807.10403](https://arxiv.org/abs/1807.10403) and Conjecture 4.4 of [Sozio, Golgoon and Yavari, arXiv:2101.00697](https://arxiv.org/abs/2101.00697).

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex)
- [Problem statement](problem.md) · [Full proofs](PROOF.md)
- [Research record](notes/research-record.md)

## The question

A cavity in a solid scatters waves. A cloak is a coating that makes the solid behave as if the cavity were not there. The usual design method starts from a map Ξ that shrinks the cavity to a very small hole, and then calculates the material of the coating. For solids, this material must also obey the balance of angular momentum. The source proves that this is not possible for a sphere, and conjectures the same for each shape.

## The reason in one paragraph

Turn the complete body, with its cloak, as a rigid object. No stress occurs, and the point X moves by ω × X. A perfect cloak must show the motion of a solid without a cavity. That motion is a rigid rotation too, and it moves the point Ξ(X) by ω × Ξ(X). The two motions are equal only if Ξ(X) = X. Then the cloak does nothing.

![Rotation test for an irregular cavity](figure.png)

*Rotation test. Panel c shows the least energy that rigid rotations store in the calculated cloak material, per unit volume of the physical body, for the best directors at each point. In a real solid it must be zero.*

## Results

| Question | Answer | Evidence |
|---|---|---|
| Can a generalized Cosserat solid cloak a cavity of any shape? (Conjecture 5.11) | No. This is true in each dimension from two, also for anisotropic solids | Written proof, exact checks |
| Can a non-centrosymmetric gradient solid do it? (Conjecture 4.4) | No. This is proved for the reduced stress in the source and for the complete stress, with a correction to the printed chiral constants | Written proof, exact checks |
| Which isotropic Cosserat solids escape? | Only those with a shear motion that costs no energy, in a precisely specified way. A fluid is the simplest example | Written proof, exact checks, explicit director fields |
| Does the answer depend on the material model? | No, if three basic properties are true (PROOF.md, section 4) | Written proof |

## What each exception costs

The proof needs a solid that is free, passive and exact at all frequencies. The second part of this entry removes these conditions one at a time (PROOF.md, section 5).

| Condition that is removed | Is an exact cloak possible? | Price |
|---|---|---|
| No initial stress | No, if the initial stress is in equilibrium without external loads (Theorem 5) | – |
| Free solid | Yes, for each cavity shape (Theorem 6) | A support must supply torque. For given radii of the hole, the cavity and the cloak, the energy has a lower bound that does not depend on the shape or on the map |
| All frequencies | Yes, for each cavity shape, at any finite set of nonzero frequencies. No, at infinitely many frequencies and thus in a band, for solids without damping or gyroscopes (Theorem 7 gives the exact conditions) | Internal resonators. An exact cloak must have a resonance below its first design frequency and between each two design frequencies |
| Exact | In a band, an approximate cloak with material error ε is possible (Theorem 8) | Rotational inertia of at least k(1 − ε²)/(2ε)·(1/ω₁² − 1/ω₂²) per unit volume, where k is the rotational stiffness of the ideal cloak. This is necessary and sufficient. It is infinite if ω₁ goes to zero |
| Solid background | Yes, for a fluid, for each cavity shape and at all frequencies (Theorem 9) | A known type of material (Norris 2008) |

"Each cavity shape" in this table means: a ball that contains the cavity fits inside the body. This is always true for a bounded cavity in an infinite solid.

![Wave fields and error against frequency](figure_waves.png)

*A calculated example in two dimensions. A pressure wave comes from the left. (b) A free cloak with rotors hides the cavity at its design frequency 4. (d) Light rotors are exact only at the design frequencies. Heavy rotors have an error of at most 6.2 % in the full band from 2.5 to 6, but they fail near zero frequency. On the dotted parts, the rotors are too light for the frequency. The effective material is then not strongly elliptic, and the values depend on the mesh and are not reliable.*

## Limits

- The results are for small motions of passive solids. Active materials, gyroscopes and large deformations are not included.
- The resonators and rotors are part of a continuum model. This entry does not design a microstructure. Theorem 8 shows that a wide band needs a large rotational inertia, which is difficult with small unit cells.
- The impossibility results are about transformation cloaks, in which the motion inside the cloak also corresponds to the virtual body. A coating that hides the cavity only for an observer outside is not excluded.
- The cloak imitates a body with a very small hole, and not a body without a hole. This is also the definition in the sources.
- The ideas of a support, of rotational resonance and of the fluid cloak are not new. The paper gives the credits.
- The observation that a transformed solid resists rigid rotation was known. The paper gives the credits. A search found no earlier proof of the two conjectures, but two doctoral theses from the group of the authors could not be opened.
- The proofs were checked by automated reviewers, not by a proof assistant or by an independent human referee. There were four rounds. The third round examined part 2 of Theorem 3 and Theorems 5 to 9. It refuted no theorem, but it found missing conditions and a wrong statement about the wave simulation. The fourth round examined the final text of Lemma 7, parts 3 and 4 of Theorem 7, and Theorem 8. It refuted nothing, found missing conditions, and gave a stronger form of part 4. All these points are corrected, and the reviewers checked the corrected text. The authors of the source papers have not been contacted.

## Replay

`./verify.sh` runs all checks in less than one minute. It needs Python 3 with sympy, numpy, scipy and matplotlib. The recorded output is in [verification.txt](verification.txt).
