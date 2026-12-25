**Earlier working note. The current report supersedes this material.**

# 419 — Universal diagonal solutions from meets and an explicit finite cutoff


Section 3 asks for other universal families and how to find a smallest solution realizing a given finite group in such a family. Consider the restricted class
\[
 R(x,y)=(x\wedge y,x\wedge y)
\]
for meet-semilattices with zero. This map is idempotent and symmetric. Both quantum Yang–Baxter words give the triple with all entries $x\wedge y\wedge z$, as do the braid words. Its automorphisms are exactly the order automorphisms, since $x\le y$ iff $x\wedge y=x$. No bijectivity is required in the question.

**Realization.** For any group $G$ choose a well-ordered generating set $D$ including the identity, indexed by ordinals $\alpha<\lambda$. Start with zero and two disjoint copies of $G$ as atoms $L_g,R_g$. For each $g$ and $s_\alpha\in D$, add a chain of order type $\alpha+1$ strictly above exactly the two atoms $L_g,R_{gs_\alpha}$. In addition give each $L_g$ a private chain of order type $\lambda+1$ above it alone, and each $R_g$ a private chain of order type $\lambda+2$. Distinct chains have no comparisons. This is a meet-semilattice. Distinct chain supports intersect in at most one atom because different labels at a fixed left endpoint have different targets. Thus the meet across chains is the common atom or zero. The other meets follow from comparability or disjointness of supports.

The atoms are intrinsically recognizable. The private chains, recognized by having exactly one atom below, distinguish left and right by their order types. Each two-atom support carries a rigid well-order determining its label. An automorphism must therefore act by permutations $u,v$ with $v(gs)=u(g)s$ for every $s\in D$. Taking $s=1$ gives $u=v$, and generation gives $u(g)=u(1)g$ (the relation also holds for inverses). Every left translation extends uniquely. Thus the full group is $G$, including for infinite $G$.

**Finding a minimum.** For a finite group of order $m$ let $d=|D|$. The construction uses
\[
 B=1+m\left(2+(d+1)+(d+2)+d(d+1)/2\right)
\]
elements. For each size from one to $B$ in increasing order enumerate the partial orders on the labelled set, retain those with zero and binary meets, compute the automorphism group by testing all permutations, and test group isomorphism by all bijections of multiplication tables. The first success gives a provably smallest solution in the displayed family, with a terminating certificate by exhaustion. For any broader family with decidable finite membership containing these maps, including all Yang–Baxter solutions or all braid solutions, one can instead enumerate the maps on ordered pairs up to this same cutoff. This also supplies a general algorithm for 405, without suggesting a closed formula or efficient search for arbitrary groups. If the broader convention allows the empty solution, first test size zero for the trivial group. A universal family without finite realizations need not admit such a finite search.

The archived literature discussion did not give this family-specific bound or minimization algorithm. This answers the open-ended existence and construction request for one family.

Source: [B-MIL-7](https://arxiv.org/abs/2610.39228). The prior comparison uses the archived write-up and the ledger.
