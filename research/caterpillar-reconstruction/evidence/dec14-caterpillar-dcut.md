# Isolated bare sites: a local reconstruction criterion with no count threshold

Partial result for Bingham et al. Conjecture 6.1, arXiv:2610.31785v1. A binary caterpillar has at most one pendant leaf at each site of its nonleaf spine \(0,\ldots,M\); both ends are occupied. A bare site is a spine vertex carrying no pendant leaf.

**Theorem.** Let T be binary with at least one bare site. Let u be the smaller of the two distances from the ends to the nearest bare site. Suppose
* the distance between consecutive bare sites is always at least \(u+3\);
* either \(u\ge2\), or the two end distances are different.

Then the full \(P(q,t)\) of T distinguishes it from **every subcubic caterpillar**, without any rival spacing hypothesis. There is no bound on the number of bare sites and no requirement that physical spacings belong to specified arithmetic progressions. For example, if one end distance is 2, the other is at least 2 and every two consecutive bare sites are at distance at least 5, all lengths and counts thereafter are arbitrary. This argument does not cover high-degree rivals, or when both end distances are 1. See also the different arbitrary-rival result in dec14-caterpillar-dark.md.

## 1. Two signatures and the first conflict

By dec14-caterpillar-binary.md §1, a nonisomorphic subcubic rival with a degree-three spine endpoint is already excluded. So the rival may be assumed binary. The number L of occupied sites, M, and hence \(r=M+1-L\), the number of bare sites, are known. Number the L occupied sites from one end starting at 1. Record label i when there are any bare sites between occupied sites i and \(i+1\). The multiset of labels read from **both** ends is known by the mod-nine result of dec14-caterpillar-binary.md §2. The target has r such labels per wing since its bare sites are isolated. Thus the rival also has r labels per wing and all its bare sites are isolated.

A wing is one of the two orientations read from an end, always using the whole spine. A label i on a wing with n earlier labels represents the bare site at physical distance \(i+n\). On each target wing the distance of successive labels is at least \(u+2\) in ordinal coordinates. Consequently each ordinal window \([i,i+u+1]\) contains at most two labels of the two-wing multiset together. No spacing property on either individual rival wing is assumed.

Let \(a(x)\) and \(b(x)=x^M a(1/x)\) be the two physical bare-site polynomials of T (coefficient 1 at a bare site, zero otherwise). Use primes for the rival. Put
\[
     R(x)=(1+x)(1-x^M)/(1-x),\qquad P=R-a,\quad Q=R-b .
\]
The two variance congruences in binary.md §1 give
\[
          C=PQ-P'Q'\equiv0\pmod{p^M}\quad\text{at }x=-p,\ p=2,3.       \tag{1}
\]
In particular after dividing out a common initial power \(x^j\), any first coefficient before degree \(M-j\) must be divisible by six.

Suppose a nonisomorphic collision exists. Align the words on their first asymmetric ordinal, meaning the first label occurring on just one wing. If there is none, the label lists are already forced. Let h be the physical position of this asymmetric label, the same in both words. Let f be the first subsequent ordinal label whose assigned side differs between the words; it exists by nonisomorphism. The two lists on each side agree before f. The first differing sites of \(P,P'\) have position k on the left, and \(Q-P'\) first differs at h. Both have coefficients of magnitude one there. The identity
\[
          C=(P-P')(Q-P')+P'(P+Q-P'-Q')                              \tag{2}
\]
shows that the first nonzero coefficient of the sum difference, if \(h+k<M\), is at \(h+k\). Indeed its first coefficient has magnitude at most two, hence is a 3-adic unit, and the product has exact valuation \(h+k\) at \(-3\). Otherwise the sum difference vanishes. In the latter case both \(P-P'\) and \(Q-P'\) are antisymmetric under reflection, so h and k would both be strictly below \(M/2\), impossible.

We describe the first difference of sums also in ordinal coordinates. Before a label i, count the earlier labels on the two wings, as an unordered pair. As long as these counts agree between the candidates, the next counts and the current unordered physical sites agree unless a singleton label chooses a wing of **different count** on the two words. At the first such event, with \(A<B\) earlier labels on the two wings, the smallest possible new physical position \(i+A\) is occupied by a bare site in only one word. No later label can contribute there, and all earlier label contributions canceled. Thus the sum difference starts at \(i+A\). This event must exist, by the previous paragraph. In particular it cannot occur at f: it would give \(i+A\le k\). Hence f has equal entering counts on the two wings, and is at physical distance k on either side. We have
\[
              h<k,\qquad e:=i+A=h+k\le M/2.
\]
The inequality follows from reflection of the sum difference. Also \(k-h\ge u+3\): between the first asymmetry and f, the other wing has had to catch up to equal counts. Whichever wing of T bears f, it therefore has an earlier bare site at distance at least h, so the claimed bound follows from the assumed physical spacing.

