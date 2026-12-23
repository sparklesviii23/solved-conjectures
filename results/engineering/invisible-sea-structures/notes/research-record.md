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
5. **Numerical results.** See section 7 of `PROOF.md` and `verification.txt`.
6. **Review.** Two AI reviewers worked on the two halves with their own code. They confirmed Theorems 1 to 4 and the numbers, and found these faults, which are repaired:
   - "A dug bed with an area below 0.46 square wavelengths" was false for the dug area. The area must include the holes. Counterexample: a ring moat.
   - The Lipschitz condition on the removed and added fluid excluded each smooth seabed, also the published annular beds. The proofs do not need it, except near the waterline of a body.
   - The condition $`Ks>1/8`$ was absent in the summary of Theorem 4.
   - There was no proof that a dug bed can be invisible to a wave. Theorem 3(a) and Lemma 4 are new (idea of a reviewer).
   - Theorem 4 used two results of papers that were not read. Lemma 5 now gives proofs.
   - Three checks were too weak or could not fail.
7. **Second review.** A third AI reviewer checked the revised text with its own code and confirmed all theorems and lemmas. Faults that are repaired: the radii of the pit of depth 300 were computed with too few vertical modes (3% and 6% became 6% and 9%); five sentences in the summaries said a little more than the theorems.
