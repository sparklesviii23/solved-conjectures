# Long occupied and empty runs against arbitrary binary rivals

Partial result concerning Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. As in dec14-caterpillar-contacts.md, work in the binary class: each site of the nonleaf spine \(0,\ldots,M\) carries either zero or one pendant leaf, with both ends carrying one. A site carrying a leaf is occupied. Lengths of runs mean numbers of consecutive occupied sites, and gaps count empty sites.

**Theorem.** Suppose one binary tree T has at least two runs, endpoint run lengths \(u\ge v\ge2\), and all its interior runs and gaps have length at least \(K=20u+1\). Then it is distinguished from **every binary rival**, without any hypothesis on rival endpoint lengths, run lengths, spacings or number of runs. In particular all run lengths and gap lengths are unbounded, arbitrarily different, and may be adjacent integers. There is no dependence on the number of clusters. The same holds against every subcubic caterpillar by dec14-caterpillar-binary.md §1. This does not resolve the full conjecture.

## 1. Two coordinates for the same switch

Let L count the occupied sites. Call an ordinal \(i\in[1,L-1]\) a boundary if the \(i\)-th and \((i+1)\)-st occupied sites are not consecutive on the spine. The boundary set \(\mathcal B\) measured from the left consists exactly of the successive partial sums of run lengths excluding the total. From the right it is \(L-\mathcal B\). The **multiset**
\[
                  \mathcal B\ \uplus\ (L-\mathcal B)                      \tag{1}
\]
is known, by the paired contact signature in dec14-caterpillar-binary.md §2; in particular a middle boundary contributes twice there. Each of the two original sets has successive elements at least K apart. Hence any interval of ordinals of diameter less than K contains at most **two** boundaries, counted with multiplicity, even after changing to any rival with the same invariant.

Suppose a nonisomorphic rival exists. By dec14-caterpillar-contacts.md §1, M,L agree, the first asymmetric position h seen from both ends of either tree is common, and after orientation aligning this asymmetry the first difference between trees at either end is at k where
\(h<k,\ k+h<M/2\).
Each tree occupies k from just one end, and the ends are opposite. Assume first that \(u>v\). Here \(h=v\). The shorter endpoint length on the rival is v. If \(v<k<u\), the rival must end the longer endpoint run at length k, but (1) has no such element. At \(k=u\) and thereafter until the first interior run from an end, both original wings are empty, so cannot host a first difference either. More precisely if the tree has only its two end runs, the region between them is empty and they force equality. Otherwise \(k>K\) and the endpoint lengths coincide. These arguments also hold for \(v=1\).

Orient both trees with the original tree T positive at k on its **left**, even if this puts the short run there. Write d,e for the endpoint lengths of T from the left and right, so \(\{d,e\}=\{u,v\}\). Let a be the generating polynomial in X of the occupied interior sites of T, \(b=X^M a(1/X)\); use a prime for the rival. Put
\[
 R=1+X+\dots+X^M,\quad P=R+a,\quad Q=R+b,\quad
 G=X^{-k}(a-a'),\quad F=X^{-k}(b'-b).
\]
Both G and F start with 1. Set \(J=16u+1\). We have \(k+J<M-u\) since \(2k<M\) and \(k>K\), so all our windows exclude both endpoint runs.

