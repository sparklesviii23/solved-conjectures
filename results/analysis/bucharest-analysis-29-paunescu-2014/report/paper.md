# A nonempty Brown embedding space with no extreme points

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-29-paunescu-2014/report) · Result from the literature

## Abstract

For a free ultrafilter $\omega$, Brown’s space consists of embeddings of a separable factor into $R^\omega$ modulo unitary conjugacy. The cited construction gives a factor for which this space is nonempty and has no extreme points. The key step is to obtain a central projection of trace $1/2$ in the relative commutant for every embedding. Brown’s criterion then rules out extremality. A nonscalar element alone would give a weaker conclusion.

## Introduction

### The problem

A convex set of embeddings can contain points while having no extreme point at all. This paper traces a counterexample to the question about Brown’s embedding space and checks that the construction meets the separability and ultrafilter requirements.

### Method

Factoriality of the relative commutant is a property of its center. The finite matrix comparisons must control commutation with every element of the relative commutant. The trace then excludes both scalar projections.

## Quantifiers and answer

For any free ultrafilter \(\omega\) on \(\mathbb N\), does **every** separable \(\mathrm{II}_1\) factor \(N\) admitting a unital normal trace-preserving embedding into the ultrapower of the hyperfinite factor \(R\) have an extreme point in Brown's space \({\rm Hom}(N,R^\omega)\) modulo unitary conjugacy? **No.**

