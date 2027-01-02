# Tutte–Coxeter occupancy through activity 539/500

**Computer-assisted theorem.** For every nonempty finite simple cubic graph $G$ of girth at least seven, and $1\le x\le 539/500=1.078$, the hard-core occupancy fraction satisfies
$$\alpha_G(x)\le\alpha_T(x),$$
where $T$ is the Tutte–Coxeter graph. Equality holds precisely when every component is isomorphic to $T$.

This gives part of the proposed interval. The argument does not decide $539/500<x\le4$. No priority claim is intended. The starting point is [P. Graham, Hexagon 2612.03373v1](https://hexagonmath.org/pdf/2612.03373v1), especially Sections 2–4 and Appendix A. Two refinements used here are a capacity bound that accounts for visible leaf chords and an insertion involving both a single and a triple contact. The certificate is specific to the interval in this theorem. At $x=1.079$ its corrected local slack for the chordless signature $(0,0,5)$ is already strictly negative, as the checker verifies separately. This identifies a limitation of the certificate and gives no graph counterexample.

## How to verify

Run `python3 check.py` here with Python 3.10+ and assertions enabled. The optional command `python3 audit.py` cross-checks the inner sums using 1,024 spin assignments per signature and verifies the polynomial transformation against the binomial formula. Only standard library modules are used. The files `geometry.py` and `dual.json` must accompany the checker. The checker verifies the finite combinatorial and polynomial claims with integers. The reduction from arbitrary graphs to those checks is a mathematical argument given below. This is not a formalization in a proof assistant.

## Transport

Write $Z_G=\sum_I x^{|I|}$ over independent sets, $M_G=xZ'_G$ and $\alpha_G=M_G/(|V(G)|Z_G)$. Take $T$ to be the incidence graph of pairs and perfect matchings on six symbols. Each vertex has three neighbors. It has no 4-cycle because two distinct pairs occur together in at most one matching. A 6-cycle would require three pairwise disjoint pairs, forcing all three matchings on the cycle to be the same. Bipartiteness then gives girth at least eight. The checker computes $Z_T$ by choosing a subset of pairs and freely selecting among all untouched matchings.

The radius-three ball at root $v$ consists of a 22-vertex tree and possible chords between leaves of distinct arms. A repeated vertex or additional inner edge would create a cycle of length at most six. Number the twelve leaves in tree order from zero. The leaf parent index is $\lfloor i/2\rfloor$ and the arm index is $\lfloor i/4\rfloor$. For a subset of leaves code each arm by its two sorted counts under the two parents. Index the pairs $(00,01,02,11,12,22)$ from 0 to 5, writing a pair without its comma. The signature is the sorted triple of arm indices.

Read the 18 integer polynomials in `dual.json` in ascending coefficient order. They are $A,B$, then fifteen $\phi_{ij}$ for $0\le i<j\le5$ in lexicographic order, then $g$. Set $\phi_{ji}=-\phi_{ij}$ and $\phi_{ii}=0$. The checker establishes
$$30Z_T A=B M_T,\qquad B>0,\qquad g\ge0.$$

For an oriented edge $vu$, use the depth-two binary trees rooted at $v$ away from $u$ and at $u$ away from $v$. Define $\phi(v,u;I)=0$ unless both roots and all four children are vacant. Otherwise use $\phi_{ij}$ where $i,j$ are the respective codes of their occupied grandchildren. These trees lie in both radius-three balls and the statistic reverses sign on reversing the edge.

For an exterior independent set $S$ outside the ball let $F$ consist of leaves with no neighbor in $S$, and $E$ the chords induced on $F$. Sum over independent sets $J$ inside the ball compatible with $S$ and put
$$H(F,E)=\sum_J x^{|J|}\left(3A-3B\mathbf1_{v\in J}+\sum_{u\sim v}\phi(v,u;J)\right).$$
The sum of $x^{|S|}H$ over all roots and exterior sets is $3(|V(G)|AZ_G-BM_G)$, by the unique splitting $I=S\cup J$ and cancellation on each edge. Its sign is the sign of $\alpha_T-\alpha_G$.

## Chord-sensitive erasure

A contact is an exterior vertex adjacent to one or more leaves. No contact meets two leaves in the same arm, since that gives a cycle of length at most six. For each free leaf $i$ let
$$f_i=(1+x)^{2-\deg_E(i)}-1.$$
For an arm of free type 22 with leaves $i,i+1,i+2,i+3$ in order, put $D_a=(f_i+f_{i+1})(f_{i+2}+f_{i+3})$. With $N_{11}$ counting free arms of type 11, define
$$R(F,E)=H(F,E)+g\left(N_{11}-\sum_{a\text{ of type }22}D_a\right).$$

At each fixed root, the weighted sum of $R$ over exterior sets is at most that of $H$. Indeed, fix one arm. From each exterior set with type 11 delete all occupied contacts of this arm. The image has type 22. For a fixed image, recover a possible preimage by choosing one blocked leaf under each parent and a nonempty subset of its contacts for each of the two leaves. For a leaf $i$ the number of contacts is at most $2-\deg_E(i)$, using the chords **in the image**. Every visible chord uses a degree slot whether or not its other endpoint was free before deletion. The two sets of contacts are disjoint. Ignoring incompatibilities gives an upper bound $D_a$ for the sum of preimage weights divided by the image weight. Summing this bound over arms and multiplying by $g$ proves the assertion.

## Verified local inequalities

The checker verifies the following claims throughout the interval.

1. For all 5,194 view orbits other than the all-free chordless view, $R\ge0$. If all leaves are free and there is a chord, $R>0$.
2. In a chordless ball whose exterior leaf incidences all meet triple contacts, every possible $H$ is identically zero. This includes the all-free case.
3. For chordless views let $R_0,R_1,R_2$ be the values with signatures $(5,5,5),(4,5,5),(4,4,5)$ respectively and $Q_i$ the value with signature $(i,4,4)$. Then
$$
\begin{aligned}
(1+x)^2 R_0 +3x R_1 &>0,\\
(1+x)^2 R_0 +2x(1+x) R_2 &>0,\\
(1+x)^2 R_0 +xR_1+x(1+x) R_2+6x^2 Q_i &>0\qquad(i=2,3).
\end{aligned}
$$

## Repaying the all-free deficit

If the ball has a chord, the exceptional view never occurs. The empty exterior set gives strict positivity. For a chordless ball with only triple contacts use claim 2 directly on $H$. Otherwise let $a,b,c$ count the single, double and triple contacts. Then $a+2b+3c=24$ and $a+2b>0$. Let $W>0$ be the weight sum for exterior sets occupying no contact. These give $R_0 W$.

For a fixed single or double contact $y$ of multiplicity $k$, start from those sets, remove all occupied neighbors of $y$ and insert $y$. This produces sets with exactly one occupied contact, $y$. For any image, the preimages differ only by a subset of at most $3-k$ exterior neighbors after removing $y$. Thus the total image weight is at least $xW/(1+x)^{3-k}$. Images for distinct $y$ are disjoint. A single gives $R_1$, a double $R_2$. With three or more singles or two or more doubles we obtain strict positivity by the first or second inequality in claim 3, since all other views have nonnegative $R$.

The only remaining possibility is $(a,b,c)=(1,1,7)$ by divisibility. Let $y$ be the single. At most one triple can meet its leaf, by degree. Choose six distinct triples avoiding that leaf. For each such triple contact $z$, perform the insertion for $y$ and also insert $z$. This is allowed because all three neighbors of $z$ lie inside the ball. Each of the six image families has weight at least $x^2W/(1+x)^2$, by the same preimage bound. The occupied contacts are exactly $y,z$, so these six families are disjoint from one another and from the previous one-contact images. The blocked leaves comprise two distinct leaves in the arm of $y$ and one leaf in each other arm. Their free signature gives either $Q_2$ or $Q_3$. Taking the lesser of the two at each activity and using the last two inequalities proves strict positivity. This finishes the rootwise bound and hence the theorem's inequality.

For equality, every root must have a chordless ball whose 24 exterior incidences all meet triple contacts. Such a ball with its eight contacts forms an entire connected component, since every vertex then has degree three inside. The checker finds one orbit of such completions. A ball in $T$ is chordless, with exactly eight vertices left to receive the 24 incidences. Thus $T$ realizes the orbit. Conversely any disjoint union of copies has the same occupancy fraction.

## Details of the finite verification

* `geometry.py` enumerates 56 free signatures, each with a canonical mask. It generates the 3,072 leaf permutations of the tree and keeps the stabilizer of the mask. Starting with no chords, the code adds each possible chord on free leaves whose endpoints have spare degree and current distance at least six. It discards previously reached orbits. This is exhaustive by induction on the number of chords, since deleting any chord preserves legality and the insertion rule is invariant under the stabilizer. Distances are updated by taking the shortest of the old path and paths through the new edge in either direction.
* For saturated chordless balls, each triple must contain one leaf per arm. The code tries triples in lexicographic order at the first unfinished leaf, requiring pairwise prior distances at least five. This is necessary and sufficient since a new cycle through the added vertex uses two incident edges. Any legal completion can be added in sorted order. The 64 completions form one orbit. All subsets of their eight contacts give 13 free signatures.
* In `check.py`, `inner` fixes an occupied leaf signature. It enumerates the counts of occupied parents in each arm with binomial multiplicities. An occupied root forces all children vacant. A vacant root allows child occupancy exactly in arms with no occupied parent. For the transport term all children and the root must be vacant and there must be no occupied parent in the selected arm. The two codes are then the counts of occupied parents in the other arms and the occupied leaf code in the selected arm. The function `w` counts allowed occupied leaf subsets by signature, resolving each chord by inclusion-exclusion on vacancy of its endpoints.
* For a polynomial $P$ of degree at most $L$ the sign test checks coefficients of $(500+500t)^L P((500+539t)/(500+500t))$. Nonnegative coefficients give nonnegativity on the closed interval, including the endpoint from the leading coefficient. Strict tests require all coefficients positive. The transformation is linear, so the checker can apply it before summing the occupied signatures with their multiplicities. All polynomial work uses Python integers.
* To reconstruct the certificate, impose the 13 saturated $H=0$ equations and four additional $R=0$ equations on the following mask/chord rows. Solve the homogeneous system over rational functions, clear denominators, cancel common factors, and choose the sign giving $B>0$. The proof uses the supplied coefficients directly and requires no rank assertion.

| Free mask (decimal) | Leaf chords |
| --- | --- |
| 3524 | (2,6), (7,8) |
| 1484 | (2,6), (3,8), (7,10) |
| 1484 | (2,8), (3,10), (6,8), (7,10) |
| 1365 | none |
