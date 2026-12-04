# The late defect of a truncated partition matroid

This is a restricted result about Sinclair, arXiv:2608.18519v2, Conjecture C (unimodality), not a full resolution. All ranks are characteristic zero. Let T(M) denote truncation by one, and let T_d(M) denote truncation to rank d, where 2≤d≤r=rk(M). We assume M simple, so these truncations remain simple.

## Truncation embedding

For all 0≤k≤d,
  Cβ_k(T_d(M)) ⊂ Cβ_{r-d+k}(M)
after identifying the truncated top generator with v_d(M) and lower flat layers canonically. In the normalized basis g_x=β_x e_x one has v_i=Σ_{rk x=i}g_x. Below rank d both lattices have identical flats, outside counts n−|x|, and edge and radial lowering matrices. On the new top, the radial map sends v_d to d v_{d−1} in either matroid; the labeled derivative at a is the unit indicator of rank d−1 flats x omitting a in either matroid, by the unique join x∨a in the old rank d layer. This verifies the identification on each lowering word. Finally v_d=[d!/r!]Dβ^(r−d)v_r in M. This proof includes all iterated truncations; it does not assert equality, nor claim δ is monotone under truncation.

## Single-truncation theorem

Suppose N=⊕_i U_(r_i,n_i) has rank R. Each factor is simple (a rank-one factor has size one). Put T=T(N) and u_k=dim C⁰_k(N). Then

  h⁰_k(T)=min(u_k,u_(k+1)),     h⁰_k(T) ≤ hβ_k(T) ≤ u_(k+1).

In particular δ_k(T)=0 for k≥floor(R/2). Thus every such T of rank at most six satisfies Conjecture C, with no bound on ground-set or block sizes: its only possibly nonzero defect coefficients have indices 1 and 2. Higher ranks are not settled by this argument.

**Proof.** The product represents classical spaces as tensors, with top polynomial F=∏_i e_(r_i)(z_i). The classical module is invariant under Dβ of N: on any fixed multidegree of source remaining ranks and any choice of lowering factor, outside counts are constant on the target multidegree (all proper uniform flats of rank a have a elements). There Dβ is a scalar times the sum of that factor's labeled derivatives. Each such classical tensor stays inside its classical module. Thus Cβ(N)=C⁰(N). The preceding embedding gives the claimed upper bound.

Put U_i=Σ_{a in i}∂_a and L=Σ_i U_i/(n_i−r_i+1). The basis polynomial B_T is the sum over all independent sets of N of size R−1. Every such set has one deficient block and the remaining blocks are full. The identity U_i e_(r_i)=(n_i−r_i+1)e_(r_i−1) therefore gives B_T=L F. Let A=Q[∂]/Ann(F). The degree-k derivative space of B_T is isomorphic as a vector space to L A_k ⊂ A_(k+1). Its dimension is min(u_k,u_(k+1)) since L has the strong Lefschetz property.

For completeness, each U_i is a strong Lefschetz element for the uniform factor, as follows directly using disjoint-subset incidence. For k≤r_i/2, take all k-subsets S of that block. After U_i^(r_i−2k)∂_S is applied to e_(r_i), the output is a common nonzero multiple of e_k in the variables avoiding S. Their coefficient matrix at degree-k monomials is the disjointness matrix on k-subsets of an n_i-set, with eigenvalues (−1)^j binom(n_i−k−j,k−j) for 0≤j≤k, all nonzero. The squarefree ∂_S span A_k, and apolar duality identifies dim A_(r_i−k)=dim A_k, proving the strong Lefschetz maps. Alternatively see Maeno–Numata, https://arxiv.org/abs/1107.5094 (elementary symmetric polynomial case). Over Q a graded strong Lefschetz operator admits a decomposition into symmetric Lefschetz strings, i.e. finite-dimensional sl2-modules with raising operator U_i. Rescale U_i by the indicated nonzero scalar and inversely rescale its lowering operator. The diagonal sl2 action on the tensor product has raising operator L and again decomposes into symmetric strings. This proves the asserted strong Lefschetz property and symmetry/unimodality of u. On or after k=floor(R/2), min(u_k,u_(k+1))=u_(k+1), giving the zero tail. QED.

## Checks and boundaries

