# First asymmetric mark: local obstructions and varying clusters

Partial results for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The hypotheses concern caterpillars with **at most one pendant leaf at each site of the nonleaf spine**, called the binary class here. The results are unbounded in order and do not resolve the full conjecture.

Index the nonleaf spine \(0,\ldots,M\), M positive. Endpoints carry one pendant leaf. Mark an interior coordinate if it carries one; let \(A\subseteq\{1,\ldots,M-1\}\) be the marked set. M and the total number of pendant leaves are known from the four-color polynomial by dec14-caterpillar-five.md §1. Write \(\bar A=M-A\). If \(A\ne\bar A\), let h be the least member of the symmetric difference, orienting by reversal so that \(h\in A\). Thus h is the first **asymmetric** mark, not necessarily the first mark. Put
\[
                   D(A)=\{\min(i,M-i):i\in A\}
\]
for the set of folded mark positions. Ignore repetitions in this set. The following assertions distinguish prescribed families, not arbitrary rivals outside the binary class.

## 1. A necessary local pattern

Suppose two nonisomorphic binary caterpillars have equal full invariants. Then neither A is symmetric, h agrees, and after orientation as above there is an integer
\[
                        h<k<M/2-h
\]
with the following properties, interchanging the two candidates if necessary.

* The first candidate has \(k\in A,\ M-k\notin A\); the second has \(k\notin A',\ M-k\in A'\). There are no earlier disagreements at either end.
* At \(e=k+h\), both candidates considered together, **exactly one** of the two positions \(e,M-e\) changes occupancy. It is occupied in A but not in \(A'\).
* If no two pendant-bearing sites are adjacent along one of the spines (this includes the endpoint sites), neither spine has such an adjacency. Then \(e+1\le M/2\) and the second candidate has at least one mark at \(e+1\) or \(M-e-1\) that the first lacks.

**Consequences.** A symmetric binary caterpillar is distinguished from all binary rivals. In the asymmetric case the invariant is injective on the class where no such k with \(k\in A,\ M-k\notin A,\ k+h\in D(A)\) exists. There is no spacing assumption here. More strongly, if **one** binary candidate has no adjacent pendant-bearing sites and has no two members of \(D(A)\) strictly after h at distance h or \(h+1\), it is distinguished from every binary rival. One can instead exclude just the two oriented configurations in the list (an earlier singleton at k on the h side with a folded mark at \(k+h\), or an earlier singleton on the opposite side with a folded mark at \(k+h+1\)). These are simple sufficient conditions.

### Proof

Write \(a(X)=\sum_{i\in A}X^i,\ b(X)=\sum_{i\in\bar A}X^i\), \(R=1+\cdots+X^M\), \(P=R+a,\ Q=R+b\). By the variance argument in dec14-caterpillar-clusters.md §1, \(C=PQ-P'Q'\) vanishes at \(X=-p\) modulo \(p^M\) for \(p=2,3\). In particular its first nonzero coefficient, if below degree M, is divisible by six. Multiplication by any integer polynomial preserves the congruences.

Suppose there is a nonisomorphic pair. Consider the two first differing positions of \(P-P'\) and \(Q-P'\), and put them in order \(h\le k\) by reversing the first candidate if needed. Set \(S=P+Q-P'-Q'\). Use
\[
                    C=(P-P')(Q-P')+P'S .                               \tag{1}
\]
Since the two differences have initial coefficients \(\pm1\), their product has exact 3-adic valuation \(h+k\) at \(X=-3\). If S is nonzero its valuation there equals its first exponent, since its coefficients have magnitude at most two. If S were zero both differences would be antisymmetric under reflection, so \(h,k<M/2\), impossible in (1). Thus S first differs at \(e=h+k\), which is at most \(M/2\) by reflection. We cannot have \(h=k\), for then both original entries at h would be opposite the same rival entry, contrary to agreement of sums there. Hence h is the common first asymmetry, and k is the first disagreement after orienting that asymmetry. Both positions are singletons in the two orientations at their respective stages. Orient both words with h on the left and name the candidate with k on the left the first. These operations preserve h and k and give the first assertion.

At e, the coefficient of the product in (1) is \(-1\), since \(P-P'\) and \(Q-P'\) start with \(+1,-1\), respectively. Thus the coefficient of S is \(+1\) there by divisibility by six. This proves the second assertion, including \(e<M/2\), since at a midpoint the change of a summed occupancy is even.

No adjacent pendant-bearing sites on one side implies the same for the other by the paired indicators of unit gaps, dec14-caterpillar-binary.md §2. In this case \(h\ge2\), the linear coefficient of \(P'\) is 1, and the coefficient one step after the leading terms of \(P-P'\) and \(P'-Q\) is in \(\{0,-1\}\) in each. Indeed A has k, and \(A'\) has h. Thus the coefficient at \(e+1\) of \((P-P')(P'-Q)\) is between \(-2\) and 0. If the coefficient of S at \(e+1\) were nonnegative, the coefficient of \(P'S\) there would be between 1 and 3, violating divisibility of the difference by six. This proves the third assertion; \(e+1>M/2\) would require \(M=2e+1\), contrary to the opposite signs at e and \(e+1\). The stated consequences follow.

## 2. Locally varying cluster theorem

Here is a different consequence in a broad class allowing adjacent contacts, varying shapes, arbitrary multiplicities of copies and arbitrary spacing lengths beyond a **local** lower threshold. No fixed repeating motif is required.

Let \(h\ge1,\ 0\le w<h\), \(R=2h+w+1\). Suppose the only interior mark within R of either endpoint is a single mark at distance h from one of them. Partition the remaining interior marks into clusters of diameter at most w, all intercluster distances strictly greater than R. Then the invariant distinguishes the members of this class. It suffices that both candidates admit these descriptions with their own h,w. Each cluster can have any nonempty subset of its window of \(w+1\) coordinates. The positions of these clusters need not form any common lattice or bounded alphabet. The proof needs just M and the two congruences from the variance.

It suffices that no two bulk marks have distance in \([w+1,R]\). This last prohibition is implied by the cluster description.

The first-asymmetry parameter h is common to any nonisomorphic pair with equal data by §1. Orient as in §1. In the following take w and R **from the first candidate**, even if the other has different parameters. Let
\[
        G=X^{-k}(a-a'),\qquad F=X^{-k}(b'-b).
\]
Both have constant one. By \(C=Q'(a-a')-P(b'-b)\), we have
\[
       G_j=F_j+F_{j-h}-F_{j-h-1}                                     \tag{2}
\]
through \(j=R\), since the first candidate has the specified endpoint caps through R, and every occupancy before k agrees with the other. Subscripts denote coefficients and negative indices give zero. Indeed after multiplying by \(1-X\) the two factors \(Q',P\) are \(1,1+X^h-X^{h+1}\) through this range. Each coefficient of the resulting difference has magnitude at most four, so the congruences force zero inductively. We need only \(k+R<M\), which holds if there is such a discrepancy since \(k>R\) (the first candidate has a mark at k) and \(k<M/2\). Also \(k+R<M-h\) as \(k+h<M/2\) and \(R<k\), so every inspected mark remains a bulk mark.

If G has no positive coefficient for \(w<j\le R\), (2) at \(j=h\) requires \(F_h=-1\). Let l be the last index in \([h,h+w]\) with \(F_l=-1\). Then \(F_{l+1}\ge0,\ F_{l+h+1}\ge0\) because the negative F positions, starting with h in this window, are within w steps of that one or more than R away. But then
\[
             G_{l+h+1}=F_{l+h+1}+F_{l+1}-F_l>0,
\]
impossible. The G condition holds since positive G positions are marks of the first candidate on the h side, starting at k; the negative F positions are marks of the **same** candidate at the opposite end.


## 3. Independent checks

The companion contacts.py enumerates every binary spine up to M=17 (starting at M=4), then every binary spine without adjacent marks including endpoint marks up to M=28, up to reversal. Among 322,894 representatives there are 121 distinct pairs tied on the two modular energies, 36 with no adjacent marks on either side. All obey the asserted h,k,e obstructions, the nonadjacent e+1 test where applicable, and the first candidate never satisfies the varying-cluster hypothesis. These tests use only the two energies, not the full invariant: tied energies **are not collisions** for purposes of this conjecture.
