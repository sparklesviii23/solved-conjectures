# Research record

2026-12-23.

1. **Choice.** 20 candidate problems were collected. This one was selected because the open statement is explicit in three papers and a negative energy argument looked possible.
2. **Novelty.** Search of the papers that cite McIver 2014, Newman 2014, Porter and Newman 2014, of the workshop IWWWFB 28 to 41, arXiv, Zenodo and the web. No proof for or against was found. Not read in full (no open copy): Dean 1948, Ursell 1950, Mehlum 1980, Davis 1974, and the 1992 paper and the 1991 book on wave lenses. A 360° phase shift of a circle could be in the lens literature.
3. **Main idea.** For an invisible structure the scattered field is local. The energy identity (4) has a sign that depends only on the structure. The energy form has a finite number of negative directions, but the space of incident waves has infinite dimension, and waves can be localized at the outer edge.
4. **Steps that failed first.**
   - The first finite-element check used the exact vertical modes on a mesh that cannot resolve them. It gave wrong phases. The modes of the mesh itself are used now.
   - The first version of the overlap integral in `rings.py` had the wrong sign. The quadrature test found it.
   - The first proof of Theorem 2, case 2, did not treat a pit that is cut by the ball $`B`$, and tunnels below an intact bed. The functional $`L`$ and the definition of an opening repair this.
   - The first proof of Theorems 3 and 4 used $`|x|=R`$ at the edge of the structure, where $`H`$ can be zero. A larger $`R`$ is used now.
   - The boundary integral for the circle needs nodes that are dense near the top. Uniform nodes gave false reflection for small gaps.
5. **Numerical results.** See section 8 of `PROOF.md` and `verification.txt`.
6. **Second pass.** All derivations were repeated, and the numbers were tested with separate programs. Theorems 1 to 4 and the numbers were confirmed. These faults were found and repaired:
   - "A dug bed with an area below 0.46 square wavelengths" was false for the dug area. The area must include the holes. Counterexample: a ring moat.
   - The Lipschitz condition on the removed and added fluid excluded each smooth seabed, also the published annular beds. The proofs do not need it, except near the waterline of a body.
   - The condition $`Ks>1/8`$ was absent in the summary of Theorem 4.
   - There was no proof that a dug bed can be invisible to a wave. Theorem 3(a) and Lemma 4 are new.
   - Theorem 4 used two results of papers that were not read. Lemma 5 now gives proofs.
   - Three checks were too weak or could not fail.
7. **Third pass.** The revised text was checked again with separate programs, and all theorems and lemmas were confirmed. Faults that are repaired: the radii of the pit of depth 300 were computed with too few vertical modes (3% and 6% became 6% and 9%); five sentences in the summaries said a little more than the theorems.

8. **One direction (Theorem 5).** Goal: decide if a three-dimensional structure can be exactly invisible to one plane wave. Result: yes, in water of finite depth. Main steps: the exact identity (7), beds without first-order scattering (10), one exceptional direction (11), a dual estimate (Lemma 6), a linear problem that is solved by separation of convex sets (Lemma 7), and a fixed point with one sign change.
   - *Why not a normal implicit function theorem.* The linear problem has an infinite number of conditions, and its solution loses derivatives. The separation argument gives a correction with a fixed regularity, and the main part $`m_t`$ of the bed is fixed and smooth, so there is no loss in the iteration.
   - *Failed attempts.* (i) Without the two symmetries the exceptional space has dimension six and not one. (ii) The design program diverged when the far field was integrated over the full box; the integral over the bed is used now. (iii) The first design with a post used a ring that was too steep for the grid; the second solver showed it (energy balance not satisfied). A wider ring and a finer grid repaired it. (iv) In the second solver, a variable name was used twice in the post part, and the bed and the post did not interact. The comparison of the two solvers found it.
   - *Evidence.* `check_onedir.py` parts 1 to 5, `beds.npz`, `onedir_angles.json`.
9. **All directions, other edges.** Theorem 2 now includes edges where the removed fluid dominates. Edges with the exact balance (4b) are excluded too: then a(w) = 0, and Lemma 3 gives w = 0 (correction; an earlier version said that these edges stay open). More edges are treated in `OPEN_CASES.md`.
10. **Fourth pass (Theorem 5 and the extended Theorem 2).** Each formula and estimate of section 7 was derived again, and the numbers were repeated with separate programs. No error was found in the proof. Repaired: the choice of $`a_0`$ for the last statement of Theorem 5, the meaning of "tend to the identity" in the corollary of Theorem 2, and some wording. A second search found exact invisibility to one wave for media in optics (Vial et al. 2016; Hurwitz and Gbur 2016); these papers are cited now. No earlier three-dimensional water-wave result was found. Not searched: MathSciNet, Google Scholar.
