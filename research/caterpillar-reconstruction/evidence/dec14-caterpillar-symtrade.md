# Symmetric endpoint runs: lowering a two-base resonance to one local trade

Partial reconstruction theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. A small finite arithmetic calculation in §§5–6 is part of the large-cap proof. Replay: dec14-caterpillar-symtrade.py (Python 3.10+, assertions on). There is no bound on the order, number of clusters or maximum interior run length. This does **not** treat arbitrary caterpillars.

Use the convention of dec14-caterpillar-runtrade.md: each site of the nonleaf spine \(0,\ldots,M\) carries either zero or one pendant leaf. A site with a pendant is occupied. Both ends are occupied. Runs are maximal intervals of occupied sites, measured by their cardinality. The gaps between runs count empty sites.

**Theorem.** Suppose both trees have at least two runs. On each tree both endpoint runs have the same length u, where \(u>6720\), and every gap between runs has at least \(1016(u+6)\) empty sites. If two nonisomorphic such trees have equal full principal specializations, then u agrees and the following local pattern must occur at the *first asymmetry* or the *first conflicting orientation* (defined in §1):

* from one end of one tree an interior run starts at that position, with length r; from one end of the other tree an interior run starts t steps later, with length s;
* \((r,t,s)\) equals \((2,u,1)\) or \((u,2,u-1)\).

In particular a common allowed set for interior run lengths need only omit at least one element from each of \(\{1,2\},\{u-1,u\}\) to get injectivity. All other lengths are completely arbitrary, even consecutive. Only the spacing between runs is bounded below. For unequal endpoint lengths the companion runtrade.md has analogous conclusions with much smaller thresholds, including two simultaneous trades if both endpoints have lengths at least two.

A second, elementary result for **every** \(u\ge2\) is in §7: arbitrary interior runs of length at least \(7u+1\) are allowed if the gaps also have length at least \(7u+1\). Thus one may combine those two results, e.g. use arbitrary endpoint lengths with larger one \(u\ge2\), all interior lengths in any common nonconsecutive subset of \([47041,\infty)\), gaps at least \(1016(u+6)\). The endpoint lengths can be recovered since for unequal ones the first asymmetry is the end of the shorter, and for equal ones the first asymmetry, if present, is later than the end of both; see §1. There is no claim about trees outside the specified classes.

## 1. The short identity from the two ends

Let \(a(X)\) sum \(X^i\) over occupied *interior* sites; \(b(X)=X^M a(1/X)\), \(P=1+\cdots+X^M+a,\ Q=1+\cdots+X^M+b\); use primes for the second tree. By dec14-caterpillar-contacts.md §1, for a putative equal nonisomorphic pair there are common oriented choices, after possible exchange, such that

* h is the first asymmetric position from the two ends of each word (occupied at left only), and k the first differing position between the two trees from either end (occupied at left only in the first and right only in the second);
* \(h<k,\ e=h+k<M/2\), and \(S=P+Q-P'-Q'\) first has nonzero coefficient at e, namely 1;
* \(C=PQ-P'Q'\) vanishes at \(X=-p\) modulo \(p^M\), for \(p=2,3\).

In particular all the endpoint runs end at the same length u in the symmetric case. Otherwise an earlier disagreement, at the smaller length, occurs at both ends. The mixed case (one tree with equal endpoint lengths and the other with unequal ones) is also impossible: both candidate endpoint lengths on the equal side are below the common h, whereas the shorter on the unequal side is h. The case of a symmetric occupied set cannot occur by that same contacts result.

