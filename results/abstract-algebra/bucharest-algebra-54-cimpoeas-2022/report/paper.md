# A normal-subgroup projection test for free monomial-character monoids

**Pomirleanu Vlad-Andrei**

Bucharest report 510 · 25 December 2026 · Partial result

**Abstract.** Unique factorization of monomial characters imposes restrictions on how representations behave on normal subgroups. A projection test transfers those restrictions to smaller pieces of the group. Some possible configurations remain, so the implication for all finite groups is still open.

## Scope and result

[Cimpoeaş–Radu, Conjecture 2.3](https://arxiv.org/abs/2205.13597) asks whether freeness of the additive monoid of linear inductions forces every irreducible character of an arbitrary finite group to be monomial.

The argument gives a general descent theorem. It covers the whole extension case of the solvable reduction, **without any condition on the derived length of the top group**. In the nonextension case there are also new ascent tests below. The remaining obstruction in this approach is unequal relative ramification in an abelian chief section.

Fix a central subgroup \(Z\le G\), a linear character \(\lambda\) of \(Z\), and the monomial monoid restricted to \(\mathrm{Irr}(G\mid\lambda)\). Throughout the proofs suppose this block monoid is free. Let \(F\lhd G\) contain \(Z\) and have a unique irreducible \(\theta\) over \(\lambda\).

**Descent theorem.** If \(\theta\) extends to \(G\) and \(G/F\) is solvable, then **every extension of \(\theta\) is monomial**.

In particular the [solvable core reduction](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-54-cimpoeas-2022/relations_r2.md) and [the Fitting structure in Theorem 3.6(a)](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/abstract-algebra/bucharest-algebra-54-cimpoeas-2022/proof_r3.md) no longer need a separate analysis of any extending top. In those core pairs \(F=F(G)\), \(Z=Z(G)=Z(F)\), \(\lambda\) is faithful, \(F/Z\) is nontrivial abelian, and the commutator pairing via \(\lambda\) is nondegenerate. This gives a unique \(\theta\) of degree \(\sqrt{|F:Z|}\). If \(\chi\) were a monomial extension induced from a linear character of \(K\), restriction to \(F\) being irreducible would force \(KF=G\) by Mackey. Necessarily \(Z\le K\) since the center acts by scalars on the induced module. Then \(K\cap F\) is normal in \(K\) and also in \(F\) because \(F/Z\) is abelian. Its derived group lies in \(Z\) and is killed by \(\lambda\), so it is abelian. Its index in \(F\) equals \(\theta(1)\), so it strictly contains \(Z\), contradicting that every abelian normal subgroup is central. Thus freeness fails for all such extending core pairs.

## 1. Restricting the atom basis

Write \(b_i\) for the atoms. Each is a genuine character induced from a linear character. They form an integral basis of the virtual character lattice in the block. Indeed Brauer induction spans the full lattice, and projection to a central character takes each generator to zero or another generator. For induction of \(\nu\) from \(K\), project after inducing first to \(KZ\), where the extensions of \(\nu\) are the products with compatible characters of \(Z\), each once. Linear independence of the atoms follows by splitting a putative integral relation into nonnegative parts and using freeness.

Let \(\phi_i\) be the dual basis for the character inner product. Then
\[
  \rho_\lambda=\sum_{\chi\mid\lambda}\chi(1)\chi
               =\sum_i d_i b_i,\qquad d_i=\phi_i(1)>0.             \tag{1}
\]
To see strict positivity, for every cyclic subgroup and every linear character of it, the pairing with \(\phi_i\) after restriction is nonnegative by reciprocity and the central projection property. Thus these restrictions are characters. Degree zero would make all restrictions zero, which is impossible for a dual basis vector.

For any normal subgroup \(N\ge Z\) define
\[
         P_N f=\frac{1}{[G:N]}\operatorname{Ind}_N^G(f|_N).
\]
It is the idempotent on class functions that keeps the values on \(N\) and sets the rest to zero. Its matrix in the atom basis is nonnegative, since it is a positive multiple of multiplication by the permutation character of \(G/N\). Products of linear inductions are sums of linear inductions by Mackey. The column vector of the \(d_i\) is a strictly positive fixed vector by (1), and the row vector of the \(b_i(1)\) is a strictly positive fixed covector.

Such an idempotent splits after permutation into strictly positive rank-one diagonal blocks. For a proof, scale by the positive fixed vector to obtain a row-stochastic matrix with a strictly positive stationary measure. In the directed graph a closed strongly connected component cannot receive mass from outside, by stationarity. Successively remove closed components. Thus no edges run between the components. Each irreducible stochastic block has only constant fixed functions, by propagating the maximum, and idempotence identifies its image with those fixed functions. Positivity on the whole block follows from irreducibility.

Call these blocks components. Within a component the restrictions \(b_i|_N\) are positive multiples of one another. Distinct components have linearly independent restriction directions. Indeed induction on the \(G\)-invariant functions on \(N\) is injective by the displayed projection formula. In the ordinary irreducible basis, the restriction directions are just the orbit sums
\[
     L_O=\sum_{\eta\in O}\eta
\]
over \(G\)-orbits \(O\) on \(\mathrm{Irr}(N\mid\lambda)\), by Clifford theory and reciprocity. Therefore there are exactly as many components as orbits, although the atom directions need not a priori be those orbit sums.

## 2. Proof of the descent theorem

Fix an extension \(\chi\) of \(\theta\), put \(D=\theta(1)\), \(Q=G/F\), and identify the block lattice with the ordinary character lattice of \(Q\) by \(\beta\mapsto\chi\beta\). This is an isometry taking irreducibles to irreducibles by Gallagher's theorem. Denote the images of the atoms in the ordinary lattice by \(a_i\), all genuine characters. Dividing the degrees in (1) by \(D\) gives
\[
       \rho_Q=\sum_i e_i a_i,\qquad e_i=d_i/D\in\mathbb Z_{>0}. \tag{2}
\]
For each normal subgroup \(U\lhd Q\), \(P_U\) is nonnegative in this basis: it corresponds to \(P_N\) for the inverse image \(N\) in \(G\). Hence the rank-one component conclusions hold for \(a_i|_U\).

Exactly one \(a=a_{i_0}\) contains \(1_Q\), and it does so once, by (2). The claim is inductively for \(U=Q,Q',Q'',\ldots\) that
\[
                         \langle a|_U,1_U\rangle=1 .              \tag{3}
\]
Suppose it holds at \(U\), and write \(f=a|_U\). All \(a_i|_U\) with the trivial constituent belong to a single component. Indeed applying \(P_U\) to \(a_i\) gives trivial coefficient \(\langle a_i|_U,1_U\rangle/[Q:U]\), and a positive trivial coefficient forces a positive coefficient of \(a\). By the component decomposition, their restrictions are exactly \(c_i f\) with \(c_i=\langle a_i|_U,1_U\rangle\).

Restrict (2) to \(U\). Its left side is \([Q:U]\rho_U\). By comparing the trivial coefficient, the entire component just identified contributes \([Q:U] f\), with all other terms nonnegative. It follows that \(f\) cannot contain any nontrivial linear character \(\mu\) of \(U\). Otherwise its multiplicity would have to be one and the other components could not contain \(\mu\) at all, by positivity of the \(e_i\). Then
\[
              \langle a_i|_U,\mu\rangle
                   =\langle a_i|_U,1_U\rangle\qquad\text{for all }i.
\]
This is impossible on a basis, since \(1_Q\) separates these two functionals. Thus among the constituents trivial on \(U'\) only \(1_U\) occurs, once. This proves (3) at \(U'\). Solvability gives \(a(1)=1\) at the terminal subgroup, so \(a=1_Q\). The atom of the original block is exactly \(\chi\), proving the theorem.

The distinction from the twist stabilizer test is important. At a subgroup \(U\) far down the derived series, the other linear characters of \(U\) may have no extension to \(Q\). The nonnegative averaging idempotent avoids needing such extensions.

## 3. Ascent tests in the absence of an extension

Say that the atoms are homogeneous over \(H\lhd G,\ Z\le H\), if each \(b_i|_H\) is a multiple of a single \(G\)-orbit sum. This holds automatically at \(Z\), and at \(F\) in the situation above. It also holds at any normal monomial subgroup containing \(Z\): the restrictions of the dual vectors there are genuine by reciprocity, and
\[
 \sum_i \langle b_i|_H,\eta\rangle\langle\phi_i|_H,\eta'\rangle
    =\sum_{\chi\mid\lambda}
          \langle\chi|_H,\eta\rangle\langle\chi|_H,\eta'\rangle=0
\]
for \(\eta,\eta'\) in distinct orbits. The coefficients on the left are nonnegative, and each restricted dual vector has positive degree, giving the assertion.

Take normal \(H\le N\) over \(Z\), suppose homogeneity holds at \(H\), and let \(N/H\) be abelian. Fix one \(G\)-orbit of characters of \(H\) and work only above it. This is a direct summand in both bases by homogeneity, so (1) and the component arguments hold on it. All the relevant irreducibles of \(N\) have a common degree \(c\). In fact after conjugating they lie above a common constituent on \(H\), and the twists by \(\mathrm{Lin}(N/H)\) act transitively there, by comparing \(\operatorname{Ind}_H^N\operatorname{Res}_H^N\eta\) with \(\eta\sum_{\kappa\in\mathrm{Lin}(N/H)}\kappa\).

Write
\[
 f_O=\gcd\{\langle\chi|_N,\eta\rangle:\chi\in\mathrm{Irr}(G\mid O)\},
                \qquad \eta\in O .
\]
The restricted integral lattice has basis \(f_O L_O\), by Clifford theory. For each component let \(v_j\) be the nonnegative integer vector on the orbits obtained by taking the primitive direction of its restrictions in this lattice. These rows form a unimodular matrix \(V\) in coordinates \(f_O L_O\): the restricted atoms span the lattice, every row direction has integral multiples as the atom rows, and the number of directions equals the rank. On restricting the corresponding part of (1), the ordinary coefficient at every \(\eta\) is the same \([G:N]c\), by restriction of the regular character. Hence a strictly positive linear combination of the rows of \(V\) equals the vector with entries \(1/f_O\).

**First test.** If all \(f_O\) in the summand are equal, homogeneity ascends on this summand. Indeed there is now a strictly positive combination of the rows giving the all-ones vector. Its coefficients are integers by unimodularity, hence all at least one. Nonnegativity forces a permutation matrix. In particular this works whenever \(G/N\) is cyclic. Every irreducible of \(N\) extends to its inertia group then, and all its Clifford multiplicities are one.

**Second test.** If \(N/H\) is central in \(G/H\), homogeneity ascends even with unequal \(f_O\). Twisting by \(\kappa\in\mathrm{Lin}(N/H)\) acts transitively on the \(G\)-orbits in question. It commutes with conjugation by centrality. It preserves the restriction cone of the atoms, since the product by \(\operatorname{Ind}_N^G\kappa\) preserves the monomial cone and restricts to \([G:N]\kappa\). The inverse twist has the same property. The cone is simplicial by the component argument; thus the twists permute its rays.

Pass to ordinary \(L_O\) coordinates and take the primitive integer vectors on these rays as rows of a matrix \(W\). The twist permutations on columns and rows intertwine via \(W\), which is invertible. Therefore every twist fixing one column fixes all columns by commutativity, hence also all rows. Conversely a twist moving the columns has trace zero there by transitivity and commutativity. It has trace zero on rows too, and fixes no row. After passage to the effective group, both actions are regular. In particular every row of \(W\) is a translate of the first one.

The matrix of lattice-primitive vectors in ordinary coordinates is
\[
        V\operatorname{diag}(f_O)=\operatorname{diag}(t_j)W
\]
for some positive integers \(t_j\). For any prime \(p\), the first row of \(W\) has an entry prime to \(p\). Translate it by the regular action to match every row to a distinct column with an entry prime to \(p\). The divisibilities in the matrix identity give
\(\sum_O v_p(f_O)\le\sum_j v_p(t_j)\).
Taking determinants forces \(v_p(\det W)=0\) for every \(p\). Thus \(W\) is unimodular. Its common positive row sum is an integer eigenvalue dividing its determinant, so that sum is one. Again \(W\) is a permutation matrix.

These tests can be iterated. If homogeneity reaches \(G\), every atom is a multiple of one irreducible, and the lattice basis condition forces the multiple to be one. For example the second test works throughout any nilpotent quotient \(G/H\) by its upper central series.
## 4. Gap and next test

For the nonextension case the role of the trivial character in (3) is unavailable. The regular-character argument at an abelian step gives coordinates \(1/f_O\), which need not be constant. Even a nonnegative unimodular matrix can have a strictly positive combination of rows equal to a vector of unequal reciprocal integers without being a permutation. For example \((1,1),(0,1)\) with coefficients \(1/2,1/2\) give \((1/2,1)\). A missing step is to exclude such mixing at noncentral abelian chief factors with varying \(f_O\), or to produce a genuine finite-group counterexample. This simple matrix example is not asserted to occur for a group.

A useful next test takes the first such step \(H<N\), computes \(V\) on the \(G\)-orbits above one \(H\)-orbit, and imposes nonnegativity in that basis of every product by \(\operatorname{Ind}_N^G\kappa\), for \(\kappa\in\mathrm{Lin}(N/H)\). This uses the whole matrix of the projection rather than an individual atom. The arguments above are algebraic proofs, independent of finite scans.

## Sources and evidence

[Original question](https://arxiv.org/abs/2205.13597) · [Problem statement](../problem.md) · [Earlier material](../README.md)
