# Replacing Hesse lines with independent new qutrit lines

For the qutrit Hesse SIC let P_i denote the nine normalized projectors, with effects P_i/3. For any new pure projector R put x_i=Tr(P_iR), m=max x_i and D=4m−1. The SIC Gram has diagonal one and all off-diagonal entries 1/4. Consequently the P_i are a real basis for Herm(3), and R=Σ d_i P_i with d_i=(4x_i−1)/3. In particular m≥1/3 and D>0. Define E(R) to have the new effect R/D and original effects 4(m−x_i)P_i/(3D). The effects are positive and sum to I. At least one original effect vanishes.

On the support consisting of the nine original lines and R, the entire normalized-weight polytope is the segment joining Hesse to E(R). Indeed the weight on each old line is 1/3−a d_i, where a is the new weight and the nonnegative range is exactly 0≤a≤1/D. Thus a counterexample with precisely one added line would also be a counterexample at an explicitly parametrized endpoint. Conversely simulating an endpoint at the Hesse threshold covers its whole segment there. Outcome labels remain separate, including copies with zero effect.

For any finite list of new lines R_j and weights a_j define D_j=4 max_i Tr(P_iR_j)−1 and λ_j=a_jD_j. If Σλ_j≤1, every normalized frame with these lines and any original Hesse lines is exactly (1−Σλ_j)H+Σλ_j E(R_j), inserting distinct labels as needed. This follows by checking the new effects and using independence of the original nine projectors for the remaining coefficients. In particular if the new lines have a common maximizing original label h, then 1−Σλ_j is three times the surviving weight on h, hence is automatically nonnegative. This proves a simulation theorem for arbitrarily many independent new lines whenever the relevant individual endpoints pass. Different cells can violate the sufficient sum criterion.

## Certified noncovariant test regions

The coordinates below are unnormalized; put s=√(−3). The radius uses Hilbert–Schmidt distance between **normalized projectors**. Within each reported open patch E(R) is simulable at 79313/100000, strictly above the Hesse value. Consequently frames with arbitrarily many added lines in a single patch are simulable at the Hesse threshold, using the known Hesse simulation for the remaining original mass.

| Additional line | Lower visibility at the center | Patch radius |
|---|---:|---:|
| (1,2+s,3) | .80259 | 1/8000 |
| (1+s,3,−2) | .81357 | point certified |
| (0,1,1) | .81027 | point certified |
| (1,4,−4) | .79627 | 1/16000 |
| (0,3,−3+s) | .80057 | 1/8000 |

The certificate gives randomized binary measurements and ternary qutrit measurements with positive effects of equal trace in each ternary pattern. Such a normalized ternary measurement lies in the convex hull of projective bases: if all ranks are at least two, the supported traceless spaces have combined real dimension at least nine, exceeding the eight constraints. There is a two-sided perturbation. At an extreme point one slot is a rank-one projector and the other two form a commuting complementary trace-one pair on its orthogonal plane. The binary blocks are implemented in their own eigenbases.

The numerical SDP only proposes the pattern matrices. The verifier reads their rational Eisenstein coordinates, makes every ternary slot trace exact, recovers the final slot by subtraction, and pads the diagonals by a common nonnegative scalar until exact Hermitian elimination proves positivity. The normalized aggregate M is thus projectively simulable. Let D_v(A)=vA+(1−v)Tr(A)I/3. At each trial rate v the checker chooses λ<1 and checks positive definiteness of D_3(D_v(E_i)−λM_i) for every effect. This residual sums to (1−λ)I. Applying the elementary universal simulator at 1/3 completes the proof: sample a rank-one input effect c_iP_i with probability c_i/3, measure its projector, report i on success, and on failure independently sample j with probability c_j/3.

For a radius r and a unique maximizing index h with gap greater than 2r, h remains maximal throughout the patch and D stays above D₀−4r. The operator-norm error on an original effect of central weight c_i is ≤(8/3+4c_i)r/(D₀−4r), by the displayed coefficient formula. The new effect changes by ≤(1+4/D₀)r/(D₀−4r). For Hermitian perturbations the inverse-noise residual has norm amplification at most 6v−1, since D_3 D_v=D_(3v). Subtracting this allowance from each tested matrix proves every patch. At the two ties in the table only the centers are claimed.

Run python3 -IS with the absolute path to verify_exchange.pyz. All five points and all three radii are checked with standard-library rational arithmetic. Arbitrary replacement endpoints, general supports with several missing Hesse lines, and the ququart analogue remain open.

## A continuous replacement path with independent new labels

Take arbitrary finitely many new directions (s_j,1,−1), with all 1/4≤s_j≤1. Every tight qutrit POVM supported on these directions and any subset of the nine Hesse lines passes at the exact Hesse threshold. The new signals do not have to be proportional. In fact each individual replacement endpoint passes at 79313/100000. The original line (0,1,−1) remains a maximizer of the overlap throughout, including ties. Its unnormalized squared overlap with (s,1,−1) is two, and all the other overlaps are bounded by max(2,(s+1)²/2). The common-cell result therefore completes the multi-label statement.

Here is the continuum gate. Let Q(s)=y(s)y(s)* with y(s)=(s,1,−1), and normalize at the end. The unnormalized new effect is Q(s) and each unnormalized old effect is (4/3)Tr((P₀−P_i)Q(s))P_i. Write F_i(s) for this tuple; its sum is (6−s²)I. On a cell [l,h] its mixture of endpoint tuples with barycenter s is F_i(s)+zL_i, where z=(s−l)(h−s). The constant quadratic coefficient is L_new=P_(1,0,0) and L_i=−(4/3)(P_i)₀₀P_i for old labels. The exact verifier certifies normalized simulations at all 13 nodes s=4/16 through 16/16. On each interval choose w to be the smaller certified endpoint visibility. Endpoint mixtures can therefore simulate the unnormalized D_w(F_i(s)+zL_i) with a scalar total mass.

To attain v=79313/100000, keep fraction λ=v/w of that unnormalized simulation. The inverse-noise residual is (1−λ)Tr(F_i(s))I/3−λzD_(3w)(L_i). Each L_i has just one nonzero eigenvalue e. Three times the top eigenvalue of D_(3w)(L_i) is (1+6w)e for e≥0, and (1−3w)e otherwise. Checking the resulting scalar quadratics by exact Bernstein coefficients on two half-cells proves positivity for every s. Their sum is scalar; the dimension-three universal 1/3 simulator supplies the residual. Then divide by 6−s². The final verifier replays all 12 continuum intervals in addition to the isolated patches.
