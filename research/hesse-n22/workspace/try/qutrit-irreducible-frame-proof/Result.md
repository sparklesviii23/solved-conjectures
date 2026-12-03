# Seven-ray fixed-frame certificate

**exact.** For support/15 as stored in the whole-frame archive, G2 loss divided by S is at most 23/320. This leaves 11/960 below 1/12. The domain is every Hermitian PSD cost with contact on its corresponding ray and S = sum of weight times trace positive. No trace cap or irreducibility-gate inequality enters the upper certificate.

**float selection.** rank.py screened the 1,655 saved tuples using the archived strict check_all_gates predicate (trace floor, anisotropy, ordered-pair Eq(P), all B2 deficits, symmetric-tensor J_Y lower bound), the archived maximum ray weight and the normalized trace cap. Eleven survived. The seven-ray support/15 led at 0.05763072442011714, ahead of support/30 at 0.057483745181075185. This ranks the saved costs. The strict screening predicate is sufficient and includes numerical tolerances. The input's Parseval residual was 6.7e−16 in maximum entry norm. The exact inequality concerns the stored dyadic coordinates and determinant weights and does not assume exact Parseval normalization.

**float construction and GPU check.** A CPU linear program selected mixtures of explicit anchor bases and the polar basis on each of 35 triples. The cloud NVIDIA RTX PRO 6000 Blackwell Server Edition independently reconstructed the projectors and polar factors in complex128 and evaluated the largest normalized eigenvalue for each of the seven compressed cost matrices. In label order the results were 0.068189516, 0.064559372, 0.067962454, 0.067305806, 0.071874059, 0.071547258, 0.066143680. The first feasible mixture cleared the target. Tightness remains open. The GPU was released.

**exact argument.** On each triple G2 costs at most each library choice because it includes polar and optimizes the two remaining columns for each anchor. Hence it costs at most their convex average. Collect the assigned projectors by label into matrices Mᵢ with the determinant weight of each triple included. With Qᵢ the orthogonal complement of the unit ray, the verifier checks Qᵢ Mᵢ Qᵢ ≤ (23/320)cᵢ I for every i. Pairing each inequality with its PSD contact cost and summing proves the claim.

The standalone checker binds rays and weights to archive bytes. Anchor projectors are rational. For a stored approximate polar matrix U, let V be its true polar factor and H the symmetric part of U*X in the real representation. If δ bounds the Frobenius norm of U*U−I then the singular-value formula gives ‖U−V‖F ≤ δ. The verifier checks H > hI. For W = polar(X), trace optimality of W against V gives h‖W−V‖F²/2 ≤ ⟨W−V,X−VH⟩. This bounds the projector error from the rational residual. The checker adds that error before testing positive definiteness by rational Schur complements. Intermediate rounding includes a diagonal allowance for every entry error.

Run from this directory on the original project checkout:

```sh
verifier="$PWD/verify.py"
(cd /tmp && python3 -IS "$verifier")
```

The checker rejects substituted bounds 0.07, 0.06 and 0.05. Rebuild the floating certificate with rank.py, solve.py and pack.py in that order using the existing atlas environment. To replay the CUDA check, place gpu.py and certificate.json beside the cloud whole-frame-budget directory and run:

```sh
python3 -c "import json,gpu; gpu.run(json.load(open('certificate.json')))"
```
