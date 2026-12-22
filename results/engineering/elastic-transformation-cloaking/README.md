# Can an elastic cloak hide a cavity of any shape?

**Status: proved.** Exact transformation cloaking is not possible in the two solid models below, for a cavity of any shape in three dimensions. This entry proves Conjecture 5.11 of [Yavari and Golgoon, arXiv:1807.10403](https://arxiv.org/abs/1807.10403) and Conjecture 4.4 of [Sozio, Golgoon and Yavari, arXiv:2101.00697](https://arxiv.org/abs/2101.00697).

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex)
- [Problem statement](problem.md) · [Full proofs](PROOF.md)
- [Research record](notes/research-record.md)

## The question

A cavity in a solid scatters waves. A cloak is a coating that makes the solid behave as if the cavity were not there. The usual design method starts from a map Ξ that shrinks the cavity to a very small hole, and then calculates the material of the coating. For solids, this material must also obey the balance of angular momentum. The source proves that this is not possible for a sphere, and conjectures the same for each shape.

## The reason in one paragraph

Turn the complete body, with its cloak, as a rigid object. No stress occurs, and the point X moves by ω × X. A perfect cloak must show the motion of a solid without a cavity. That motion is a rigid rotation too, and it moves the point Ξ(X) by ω × Ξ(X). The two motions are equal only if Ξ(X) = X. Then the cloak does nothing.

![Rotation test for an irregular cavity](figure.png)

*Panel c shows the least energy that rigid rotations store in the calculated cloak material, per unit volume of the physical body, for the best directors at each point. In a real solid it must be zero.*

## Results

| Question | Answer | Evidence |
|---|---|---|
| Can a generalized Cosserat solid cloak a cavity of any shape? (Conjecture 5.11) | No. This is true in each dimension from two, also for anisotropic solids | Written proof, exact checks |
| Can a non-centrosymmetric gradient solid do it? (Conjecture 4.4) | No. This is proved for the reduced stress in the source and for the complete stress, with a correction to the printed chiral constants | Written proof, exact checks |
| Which isotropic Cosserat solids escape? | Only those with a shear motion that costs no energy, in a precisely specified way. A fluid is the simplest example | Written proof, exact checks, explicit director fields |
| Does the answer depend on the material model? | No, if three basic properties are true (PROOF.md, section 4) | Written proof |

## Limits

- The result is about exact cloaking. Approximate cloaks can exist.
- The solid must be free and without initial stress. A solid that is attached to a support, or that has external torques, is not included. The polar lattice cloak of [Xu et al. (2020)](https://doi.org/10.1103/PhysRevLett.124.114301) is of this type.
- The background solid must have positive energy. Fluids are not included.
- The general principle (Theorem 4) uses static motions. It does not exclude cloaks that work at one nonzero frequency only, such as the resonant media of [Nassar et al. (2020)](https://doi.org/10.1103/PhysRevLett.124.084301).
- The observation that a transformed solid resists rigid rotation was known. The paper gives the credits. A search found no earlier proof of the two conjectures, but two doctoral theses from the group of the authors could not be opened.
- The proofs were checked by automated reviewers, not by a proof assistant or by an independent human referee. Part 2 of Theorem 3 was added after this review and was checked only by the two scripts `check_complete.py` and `check_modes.py`. The authors of the source papers have not been contacted.

## Replay

`./verify.sh` runs all checks in less than one minute. It needs Python 3 with sympy, numpy, scipy and matplotlib. The recorded output is in [verification.txt](verification.txt).
