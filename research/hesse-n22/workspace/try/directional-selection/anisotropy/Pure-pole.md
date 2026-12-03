# Three-state sampling closes the pure qutrit cost pole

Let A_i=s_i Q_i have arbitrary positive traces s_i and rank-one projectors Q_i on C³. Assume a normalized contact POVM exists, with each contact effect supported on ker A_i. There is a projective strategy passing at **√(2/3)>0.81649**, strictly above the Hesse threshold. Outcome count, traces, and phases are unrestricted. The previous general rank-one bound was √(4/7).

## Three-label min-cost formula

Take any three rays with unit cost vectors φ_i and positive traces s_i, independent first. The optimum h of the three-outcome unrestricted exclusion SDP has dual h=max tr Y subject to Y≤s_i Q_i. The feasible Y=0 gives h≥0. Both optima are attained by finite-dimensional SDP duality (strict primal and dual points exist).

If h>0, an optimal Y has at least one positive eigenvalue, and at most one since each upper bound has rank one. Any vector z in ker Y must be orthogonal to every φ_i: otherwise a linear combination of a positive eigenvector and z can be chosen perpendicular to φ_i while retaining positive Y expectation, contradicting Y≤s_i Q_i. Thus the spanning assumption makes Y invertible. Each slack s_i Q_i−Y has nullity at most one by the rank-one update. Complementarity forces the three optimal effects to have ranks at most one. Summing to I in dimension three forces all three to be rank-one projectors of an ONB.

If h=0 the three rays admit perfect POVM exclusion. The elementary three-ray factorization in the archived Directional-costs.md constructs a perfectly excluding basis; a short proof follows. Write T for the matrix of rays and transform the excluding effects by T*E_i T. Each is PSD and has row/column i zero. Their sum is the Gram G. If two rays are orthogonal, exchange their labels on those two axes, and give the perpendicular axis to either. Otherwise parameterize the supported diagonal pairs of the three positive contributions by (x,y), (z,1−y), (1−z,1−x), with all coordinates strictly between zero and one. Positivity gives xy≥|G_23|², z(1−y)≥|G_13|², (1−z)(1−x)≥|G_12|². At the same x set y=|G_23|²/x and z=|G_13|²/(1−y); both decrease weakly. Vary x continuously upwards to 1 along these formulas. The third product goes from at least |G_12|² to zero, so equality holds somewhere, with the other two products exact throughout. Each resulting two-by-two block, with the assigned Gram off-diagonal phase, is positive of rank one. Their factors are three rows of a square matrix with zero diagonal and Gram G. A left unitary takes T to this matrix, giving perfect projective exclusion.

Thus for independent rays h is also achieved projectively, allowing unused labels or repeated reports in the zero-cost case. The dependent and coincident cases follow by independent-ray approximation of the three slots and compactness of the union of labeled basis spaces. Duplicated slots may be merged classically.

## Bounding h with the spectrum of the equally weighted cost triple

For h>0 diagonalize Y with eigenvalues a,−b,−c for a,b,c>0 and h=a−b−c. Its determinant is positive. The rank-one determinant identity and positivity of each slack imply ⟨φ_i,Y⁻¹φ_i⟩≥1/s_i. Average over the three labels and denote the diagonal of τ=(Q₁+Q₂+Q₃)/3 in this eigenbasis by p,q,r and the mean of 1/s_i by M. Then

    p/a ≥ M+q/b+r/c ≥ M+(√q+√r)²/(a−h).

Minimizing the resulting lower bound for p over a>h gives √p≥√(Mh)+√q+√r. This yields

    Mh ≤ (√p−√q−√r)² ≤ 1 − √[2(1−tr τ²)].

Indeed the first upper bound equals 1−2(√(pq)+√(pr)−√(qr)). The square of the bracket minus (pq+pr+qr) equals 2√(pqr)(√p−√q−√r)≥0. Finally p²+q²+r²≤tr τ². If tr τ²<1/2, h>0 is impossible, giving h=0. Since (s₁+s₂+s₃)M≥3, the witnessed visibility is at least min(1,√[2(1−tr τ²)]). For h>0 all slots are used by the constructed basis, so its sum of assigned traces is exactly s₁+s₂+s₃. For h=0 any changes to the assigned traces preserve perfect passing.

