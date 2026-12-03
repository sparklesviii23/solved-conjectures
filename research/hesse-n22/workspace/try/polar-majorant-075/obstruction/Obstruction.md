# Two obstructions for local equal-weight polar majorants

Every pointwise majorant that uses only \((x,y,z,\delta,s_i,a_{ij},a_{ik})\) scores strictly above \(0.13488\) at isotropic Hesse and \(0.13390\) at mixed Hesse. Both exceed \(1/12\). These bounds apply to arbitrary functions of those inputs. [Exact local witnesses](verify_obstruction.py)

## Local witnesses with identical observed costs

Set \(x=y=1/4,\ s_i=1\) and gauge the two incident overlaps to \(1/2\). On the pivot complement the projected neighbor vectors have Gram matrix with diagonals \(3/4\), off-diagonal \(r\), and determinant \(\delta\). Thus \(R=|r|^2=9/16-\delta\); the remaining overlap \(z\) fixes the real part of \(r\) by \(z=|r+1/4|^2\). Their cost compression has diagonal \(a,b\) and off-diagonal \(h\). A trace-one complementary cost of determinant \(d\) must satisfy
\[
 H=\operatorname{Re}(\bar r h)=\big[3(a+b)/4-\delta\big]/2,\qquad
 |h|^2=ab-\delta d .
\]
Conversely, for independent projected neighbors these conditions and positivity of the compression give a physical cost by congruence with their dual basis. The verifier checks nonnegativity of \(R(ab-\delta d)-H^2\) and chooses the sign of the imaginary part attaining the sharp polar bound. For \(d=0\) this constructs a positive rank-one cost. Any local triple with weights \(1/3\) extends to a Parseval frame by spectrally resolving \(I-(P_i+P_j+P_k)/3\succeq0\).

In a positive-volume Hesse triple all three squared overlaps equal \(1/4\) and \(\delta=3/8\). At an isotropic pivot the normalized directed costs are \(a=b=3/8\). At the mixed pivot let \(L=237/800\) and \(H_*=321/800\). There are twelve positive-volume triples of type \(L,H_*\), and twelve of type \(H_*,H_*\), with equal probability among the 24. Each pair of local cost values is attainable also at \(d=0\). Consequently the proposed function must bound the largest rank-one leakage on these same scalar inputs. On a zero-volume triple it must be nonnegative. Summing the interval-certified rank-one lower bounds gives the stated scores. The quantifier ranges over physical triples individually, so it does not require a single rank-one cost to realize all the maxima at once. Using the genuine Hesse determinant of the cost instead, the sharp scalar envelope lies between \(0.06895\) and \(0.06896\) at isotropy and between \(0.07460\) and \(0.07461\) on the mixed fixture.

## Fixed-spectrum obstruction for first moments

Even if the local formula uses \(d\), consider dependence on the nonincident squared overlap \(z\) and determinant through \(\delta(D_j+D_k)+z(Z_j+Z_k)\), where the coefficients can be arbitrary functions of the pivot and its individual neighbor. Additional arbitrary functions of the incident neighbor data are allowed. This includes the displayed determinant-linear proposal. At each pivot retain the mixed Hesse costs, weights, and incident overlaps, and impose this table independently on its neighbor pairs.

| Costs | Pair count | \(\delta\) | \(z\) |
|---|---:|---:|---:|
| \(L,L\) | 1 | 0 | 1 |
| \(L,H_*\) | 12 | \(3/8\) | \(1/8\) |
| \(H_*,H_*\) | 15 | \(3/10\) | \(3/10\) |

The \(LL\) case can use identical projected rays. The verifier checks the other two cases by the preceding local PSD construction with the genuine fixed determinant. At each of the eight neighbors the unweighted determinant row sums are \(9/4\) and the unweighted overlap row sums are \(7/4\), exactly as on Hesse. Therefore every sum in the stated first-moment class is invariant under this substitution. The resulting sharp leakage has normalized score strictly above \(0.08431>1/12\). Joint realization of the table by a frame is unnecessary for a pointwise upper bound. The second overlap moment *does* change, which is why the full-frame construction can pass. [Pair-data solution](../spectral/Polynomial.md)

## An all-minimum control for the spectral polynomial

On the same Hesse frame take \(A_i=s_i[e(I-P_i)+(1-2e)R_i]\), where \(R_i\) is the missing-coordinate projector and \(e=2/5\). For each \(m\in[0,1]\), choose \(s_0=m\) and \(s_i=(9-m)/8\) for the other eight labels. Each normalized row cost is \(20/21\) times its mixed \(e=79/200\) value plus \(1/21\) times its isotropic value by linearity of the genuine polar loss in the cost matrix. The row and aggregate polar scores are therefore below \(39029/525000<1/12\) after normalization by the positive cost traces. A zero trace contributes zero.

The two same-group neighbors at each positive-trace pivot have normalized directed cost \(3/10\). Each contributes its node penalty to seven unordered pairs of neighbors, all with weight \(1/9\). The nonnegative node term of the spectral polynomial alone gives the lower score
\[
\frac{14}{9}\,10^{30}
\left[(3/10-237/800)(3/10-3/8)(3/10-321/800)\right]^2
=1261422729492187500000.
\]
The positive determinant-linear term makes the full score strictly larger.

At \(m=1\) the threshold for the total cost of any labeled basis is \(1/4\). For a pair-normal basis, the squared overlap of its pair normal with every contact ray is at most \(1/2\) by the Hesse determinants. The pair plane thus contains projections of contact rays having squared norm either \(1\) or \(1/2\). Two complementary axes can have squared overlaps totaling at most \(1+\sqrt3/2\) with their assigned rays. If either assignment projects with squared norm \(1/2\), the sum is at most \(3/2\). If the assignments repeat a label, the sum is at most one. For distinct labels lying entirely in the plane, the sum has maximum \(1+\sqrt{1-1/4}\), by the eigenvalues of the difference of their two projectors. Because \(A_i\succeq (2/5)(I-P_i)\), the cost of every pair-normal basis with arbitrary labels is at least \((3-\sqrt3)/5>1/4\).

A basis with a planted contact axis can choose its matching label on that axis for zero cost. On the complement, for fixed ordered labels \(j,k\) let \(B_j,B_k\) be the compressions of their costs and \(D=B_j-B_k\). The minimum over axes is
\[
\frac{\operatorname{tr}B_j+\operatorname{tr}B_k-\sqrt{2\operatorname{tr}(D^2)-(\operatorname{tr}D)^2}}{2}.
\]
The exact check enumerates all nine planted axes and \(9^2\) ordered label choices in Eisenstein arithmetic and bounds each minimum strictly above \(109/400\). The separate rotated-Hesse gate passes because each contact has squared projective distance zero from its reference ray.

## Replay

```sh
python3 -IS verify_obstruction.py
python3 -IS control.py
```