We will use a window of length K, smaller than h, with gaps of length at least \(K-1\); for the main theorem take \(K=1016(u+6)+1\). Interior windows of K consecutive sites contain at most one occupied interval from each list. Put
\[
 \begin{split}
       G&=X^{-k}(a-a'),\qquad F=X^{-h}(a'-b),\qquad D=X^{-e}S,\\
       A&=(1-X)F,\qquad B=(1-X)G,\qquad Z=(1-X)D,\qquad L=1+X-X^u .
 \end{split}
\]
Here and below truncate these factors to exponents \(0,\ldots,K-1\) unless specified. From \(C=(P-P')(Q-P')+P'S\) and \((1-X)P'=L\bmod X^K\),
\[
                           A B-L Z=0\bmod p^K\quad(X=-p,\ p=2,3).           \tag{1}
\]
Indeed \(M-e>K\). Each A or B is a truncation of
\[
                           1-X^r-X^t+X^{t+s},\quad r,t\ge1,\ s\ge0,      \tag{2}
\]
because the contributing signed occupancy starts with a positive interval, followed or overlapped by one negative interval if any. For Z the constant coefficient is 1, the absolute coefficient sum is at most 8, and each individual coefficient has absolute value at most 4. In fact each of four occupancy lists changes at most twice from position \(e-1\) through \(e+K-1\); if two separate runs meet that larger window, the first can only meet its first position and the other its last. The constant coefficient of Z records the net change at e because \(S_{e-1}=0\).

Our aim for large u is to prove that A or B has exactly the four-term form \((1-X)L\) locally. All three additional jumps in (2) are then accounted for, giving either \(r=2,t=u,s=1\) or \(r=u,t=2,s=u-1\). They represent actual interior run lengths: a common occupied site just before the discrepancy would prevent a new start after just t steps in the other list; all sites involved are well outside the end runs. This is the same argument as in runtrade.md §3, and also applies at h, comparing the second left list with the first right list.

## 2. Isolating a bounded list of additive equations

In (1) take a cut retaining entire products of the relevant terms of A,B. Set \(s_0=0,\ s_{i+1}=2s_i+8(u+6)\), so \(s_7=K-1\). At most six positive shifts occur in A,B combined, hence we can choose \(0\le i\le6\) with none in \((s_i,s_{i+1}]\). Retain the shifts \(\le s_i\le504(u+6)\) in both. Among the eight successive blocks of length \(u+6\) in \((2s_i,s_{i+1}]\), one has no Z shift since there are at most seven nonconstant shifts. Retain just the Z shifts *before* this block. With these cut-down factors, every discarded product term lies beyond the block and every retained one ends at least six below the last position of the block. We keep the same letters for these cut-down factors. Opposite terms at the same shift are canceled.

The signed terms of \(AB-LZ\) have total absolute multiplicity at most \(4\cdot4+3\cdot8=40\). Group them by exponent, breaking whenever the jump is at least six. Within every group their sum vanishes at both \(-2,-3\). Indeed the lowest group, whose largest exponent is g, has magnitude at most \(40p^g<p^{g+6}\) and is divisible by \(p^{g+6}\) by (1) and the cut. Remove it and repeat.

Regard the nonconstant shifts of A,B,Z and u as individual integer coordinates (one per distinct shift in each list). Each term of the product has exponent \(a_i+b_j\) or \(z_k+\epsilon u+c\), where \((\epsilon,c)\) is \((0,0),(0,1)\) or \((1,0)\); zero shifts mean literal zero. Impose the affine equations saying that consecutive exponents within each group differ by their observed differences. Let W be the rational vector space of the homogeneous solutions. For a coordinate x use \(\bar x\) for its restriction as a linear form on W; let \(\Gamma\) be the free abelian group generated by these forms. We need the following bounds:
\[
   \bar u\ne0,\qquad
   \bar x=j\bar u,\ j\in\mathbb Z,\ x\text{ a retained shift of A or B}
   \ \Longrightarrow\ 0\le j\le506,\quad |x-ju|\le5760.                  \tag{3}
\]

To verify them, eliminate the at most seven nonconstant z's. The equations are edges between nodes \(a_i+b_j\) (including the node 0) and nodes \(z_k\), allowing edges of either type and loops. Each is a difference of the two node values plus at most one signed u, equal to an integer of absolute value at most six. After eliminating z's it suffices to keep relations along simple paths between the former nodes through z's, and simple cycles through z's, including loops. This suffices by integrating along a spanning tree in each component: path equations enforce prescribed node values and cycle equations enforce consistency (a cycle containing prescribed nodes splits into such paths). Each resulting equation has the form
\[
       a_i-a_{i'}+b_j-b_{j'}+c u=d,\qquad |c|\le8,\quad |d|\le48,
\]
allowing zero terms. Every square minor not involving the u column has magnitude at most 20. Indeed the a and b blocks separately are incidence matrices with the zero column removed, hence each has all minors at most one by expansion in any row with at most one entry, or by row sums zero. Expand across the two blocks: at most \(\binom63=20\) choices, since each has at most three columns.

