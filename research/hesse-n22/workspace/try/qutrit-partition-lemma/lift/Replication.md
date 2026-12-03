# A trace-compatible extension by splitting outcomes

There is a way to retain determinant partitions at unequal weights by changing the number of triples. It introduces a new universal inequality. The trace obstruction in the nine-label problem explains why this modification is needed.

Let \(E_i=c_iP_i\) be a rank-one qutrit POVM. Append a row \(\sqrt{c_i}\psi_i^*\) to the analysis matrix \(V\) for each label. Then \(V^*V=I_3\). Cauchy–Binet gives the probability distribution on single triples
\[
 q_T=\det(G_T)\prod_{i\in T}c_i,\qquad \sum_T q_T=1,\qquad
 \sum_{T\ni i}q_T=c_i.
\]
For the last identity differentiate \(\det(\sum_i z_i c_iP_i)\) in \(z_i\) at \(z=\mathbf1\). This is the projection determinantal distribution with kernel \(VV^*\).

## Exact finite construction

Assume \(k c_i\) are all integers. Make \(k c_i\) distinguishable copies of label \(i\), each carrying its ray at weight \(1/k\). There are \(3k\) labels with \(\sum P_j=kI\). Partition them into \(k\) independent triples with probability proportional to the product of their Gram determinants. Choose one triple uniformly. After merging copies the output trace at original label \(i\) is exactly \(c_i\).

At least one positive partition exists. Any subset of copies spanning an \(r\)-plane contains at most \(kr\) elements, by tracing \(\sum P_j=kI\) against its span projector. The matroid partition theorem decomposes the copies into \(k\) independent sets. Their sizes must all equal three. For \(k\ge3\), the stable polynomial \(f(z)=\det(\sum_j z_jP_j/k)^k\) has capacity one, total degree \(3k\), and each variable has degree at most \(k\). Its square-free coefficient is \(k!Z_k/k^{3k}\); Gurvits' degree-sensitive bound supplies a strictly positive explicit lower bound. [Rado–Horn](https://arxiv.org/abs/1112.0161) · [Gurvits](https://arxiv.org/abs/0711.3496)

There is an equivalent description involving only the original labels. Draw \(k\) independent triples of law \(q_T\), and **condition each label to appear exactly \(kc_i\) times**. In every admissible ordered list, the product of the \(c_i\)-factors is the same. Every such list has precisely \(\prod_i(kc_i)!\) lifts to ordered partitions of distinguishable copies, because positive triples contain at most one copy of each label. Thus this conditional law is exactly the determinant partition law after forgetting copy identities. In particular the original equal-nine law is the case \(c_i=1/3,\ k=3\).

A \(3/4\) matrix-marginal theorem for this construction for every \(k\) would imply the unrestricted \(3/4\) claim. Gaussian-rational column isometries are dense, by completing to a unitary and approximating its skew-Hermitian Cayley parameter with Gaussian rationals, after a phase shift if needed. Their squared row norms are rational. Depolarization commutes with merging copies. The set of projectively simulable POVMs with any fixed finite label set is compact, so the statement would then pass to all rank-one POVMs and to general POVMs by spectral refinement. The existing nine-label conjecture controls only \(k=3\). The weight, positivity and compactness arguments above establish a reduction; they do not supply the required matrix-marginal inequality.

## What can be proved for the unconditioned single-triple law

The same \(q_T\) has an exact operator guarantee. Fix an orthonormal basis \(u_1,u_2,u_3\), and let \(K_r\) project onto the span of \(Vu_1,\ldots,Vu_r\). Nested projection determinantal distributions admit a monotone coupling by Lyons' stochastic domination theorem. Glue the two pairwise monotone couplings over their common rank-two marginal. This gives \(S_1\subset S_2\subset S_3\) with \(|S_r|=r\) and \(S_3\) of law \(q\). Report the newly added label at detector \(r\). The probability that this label is \(i\) is \((K_r-K_{r-1})_{ii}=c_i|\langle u_r,\psi_i\rangle|^2\). The conditional assignment of the three labels is bijective. This implements exactly the dephasing of \(E\) in the chosen basis, with the prescribed unconditioned triple distribution. [Lyons, *Determinantal Probability Measures*](https://arxiv.org/abs/math/0204325)

Averaging over the basis gives \((E_i+\operatorname{tr}(E_i)I)/4\) by the Haar second moment. Thus the unconditioned trace-correct law achieves visibility \(1/4\) for all weights, and full input score for every jointly diagonal witness in its eigenbasis. These constants concern the single-triple law. Conditioning all label counts changes its marginal distribution. To transfer a stronger guarantee to the partition law one needs an estimate on this conditioning at the matrix level.