partition.cpp specializes the rank constructor to min(d,Σ_i min(r_i,|S∩E_i|)); its common exact integer fraction-free elimination comes from the team's matroid02/search.cpp, not an independent rank kernel. To reproduce examples: g++ -std=c++17 -O3 partition.cpp -lgmpxx -lgmp -o partition; ./partition 1 Q 3 2 4 3 3 2. Arguments after Q are pairs (number of elements, rank). See exact.txt.

The exact vectors are diagnostic only. For two truncations of U_(3,4) ⊕ U_(3,5) ⊕ U_(2,2), the middle classical rank is 108, whereas the parent ambient/classical cap is 109 and the enriched rank is 109. This illustrates why replacing the two-step basis polynomial by a pure power of a Lefschetz operator, or freely extending the single-step zero-tail rule to arbitrary truncations, would require a new argument.

## Stronger rank-eight corollary (all block sizes)

For a truncation of the above form with T nonuniform and R≥8, δ₂(T)≥1. Consequently **Conjecture C holds for every single truncation of a direct sum of simple uniform blocks of rank rk(T)≤8**, even with arbitrarily many elements. Indeed δ₁≤1 since there is just one extra generator at degree one; for R≤9 the proven zero tail leaves at most δ₁,δ₂,δ₃. Any such nonnegative triple is unimodal if δ₁≤δ₂. The uniform exceptions have zero defect since D is a multiple of the sum of atom derivatives in every rank layer.

To prove the assertion, use the parent apolar algebra A=A(N), put a_i=n_i−r_i+1, x_i=U_i/a_i, and again L=Σx_i. On the product top F, the operator
  P₂=Σ_i [a_i/(a_i+1)]x_i² + Σ_(i<j)x_i x_j
yields the independence polynomial of degree R−2, i.e. the embedded radial vector v_(R−2). This follows by checking in which block(s) each independent (R−2)-set is deficient. In A/(L), this gives P₂≡Q=Σ_i γ_i x_i² where γ_i=(a_i−1)/(2(a_i+1)), since L²/2 vanishes there. Every γ_i is nonnegative, and is positive precisely in a nonfree block.

The truncated degree-two space includes dP₂ for every linear differential d: the word is one radial lowering from the truncated top followed by d. Its classical degree-two part is LA₂ in A₃. We exhibit d for which dQ survives in A/(L). Merge all coloops into a single free uniform block. If the parent is free, or there is just one nonfree block and at most one coloop, T is uniform. In every other case at least two blocks have rank ≥2 and at least one of these is nonfree.

For any chosen block k of rank r_k≥2 let d=∂_a−∂_b for distinct elements a,b of k. Its string under x_k in A_k (here the subscript labels a block rather than homogeneous degree) has length r_k−2: it starts in differential degree one and ends in degree r_k−1. Indeed as a polynomial d e_(r_k)=(z_b−z_a)e_(r_k−2) on the other variables, and summation of derivatives kills z_b−z_a. Repeated x_k differentiation leaves a nonzero result through r_k−2 steps and then gives zero. This is a degree-one primitive for the Lefschetz sl₂ action: in degree one the only possible nonprimitive summand is the single degree-zero top string, and x_k^(r_k−1) is nonzero on that degree-one line. Its string is therefore a direct summand under x_k, as is the top string in every other factor (see the symmetric-string proof above). The tensor W generated by d under all x_i is consequently a direct summand as a Q[x_1,…,x_s]-module. Thus W/LW embeds into A/(L). Up to the factor d, W/LW is
  Q[x_1,…,x_s]/(L, x_i^(r'_i+1) for all i),
where r'_k=r_k−2 and r'_i=r_i for i≠k.

Choose k so that two indices i,j still have r'_i,r'_j≥2, with γ_i>0. If there are ≥3 rank-at-least-two blocks, choose k outside a pair consisting of a nonfree block and one other. If there are exactly two such blocks, any additional singleton is at most one (coloops were merged). Since R≥8, at least one of these two blocks has rank ≥4; choose it as k, so both survive at rank ≥2. Sending x_i↦t, x_j↦−t and other generators to zero defines a homomorphism of this quotient to Q[t]/(t³). It takes Q to (γ_i+γ_j)t²≠0. Hence dP₂∉LA₂ and δ₂(T)≥1. This also handles the case k=i or k=j.

The proof is over characteristic zero and makes no claim that ranks 9 and above have unimodal defect.