By the variance congruences, at \(X=-p,\ p=2,3\), \(PQ-P'Q'=X^k(Q'G-PF)\) vanishes modulo \(p^M\). Write \(L_i=1+X-X^i\) even for \(i=1\). Through degree \(J-1\), \((1-X)Q'=L_e\) and \((1-X)P=L_d\). In this window the original left occupancy at \(k+j\) is nonincreasing, and the original right occupancy nondecreasing: each list can change at most once. As a result neither F nor G can have a negative digit followed by a positive digit. Every digit of \(L_eG,L_dF\) lies in \([-3,2]\): three positive contributions would violate this order. Thus
\[
                        L_eG=L_dF\bmod X^J                              \tag{2}
\]
over the integers. Any first mismatch would be divisible by six, impossible from the digit bounds. Notice that no spacing assumption was needed on the rival.

## 2. A forbidden short boundary transfer

Inside any J-site window in either rival wing there are at most three occupied intervals. Otherwise there would be at least three boundaries among J consecutive ordinals, violating (1). Hence in the window the rival occupancy changes at most six times, and the original at most once on each wing. The shifts below J of \((1-X)G,(1-X)F\) together therefore include the constant 0 and at most 14 further positions. List these in order and append J. Some jump exceeds u, since \(J>15u\). Retain just the shifts before this jump, obtaining \(G_*,F_*\), so that (2) gives
\[
                         L_eG_*=L_dF_*                                  \tag{3}
\]
as an exact polynomial identity. Indeed multiplication cannot bridge the jump, and the degrees of the retained products are below J.

Suppose \(d\ge2\). There is a real \(\beta>1\) solving \(L_d(\beta)=0\), and it is not a root of \(L_e\) as \(d\ne e\). Thus \(G_*(\beta)=0\). This is impossible:

* If the original left run persists throughout the window, the local digits of G are 0 and 1, starting with 1. Every prefix of \((1-X)G\) is nonzero at \(\beta\). For a prefix ending at r, if the last occupancy difference is 0 the value is \((1-\beta)\sum_{i=0}^r G_i\beta^i<0\). If it is 1 the value is \(1+(\beta-1)\sum_{i=0}^{r-1}(1-G_i)\beta^i>0\).
* Otherwise let r be the remaining length of this run including the site at k, with \(1\le r<J\). It must have begun before k since its full length is at least K. Write q for the number of occupied sites before k on this wing, common to the two trees. The rival has a boundary at q, since it too occupies \(k-1\) but not k. The original has a boundary at \(q+r\). By (1), the **only possible** further rival boundary on this wing in \((q,q+J]\) is \(q+r\), once. Thus in the window the rival can start a new run at some offset \(t>0\) and, if it ends in the window, that run has precisely length r. There can be at most one subsequent start, at \(s>t+r\), without a further end. Consequently \((1-X)G\) through degree \(J-1\) is given by
\[
                  1-X^r-X^t+X^{t+r}-X^s,                              \tag{4}
\]
with absent starts and their consequences omitted, and exponents clipped by the window. A prefix before \(t+r\) is either 1 or strictly negative at \(\beta\). A prefix including \(t+r\) but not s has value \((1-\beta^r)(1-\beta^t)>0\); including s makes this negative again since \(\beta^s>\beta^{r+t}\).

This proves the unequal case. It proves also the same conclusion for \(v=1\) unless the first switch puts the original extra site on its short-end wing. The proof uses only the paired ordinal cut data and the two variance congruences.


## 3. Equal endpoint lengths: a necessary interval on each side

Let \(u=v\ge2\), and retain \(K=20u+1,\ J=16u+1\). Let T be original, with only it required to meet the long-run and long-gap bounds. The contacts result applies as before: both trees have a common first asymmetric position h, a first disagreement at k, and \(e=h+k<M/2\). In particular \(h>K\) since the first occupied positions following the two endpoint runs lie beyond K. All windows of J sites starting at \(h,k,e\) from either end are outside both caps. The rival agrees at every position before k from either end, so has the same endpoint lengths.

First \(k-h\ge K\). Otherwise orient T as positive from the left at h. The two lists either were both vacant at \(h-1\), in which case the left stays occupied through k, or were both occupied, in which case the right stays vacant through k. Thus T must be positive on the left at k as well, with left occupied throughout \([h,k]\); at k the rival puts the occupied site on the right. If p is the common number occupied before h from either end, there is a rival left boundary at \(p+(k-h)\), no such original left boundary, and no such original right boundary: the next possible right boundary after p is at least \(p+K\). This contradicts (1). In particular the original left minus right occupancy from h through \(h+J-1\), with initial sign normalized to positive, is a single initial interval of ones. One of the two lists is constant on this range; the other changes at most once.

Now orient with T positive at k on the left, not necessarily the same end as at h. Write A,B for the original left and right occupancies starting at k, and \(A',B'\) for the rival lists. The contacts result gives agreement of the sums up to e, hence in this window of J sites (offsets \(0,\ldots,J-1\))
\[
                         G=A-A'=B'-B.
\]
Here \(A(0)=B'(0)=1,\ A'(0)=B(0)=0\). Let q,p denote numbers occupied strictly before k, from the left and right respectively, common to both candidates. Write r for the length of the initial occupied interval in A, clipped to J. The original left boundary list agrees with the rival strictly below q, and has no element in \((q,q+r)\). At q the original boundary is absent if \(k-1\) was occupied from the left, and otherwise present on both lists. On the right the boundary lists agree below p. The original right list has no boundary in \((p,p+J]\) since the first run after k must have length at least K if it ends before the far endpoint. At p the original right boundary can be lost to the rival only if \(k-1\) was occupied on that wing.

**Claim:** G is also a single initial interval of ones. For a negative digit we would need A to end before J and B to start before J. Thus at \(k-1\) the original was occupied on the left and vacant on the right. The rival has a left boundary at q, absent on the original left, requiring a new original right boundary there, so \(q\ge p+K\) (or the compensating boundary does not exist). The rival right run starting at k has also ended, at ordinal \(p+y\) with \(1\le y<J\). The original right has no such boundary, and the original and rival left lists still agree below q, a contradiction.

Suppose instead the first positive interval lasts to offset \(t-1\) and a positive digit returns for the first time at offset j, \(0<t<j<J\). A stays occupied and B stays vacant through j. During \([t,j)\) the rival is occupied only on the left; in \([0,t)\) and at j, only on the right. Thus there are two new rival boundaries
\[
                        q+j-t \quad\text{and}\quad p+t
\]
from left and right respectively. The first requires an original-only right boundary at \(q+j-t=p\) or \(q+j-t\ge p+K\); the second requires an original-only left boundary at \(p+t>q+j\). To see the latter inequality, below q there is agreement while the original left stays occupied through j, and at q a boundary cannot be lost (even if k begins a run there, the rival also has a break after q). The two requirements are incompatible. This proves the claim.

## 4. Two signed carries

Let \(F=\sigma X^{-h}(a'-b)\) with \(\sigma=\pm1\) chosen for constant term 1, and
\(D=\sigma X^{-e}(P+Q-P'-Q')\). Put \(G=X^{-k}(a-a')\) as before. The last section shows F and G, through the length-J windows, are positive intervals of lengths \(a_0,b_0\) starting at zero; use \(a_0\le b_0\) by interchanging these two lengths. D has digits between \(-2\) and 2. Its total variation, including the first jump from 0, is at most 10: each original wing changes at most once from offset \(-1\) through \(J-1\) at e; each rival wing changes at most four times. Indeed five alternating transitions would exhibit three successive ordinal run boundaries in fewer than K ordinals. Count either three ends, or two complete occupied runs and the boundary before them, using the fact that the previous end run has already occurred. The constant jump uses the sum agreement before e.

Since
\[
 PQ-P'Q'=(P-P')(Q-P')+P'(P+Q-P'-Q'),
\]
the congruences, after multiplying by \(1-X\), give
\[
 (1+X-X^u)D=T,\qquad T_j=[0\le j<a_0]-[b_0\le j<b_0+a_0]             \tag{5}
\]
at \(X=-p\) modulo \(p^J\) for \(p=2,3\). These are numerical congruences, not a formal identity: T represents \((1-X)FG\) through degree \(J-1\). Here \(e+J<M\).

The following elementary digit check proves (5) impossible. Start with carries \(c_2=c_3=0\) and read from position j=0. With \(z=T_j-D_{j-1}+D_{j-u}\), taking negative positions as zero, the new digit must obey
\[
  D_j\equiv z+c_p\pmod p,\qquad
  c_p^{\rm new}=-(c_p+z-D_j)/p .
\]
Indeed the carry represents the discrepancy T minus the left side from earlier positions divided by \((-p)^j\). There is at most one digit in \([-2,2]\); check whether it exists and respects the variation budget. The companion dec14-caterpillar-cut.py checks all possibilities as follows:

1. For \(2\le u<32\), the first \(6u+1\) positions suffice; clip both lengths to this. There are 191,955 tests.
2. Let \(u\ge32\). Since D starts \(1,0,1,0,\dots\) throughout the positive part up to j=u, the shorter length satisfies \(a_0\le10\). If odd and \(b_0\ge12\), D alternates \(-1,1\) from \(a_0\) through 11, already too much variation. Hence either \(b_0\le11\) or \(a_0\) is even. In the former case at least one length must again be even: otherwise at \(j=a_0+b_0-1\) the alternating convolution of T with \((1+X)^{-1}\) has magnitude 2 and alternates thereafter through \(u-1\), exceeding the budget. More explicitly all digits before u are given by this convolution exactly, since each alternating interval sum has magnitude at most 1. Denote the even length at most 10 by c and the other by d.
3. For \(d\le11\), T is supported in positions \(0,\ldots,20\). Use three consecutive *windows* of 24 positions starting at \(0,u,2u\). Each surviving window ends with its last digit and both carries zero, as checked by the script; thus all the intervening positions have digit and carries zero by the same recurrence. The windows are consequently independent of u, so using 32 in the script represents every such u. No pattern out of 55 survives the third window.
4. If \(d\ge12\), then \(c=a_0\). For \(j<u\) we have \(D_j=B_j-B_{j-d}\) with \(B_i=[0\le i<c,\ i\text{ even}]\), and carries zero. The 12 positions starting at u therefore have \(D_{u-1}=-B_{-1-v}\) as preceding digit and \(D_j=B_j\) as delayed inputs for \(0\le j<12\), where \(v=d-u\). The T inputs at \(u+j\) are \(-[v\le j<v+c]\). These data are unchanged on clipping v to \([-11,12]\). Even allowing a **fresh** cost budget of ten, none of the 120 patterns survives.

This proves the equal case. The arithmetic check needs only standard Python with assertions enabled. It is a finite part of the argument; no upper bound on actual tree size has been assumed.
