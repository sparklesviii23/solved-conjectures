# Five-ray fixed-frame upper certificate

**exact.** For the stored rays and weights of n5/10/Core-4, the normalized G2 loss is at most 77526/1000000 for every PSD cost supported on its ray's orthogonal complement, with positive normalization S equal to the weight-sum of cost traces. The argument also covers costs outside the trace cap.

Only triples containing the perpendicular flag have positive determinant weight. For planar labels i,j, use the following library on the triple (i,j,flag).

* Anchor the flag. Assign the positive eigenline of the difference of the two unit planar ray projectors to i and the other planar line to j. In Bloch coordinates the first eigenline points along the normalized difference of the two unit Bloch vectors. Its probability on the orthogonal complement of i in the plane is (1−s)/2, where s²=(1−bᵢ·bⱼ)/2. The same coefficient holds for j.
* Anchor i, assign the flag direction to j, and assign the planar perpendicular to i to the flag label. Also use the variant interchanging i and j, each with half the weight of this branch.

The minimum G2 anchor cost is bounded above by the mean cost of this library. Weight the first branch by 844949/1000000. For each label, accumulate its assigned projectors over the triples using their determinant weights. Compress to the contact plane. If the resulting matrix is bounded above by the label weight times the claimed constant times the identity, pairing with its PSD cost and summing proves the claim. For each planar label the compressed matrix is diagonal in the planar-perpendicular and flag directions. For the flag label the two eigenvalues have form scalar ± length(vector) in the Pauli basis.

**exact check.** verify.py reads the archived binary64 numbers as exact dyadic rationals, normalizes projectors while retaining the original squared norms in the determinant weights, and uses an integer square root to bound s from below. It checks each matrix inequality and rejects three altered certificates. From this directory run:

```sh
verifier="$PWD/verify.py"
(cd /tmp && python3 -IS "$verifier")
```

**float.** Quadrillion NVIDIA RTX PRO 6000 Blackwell Server Edition, complex128. On the archived frame the maximum compressed eigenvalue divided by the corresponding label weight at mixture 0.8449489742783178 was 0.0775255128608413. Direct G2 evaluation on the saved cost gave 0.07752551286026278. Their numerical difference was 5.79e−13. The live notebook cell and five-ray-certificate.json are in the cloud workspace. The exact upper certificate uses a slightly looser rational bound. This frame is a flagged tetrahedron in the previously studied reducible family.