## Selecting the triple

Use the archived physical contact lemma: some ρ in conv{Q_i} has trρ²≤1/2. The proof from Directional-costs.md uses the nearest-to-isotropic hull element ρ and t=trρ². Then tr(Q_iρ)≥t by optimality. If t>1/2, ρ−tI has signature (+,−,−) and strictly positive determinant. The inverse is nonpositive on each φ_i^⊥ by indefinite Cauchy–Schwarz. Summing its expectations over the contact POVM gives nonpositive trace. Its trace is actually positive since e₂(ρ−tI)=(3t−1)(2t−1)/2>0. The scalar-on-support exceptional case cannot have t>1/2 except a pure hull singleton, impossible under contact.

Draw three independent labels from a convex decomposition of ρ. Their equally weighted average projector τ satisfies E tr τ²=(1+2trρ²)/3≤2/3. At least one triple therefore passes the spectral bound above at √(2/3). This fits the contact criterion for every v≤√(2/3).

For mixed costs let Q_i now be a maximum-eigenvalue ray of A_i, which remains orthogonal to the contact ray. If each smaller nonzero eigenvalue is at most ε s_i, then A_i≤s_i Q_i+ε s_i I. Applying the pure-pole result with these same label traces yields a physical basis of visibility at least √(2/3)−3ε, valid for arbitrary traces and eigendirections. Thus ε≤0.00778 suffices for the Hesse target. This gives an explicit excluded band around the highly anisotropic pole, in addition to the neighborhood of isotropy.

## Improved universal pole from distinct triples

In fact the pure-cost conclusion strengthens to **4/√21**, with arbitrary traces. If the minimum-purity hull state has t=1/3, the preceding independent-draw estimate gives √(8/9), enough. Otherwise its exposed contact face is proper, and its active decomposition uses at most eight rays by Carathéodory on the supporting hyperplane inside the eight-dimensional trace-one space. Put d_ij=1−tr(Q_iQ_j). Every active i has Σ_j p_j d_ij=1−t.

Try all binary assignments first. A pair with d_ij≥u², u=4/√21, passes at u regardless of traces. In the two-ray span choose orthogonal exclusion axes attaining equal errors (1−√d_ij)/2. Assign the orthogonal line to whichever of the two has larger trace, whose total contribution to cost is zero. This gives the asserted visibility. With no such pair, the row sums imply p_i≤1−(1−t)/u²≤11/32. Hence at least three distinct labels occur. Pad to length eight with zero weights and write b=Σp_i³, a=Σp_i². One has 10a−16b≥1, by expanding about 1/8 and using p_i≤3/8:

    10a−16b−1=Σ (p_i−1/8)²(6−16p_i) ≥ 0.

The probability of all-distinct draws is 1−3a+2b. The unconditional expectation of the three pair distances is 3(1−t). Configurations with exactly two equal contribute 6a(1−t), by the row sums. Thus conditional on distinct draws the mean sum of the pair distances is 3(1−t)(1−2a)/(1−3a+2b)≥(24/7)(1−t)≥12/7. For that triple 2(1−tr τ²)=4Σd_ij/9≥16/21. The three-state certificate proves the claim.

For the mixed pole improve the trace accounting as follows. If A_i/s_i has eigenvalues (1−ε_i,ε_i,0), with ε_i≤ε<1/2, then A_i≤s_i[(1−2ε_i)Q_i+ε_i I]. Apply the pure result to Q_i with weights (1−2ε_i)s_i, leaving their kernels and the contact unchanged. For the selected projective assignment this gives the lower visibility bound u−(1+2u)ε, hence the entire Hesse target whenever ε≤0.029. Both the directional eigenbasis and the cost traces can vary independently.