All comparisons below are through degree \(u+1\) inclusive after removing the indicated leading powers. We write congruences modulo \(p^{u+2}\) at \(x=-p,\ p=2,3\); (1) permits this since \(e\ge2u+3\) and \(M-e\ge e\). Reversing both words if necessary, put the bare site at k on the left wing of T. Set
\[
         G=x^{-k}(a-a'),\qquad F=x^{-k}(b'-b).
\]
By (1) we have \(Q'G\equiv P F\). The ordinal window starting at f has at most one further label, necessarily on the opposite target wing. It has positive ordinal offset j, hence physical offset j in T. In the rival this label either goes on the other wing from f (physical offset j), or the same one (physical offset \(j+1\)). All earlier labels cancel from G,F. Thus the only possibilities in the indicated window are
\[
 (G,F)=(1,1),\quad (1-x^j,1-x^j),\quad
                   (1,1-x^j+x^{j+1}).                               \tag{3}
\]
Terms beyond the window are simply truncated.

## 2. Unequal end distances

Here \(h=u\). Let d and t be the left and right first bare positions of T, in the orientation just chosen. Through degree \(u+1\),
\[
           (1-x)P=L_d,\quad (1-x)Q'=L_t,\quad
           L_c=1+x-x^c+x^{c+1}.
\]
The rival agrees near both ends. The first two cases of (3) give \(L_d\equiv L_t\), impossible since they first differ by one at exponent u. In the third case \(L_t G\equiv L_d F\) gives, after dividing by the unit \(1-x\),
\[
                      x^d-x^t+x^j L_d\equiv0 .
\]
The leading coefficient forces \(t=j=u<d\). But then the coefficient at \(u+1\) is \(1+[d=u+1]\), impossible. This also covers \(u=1\).

## 3. Equal end distances

Here \(u\ge2,\ h\ge u+(u+3)\). The two sums of bare-site counts agree before e, so the third case in (3) is impossible: it would make the sums differ already at \(k+j<e\). Thus \(G=1-x^\alpha\) in the window, with the convention that a missing term has exponent infinity. Likewise \(Q-P'\), normalized by its sign and \(x^h\), is \(1-x^\beta\): the first asymmetric label has equal entering counts on both wings, the two words agree in this window, and there is at most one other label, on the opposite wing. Also \((1-x)P'=L_u\) to the required precision.

Normalize the first sum difference in (2) by its sign and \(x^e\) to give a polynomial W with constant 1. The two leading signs of the summands in (2) must cancel by (1). Consequently
\[
              L_u W\equiv(1-x)(1-x^\alpha)(1-x^\beta).               \tag{4}
\]
Its linear coefficient comparison gives
\[
                1+W_1=-1-[\alpha=1]-[\beta=1].
\]
Indeed \(-2\le W_1\le2\), and the absolute difference of the two coefficients is at most six; more precisely \(W_1\le1\) since the word contributing \(+1\) at offset 0 cannot have a bare site on that same wing immediately afterwards. Thus the difference is at most five.

It follows that \(W_1=-2\) and \(\alpha,\beta\ge2\). The negative word uses a bare site on both wings at offset 1. At the mismatch label i its physical position was \(i+B\), so \(B-A=1\). The other label is \(i+1\) on its nearer wing; no more labels occur in the ordinal window \([i,i+u+1]\). On the positive word, the second label lies at offset 2 whether on its near wing again or on the farther one. In these statements labels before i have canceled, and a label after \(i+u+1\) cannot appear within the physical window. This proves
\[
                           W=(1-x)^2
\]
through the required degree. Dividing (4) by \(1-x\) now gives
\[
       1-x^2-x^u+2x^{u+1}-x^{u+2}
             \equiv (1-x^\alpha)(1-x^\beta).                         \tag{5}
\]
The coefficient at 2 forces exactly one exponent equal to 2 if \(u>2\), both if \(u=2\). In the former case the other exponent is forced to be u: any earlier discrepancy or failure at u has magnitude one. The coefficient at \(u+1\) is then 2 on the left and 0 on the right, violating (5). This rules out the equal case and proves the theorem.

The companion dec14-caterpillar-dcut.py checks the short-polynomial alternatives independently on representatives; these checks are not a finite cutoff in the proof.
