# Research record: exact elastic cloaking

Date: 22 December 2026.

**Goal.** Prove or disprove Conjecture 5.11 of arXiv:1807.10403: exact transformation cloaking is not possible in linear generalized Cosserat solids in three dimensions, for a cavity of any shape.

**Result.** Proved. The same method proves Conjecture 4.4 of arXiv:2101.00697 for non-centrosymmetric gradient solids. See ../PROOF.md.

**Assumptions.** Linear elasticity about a stress-free state; virtual body with uniform directors and with energy that is positive except for rigid rotations; the cloaking map is C1 (C2 for gradient solids) and is the identity on the outer boundary of the cloak.

## Path

1. The equations (5.171) were entered from the page images of the source. The count agrees with the source: 108 equations, 27 unknowns.
2. A numerical test with random positive materials gave a zero residual only if the inverse gradient M is a multiple of the identity.
3. The contraction of the equations with a skew matrix shows that they say one thing: a rigid rotation of the physical body stores no energy. With positive energy this gives Theorem 1 in a few lines.
4. The split into trace, shear and skew parts gives an exact description of the solutions without sign conditions (Lemma 3, Theorem 2). An exact rank calculation confirmed the dimensions 1, 6 and 9 of the space of permitted matrices M.
5. The literature search found that the 2021 paper contains a second open conjecture. Its balance laws give 27 equations. That paper uses nine of them.
6. Theorem 4 states the principle without a constitutive formula.
7. Four automated reviewers examined the draft. No theorem was refuted. Changes after the review: Theorem 4 now states that the virtual body is also free of stress in a rigid motion (the first draft used this without saying it); the chiral tensor printed in the 2021 paper is not symmetric in its last two indices, and Theorem 3 now covers the corrected tensor; earlier work on the rotation argument is credited.
8. Two more reviewers examined the new version. They confirmed Theorems 3 and 4. They found that a remark on the omitted third derivatives was wrong, because its example used a different definition of the stress. The correct analysis gave a stronger result: Theorem 3, part 2, for the complete stress.
9. After publication, the four limits in the README were studied as problems of their own (PROOF.md, section 5). Initial stress does not help (Theorem 5). A support, a finite set of frequencies, and a fluid background permit exact cloaks for each shape (Theorems 6, 7 and 9). A band permits approximate cloaks at a price in inertia (Theorem 8).
10. Two more automated reviewers examined Theorems 5 to 9 and Theorem 3, part 2, with their own programs. No theorem was refuted. Corrections: the cavity must fit in a ball inside the body; the meaning of a free cavity under pressure; the conditions of Theorem 7, part 2; the wrong statement that the light-rotor curves depend on the mesh only below frequency 2.5 (the correct limit is 3.48, below which the effective material is not strongly elliptic). Improvements: the constant in Theorem 8 is exact, and Theorem 7, part 3, covers solids with zero-energy twists.
11. A first proof of Theorem 7, part 4, showed that an exact wave field in a band is not possible if the effective energy is bounded. Two more automated reviewers examined Theorems 7 and 8. They refuted nothing. One of them proposed the stronger statement that is now in part 4 (only finitely many frequencies). It is proved with weaker conditions than in the proposal, and its local form includes solids whose resonances change from point to point. Both reviewers then checked the corrected text.
12. The cases that Theorem 7, part 4, did not include were studied next (PROOF.md, section 5.6). Internal masses, damping, and gyroscopes with springs or with real wheel inertia do not change the result (Theorem 10). Three model solids are exact at each nonzero frequency (Theorem 11). Each exact cloak for a band must have additional internal momentum (Theorem 12). The same two automated reviewers examined the text with separate programs. They refuted no theorem. Corrections: free gyroscopes are exact only in the limit of infinitely fast wheels, because a real wheel has inertia against the rotation of its frame (this is now Theorem 10, part 4); a statement about small cells was too general and was replaced by the local formula (17); a missing condition for resonances that depend on the position; missing reasons in the proof of Theorem 12, part 2. One reviewer found a numerical example of an exact cloak at one frequency without internal motions. A proof for each enclosed cavity was then added.

## Points that needed care

- The source says that the energy is positive for each nonzero pair of gradients. This cannot be exact, because the minor symmetry of the virtual constants gives zero energy to a rotation. PROOF.md uses positive energy for all other gradients.
- The printed equations (4.51) and (4.52) of the 2021 paper agree with the calculation here if their constant beta is three times 8 b0. The value of beta is not used in the proof.
- The exceptional materials are real solutions of the 108 equations. Thus an assumption on the shear energy is necessary.
- A first test of the rotor formula failed with a residual of 4e-4. The cause was rounding for nearly singular maps. The same case with 60 digits has a residual of 1e-52.
- A cloak with rotors only has zero-energy strains in statics. The resonators in Theorem 7 also act on the strain and do not have this defect.
- The first sign of the support torque in Theorem 6 was wrong. The torque on the solid is minus the derivative of the energy. This did not change a result. A calculated wave agrees with the correct sign to 3e-9.
- The first finite-element meshes converged slowly, because the field changes quickly near the cavity. Meshes with small elements there removed the problem.
- Norris and Parnell (2012) make cloaks with initial stress. Their designs are for plane motions and need tractions on the hole that keep their direction, so they do not contradict Theorem 5.

## Evidence

`verify.py` (exact and numerical checks), `check_gradient.py` (comparison with the printed equations), `check_tensor.py` (chiral constants, both values of beta), `check_complete.py` (complete gradient model), `check_modes.py` (numerical search for exponential solutions), `check_extensions.py` (section 5), `check_band.py` (Lemma 7 and Theorem 7, part 4), `check_wider.py` (Theorems 10 to 12), `waves.py` and `figure_waves.py` (wave simulation), `figure.py` (rotation test for an irregular cavity), `verification.txt` (recorded output).

## Open points

- Theorem 7, part 4, uses all solutions of the virtual body. It is not known if a solid with zero-energy twists can be exact in a band for the six rigid boundary displacements only. Such a solid is not a cloak.
- The continuum models of section 5 have no microstructure design.
- It is not known if a passive solid with gradients of internal motions can be exact in a band when each part has a real position and mass inside the cloak. Solid 2 of Theorem 11 is only a model.
- The local formula (17) is proved for the solids of Theorem 10. For materials with gradients or long-range forces, only the total (16) is proved.
- No independent human referee and no proof assistant has checked the proofs.
- The authors of the source papers have not been contacted.
- The arXiv versions of the sources were used. The journal texts were not compared line by line.
- The theses of A. Golgoon (2020) and F. Sozio could not be opened, because the repository did not answer. The 2023 list of results by Sozio, Faghih Shojaei and Yavari is later than the first thesis and gives only the two-dimensional result and the sphere.
