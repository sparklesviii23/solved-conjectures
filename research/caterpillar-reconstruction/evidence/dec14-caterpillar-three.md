# Any collision requires at least three independent small relations

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. For \(m\ge6\) only \(F=P_T(q,1)\) is used. For \(m\le5\) the earlier definitive exclusion uses the full \(P_T(q,t)\). No claim of a general resolution. Proof prerequisites: dec14-caterpillar-five.md, dec14-caterpillar-flags.md and dec14-caterpillar-flagpair.md, with their dependencies. Exact finite replay: dec14-caterpillar-three.py, Python 3.8+ standard library, run without -O.

Use the notation of flags: m nonleaf sites, \(b_i=\deg(v_i)-1\), \(R=8\cdot3^{m-1}\), \(D=R(15m+8R)\). If two nonisomorphic caterpillars have equal \(P_T(q,t)\) (or just equal F when \(m\ge6\)), then for either profile the space
\[
 V=\operatorname{span}_{\mathbb Q}\{\mathbf1_I-\mathbf1_J:I,J\text{ independent on the path},
                \ |b(I)-b(J)|\le4D\}
\]
has rank
\[
                    r\ge \max\{3,\lceil\log_3(m+1)\rceil\}.
\]
The independent sets here may be empty. In particular necessity of three independent relations has no restriction on m or on the leaf counts. No hypothesis on the rival is needed.

By the five-site theorem, \(m\ge6\). By flagpair §3, \(m\le3^r-1\). Thus for the whole theorem the only cases still to exclude are \(m=6,7,8\) and \(r=2\). This is a finite set of **signature patterns**, not a bound on the size of the two trees.

## 1. Complete basis enumeration

Choose two linearly independent generator rows for V. Each entry is in \(\{-1,0,1\}\); consecutive entries in either row have product at most zero, because its positive and negative supports are each independent. Conversely each such row is a difference of two independent-set indicators. We ignore the load-discrepancy bound when enumerating, so this step can only enlarge the candidate list.

By flags §4 the first and last columns cannot be visible: a visible endpoint already forces isomorphism. Thus the first column is nonzero, and by row interchange and independent row negation we may normalize it to \((1,0)\) or \((1,1)\). The function possible(m) in the script lists exactly these signed column strings satisfying the consecutive-entry constraint, pruning those with either endpoint visible or a visible site adjacent to anything other than a singleton nonzero class (flagpair). Visibility here means a zero column or a column whose nonzero class up to sign has at least three sites.

Discard rank less than two by requiring an independent second pivot column. Choose the first column p and such a column q, preferring determinant of absolute value one. If the absolute determinant is two and no unit determinant with p exists, every column is zero or up to sign one of \((1,1),(1,-1)\), so these two columns still form an integral basis for all the columns. For each nonpivot j set the j coordinate of an observable load vector to one, all other nonpivot coordinates to zero, and solve the two equations on p and q by Cramer's rule to annihilate the two generator rows. The obtained \(m-2\) vectors form an integral-valued rational basis U of \(V^\perp\). The script deduplicates identical basis lists; keeping multiple bases for a subspace is harmless.

## 2. Exact test for possible rival maps

By flags §1 each \(w\in U\) transports to \(z=Tw\) on the rival, with integral entries, the same total and the same distribution of the color sums at \(q=1\). In particular the minimum and maximum independent-set sums coincide: every independent set, including the empty one, is realized as the entire class of one color. Also for all pairs \(w,v\in U\)
\[
      w^\top C v=(Tw)^\top C(Tv),\qquad
      C_{ij}=(-1)^{|i-j|}3^{m-1-|i-j|},
\]
by the uniform path covariance identity, scaled by \(3^{m-1}\).

The code make(m) enumerates the possible rival z for each basis vector w using only its total, these minimum and maximum sums and its self-pairing. Specifically for prescribed bounds L,H, let lo,hi be the min and max independent sums of the prefix so far and a,b those of the prefix with its last position dropped (initially all zero). A new integer entry x gives extrema \(\min(lo,a+x),\max(hi,b+x)\), by separating subsets containing the new position from the others. All prefix extrema must stay in \([L,H]\), hence exactly \(L-a\le x\le H-b\) is explored. At completion the exact extrema, total, and quadratic form are checked. The quadratic update is \(x(2\sum_{j<i}C_{ij}z_j+C_{ii}x)\). No other restriction is used in this enumeration.

For each ordered basis list, recur then tries every such choice for successive images, retaining precisely all cross-pairings with preceding choices; ordering the basis by increasing candidate count affects no constraints. In every case exactly two image lists remain: the original vectors, or their simultaneous coordinate reversal. Reflect the rival if needed. Thus w transports to w itself throughout the observable space, and the exact refined equality of flags §1 holds with the same w on the two paths.

## 3. The first derivative forces the entire unknown load vector

Group all colorings by the vector of basis loads at color zero. If its class is \(I\), its group tag is \((w(I):w\in U)\). For one coloring X the logarithmic derivative of its weight at \(q=1\) is
\[
       \sum_i X_i +\sum_i \ell_i(6-X_i)/3,\qquad
       \ell_i=b_i-1+[i\text{ an endpoint}].
\]
The weight itself at one is the same \(3^{\sum\ell_i}\) for both paths, whose total leaf counts agree. For fixed I and any \(i\notin I\), the three other colors have equal probabilities by symmetry, so the mean of \(X_i\) is two. For \(i\in I\) it is zero. Thus the difference of average logarithmic derivatives at fixed I is exactly \((2/3)\sum_{i\in I}(b_i-b'_i)\), since the totals agree.

There are \(K(I)=3^c 2^{m-|I|-c}\) path colorings with prescribed zero class I, with \(c=|I|+1-[0\in I]-[m-1\in I]\) components in the complement. This is the product of the three-coloring counts of the remaining path segments. Equality of the refined polynomials and differentiation force \(b-b'\) to be orthogonal to every row
\[
        \sum_{I:\, (w(I))=\text{tag}} K(I)\mathbf1_I .
\]
The empty I can be omitted because its row contribution is zero. The function minors constructs these rows and finds column rank m modulo the prime 1009 by forward elimination, hence rank m over the rationals. The two profiles therefore coincide. The finite result printed by the script is:

    6 512 all forced up to reversal and full derivative rank
    7 744 all forced up to reversal and full derivative rank
    8 316 all forced up to reversal and full derivative rank

## 4. Counting consequence

For \(m\ge6\), at fixed total \(B=\sum b_i\ge m\), the fraction of ordered positive profiles possibly having a nonisomorphic rival is at most
\[
 \min\left(1,\quad
  27^m(8D+1)^3
  \frac{(m-1)(m-2)(m-3)}{(B-1)(B-2)(B-3)}\right).
\]
Indeed choose three independent rows in at most \(27^m\) ways. If adjoining the all-ones row gives rank four, fix all coordinates except those of an invertible four-column minor. There are at most \(\binom{B-4}{m-4}\) choices leaving at least four units, and at most \((8D+1)^3\) possible triples of relation values. Each determines the four remaining entries uniquely. Divide by \(\binom{B-1}{m-1}\). If the all-ones row lies in the span of the three rows, every coefficient expressing it has absolute value at most six, by a three-column minor and the determinant formula. Then \(B\le72D\), when the displayed upper bound is already one. In particular the exceptional count is \(O_m(B^{m-4})\) and the exceptional proportion \(O_m(B^{-3})\) for fixed m.
