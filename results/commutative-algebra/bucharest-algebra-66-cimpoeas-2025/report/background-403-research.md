**Earlier working note. The current report supersedes this material.**

# 403 — Stanley length of three-generated monomial complete intersections


In the complete-intersection setting of Remark 3.12, let $a\le b\le c$ be the positive generator degrees and $n=a+b+c$. Then
\[
\operatorname{slength}(I)=1+\min\{a+ab,n\}.
\]
The archived dual certificates covered only degrees up to five. Here is a counting proof in all degrees.

**Reduction and upper bounds.** The upper bounds for arbitrary monomial complete intersections are the source's Theorem 2.21 and Proposition 2.22, cited in Remark 3.12. For the lower bound Theorem 2.14 gives $\operatorname{slength}(I)\ge\operatorname{slength}(I^p)$ after polarization. Using Proposition 2.5 to omit unused variables, it therefore suffices to treat squarefree generators on disjoint blocks $A,B,C$ of sizes $a,b,c$ covering the ground set. Complement every set in the squarefree interval problem. The argument musts partition the family of subsets missing at least one whole block into Boolean intervals. This preserves partition length.

In a block of size $s$, all nonempty subsets split into $s$ intervals according to their least member. For the first bound, take all sets avoiding $A$ in one interval. For the remainder take sets meeting $A$ and avoiding $B$ in $a$ intervals, then sets meeting both $A,B$ and avoiding $C$ in $ab$ intervals. For the second bound use the empty set alone and the three cyclic classes “meets $A$, avoids $B$”, “meets $B$, avoids $C$”, “meets $C$, avoids $A$”. Each nonempty allowed support belongs to exactly one. This costs $1+a+b+c$ intervals.

**Lower bound.** Take any partition. The unique interval containing the empty set is $[\varnothing,T]$ with $T$ in at most two blocks. Call vertices of $T$ absorbed. Each other singleton $\{v\}$ is the bottom of its own interval. Its top intersects at most two blocks, so every cross-block pair in that interval joins $v$ to *one* other block. Mark $v$ with an arrow to that block, choosing either other block if there are no such pairs.

Charge one interval for the empty set and one for each unabsorbed vertex. Charge another for each cross-block pair whose endpoints are not both absorbed and for which neither endpoint points to the other's block. Indeed such a pair cannot lie in any interval charged so far, and its own interval must have it as bottom. Different such pairs require different intervals. Thus the charge is a lower bound even though an arrow may claim more pairs than its actual interval covers.

Now independently choose a uniform vertex of each block and copy its mark (absorbed or one of two arrow directions) to every vertex in that block. The expected charge stays exactly unchanged. Each vertex charge depends only on one block's mark, and the sum of the charges over a pair of blocks is the product of their sizes times the fraction of vertex pairs meeting the charge rule. Independence between blocks gives precisely that expectation. At most two blocks can be absorbed in any outcome. It therefore suffices to bound the charge when marks are constant on each block. Those copied marks need not come from a partition.

* With no absorbed block the singleton charges alone give $1+n$ including the empty set.
* With exactly one absorbed block the other two blocks can point to at most two of the three block pairs. At least one entire block pair is charged, giving at least $ab$ pair charges and at least $a$ singleton charges.
* With two absorbed blocks only the remaining block can point, so one of the block pairs joining it to an absorbed block is charged in full. Again there are at least $ab$ pair and $a$ singleton charges.

All outcomes have charge at least $1+\min\{n,a+ab\}$. This proves the matching lower bound and the formula.

**Scope.** The disjoint-support reduction in Remark 3.12 requires a monomial complete intersection. If the abbreviated ledger title is read as applying to arbitrary triples, that statement is false. For $I=(xy,xz,yz)$ the three intervals $[xy,xyz]$, $[xz,xz]$, $[yz,yz]$ in squarefree notation suffice and the three minimal generators force length three, whereas the degree-only formula gives seven.

Source: [ALGEBRA-66](https://arxiv.org/abs/2507.17935). The prior comparison uses the archived write-up and the ledger.