If \(\bar u=0\), the u column is independent of all the other columns. Choose a maximal independent set of columns containing it, set the other variables to zero and solve a nonsingular subsystem. This does not change u, and Cramer's rule gives \(u\le7\cdot20\cdot48=6720\), excluded. Otherwise the u column is spanned by the others and we may impose \(u=0\) on the affine system. If \(\bar x=j\bar u\), x then has the fixed value \(x-ju\) from the original assignment, now bounded in magnitude by \(6\cdot20\cdot48=5760\). The bound \(0\le x\le504(u+6)\) on the original assignment gives the remaining claims in (3).

## 3. A binomial in an auxiliary grading

At \(\chi=-2,-3\) consider the rational group algebra of \(\Gamma\) with its monomials written \(Y^\gamma\). Replace a term \(X^x\) with \(\chi^x Y^{\bar x}\), taking the bar of the literal exponent 1 from L to be zero. Each exponent group from §2 acquires a common monomial; its numerical coefficient vanishes. Hence in this algebra
\[
                 A_\chi B_\chi=(1+\chi-T)Z_\chi,\qquad
                 T=\chi^u Y^{\bar u}.                                  \tag{4}
\]
In the coset of \(\mathbb Z\bar u\) itself, a term with \(\bar x=j\bar u\) has value \(\chi^{x-ju}T^j\).

For \(\chi=-3\), \(1+\chi-T=-2-T\) is prime in this algebra. Indeed after taking a basis of the free abelian group with \(\bar u\) a nonzero positive multiple d of the first basis element, it is a univariate binomial of degree d, Eisenstein at two. Its quotient ring is a Laurent polynomial ring over a field in the remaining variables. Thus it divides A or B, say A, interchanging these labels in the calculation as needed.

In each coset of \(\mathbb Z\bar u\) separately this divisibility gives vanishing after setting \(T=-2\), since multiplication by \(1+\chi-T\) preserves cosets. In the principal coset the constant 1 cannot cancel a single further signed term \(\pm(-3)^i(-2)^j\): valuation at two would force \(j=0\), then \(i=0\), impossible for a positive physical shift. So there are at least three terms with multiplicity in this coset. The one remaining term, if any, cannot vanish alone elsewhere. All terms of A therefore lie in this coset. Its slopes j are nonnegative by (3).

Modulo two at \(T=-2\), there must be one or three further terms of slope zero. If all terms have slope zero, their sum is congruent to 1 modulo three since all physical shifts except the constant are strictly positive. Hence there is exactly one further term of slope zero. It is negative. Indeed, if the sole further zero-slope term were \(+X^{t+s}\), then \(t+s\le5760\) and the earlier negative term \(X^t\) must have a positive slope j and a strictly negative offset \(i=t-ju\). Moving all positive-slope terms to the other side gives a sum of at most two terms \((-3)^i(-2)^j\) with **plus** signs and minimum offset negative. Its three-adic valuation equals that minimum even in a tie, since \((-2)^j=1\bmod3\). This contradicts integrality of \(1+(-3)^{t+s}\).

## 4. Nineteen exceptional first factors

Write \(\alpha>0\) for the zero-slope negative shift. A possible factor with only one further term must obey
\[
                  1-(-3)^\alpha=\pm(-3)^i(-2)^j,\qquad 1\le j\le506.
\]
Valuation at three gives \(i=0\), reduction modulo three gives the plus sign, and only \((\alpha,j)=(1,2),(2,3)\) work. For the last assertion, odd \(\alpha\) gives two-adic valuation two on the left. For even \(\alpha\) factor \(3^\alpha-1\): the odd part of \(\alpha\) must be one (otherwise there is an odd factor exceeding one), and if \(\alpha\) is a multiple of four then \(3^2+1=10\) divides the difference.