[Păunescu, §1.1, Thm. 1.2 and following sentence](https://arxiv.org/pdf/1402.5688#page=3) recall Brown's characterization by factoriality of the relative commutant. [Zhenyu Sun, *Diffuse centers of relative commutants for embeddings of Jeong's factor*, 2612.06626, Thm. 1.1 p. 2 and Cor. 6.3 p. 13, PDF mirror](https://aixiv.online/pdf/2612.06626) answers precisely this question. The text was checked in the linked mirror because the [canonical arXiv URL](https://arxiv.org/abs/2612.06626) was unavailable to the browser. The answer does not rely on allowing an empty space of embeddings.

Here is a derivation specialized to a projection of trace \(1/2\), with simplified estimates. It follows Jeong's group construction and Sun's block comparison and variation of scale. The main external input besides Brown's criterion and Kazhdan's theorem is [Alekseev–Liu–Thom, Theorem B, p. 2](https://arxiv.org/pdf/2609.37761#page=2).

## The example and embeddability

Let \(H=\mathbb Z^3\rtimes {\rm SL}_3(\mathbb Z)\), \(L=\mathbb Z[1/2]^3\rtimes {\rm SL}_3(\mathbb Z)\), \(K=L\rtimes\langle t\rangle\) with \(t(w,B)t^{-1}=(2w,B)\). Put \(F=\mathbb F(K/H)\), the free group on these left cosets, and \(G=F\rtimes K\) for the action permuting the basis by left translation. Let \(c\) denote the basis element at \(H\), \(h=(e_1,I)\in H\). Then \(G=\langle H,t,c\rangle\), \(tHt^{-1}\subset H\), \(c\) centralizes \(H\), but \(h\) moves \(tH\) since \(t^{-1}ht\notin H\). In particular \([tct^{-1},h]\ne0\) in the group algebra, with brackets now denoting the additive commutator.

A nonidentity element \((w,B)t^p\in K\) has infinite conjugacy class. Conjugation by integral translations adds \((I-2^pB)a\) to \(w\), yielding infinitely many results unless \(p=0,B=I\) by the determinant. In that case the nonzero \(w\) has infinite orbit under elementary matrices. Projecting to \(K\), and using that any nonidentity element of \(F\) has infinitely many conjugates by fresh generators, shows \(G\) is ICC. Hence \(N=L(G)\) is a separable \(\mathrm{II}_1\) factor.

For \(j\ge0\), \(H_j=2^{-j}\mathbb Z^3\rtimes {\rm SL}_3(\mathbb Z)\) has finite orbits on \(K/H\). Indeed a coset is specified by \(p\) and \(w\bmod 2^p\mathbb Z^3\), and common denominators stay bounded on each orbit. Each \(F\rtimes H_j\) is residually finite. The \(H_j\) part is detected by reducing integral affine matrices modulo integers after rescaling. For a nontrivial word in \(F\), keep the finite union of the orbits of its letters, kill other letters and use the finite permutation image of \(H_j\) on those orbits. A finite quotient of this finite-rank free group detecting the word can be made invariant under that finite permutation image by intersecting the translates of its kernel. This gives the required finite semidirect product.

Write \(G=(F\rtimes L)\rtimes\langle t\rangle\), with automorphism \(\theta={\rm Ad}(t)\). For finitely many elements \(g t^a\), their products and large \(J\), the finitely many base elements required in the next formulas all lie in a common \(F\rtimes H_j\). Pick a finite quotient \(\rho\) there detecting each nonidentity base element on this list, including its translates \(\theta^{-i}\) for \(0\le i<J\). Using the finite left regular representation \(\lambda\), put \(D(g)_{ii}=\lambda\rho(\theta^{-i}g)\), \(0\le i<J\), and take \(U(g t^a)=D(g)V^a\) with \(V\) the cyclic forward block shift. For \(J>|a|\), \(V^aD(f)V^{-a}\) agrees with \(D(\theta^a f)\) except on at most \(|a|\) blocks. The latter translates can be included in the finite list from the start. The normalized 2-norm multiplicative error is at most \(2\sqrt{|a|/J}\), and every listed nonidentity element has trace zero either by the shift or by the quotient. Exhaust the countable group by finite sets and take \(J\) sufficiently large at each step. This gives a unitary representation with regular trace in a matrix ultraproduct, so the tracial GNS construction gives a normal embedding of \(N\), hence also one into \(R^\omega\).

## A weighted comparison of matrix subalgebras

Use normalized trace \(\tau\) on \(M_d\) and its 2-norm. Suppose \(A=\bigoplus_i M_{r_i}\otimes1_{s_i}\) with block projections \(e_i\), and \(B=u^*Au\), \(f_i=u^*e_i u\). Write \(a_i=r_i/s_i\). For any \(m>0\), let \(x=\sum x_i e_i\), \(x_i=a_i/(a_i+m)\), \(z=x(1-x)\). Write \(\delta\) for the Haar mean of \(\operatorname{dist}_2(b,A)^2\) over \(b\in\mathcal U(B)\). Then
\[
 \|u^*xu-x\|_2^2\le2\delta,\qquad
 \sup_{v\in\mathcal U(A)}\operatorname{dist}_2(zv,B)^2\le 2\delta .
\]

Indeed put \(w_{ij}=\tau(f_i e_j)\), \(h_{ij}=d^{-1}{\rm Tr}(Q_iP_j)\), where \(Q_i,P_j\) are the Hilbert–Schmidt projections onto \(f_iB,e_jA\). These entries are nonnegative, the two marginals of \(w\) agree, and
\[
 h_{ij}\le\min(a_i,a_j)w_{ij}.
\]
For example \(Q_i\) is dominated by left multiplication by \(f_i\), and summing \(bb^*\) over the unnormalized Hilbert–Schmidt orthonormal basis \(E_{kl}\otimes1_{s_j}/\sqrt{s_j}\) of \(e_jA\) gives \(a_j e_j\). Reverse the roles for the other bound. A Haar unitary of \(B\) has covariance \(\sum_i Q_i/a_i\) in that Hilbert space, by the entry variance \(1/r_i\) and orthogonality of Haar entries. Projecting orthogonally and subtracting the mean squared projected norm gives
\[
 \delta=\sum F_{ij},\quad F_{ij}=w_{ij}-h_{ij}/a_i,\qquad
 \mathbb E_{v\in\mathcal U(A)}\operatorname{dist}_2(\sqrt z\,v,B)^2
   =\sum z_j G_{ij},\quad G_{ij}=w_{ij}-h_{ij}/a_j .
\]
Both arrays are nonnegative. Now \(w_{ij}(x_i-x_j)_+\le w_{ij}(1-a_j/a_i)_+\le F_{ij}\), so equality of marginals gives \(\sum w_{ij}|x_i-x_j|\le2\delta\). This proves the first inequality by bounding the squared differences. For \(a_i<a_j\) one has
\[
 z_j(G_{ij}-F_{ij})
 = (h_{ij}/a_i)(x_j-x_i)(1-x_j)/(1-x_i)
 \le w_{ij}(x_j-x_i),
\]
and otherwise the left side is nonpositive. Thus \(\sum z_j G_{ij}\le 2\delta\). For fixed \(v\in\mathcal U(A)\) factor \(zv=(\sqrt z\,w)(\sqrt z\,w^*v)\) with \(w\) Haar in \(A\). Both factors have operator norm at most \(1/2\). Replace each by its conditional expectation onto \(B\), bounding the product error in 2-norm by half the sum of the two errors. Square and integrate to finish.

## From the matrix calculation to every embedding

Fix an arbitrary embedding of \(N\) into \(R^\omega\), identifying its image with \(N\). By separability and hyperfiniteness it lies in \(Q=\prod_\omega M_{d_n}\) for some matrix tensor factors \(R=M_{d_n}\bar\otimes R_n\) at each coordinate. Indeed approximate the first \(n\) lifted generators to \(1/n\) in 2-norm using a sufficiently long initial tensor product in the usual model of \(R\). Set \(P=L(H)\), \(A=P'\cap Q\). By [Bekka–de la Harpe–Valette, Example 1.7.4(i), p. 68](https://metaphor.ethz.ch/x/2017/hs/401-3370-67L/sc/Bekka.pdf#page=74), \(H\) has property (T). In the conjugation representation on \(L^2(Q)\) the invariant subspace is \(L^2(A)\) by truncating invariant vectors. A finite generating Kazhdan tuple \(s_i\) therefore satisfies \(\kappa\|b-E_A b\|_2\le\max_i\|[s_i,b]\|_2\). Theorem B of Alekseev–Liu–Thom gives \(A=[A_n]_\omega\) for unital matrix subalgebras \(A_n\). The theorem only requires this gap **in the ultraproduct**.

Use the block formulas at each \(n\), choosing \(m_n\) so \(\tau_n(x_n)=1/2\) by continuity between 1 and 0. Put \(x=[x_n]\in Z(A)\). Each \(u=t,c\) satisfies \(u^*Au\subset A\). Lift \(u\) by unitaries \(u_n\). The maximal distance to \(A_n\) on the unitary group of \(u_n^*A_nu_n\) tends to zero along \(\omega\), since a sequence of maximizers represents an element of \(A\). The estimates just proved give \([x,u]=0\) and \(x(1-x)A\subset u^*Au\), using unitary lifts within \(A_n\) and the linear span of unitaries. Consequently \(x\) commutes with \(N\). For \(q=1_{(0,1)}(x)\), \(qA\subset t^*At\) by multiplying \(x(1-x)A\) by \((x(1-x)+1/k)^{-1}\in t^*At\) and taking strong limits. In particular \(q t c t^*\in A\). Hence \(q[tct^*,h]=0\). Since \(q\) commutes with the factor \(N\), \(E_N(q)=\tau(q)1\), forcing \(\tau(q)=0\) by the nonzero commutator. Thus \(x\) is a projection.

Finally \(x\) also centralizes \(P'\cap R^\omega\). Here is a direct check of this crucial amplification step. Choose lifts \(s_{i,n}\in M_{d_n}\) and put \(e_n(b)^2=\sum_i\|[s_{i,n},b]\|_2^2\). For each \(\epsilon>0\) there is \(C\) such that, on an \(\omega\)-large set,
\[
 \|[x_n,b]\|_2\le C e_n(b)+\epsilon\|b\|_\infty,\qquad b\in M_{d_n}.
\]
Otherwise take the largest failing integer \(C\le n\) and a norm-one witness at each such \(n\), zero elsewhere. Then \(C\to_\omega\infty\), \(e_n(b)\to_\omega0\), contradicting \(x\in Z(A)\). For a contraction \(Y\in M_{d_n}\bar\otimes R_n\) write \(Y=\sum a_j\otimes b_j\) using an \(L^2\)-orthonormal basis of the span of its finitely many matrix entries. For independent uniform phases \(\zeta_j\), \(b=\sum\zeta_j a_j\) satisfies
\[
 \mathbb E\|[x_n,b]\|_2^2=\|[x_n\otimes1,Y]\|_2^2,\quad
 \mathbb E e_n(b)^2=e_n(Y)^2,\quad
 \mathbb E\tau_n|b|^4\le2.
\]
The last bound follows by pairing equal indices in the phase expansion, using \(\sum a_j^*a_j,\sum a_j a_j^*\le1\) from the partial trace of \(Y^*Y,YY^*\). Project \(b\) in 2-norm onto the closed operator norm ball of radius \(T\). The projection is nonexpansive and equivariant under unitary conjugation, so it decreases \(e_n\). Its mean squared error is \(\le2/T^2\) by singular-value truncation. Applying the displayed inequality to this projection and using the triangle inequality in mean square bounds \(\|[x_n\otimes1,Y]\|_2\) by
\[
 C e_n(Y)+\epsilon T+2\sqrt2/T .
\]
For a sequence representing a contraction commuting with \(P\), first take the ultralimit, then let \(\epsilon\downarrow0\) and \(T\uparrow\infty\). This proves the assertion. Thus \(x\in Z(N'\cap R^\omega)\) has trace \(1/2\), ruling out factoriality for every embedding. Brown's criterion finishes the proof.

## Verification and scope

Consult the cited source and compare Sun's Thm. 1.1, Sections 2–5 and Cor. 6.3 with the cited Theorem B. Merely producing nonscalar commutants would fail because a factor can have many nonscalar elements. The projection above is central. No further test is required for the existential counterexample. An independent extension would examine extreme points in Păunescu's *sofic* space, which is a different question.

## References and supporting material

Liviu Păunescu, *Convex structures revisited* (2014), [arXiv:1402.5688](https://arxiv.org/abs/1402.5688).

[Problem statement](../problem.md) · [Earlier material](../README.md)
