# The slope-zero character for arbitrary quivers

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/abstract-algebra/bucharest-wave2-imar-1-negut-2021/report) · Proposed proof

## Abstract

Let $Q$ be a finite quiver with loops and parallel arrows allowed. For independent shuffle parameters, the proposed character of the slope-zero subalgebra is the plethystic exponential of the Kac series evaluated at one. The proof compares equivariant algebraic ranks in a slope window with topological dimensions of quasi-BPS categories. A change of grading, localization on nilpotent strata and a parity argument supply the comparison.

## Introduction

### The problem

A quiver is a directed graph, and its Kac polynomials count certain indecomposable representations. The proposed proof connects those counts with the dimensions of the slope-zero part of a shuffle algebra. A comparison of two ways to compute the same ranks gives the predicted character formula.

### Method

The shuffle calculation is equivariant, whereas the dimension formula on the categorical side is topological. Comparing them requires control of the parameter forgotten at each step. The vanishing of the odd groups is used when the last circle is removed.

## Statement

Let \(Q=(I,E)\) be any finite quiver, including loops and parallel arrows. Use the independent parameters \(q,(t_e)_{e\in E}\) and the symmetric Laurent shuffle algebra with the wheel conditions of [Neguţ, (2.4)](https://arxiv.org/abs/2109.14517). For \(v\in\mathbb N^I\), let \(B_{0,v}\) be the subspace homogeneous of total Laurent degree zero such that scaling the first \(k_i\) variables in each color by \(s\) gives growth at infinity at most
\[
                        s^{\sum_{e:i\to j} k_i(v_j-k_j)}
                 \qquad(0\le k\le v).
\]
Write \(A_{Q,v}(t)\) for the Kac polynomial counting absolutely indecomposable representations of dimension \(v\). The argument gives [Conjecture 4.5](https://arxiv.org/pdf/2109.14517) in the form
\[
 \boxed{\quad
     \sum_v\dim_{\mathbb Q(q,(t_e))} B_{0,v}\ z^v
       =\prod_{0\ne e\in\mathbb N^I}(1-z^e)^{-A_{Q,e}(1)} .
       \quad}                                                     \tag{1}
\]
The right-hand product is formal and coefficientwise finite. Here \(e\) in the product denotes a dimension vector.

The crucial point is to pass from the **generic equivariant algebraic** K-group of a window to its **nonequivariant topological** K-group. Specializing the wheel equations at \(q=1\) need not preserve the kernel dimension. Instead the proof compares equivariant groups on a different cut, removes the arrow torus, and uses an odd-group vanishing argument to remove the last circle. All K-groups below are rationalized. Only the coefficient torus is forgotten. Gauge equivariance is retained throughout.

## 1. Inputs and notation

Work over \(\mathbb C\). Write \(G=\prod_i\mathrm{GL}_{v_i}\), and \(T=\mathbb C_q^\times\times\prod_e\mathbb C_{t_e}^\times\). For any coordinate subtorus \(D\) of \(T\), let \(R_D\) be its representation ring tensored with \(\mathbb Q\). Use \(F=\operatorname{Frac} R_T\). Denote by \(Y\) the derived zero fiber of the moment map of the doubled representation space modulo \(G\). For a subgroup \(D\), write
\[
  \mathcal D_D=D^b\mathrm{Coh}_D(Y),\qquad
  M_i(D)=K_i^{\rm top}(\mathcal D_D)_{\mathbb Q}
                    \quad(i\in\mathbb Z/2).
\]
Use \(K^{\rm top}\) of complex dg-categories, with all categories given their natural enhancements. Write \(G_0^D(Y)\) for the rationalized algebraic Grothendieck group. The notation \(D=1\) means trivial coefficient group.

The argument uses the following results.

* [Zhou–Zhu (ZZ), Proposition 4.3, Theorem 4.12, Lemma 4.13 and Corollary 4.16](https://arxiv.org/pdf/2612.13185) identify the slope window, provide a semiorthogonal decomposition and identify its localized algebraic Grothendieck group with the specified shuffle space. The relevant orientation shift is
\[
    \delta_i(v)=\frac12\sum_j (a_{ij}-a_{ji})v_j,\qquad
                             a_{ij}=\#\{i\to j\}.
\]
  Let \(\mathcal W_D\) be the slope-zero window on the preprojective side, i.e. the inverse Koszul image of the graded factorization window. For \(D=1\), this is exactly the category \(\mathbb T(v;\delta(v))\) of [Pădurariu–Toda (PT), §3.8](https://arxiv.org/pdf/2309.08432). Put \(W_i(D)=K_i^{\rm top}(\mathcal W_D)_{\mathbb Q}\). ZZ give
\[
           B_{0,v}\simeq K_0(\mathcal W_T)_{\mathbb Q}
                                  \otimes_{R_T} F .                \tag{2}
\]
  In particular this is finite-dimensional, also directly by the singleton and complementary slope bounds on each Laurent exponent. The weights on original arrows, reverse arrows and the extra endomorphisms are \(t_e^{-1},t_e/q,q\) as in ZZ. Their shuffle character is precisely the one in (1). The coefficient twist in their Hall product is a unit and does not change any vector-space dimension.

* [PT, Corollaries 10.3 and 10.9, Definition 8.1 and (10.2)](https://arxiv.org/pdf/2309.08432) give vanishing of the odd topological group of every nonequivariant preprojective quasi-BPS category and the dimension of its even group as total cohomology of a specified sum of preprojective BPS sheaves. These statements apply also to disjoint unions of quivers and arbitrary Weyl-invariant real window centers.

* [Blanc, Theorem 1.1](https://arxiv.org/pdf/1211.7360) gives functoriality, Morita invariance, exactness and compatibility with filtered colimits of \(K^{\rm top}\), with its natural map from algebraic K-theory. For the coherent derived categories of the quotient stacks use the identification with equivariant topological K-homology in [PT, (5.1)](https://arxiv.org/pdf/2309.08432), from [Halpern-Leistner–Pomerleano](https://arxiv.org/abs/1507.01924). In particular the argument uses localization for closed and open substacks, dévissage to the classical truncation and the complex vector bundle Thom isomorphism. These applications to derived zero fibers can also be made by coherent dévissage before topological realization. Truncation pushforward induces the equivalence on coherent K-theory after products with smooth affine test schemes, by the bounded coherent t-structure, hence after realization and Bott inversion. The same applies to the subcategory supported on a closed locus by the filtration of supported coherent sheaves by powers of the ideal. On smooth quotients the argument uses the ordinary equivariant topological K-groups, with respect to a maximal compact subgroup.

Hereafter assume \(v\ne0\). The empty dimension contributes 1 on each side.

## 2. Two consequences of the window decomposition

Use the straight line \(\mu(t)=t\mathbf 1\) in ZZ, Theorem 4.12. This gives
\[
                        M_i(D)=W_i(D)\oplus M'_i(D).                \tag{3}
\]
Indeed the labels are sequences of nonzero dimension blocks \(v_l\) with strictly increasing \(t_l\), and energy \(\frac12\sum_l |v_l|t_l^2\). The only possible zero-energy component is the one-block window at zero. Finite energy sublevels are finite semiorthogonal decompositions exhausting the category. Additivity followed by the filtered colimit proves (3), just as for algebraic \(K_0\) in ZZ, Lemma 4.13. In particular (3) is a direct **sum**, and the same assertions hold for the natural algebraic-to-topological map.

Two features will be important.

1. These decompositions are compatible with restriction to smaller coefficient tori. In ZZ's proof of Theorem 4.12 one can use any such \(D\) in the equivariant lift: equivariant Hom computations take invariants of a reductive torus, the gauge weights in the filtrations are unchanged, and the same allowed gauge bundles with arbitrary \(D\)-characters generate the windows. This includes \(D=1\), keeping the factorization grading torus. Restricting characters, the flag pullbacks and pushforwards, determinant twists and Koszul functors forget equivariance without changing the label. Thus every summand maps into the corresponding summand, with zero labels included if necessary. No assertion that the forgetful functor is essentially surjective on the category is used.

2. \(M_1(1)=0\) for the **whole** preprojective stack. In fact each summand in the nonequivariant decomposition is the external window with centers \(t_l\mathbf 1+\delta(v_l)\). It is one quasi-BPS category on the disjoint union of the copies of \(Q\), with the corresponding weight on each copy. The gauge polytope is a product and the potential is the sum with one common grading. Equivalently this is the external-window construction preceding ZZ, Lemma 4.13. Apply PT, Corollary 10.3 separately to each such category and use additivity. This avoids inferring odd-group vanishing from an uncompleted Chern character for an arbitrary stack.

## 3. Comparing the two K-theories with the \(q\)-circle retained

Suppose \(D\) contains \(\mathbb C_q^\times\). Put
\[
                         P=\prod_{j=1}^{|v|}(1-q^j).
\]
The argument proves the following properties:
\[
 \begin{split}
 G_0^D(Y)[1/P]&\xrightarrow{\ \sim\ }M_0(D)[1/P],\\
 M_0(D)[1/P]&\text{ is free over } R_D[1/P],\\
 P\,M_1(D)&=0.                                                     \tag{4}
 \end{split}
\]
In addition there is a free \(R_D\)-module \(N\) embedded in \(M_0(D)\) with \(P M_0(D)\subset N\). Freeness here may have infinite rank.

**Changing the cut.** On the tripled quiver the potential can be written either as the trace of \(\omega\) paired with the moment map or as the trace of reverse arrows paired with \(\omega_{t(e)}X_e-X_e\omega_{s(e)}\). Use the two Koszul equivalences and the regrading of [ZZ, §3.3](https://arxiv.org/pdf/2612.13185) to replace \(Y\) by the derived incidence stack with classical truncation
\[
          Z=\{(X,\omega):\omega_{t(e)}X_e=X_e\omega_{s(e)}
                                          \text{ for every } e\}/G.
\]
To make explicit why this works also on topological groups, the regrading is pullback of equivariant graded factorizations by
\((q,(t_e),u)\mapsto(qu^{-1},(t_e),u)\), where \(u\) is the auxiliary grading character. It fixes the potential character. The two equivalences are given by Koszul kernels and the intervening pullback is an equivalence on factorization complexes, hence these are equivalences of the enhanced categories. Tensoring by \(q^a\) is carried to tensoring by \(q^a\) followed by the even shift \([-2a]\). This shift acts as the identity on both kinds of K-groups by additivity. The induced group identifications are therefore \(R_D\)-linear, commute with realization, and work for any of the indicated \(D\). The argument requires no linearity of the equivalences themselves over \(\mathrm{Rep}(D)\). The argument uses coherent dévissage on the incidence side.

**Nilpotent part.** Let \(Z_0\) be the closed locus with all \(\omega_i\) nilpotent. Stratify by their Jordan types. Over an orbit the commuting-arrow equations are linear of constant rank, so the stratum is a vector bundle over the orbit quotient. Its base with \(D\)-equivariance is the classifying stack of the stabilizer in \(G\times D\). This group is an extension of \(D\) by the product of the Jordan centralizers. It splits by choosing diagonal weights along each Jordan string to compensate the \(q\)-scaling, with the same weights on equal strings. Its reductive quotient is
\[
                          D\times\prod_{i,j}\mathrm{GL}_{m_{ij}},
\]
where \(m_{ij}\) is the multiplicity of the length-\(j\) strings at \(i\). Indeed the multiplicity spaces furnish the usual Levi subgroup and commute with these weights. The unipotent radical acts trivially in irreducible algebraic representations and does not affect a maximal compact subgroup. Thus on each stratum the comparison in degree zero is the character-ring isomorphism, a free \(R_D\)-module, and the odd topological group is zero. For the topological statement one can equally use the compact-group equivariant homotopy type of the homogeneous space: quotient by the maximal compact of the stabilizer has contractible fiber over the orbit and retracts equivariantly to the compact homogeneous space. The vector bundle adds no K-degree shift modulo two.

Filter by the finitely many Jordan strata in closure order. Localization now gives comparison in degree zero, freeness over \(R_D\), and odd vanishing for \(Z_0\). More explicitly the topological degree-zero sequences are short exact because the odd groups vanish, and split as modules since the open-stratum groups are free. The algebraic degree-zero localization sequence is right exact. Its left map is injective by comparison with the topological sequence and the already established comparison on the closed part. This proves the assertions by induction.

**Complement.** The coefficients of the characteristic polynomial of the direct sum of all \(\omega_i\), other than the leading 1, have weights \(q^j,\ 1\le j\le|v|\), up to simultaneous character inversion. On \(Z\setminus Z_0\) they give a nowhere-zero equivariant section of the sum of those character lines. Its Koszul class is zero there, so \(P\) acts by zero on the algebraic and topological groups of the complement. This uses just the Euler class of the sum, with inverse characters changing it by a unit. Thus after inverting \(P\) both groups are those of \(Z_0\). Before localization, in the topological sequence the boundary map from the odd group of the complement to the free even group of \(Z_0\) vanishes by this annihilator. The even group of \(Z_0\) embeds as the stated \(N\), with quotient killed by \(P\). The total odd group embeds into the odd group of the complement. This proves (4) and the extra assertion.

## 4. Forgetting the coefficient parameters

For one coordinate character \(x\) of \(D\), put \(D'=\ker x\). On the **ambient** groups the exact sequence is
\[
  \cdots\longrightarrow M_i(D)\xrightarrow{1-x^{-1}} M_i(D)
             \xrightarrow{\rm forget} M_i(D')
             \longrightarrow M_{i-1}(D)
             \xrightarrow{1-x^{-1}} M_{i-1}(D)\longrightarrow\cdots . \tag{5}
\]
Indeed apply localization to \(Y\) times the character line, with closed zero section. The Thom identification gives the first map by the two-term Koszul complex, and the open complement modulo \(D\) gives precisely \(D'\)-equivariance. The map to that complement is restriction of equivariance since one can take the slice at 1 on the line. This proof works in coherent topological K-homology by §1. The arguments only need the compatibility of the middle two maps with (3), a fact established independently there.

**Arrow characters.** Over \(R_T[1/P]\), \(W_0(T)[1/P]\) is a direct summand of a free module, by (3)–(4). Its rank over \(F\) equals \(\dim_F B_{0,v}\) by (2), (4) and naturality of the algebraic-to-topological map on the decomposition. This rank is finite. A submodule of a free module over a Noetherian domain with finite generic rank is finitely generated: project onto finitely many basis coordinates giving an injection on the generic subspace, which is injective already on the torsion-free submodule. Hence this summand is finite projective, with constant rank over the domain.

Forget the arrow characters one at a time, retaining \(q\). In (5) after inverting \(P\), the group on the right of \(M_0(D')\) vanishes by (4). Thus restriction is exactly quotient by \(1-x^{-1}\) in degree zero. Since both maps respect (3), this holds on the window summand too. Base change of the finite projective module therefore gives
\[
        \operatorname{rank}_{\mathbb Q[q^{\pm1}]}
                    W_0(\mathbb C^\times_q)=\dim_F B_{0,v}.         \tag{6}
\]
This step needs no shuffle assertion at coincident or specialized arrow parameters.

**Final circle.** Now take \(D=\mathbb C_q^\times\). By (3) and §2, \(M_1(1)=0\), so (5) says multiplication by \(1-q^{-1}\) on \(M_1(D)\) is surjective, and on \(M_0(D)\) it is injective. Localize over \(\mathcal O=\mathbb Q[q^{\pm1}]_{(q-1)}\). The polynomial \(P\) is a unit times \((q-1)^{|v|}\) in this ring. Surjectivity and the annihilator (4) force \(M_1(D)_{\mathcal O}=0\), even without a finiteness hypothesis on the odd group. Therefore
\[
        W_0(1)\simeq W_0(D)_{\mathcal O}/(q-1)W_0(D)_{\mathcal O}.   \tag{7}
\]
Here again (5) gives the isomorphism on the entire degree-zero group and restriction respects all labels in (3).

The module on the right before taking the quotient is finite free over \(\mathcal O\). Indeed multiplication by \(P\) embeds it into the free \(N_{\mathcal O}\) of §3, by the injectivity just proved. Its finite generic rank (6) makes it finitely generated by the coordinate projection argument. It is torsion-free over a discrete valuation ring, so it is free. Consequently (6)–(7) give the desired comparison
\[
                 \dim_F B_{0,v}=\dim_{\mathbb Q} W_0(1).            \tag{8}
\]
The bounded annihilator and this finiteness check are both important. A torsion-free module of finite generic rank over a local ring can lose rank at the closed point if finiteness is absent.

## 5. Evaluating the canonical weight

The argument finishs by identifying the summands in PT's nonequivariant formula. For a cocharacter \(\lambda=(\lambda_{ia})\) the extra loops of the tripled quiver cancel the Lie algebra contribution in the window width (ZZ, Proposition 4.3), giving
\[
 n_\lambda=\sum_{e:i\to j}\sum_{a=1}^{v_i}\sum_{b=1}^{v_j}
                  |\lambda_{ia}-\lambda_{jb}|,\qquad
 2\langle\lambda,\delta(v)\rangle
    =\sum_{e:i\to j}\sum_{a=1}^{v_i}\sum_{b=1}^{v_j}
                       (\lambda_{ia}-\lambda_{jb}).
\]
Thus \(n_\lambda/2+\langle\lambda,\delta(v)\rangle\) is an integer for **every** integral cocharacter, since \((|x|+x)/2\in\mathbb Z\) for integral \(x\). By [PT, Definition 8.1](https://arxiv.org/pdf/2309.08432#page=42) every unordered partition of \(v\) into nonzero dimension vectors occurs. In particular no restriction involving \(\gcd(v_i)\) remains. The total central weight is zero.

By [PT, (8.6), (10.2), Corollary 10.9](https://arxiv.org/pdf/2309.08432#page=67), for a partition having \(m_e\) copies of the vector \(e\), its contribution to \(\dim W_0(1)\) is
\[
                \dim\bigotimes_e\operatorname{Sym}^{m_e}
                            H^*(P(e),\mathrm{BPS}^p_e).
\]
Here \(P(e)\) is the good moduli space of preprojective representations. Indeed the sheaf for the partition is formed by external products, symmetric-group invariants and finite direct-sum pushforwards. Hypercohomology gives the displayed expression by Künneth and exactness of finite-group invariants over \(\mathbb Q\). The individual cohomologies are even and have total dimensions \(A_{Q,e}(1)\) by [Davison, equations (44)–(46)](https://arxiv.org/pdf/2007.03289#page=21), so the powers are ordinary symmetric powers. Summing over the multiplicities with \(\sum m_e e=v\) gives exactly the coefficient of the product in (1). Equation (8) proves the claim.

## Verification and scope

This proof uses the stated published and preprint results, in particular the window identifications and decomposition of [Zhou–Zhu](https://arxiv.org/abs/2612.13185) and the topological calculation of [Pădurariu–Toda](https://arxiv.org/abs/2309.08432). It is a proposed proof of the dimension identity. It makes no claim that algebra multiplication deforms a prescribed enveloping-algebra multiplication.

To verify the argument, check in order the regrading of the two cuts, the exact sequences of the nilpotent strata, the Euler class on the complementary incidence locus, and both uses of (5). Check the window shift in ZZ (26) against PT (8.1). For a single vertex without arrows the sole Kac contribution is 1 in degree one, giving one dimension at each nonnegative degree, as the subset inequalities force every exponent to vanish. For a single arrow in dimension \((1,1)\) the shift is \((1/2,-1/2)\). The width term for the two singleton blocks cancels this half-integrality, giving the two partitions and the same two dimensions as the allowed Laurent monomials. The earlier pendant-vertex computation gave a wider consistency check but could not handle repeated neighbors. An independent review should focus on the compatibility with the enhanced categories and the passage through the last circle, since equality of the generic shuffle description and nonequivariant topological calculation alone would not prove (8).

## References and supporting material

Andrei Neguţ, *Shuffle algebras for quivers and R-matrices* (2021), [arXiv:2109.14517](https://arxiv.org/abs/2109.14517).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