With two further terms, (2) gives
\[
     1-(-3)^\alpha=(-3)^i(-2)^j-(-3)^k(-2)^l,\qquad 1\le j,l\le506.         \tag{5}
\]
For \(i=k\), necessarily \(j\ne l\) and \(i=-1-\nu_3(j-l)\). Here \(\nu_3(1-(-2)^n)=1+\nu_3(n)\) for \(n\ne0\), by expanding \((-2)^n=(1-3)^n\) for n prime to 3 and then cubing, or by inversion for negative n. For \(i\ne k\), the minimum offset must be zero, with \(i=0,k>0\) by reduction modulo three. Rearranging gives
\[
                   1-(-2)^j=(-3)^\alpha-(-3)^k(-2)^l.
\]
Consequently either \(1\le\alpha\le1+\nu_3(j)\) or \(k=1+\nu_3(j)\): if \(\alpha\) is larger, the second term must have exactly this valuation. In each case the other exponent is then determined by a single integer power test. This proves that the arithmetic loop in the companion's table() exhausts (5).

There are 18 solutions in (5) and the two shorter candidates above. Exactly one also vanishes at the second specialization \(\chi=-2\), \(T=1+\chi=-1\). This is
\[
     A=1-X^2-X^u+X^{u+1}=(1-X)L,                                       \tag{6}
\]
which gives the claimed trade immediately. For the other 19 candidates the offsets all lie in \([-2,6]\), as checked explicitly.

## 5. The second base forces a tiny list of trials

For these 19 candidates, put \(\chi=-2\) in (4) and restrict to the principal coset of \(\mathbb Z\bar u\). Since A is wholly there and does not vanish at \(T=-1\), the principal part of B must vanish at \(T=-1\). This expresses a sum of at most four signed powers of two, allowing negative exponents, with the constant 1 included.

* If no nonempty proper subsum vanishes, all offsets lie between \(-2\) and 2. Indeed the smallest exponent is repeated, and two equal signed smallest powers may be joined to a term one exponent higher. Opposite signs there would already give a proper zero subsum unless only two terms occur. Induction gives spread at most \(j-2\) for a primitive zero sum of j terms.
* Otherwise there are exactly two canceling pairs. One pair includes the constant 1 and another term of offset zero. The other two terms share an arbitrary integral offset w, not necessarily zero.

Use only the slopes \(0,1,2\) of (4). At each of \(\chi=-2,-3\), for each such slope j the numerical coefficient of Z in that coset must be
\[
       z_j(\chi)=[T^j]\frac{A_\chi(T)B_\chi(T)}{1+\chi-T},                \tag{7}
\]
using the principal parts only. Indeed the A and B parts have no negative slopes by (3); neither does the Z part after numerical evaluation, as multiplication by \(1+\chi-T\) preserves its lowest nonzero slope. The pair of numbers \(z_j(-2),z_j(-3)\) must come from a single Laurent polynomial in X whose individual digits have absolute value at most four, and the sum of absolute digits over the three polynomials must be at most eight. This follows because the actual physical shift at slope j and offset d is \(ju+d\), and Z has exactly those coefficient bounds. Slopes outside the principal coset cannot help.

In the two-pair case it suffices to test \(|w|\le120\), together with testing the pair containing the constant alone. Indeed multiply (7) by \((1+\chi)^3\) and clear the denominator by expanding to that slope. On the right this uses
\[
              [T^j] A B\sum_{r=0}^2(1+X)^{2-r}T^r ,
\]
evaluated at \(X=\chi\). The two portions of B yield supports in \([-2,8]\) and \([w-2,w+8]\) in the offset coordinate, since the A offsets are in \([-2,6]\). The right side has absolute coefficient sum \(\le4\cdot4\cdot7=112\); the left side has at most \(8\cdot8=64\). If \(|w|>120\), there are nine disjoint intervals of eleven consecutive positions strictly between the two supports. At least one has no occupied Z offset, and the multiplication by \((1+X)^3\) can encroach only three places from the left. Hence the difference splits at a gap of at least eight between exponents. By \(112+64<2^8\), the portion on each side must vanish separately at both bases, just as in §2 after clearing any negative powers. The Z offsets on the side of the constant pair alone therefore meet (7) for that pair and cost no more. This is legitimate for each of the three slopes separately.

