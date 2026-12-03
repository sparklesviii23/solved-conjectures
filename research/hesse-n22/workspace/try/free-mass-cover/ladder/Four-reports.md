# Arbitrary qutrit POVMs with at most four reported outcomes pass at 0.7583

Let \(v=7583/10000\). For any four-label qutrit witness take an extremal maximizer of its noisy POVM support. As proved in the [five-contact theorem](Five-contact-whitening.md), there is at most one positive rank-two effect. A rank-one extremal is covered at 0.82 by the earlier four-ray simulator. A deterministic extremal is itself projective. With three or fewer nonzero effects use the arbitrary-rank three-report theorem at \(351/400\). Thus the remaining maximizer has rank pattern \((2,1,1,1)\). Split the double effect in its eigenbasis, retaining the common output label \(f\). Its two normalized rays are orthogonal. Their weights are \(c_0\le c_1\), and the three other weights are \(c_2,c_3,c_4\). Put \(u_i=1-c_i\). The five weights satisfy \(\sum_i u_i=2\). [Three-report theorem](../../joint-certificates/qutrit-structure/Ternary.md)

For a positive visibility \(b>v\) put \(r(b)=\sqrt{(b-v)/(3b)}\), \(C(b)=4r(b)/(1+r(b))^2\). Omitting a single ray of weight \(c\le C(b)\) and whitening the others gives a passing assignment whenever those whitened reports simulate at \(b\), by the condition-number argument of the five-contact theorem. If the omitted ray carries label \(f\), there are four remaining rank-one reports, with \(b=41/50\). If a singleton is omitted there are only three remaining reports, including the rank-two effect, with \(b=351/400\). Both cases share the same Helstrom cost on the two split rays. Decomposing the *score* of a merged effect into two terms requires only the coarse reported simulator.

There is one more omission. Remove both orthogonal rays of \(f\) and whiten the remaining three rays. These give an orthonormal basis. The sum before whitening has condition number at most \(1/(1-c_1)\), so this pure basis works if \(c_1\le C(1)\). It follows that outside these three tests each \(c_i\) is bounded below by the corresponding entry of \((C(41/50),C(1),C(351/400),C(351/400),C(351/400))\). The verifier rounds downward to get rational outer bounds.

## A common mixture throughout the remaining weight region

In branch \(j\) remove ray \(j\) and whiten the others. For the two \(f\) indices use branch visibility \(b_j=41/50\), and for the three singleton indices use \(b_j=351/400\). Put \(\eta_j=(b_j-v)/(3b_j)\) and \(h_j=1/\sqrt{u_j}-1\). Use masses proportional to \(c_j/(b_j h_j^2)\). These masses are positive throughout the remaining compact region. Each branch uses an actual simulator on at most four reported labels.

For \(i\ne j\), write \(a_j=c_j\operatorname{tr}(P_iP_j)\), with \(i\) understood as fixed. The same computation as for five contacts gives the sufficient row test
\[
 \frac{u_i}{1+u_i}\ \le\ \sum_{j\ne i} \eta_j g(u_j)(u_j+a_j),
 \qquad g(s)=\frac{1+\sqrt{s}}{1-\sqrt{s}} .
\]
Indeed the left side upper-bounds the complementary operator cost at ray \(i\). The right side is the weighted sum of available noise, since branch \(j\) simulates at \(b_j\). If all five row tests hold, summing the two \(f\) scores gives the required coarse cost inequality. On the row for one \(f\) ray, the other has \(a_j=0\). Generally \(\sum_{j\ne i}a_j=u_i\) and \(0\le a_j\le\min(1-u_j,u_i u_j/(1-u_i))\) by the complementary Gram projection minor.

## Exact proof on the scalar simplex

The [standalone verifier](verify_four_labels.py) encloses the five \(u_i\) with integer endpoints at denominator \(10^7\). Subdivision only uses these weights. The box of actual real weights is continuous. For each row \(i\) and current intervals \([l_j,H_j]\) the verifier performs the following operations.

1. Tighten intervals using \(\sum u_i=2\). Lower-bound \(g(l_j)\) and \((s g(s))'|_{s=l_j}\) with integer square roots. The latter function is increasing because \(s g(s)\) is convex.
2. Lower-bound the constant part of the right side by \(\sum_{j\ne i}\eta_j l_j g(l_j)\) plus the smallest lower derivative times \(\max(0,2-H_i-\sum_{j\ne i}l_j)\).
3. Distribute total overlap mass \(l_i\) in increasing order of the lower coefficients \(\eta_jg(l_j)\), with capacities \(\min(1-l_j,H_iH_j/(1-H_i))\). Remove the orthogonally forbidden slot when applicable. Greedy filling is the exact fractional linear-program minimum. Any physical row has total at least \(l_i\) and obeys these enlarged capacities. A shortage certifies that the box contains no physical such row.
4. If the sum of the two lower bounds exceeds \(H_i/(1+H_i)\) for every row, the box is covered. Otherwise bisect a longest interval and verify both halves.

The three light tests and all residual boxes give the cost inequality for every extremal four-report maximizer. Support-function duality extends it to all four-report inputs, regardless of ranks. This establishes the claimed class at a visibility above three quarters. A five-report maximizer can have six split rays, and the same input proof does not yet cover those.

Run `python3 -ISB verify_four_labels.py` using standard Python.

## A test on the six-ray contact configuration for five outputs

For rank pattern \((2,1,1,1,1)\), let \(n\) be the normal to the rank-two support plane. The common complementary cost at that label has rank at most one and is proportional to \(nn^*\). If a singleton ray \(p_i\) satisfies \(|\langle n,p_i\rangle|^2\ge1/2\), there is a unit vector \(e\) with squared overlaps at least \(9/10\) with \(p_i\) and \(4/5\) with \(n\). Indeed the sum of the permitted angular radii has cosine \(\sqrt{(9/10)(4/5)}-\sqrt{(1/10)(1/5)}=1/\sqrt2\). Take the basis line \(e\) for the singleton and its plane complement for the rank-two label. At \(v=7/10\), their allowed leakages are \(1/10\) and \(2/10\), respectively, proving the cost test for the two labels and hence every complementary cost on the entire configuration. In any physical such contact \(\sum_{i\text{ singleton}}c_i|\langle n,p_i\rangle|^2=1\). A rank-two effect of trace at least 1 leaves singleton trace at most 2 and forces this binary test to pass.

Thus failure of this five-report sufficient test at 0.70 requires an extremal maximizer with exactly this rank pattern, rank-two trace less than 1, and every singleton overlap with \(n\) below one half. A singleton weight below \(C(7583/10000)\), with \(C\) evaluated at target 0.70, also rules it out by omission and the four-report theorem. If the largest eigenvalue of the rank-two effect is at most \(C(41/50)\) at target 0.70, omitting the rank-two effect and whitening the four remaining rank-one rays rules it out. These are conditions on the support maximizer of a witness.

The separate [oriented-collision theorem](../recovery/Recovery.md) now covers all physical frames with up to seven contacts at 0.70. It implies the stronger input consequence that every POVM with at most seven reported outcomes, arbitrary ranks, passes there. In fact if a nontrivial extremal maximizer has a rank-two effect and \(m\) positive labels, injectivity of the map summing Hermitian perturbations on the effect supports requires \(4+(m-1)\le9\). Thus \(m\le6\) and at most seven rank-one contact rays arise after splitting. With only rank-one effects the number is the number of active reports. The [global qutrit certificate](../fixedframe/paircover/Pair-cover.md) extends the 0.70 conclusion to every finite number of reported outcomes. The four-report theorem above supplies the higher visibility 0.7583.
