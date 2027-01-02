# Detecting rational Tate classes on fourfolds

**Entry 605 · Partial · Awaiting independent review**

The full Tate conjecture remains open. The proposed counterexample concerns uniform bounds on detector degrees. All the classes in that example are algebraic.

[Paper](paper.pdf) · [Combined Lean file](Proof.lean) · [Verification](verification.txt) · [Source question, Moonen, p. 1, (T)](https://arxiv.org/abs/1709.04489v1)

[Uniform degree obstruction](Uniform.md) gives a fixed-field family with an exact growing minimum for one primitive class, joint bounds, and a separate argument for singular divisors.

[Specialization and new detectors](Specialization.md) constructs 71 planes, computes supported ranks, and treats a smaller family with an exact proof of the generic jump.

[Fourfold case study](Fourfold.md) gives the proof for two sextic families, a smooth specialization where the original detector fails, and the exact obstruction in the general case.

**Status, 2 January 2027.** This is a sufficient condition with a checked linear algebra proof. The geometric detection claim below remains open. This is not a proof of the Tate conjecture. No novelty is claimed for the reduction. I have not independently checked the full upstream formalizations.

## What can be reused

* [Adam Topaz, Tate for divisors](https://github.com/adamtopaz/tate-conjecture) treats finitely generated fields of characteristic zero and uses [an inclusion for Mumford–Tate groups](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/PeriodComparison.lean#L1427-L1432). Its final algebraicity input is Lefschetz (1,1). Substituting higher degree would need another algebraicity theorem.
* [Positive characteristic divisor manuscript](https://github.com/openai/math/tree/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026). The [formal scope](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/386.md) covers dimension at most two over finite fields. [Ambrosi, Corollary 1.2.3](https://emiliano-ambrosi.perso.math.cnrs.fr/pdf/paper/Tate.pdf) explains the classical passage to all dimensions and finitely generated fields of positive characteristic.
* [Pham, Theorem 1.4](https://github.com/robertkohahimn/higher-dim-tate-charp/blob/main/main.tex) treats the part already supported in codimension at least $r-1$ over finite fields. The theorem below tests one dimension at a time, via pullback on the dual group. [R. P. Thomas](https://arxiv.org/abs/math/0212216) gives an important complex analogue involving nodal divisors.
* [Milne, Theorem 3.1](https://jmilne.org/math/xnotes/HTS.pdf) discusses all abelian varieties over finite fields conditional on the CM Hodge input. [The CM formal scope](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/032.md) distinguishes that input from its consequences. [Frohman's Lean interface](https://github.com/BenFrohman/TateConjecture) leaves the mathematical assertion as an axiom. Neither is a general solution.
* [The anonymous index](https://www.alphaxiv.org/abs/2612.anonymous-solutions-to-langlands-reciprocity), [its Lean challenge](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37634-L37649) and [the separate arithmetic tensor curve formal scope](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) motivate the rank test below. [Independent verification](https://math.mit.edu/~drew/gln/) concerns the precise formal statements. The Lean file here does not import these repositories.

## The single missing geometric assertion

Let $X/k$ be smooth projective of pure dimension $d$ over a finitely generated field, $G=G_k$, $\ell$ invertible in $k$. Use geometric étale cohomology with $\mathbf Q_\ell$ coefficients. Let $L$ be cup product with a very ample class over $k$. For $2\le r\le d/2$, set

$$V=H^{2r}(X_{\bar k},\mathbf Q_\ell(r)),\quad T=V^G,\quad P=T\cap\ker L^{d-2r+1}.$$

**Detection hypothesis.** For each nonzero $t\in P$, there is a proper map $f:Y\to X$ from a smooth projective variety of pure dimension $d-1$ for which

$$f^*(L^{d-2r}t)\ne 0\quad\text{in }H^{2d-2r}(Y_{\bar k},\mathbf Q_\ell(d-r)).$$

One can allow a finite separable extension by viewing its source as a $k$-scheme. Geometrically it becomes a disjoint union of conjugates. Require the hypothesis for all indicated $X,k,r,\ell$. It is a serious geometric requirement. A map constructed using a cycle already pairing nontrivially with $t$ would presuppose the hard part.

## Why this would suffice

Assume the divisor results above with rational coefficients. Induct on dimension, proving both algebraicity of all invariants and the decomposition $V=A\oplus D$, where $A$ is the image of the cycle map over $k$ and $D$ is the span of $gv-v$. In degree zero this is the permutation representation on components. For divisors, the intersection pairing with $L^{d-2}$ is nondegenerate on the geometric Néron–Severi space by the divisor index theorem. Its finite Galois action allows averaging, so it remains nondegenerate on its invariant part. Divisor Tate identifies this part with $T$, giving the decomposition. Curves use the degree-zero case and hard Lefschetz. For $r>d/2$, hard Lefschetz transports the result for $d-r$ by a power of $L$, preserving algebraicity. Thus the first case to tackle is $d=4,r=2$.

For $2\le r\le d/2$, hard Lefschetz and Poincaré duality give a perfect $G$-invariant pairing

$$b(t,v)=\int_X L^{d-2r}t\smile v.$$

It identifies $T$ with the annihilator of $D$ in $V^\vee$, so $\dim T+\dim D=\dim V$. This does **not** assume $b$ restricts nondegenerately to $T$.

1. For each $f$, put $W_f=H^{2r-2}(Y_{\bar k},\mathbf Q_\ell(r-1))$ and $c_f=f_*$. Induction writes $W_f=B_f+R_f$ as cycle classes over $k$ plus Galois differences. Proper pushforward and equivariance give $c_f(W_f)\subset A+D$.
2. If $b(t,-)$ annihilates every $c_f(W_f)$, the projection formula and duality on $Y$ imply $f^*(L^{d-2r}t)=0$ for every $f$. In particular use a smooth member $i:Y\hookrightarrow X$ of $|mL|$ after finite separable extension. The identity $i_*i^*=mL$ implies $t\in P$. Detection would then force $t=0$.
3. Hence the annihilator of $A+D$ is zero and $A+D=V$. Since $A\subseteq T$ and $\dim T+\dim D=\dim V$, necessarily $A=T$ and $T\cap D=0$. This closes the induction **conditional on detection**.

## A concrete restriction on where to search

For a smooth member of $|mL|$, weak Lefschetz gives $H^{2r-2}(X)\simeq H^{2r-2}(Y)$ because $2r-2<d-1$. Thus every pushforward is divisible by $L$ and every primitive functional above annihilates it. This excludes every smooth member of these linear systems, even at arbitrarily high degree.

There is a stronger filter for **ordinary double points**. Work in characteristic different from two. Take a member $Z$ of $|mL|$ with only isolated geometric nodes, with finite étale node scheme. Let $Y$ be its blow-up at the nodes, $f:Y\to X$ the composite. Assume the usual nodal local model, so $Y$ is smooth and each exceptional divisor $E_j$ is a smooth quadric of dimension $d-2$ with normal bundle $\mathcal O(-1)$. Write $a=2r-2>0$ and use the twist $r-1$.

* The proper excision sequence for the blow-up shows that the kernel of $H^a(Y)\to\bigoplus_j H^a(E_j)$ comes from $H^a(Z)$, since the finite node scheme has no positive-degree geometric cohomology. The restriction $H^a(X)\to H^a(Z)$ is an isomorphism by affine vanishing on $X\setminus Z$ and duality, using $a<d-1$.
* The power $[E_j]^{r-1}$ restricts to the corresponding signed hyperplane power on $E_j$ and to zero on all other exceptional components. Its pushforward to $X$ vanishes because its positive-dimensional cycle is contracted to a point. Classes pulled back from $X$ push forward to $mL$ times the original class.
* Consequently the functional $b(t,f_*(-))$ for primitive $t$ factors through a subspace of the sum of the exceptional quadric cohomologies modulo their hyperplane powers. When $2r<d$ this quotient is **zero** by the cohomology of quadrics. At $2r=d$ each node contributes at most one dimension, from the difference of the two rulings.
* In the middle degree, Galois permutes those lines, possibly changing signs. This action factors through a finite group, so any invariant functional on a subrepresentation extends by averaging. A node orbit contributes at most one dimension if its stabilizer preserves the two ruling families, and zero if it swaps them. See [Chênevert on the primitive character of a quadric](https://krab.fr/chenevert/PDF/thesisA4.pdf#page=56).

For a fourfold, if the primitive fixed space has dimension $e$, a collection of such sections needs at least $e$ ruling-preserving node orbits in total to detect it. This count is only necessary. Local ruling differences may fail to extend to cohomology of the resolved threefold, and their images may be dependent. The next computation is the rank of the restriction maps on the primitive fixed space, not the number of nodes. For $2r<d$ one must enlarge this search beyond ordinary nodal members of $|mL|$.

## How Langlands could shorten an individual calculation

Over a number field, assume the needed comparison of the normalized incomplete $L$-function with the automorphic factors of $V^{ss}$, including the pole formula at $s=1$ and nonvanishing of the other factors there. Then the pole order $m$ counts trivial composition factors. In particular $\dim T\le m$. Applying the statement requires checking the comparison and the normalization for this $V$. Meromorphic continuation or a zero-location theorem on its own does not provide that comparison.

Let $c$ be the sum of the selected pushforwards, $R=\dim(\operatorname{im}c+D)-\dim D$. Then $R\le\dim A$ by step 1, so

$$\dim(T/A)\le m-R.$$

Thus a matching rank is sufficient. A pole bound need not be sharp without semisimplicity. Over a finite field $D=\operatorname{im}(F-1)$ for twisted Frobenius $F$. For matrices in compatible bases the exact test is full row rank of $[F-1\mid c_1\mid\cdots\mid c_s]$. A polynomial for Frobenius alone cannot supply the $c_i$. The weight $-1$ Bloch–Kato statement is about a Selmer group. Here $V$ has weight zero and the required map starts with cycles.

## Reproduce the checks

From this directory, with elan and Python 3.10 or later, run

```sh
lake update
lake exe cache get
bash verify.sh
```

The Lake configuration pins Mathlib and the Lean toolchain. To reuse an existing project with those exact versions, set MATHLIB_PROJECT to its absolute path and skip the first two commands. The combined file and five individual modules are checked separately. The 19 local Lean proofs cover algebra and arithmetic. The geometry is in the written arguments. The Python scripts check the stated finite calculations. No upstream Langlands repository is required to run them.