For implementation, use signs from (2); the nonconstant signs of the principal coset form a nonempty submultiset of \(\{-,-,+\}\). A slope of at least three matters only by parity and can be replaced by 3 or 4 for the dyadic test. A nonconstant term of slope zero has positive offset. No positive term of slope zero and offset 1 is allowed, since the only possible positive nonconstant shift in (2) is \(t+s\ge2\) after cancellations. Opposite terms at a common slope and offset in the three retained slopes have already been canceled. These are precisely the restrictions in balls() and verify(); no further ordering at late slopes is needed.

## 6. Exact sparse-digit replay

For clarity the calculation of the minimum cost needed in (7) is as follows. For a nonzero pair of rational targets \(a,b\), the first Laurent exponent has to be
\[
                     i=\min(\nu_2(a),\nu_3(b))
\]
where the valuation of zero is infinite. A first nonzero digit of magnitude at most four cannot be divisible by both primes, proving the assertion. The digit at i is congruent to \(a/(-2)^i\bmod2\) and \(b/(-3)^i\bmod3\), so there are at most two candidates in \([-4,4]\setminus\{0\}\). Recurse after subtracting their contributions and reducing the budget by their absolute value. There are at most eight levels. The zero pair costs zero. In taking residues of rationals the denominators are units at the respective primes.

The companion checks all 19 choices of A other than (6). There are 4,256 distinct B prefixes before rejecting a positive shift at 1, giving 80,731 final tests. The only B prefix compatible with budget eight is
\[
                  B_\chi(T)=1-\chi^2-T+\chi T
                       \quad\bmod T^3 .
\]
All three nonconstant shifts of B are then accounted for, so B itself has form (6) in the actual physical exponents. This proves the main result. The program uses the standard library only, with exact integers and fractions. The cutoff above is a consequence of the linear systems and degree bounds, **not** a maximum tested tree order.

## 7. An elementary complementary case

Suppose now that \(u\ge2\) is arbitrary, and that the two trees each have all interior runs and separating gaps of length at least \(K=7u+1\). The same argument in §1 gives (1) and its variant \(LD=(1-X)FG\) at both bases modulo \(p^K\). In the length-K windows, F and G must be initial positive intervals, since each list changes occupancy at most once including the transition to the first position in the window. More explicitly a first positive interval that ends within the window was already present before it; the opposite list then ended at the preceding position and cannot restart. A new positive interval lasts the whole window, possibly cut short in the difference by the other list starting. The endpoint runs are outside these windows because \(e>k>h>K\) and \(2e<M\). For the same reason D, starting with 1, has total variation at most four, counting the initial jump from zero. Also \(|D_j|\le2\).

Put \(T=(1-X)FG\), now using T as a polynomial in X. Its coefficients form an initial run of ones, then zeros, minus ones, then zeros, with some parts possibly absent or truncated. Indeed \(T=(1-X^\alpha)(1-X^\beta)/(1-X)\) for the two interval lengths. We claim
\[
                          LD=T\bmod X^K.
\]
A first discrepancy below K must be divisible by six. But \(D_j+D_{j-1}-D_{j-u}\) lies between \(-5\) and 4: reaching a 2 after a negative value, or a \(-2\) after a 2, would exceed the variation budget since the path starts with a jump from 0 to 1. Thus the only possible discrepancy is \(-6\), requiring \(D_j=D_{j-1}=-2,\ D_{j-u}=1,\ T_j=1\). (A prior 2 would rule out even a single \(-2\).) In that case the whole budget is spent by the initial 1 and its descent to \(-2\). Thus \(D_{j-2}\le1,\ D_{j-1-u}\ge0\) with negative indices read as zero. This is inconsistent with the already required \(D_{j-1}+D_{j-2}-D_{j-1-u}=T_{j-1}=1\).

Finally \(L(1-X)D=(1-X^\alpha)(1-X^\beta)\bmod X^K\). On the two sides combined there is a constant shift and at most six other shifts before K (at most three later jumps in D and three right-hand terms). As in runtrade.md §1, isolate the initial segment before a gap greater than u. This gives an exact polynomial equality between L times a polynomial and an initial portion of \(1-X^\alpha-X^\beta+X^{\alpha+\beta}\) containing the constant. This portion cannot vanish at a positive real root of L greater than one. The contradiction proves the additional assertion.
