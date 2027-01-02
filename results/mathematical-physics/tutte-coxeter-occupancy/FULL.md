# Tutte–Coxeter occupancy through activity four

**Theorem (computer-assisted).** Let $G$ be a nonempty finite simple cubic graph of girth at least seven. Let $T$ be the Tutte–Coxeter graph. For every $1\le x\le4$, the hard-core occupancy fractions satisfy
$$\alpha_G(x)\le\alpha_T(x).$$
For each such $x$, equality holds precisely when every connected component of $G$ is isomorphic to $T$.

This proof uses the depth-three transport, exterior erasure and insertion ideas of [P. Graham, Hexagon 2612.03373v1, Sections 2–4](https://hexagonmath.org/pdf/2612.03373v1), building on work of T. B. Hughes. Graham's stated interval is $0<x\le1$. The argument below proves the displayed theorem independently of the earlier interval certificates. It allows transfers between arbitrary nested arm types, weighted according to the other two arms. For balls close to the Tutte–Coxeter geometry it instead sums over all triple contacts before testing positivity. This last step avoids imposing equality on individual exterior profiles of $T$.

The proof combines the graph argument below with an integer calculation. Run `python3 interval.py` from the directory containing `interval.json`, `geometry.py`, `contacts.py` and `check.py`. Python 3.10 or later suffices, with no external packages. The checker verifies the finite enumerations and polynomial signs. The reduction from all graphs to these checks is proved by hand. This is a draft for independent review.

## 1. Transport and the local problem

Let $Z_G(x)=\sum_I x^{|I|}$ over all independent sets, $M_G=xZ'_G$ and $\alpha_G=M_G/(|V(G)|Z_G)$. Define $T$ as the incidence graph of pairs and perfect matchings on six symbols. It has 30 vertices, each of degree three. Two distinct pairs belong together to at most one matching. A 6-cycle would require three pairwise disjoint pairs, forcing all three matchings on the cycle to be identical. Thus $T$ has girth at least eight by bipartiteness. The function `tc` computes $Z_T$ by choosing a set of pairs and freely selecting from all untouched matchings. Set $A=\alpha_T(x)$.

The induced radius-three ball at $v$ is a 22-vertex tree with possible chords connecting leaves of distinct arms. A repeated vertex or additional inner edge would close a cycle of length at most six. Number the 12 leaves in tree order from zero. The parent of leaf $i$ has index $\lfloor i/2\rfloor$ and its arm has index $\lfloor i/4\rfloor$. For a subset of leaves, the **type** of an arm is the sorted pair of counts under its two parents. Index the types
$$(0,0),\ (0,1),\ (0,2),\ (1,1),\ (1,2),\ (2,2)$$
from 0 to 5. The signature of the subset is the sorted triple of arm indices. In a signature we always mean the type indices.

For each oriented edge $vu$, use the depth-two binary trees rooted at $v$ away from $u$ and at $u$ away from $v$. Define $\phi(v,u;I)=0$ unless both roots and all four children are vacant. Otherwise use $\phi_{ij}$ where $i,j$ are the respective types of the occupied grandchildren. Here $\phi_{ji}=-\phi_{ij}$ and $\phi_{ii}=0$. The 15 parameters $\phi_{ij}$ for $i<j$ depend only on $x$ and are given below. Both trees lie in both radius-three balls, and reversing the orientation changes the sign.

Fix an exterior independent set $S$ outside the ball. Let $F$ consist of leaves with no neighbor in $S$, and $E$ the chords induced on $F$. Sum over independent sets $J$ inside the ball compatible with $S$ to define
$$H(F,E)=\sum_J x^{|J|}\left(3A-3\mathbf{1}_{v\in J}+\sum_{u\sim v}\phi(v,u;J)\right).$$
Write $H(F)$ when $E$ is empty. The expression depends only on the indicated view, since leaves outside $F$ are vacant. By the unique splitting $I=S\cup J$ and cancellation on each edge,
$$\sum_v\sum_S x^{|S|}H(F,E)=3|V(G)|Z_G(\alpha_T-\alpha_G).$$

A **contact** is an exterior vertex adjacent to one or more leaves. Its multiplicity is their number. No contact meets two leaves in the same arm, by girth. If a chordless ball has eight triple contacts, they use all 24 exterior leaf incidences and have no other neighbors. These 30 vertices form a whole component. The enumeration below gives one orbit of such completions. A ball in $T$ has no chords, and the eight vertices outside it must receive all 24 incidences, so $T$ realizes that orbit. We may remove all components isomorphic to $T$ from consideration, as their total contribution vanishes by the transport identity. For every remaining root we will prove that the inner sum over $S$ is strictly positive.

## 2. Transfer between arm types

Use the following argument for balls with chords and for chordless balls with at most four triple contacts. For types $i,j$, write $i\preceq j$ for coordinatewise order on the two sorted counts, and $|i|$ for the sum of those counts. Put $U=2x+x^2$. For $i\prec j$ set $d=|j|-|i|$ and let $c_{ij}$ be the number of subsets of type $i$ in a fixed arm subset of type $j$. For $j=(j_1,j_2)$ it is
$$c_{ij}=\sum_{(u,w)}\binom{j_1}{u}\binom{j_2}{w},$$
where the sum runs over distinct permutations of the two counts of $i$.

Distinguish one of the three arms. Let $b$ denote the unordered pair of types of the other arms. For $i\prec j$ choose a nonnegative function $g_{ij,b}(x)$. For every pair $b'$ choose a nonnegative $v_{ij,b'}(x)$ satisfying
$$v_{ij,b'}(x)\ge g_{ij,b}(x)$$
whenever the types in $b$ can be matched bijectively to those in $b'$ so that each matched pair $k,\ell$ has $k\preceq\ell$ and $|\ell|-|k|\le2d$. Either matching is allowed. The finite data below specifies these functions.

For the distinguished arm add $g_{ij,b}$ to $H$ if its free type is $i$, and subtract $c_{ij}U^d v_{ij,b}$ if its free type is $j$. Make both rules additive over all $i\prec j$ and choices of distinguished arm, always evaluating types on the original view. Call the resulting quantity $R(F,E)$.

**Erasure lemma.** At every root,
$$\sum_S x^{|S|}R(F,E)\le\sum_S x^{|S|}H(F,E).$$

Fix the arm and $i\prec j$. From a set $S$ giving type $i$, choose $d$ blocked leaves of this arm whose release gives type $j$. Such a choice exists by the sorted coordinatewise comparison. Use the first choice in a fixed ordering to make a function. Delete all occupied contacts of those $d$ leaves. The resulting set $S'$ is independent, and exactly those $d$ leaves are freed in this arm because contacts meet it at most once. At most $2d$ contacts were deleted. Each other arm gains at most $2d$ free leaves, so its original and final types admit the matching used in the definition of $v$.

Given $S'$, the original free subset of the arm has at most $c_{ij}$ choices. For each newly freed leaf the deleted set includes a nonempty subset of its at most two contacts, and the choices for distinct leaves use disjoint contact sets. The total relative weight for one leaf is at most $2x+x^2$, even if some choices are incompatible. These data reconstruct $S$. Thus the preimages contribute at most $x^{|S'|}c_{ij}U^d v_{ij,b'}$ after weighting by $g_{ij,b}$. Summing proves the lemma.

## 3. Balls with chords or at most four triples

The exact checks give $R(F,E)>0$ on all 5,194 view orbits other than the all-free chordless view. If the ball has any chord, it survives whenever all leaves are free, so every term is positive.

For chordless views let $R_0,R_1,R_2$ be the values for signatures $(5,5,5),(4,5,5),(4,4,5)$. The checker proves
$$R_0+12\frac{x}{(1+x)^2}R_1>0,\qquad
  R_0+6\frac{x}{1+x}R_2>0.$$

Write $a,b,h$ for the numbers of single, double and triple contacts at this root. If $h\le4$, then $a+2b=24-3h\ge12$. Let $W>0$ be the total exterior weight with no contact occupied. For any one contact $y$ of multiplicity $k\in\{1,2\}$, start from those sets, remove all occupied neighbors of $y$, and insert $y$. For each image the preimages differ, after removing $y$, only on at most $3-k$ exterior neighbors. The image weight sum is at least $xW/(1+x)^{3-k}$. Images for distinct $y$ are disjoint, since the only occupied contact is $y$. A single produces $R_1$, a double $R_2$. Thus the weighted sum of $R$ is at least
$$W\left(R_0+a\frac{x}{(1+x)^2}R_1+b\frac{x}{1+x}R_2\right)>0.$$
Indeed the two positive terms being added per single and per double are each greater than $-R_0/12$ and $-2R_0/12$ respectively if $R_0<0$. If $R_0\ge0$, at least one positive term occurs. The erasure lemma concludes this case.

## 4. Chordless balls with five, six or seven triples

In this case use $H$ directly. Let $\mathcal T$ be the collection of triples, viewed as subsets of the leaf set $L$. Every triple contact has no exterior neighbors. Delete these contacts from the exterior graph temporarily. For $S$ in the remaining exterior graph, let $D$ be the union of the leaves touched by its occupied contacts. The weight over all ways of restoring the triple contacts gives the contribution $x^{|S|}K(D)$, where
$$K(D)=\sum_{J\subseteq\mathcal T}x^{|J|}H\!\left(L\setminus\left(D\cup\bigcup_{e\in J}e\right)\right).$$
In particular this averaging is exact even when the triples share leaves.

Let $L_*$ be the set of leaves belonging to fewer than two triples. Then $D\subseteq L_*$. The checker proves $K(D)>0$ for every nonempty subset of $L_*$, separately for every orbit of triple systems of the relevant sizes. Let $\mathcal C$ be the remaining contacts, recorded as a multiset of singleton and doubleton leaf sets. The other checked inequality for every possible completion is
$$K(\varnothing)+\sum_{e\in\mathcal C}\frac{x}{(1+x)^{3-|e|}}K(e)>0.$$
Apply the same insertion argument as in Section 3 in the remaining exterior graph. The no-contact mass is positive, each image with one occupied contact contributes its positive $K(e)$, and all unused terms have nonempty $D$. This proves strict positivity without any erasure adjustment. Combining the cases with the transport identity proves the theorem, including its equality statement.

## 5. Finite enumerations

**Views.** In `geometry.py` the 56 signatures specify free masks up to tree symmetries. Permuting the three arms and independently swapping sibling branches at nine binary splits gives 3,072 leaf permutations. For each representative mask, the checker starts with no chords, adds every possible free-leaf edge with spare degree at both ends and current distance at least six, and keeps one representative per orbit under the mask stabilizer. This is exhaustive by induction, since deleting any chord preserves legality and the insertion test is invariant under the stabilizer. The distance rule excludes exactly the too-short cycles created by the new edge. This gives 5,139 chorded views in addition to the 56 chordless ones.

**Contacts.** In `contacts.py` start with the chordless tree. Add each triple meeting one leaf of each arm with spare degree, requiring pairwise prior distances at least five. A new short cycle through the added vertex would use two incident edges, so this is necessary and sufficient. The updated distance between two leaves is the minimum of the old distance and two plus the sum of their distances to the inserted subset. The same deletion induction, now using all tree symmetries, gives the orbit counts
$$1,1,5,8,20,7,4,1,1\qquad(h=0,\ldots,8).$$
For $h=5,6,7$ add double contacts in increasing lexicographic order, applying the same degree and distance rules. Repeated doubletons would create a 4-cycle. Any legal collection works in sorted order since deleting other contacts cannot decrease a distance. Fill every unused incidence by a singleton, allowing repeated singletons. Any further edges among the exterior vertices are immaterial to these necessary tests. This gives 2,908 nonempty mask checks and 495 completion checks across these three values of $h$.

**Inner sums.** For each signature of occupied leaves, `inner` in `check.py` enumerates how many parents are occupied per arm, using binomial multiplicities among the parents with no occupied leaf. An occupied root forces all children vacant. A vacant root allows child occupancy just in arms with no occupied parent. For the edge transport all children and the root must be vacant and no parent in the selected arm may be occupied. The first code counts the occupied parents under the other two children, and the second is the occupied leaf type of that arm. Each inner polynomial has degree at most 16 since any occupied parent excludes two leaves. The function `make_basis` applies these sums separately to each of the 17 coefficients $A,1,\phi_{ij}$. For a chorded view, allowed occupied leaf subsets are counted by signature via inclusion-exclusion on vacancy of the endpoints of each chord.

## 6. Certificate specification

The file `interval.json` contains 29 records defining 28 adjacent intervals. Each record contains an integer $a$, a vector of 15 integers in lexicographic order of $i<j$, and a sparse list of rows $(i,j,b_1,b_2,z)$ for $g_{ij,b}$ with sorted $b=(b_1,b_2)$. The abscissa is $a/512$. Divide parameter values by $10^{14}$. Unlisted $g$ values are zero. At each endpoint $v_{ij,b'}$ is the maximum of the $g_{ij,b}$ allowed by the matching rule. Thus the whole correction can be stored at an endpoint as five signed coefficients of $1,U,\ldots,U^4$ per signature. This is done in `transfer`.

For consecutive endpoints $l,r$ take $x=(l+rt)/(1+t)$ with $0\le t\le\infty$. For an endpoint parameter $w$ use
$$w(x)=\frac{(1+x)^m}{1+t}
\left(\frac{w(l)}{(1+l)^m}+t\frac{w(r)}{(1+r)^m}\right),$$
with $m=2$ for transport and $m=8$ for both $g$ and $v$. This preserves nonnegativity and all required comparisons between $g$ and $v$. The correction uses the actual $U(x)$ after interpolation.

The verification uses integer polynomials in $t$. Write $P=a+bt$, $Q=512(1+t)$ for consecutive recorded integers $a,b$, so $x=P/Q$. With
$$E_*=10^{14}(512+a)^8(512+b)^8(1+t)Q^8,$$
the interpolated parameters multiplied by $E_*$ are polynomials with integer coefficients. The common positive factor used to clear $H$ and $R$ is
$$30Q^{15}Z_T(P/Q)\,E_*\,Q^{16}.$$
Both resulting polynomials have degree at most 40. For the two insertion tests of Section 3 multiply also by $(P+Q)^2$. For Section 4 multiply by $Q^h$ and for the completion test by $(P+Q)^2$ as well. The checker requires every coefficient through the full degree bound to be strictly positive. This proves positivity on the entire closed interval since the top coefficient controls the limit at $t=\infty$ after dividing by the positive clearing factors.

To accelerate integer linear combinations, `packer` encodes a coefficient vector as its polynomial evaluated at $B=2^k$. For the chord test the nonnegative weights sum to at most $4096+1$ including the correction. For a triple sum they total $2^h$. The radix is chosen so that the absolute value of each resulting coefficient plus one is strictly less than $B/2$. Subtracting $1+B+\cdots+B^{n-1}$ reduces strict positivity to nonnegativity of all $n$ digits. If there is a first negative coefficient after subtraction, its lower neighbors require no borrow and its base-$B$ digit has high bit set. If all are nonnegative no high bit is set. This proves the exactness of the bit test.

The numerical search that suggested the data has no role in the sign proof. One can search at a fixed activity by varying the 15 transport values and the nonnegative $g,v$ values subject to the matching comparisons. Minimize a common additive change in $A$ subject to the weak versions of the displayed local inequalities. A negative optimum supplies room for rational rounding and interpolation. The independent mathematical conclusion uses only the supplied integers and the verified inequalities.

## 7. Additional checks

Run `python3 geometry_audit.py` to check the catalogs using direct adjacency lists and breadth-first search. The audit expands the symmetry orbits, checks disjointness and closure under every legal insertion, and compares all completions to an independent recursion that fills the first unassigned incidence. It covers 43,681 labeled triple systems and 11,171,072 labeled views. It recomputes the allowed occupied-leaf histograms using bitsets and the endpoint erasure bounds by literal mask inclusion. Run `python3 arithmetic.py` with `audit.py` present to cross-check the inner sums by spin enumeration and recompute the packed sign tests by direct coefficient arithmetic.
