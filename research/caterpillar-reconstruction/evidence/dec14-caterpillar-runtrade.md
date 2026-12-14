# A finite trade normal form for long and short runs of marks

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. No global collar, order cutoff, bound on the number of runs, upper bound on a run length or common spacing alphabet is needed. This does not settle the conjecture.

As in dec14-caterpillar-contacts.md, work within the binary class: the nonleaf spine has positions \(0,\ldots,M\), each carrying zero or one pendant leaf. Call a position with a pendant leaf *occupied*. Both endpoints are occupied. A run is a maximal interval of occupied positions; its length counts positions. A gap between runs counts **empty** positions.

Consider all such trees with at least two runs, of first and last lengths \(u,v\) where we orient so \(u>v\ge1\), and with every gap between runs at least \(7u\). The parameters \(u,v\) need not be fixed in advance. Interior run lengths are arbitrary positive integers.

**Necessary pattern for an equal nonisomorphic pair.** The two endpoint lengths agree in this orientation. Let k be the first differing occupancy, measured from either end. Up to exchanging the trees, the first tree has the extra left occupancy there, the second the extra right occupancy there. On the left, an interior run starts at k on the first tree, and one starts at \(k+t\) on the second tree. Their lengths r,s satisfy
\[
                       (r,t,s)=(2,u,1)\quad\text{or}\quad(u,2,u-1).       \tag{A}
\]
If \(v\ge2\), the same holds on the right after interchanging the two trees and using v instead of u. For \(v=1\), the ordinary right discrepancy is a single extra site in the second tree locally; there are also just two exceptional trades, only for \((u,v)=(3,1)\), listed in §3.

Thus in particular, within the class just specified:

* For \(v\ge2\), it suffices that one of the two numbers \(d=u,v\) admits neither length pair \(\{1,2\}\) nor \(\{d-1,d\}\) among the allowed interior run lengths. For \(v=1,u\ne3\), this works for \(d=u\).
* The invariant is injective if every tree considered has no interior singleton and all its interior lengths are even; more generally one can allow any common set of lengths \(\ge2\) containing no consecutive numbers. There is no upper bound on the allowed lengths.
* If every interior run is longer than u, or even if every interior run has length at least \(u\) when \(u\ge3\), the invariant is injective. For the latter claim the exceptions below would require an interior singleton.

These statements only compare trees satisfying the indicated assumptions. For v≥2 the two simultaneous trades are mandatory, not a sufficient condition for equality.

## 1. From two variance measurements to a local polynomial identity

Write \(a(X)\) for the sum of \(X^i\) over occupied interior sites, \(b(X)=X^M a(1/X)\), \(P=1+\cdots+X^M+a,\ Q=1+\cdots+X^M+b\). Use primes for the rival. From the content and variance arguments (dec14-caterpillar-five.md §1, dec14-caterpillar-clusters.md §1), M and the occupied count are common and
\[
          (PQ-P'Q')(-p)=0\bmod p^M\qquad(p=2,3).
\]
In particular the first nonzero coefficient below M, if any, must be divisible by six. This remains true after multiplying the polynomial by any integer polynomial.

Take \(L_j=1+X-X^j\) for all \(j\ge1\), including \(L_1=1\). For a tree with larger endpoint length u, the two polynomials \((1-X)P,(1-X)Q\) begin with \(L_u,L_v\) through degree \(7u\). To compare possibly different endpoint lengths, one may first use the contacts.md §1 argument: the first asymmetric occupancy h is common and equals v on each side; after this orientation there is a first difference k with \(k+h<M/2\) and opposite singleton occupancies at k. If the longer lengths differed, k would be the smaller of them: before that both left sides agree and neither short side has a new run yet. Both short sides remain empty there, contrary to opposite singletons. Thus the longer lengths agree as well. If there are just two runs on one tree, the known occupied count now forces equality.

Hence set \(K=7u+1\). Then \(k\ge K,\ k+K-1<M\) by the gap and midpoint bounds. Put
\[
                   G=X^{-k}(a-a'),\qquad F=X^{-k}(b'-b).
\]
Both constant terms are one. Locally, through \(K-1\), each has the form
\[
                  \mathbf1_{[0,r)}-\mathbf1_{[t,t+s)},                 \tag{1}
\]
meaning the generating polynomial of the signed interval occupancy: \(r\ge1,\ t\ge1,\ s\ge0\); later intervals and unknown ends may be clipped at K. Indeed a window of K consecutive positions contains at most one run in each list, and the positive interval starts at its first position. The interval lengths in (1) are not yet assumed to be full run lengths. Such a polynomial can have a positive part then a negative part, but never a negative coefficient followed by a positive one.

The congruences applied to \((1-X)(PQ-P'Q')=X^k(1-X)(Q'G-PF)\) give
\[
                         L_v G=L_u F\bmod X^K                        \tag{2}
\]
as a polynomial identity over the integers. Indeed a coefficient of \(L_j G\) is in \([-3,2]\): three positive contributions would require an earlier negative coefficient followed by a positive. The same holds for F. Therefore any first nonzero difference through this range has magnitude at most five, impossible modulo six.

Multiply (2) by \(1-X\). The factors \((1-X)G,(1-X)F\) have a constant one and at most three additional monomials each, of the form \(-X^r-X^t+X^{t+s}\) in (1). Among the ordered list of the shifts in \([0,K)\), including 0 and then appending K, there is a jump greater than u, since \(K>7u\). Retain only shifts before this jump, obtaining polynomials \(G_*,F_*\) with constant one. Then
\[
                            L_v G_*=L_u F_*                          \tag{3}
\]
exactly, since multiplication by \(L_u,L_v\) cannot bridge the jump. The polynomials \(L_u,L_v\) are relatively prime: any common root has \(x^{u-v}=1\) and \(|1+x|=1\), hence is a primitive cube root, but \(1+x\) is not a power of that root.

## 2. A small divisibility lemma

For \(j\ge2\), if \(L_j\) divides a truncated expression of the above kind, that expression must be
\[
                  1-X^\ell-X^d+X^{d+b},\quad
                  1\le b<\ell\le d .
\]
Indeed \(L_j\) has a positive real root \(\alpha>1\). Before both negative terms occur, a prefix cannot vanish there: the possibilities are 1, \(1-X^t\) for some positive t, or \(1-X^t+X^{t+s}\). If both negatives occur but no positive power follows, the value is negative. If the last positive precedes or ties a negative, the full expression divided by \(1-X\) is nonnegative coefficientwise and not zero by (1). Finally \(\alpha^\ell-1=\alpha^d(\alpha^b-1)\) requires \(\ell>b\).

The only possible triples are
\[
       (\ell,d,b)=(2,j,1)
\]
and additionally, when j=3 only,
\[
                         (3,5,1),\quad(5,5,2),\quad(5,8,1).            \tag{4}
\]

Here is a proof, with a tiny finite substitution table. For \(j\ge12\) there is a complex root \(\beta\) of \(L_j\) with \(|\beta|^j<1/3\). For even j use \(-r_0\), where \(r_0^j=1-r_0,\ 0<r_0<1\); we have \(r_0>5/6\). For odd j and \(r_0\le r\le1\), choose \(\theta\ge0\) continuously so that
\[
            |1-r e^{i\theta}|=r^j,\qquad
            \cos\theta=(1+r^2-r^{2j})/(2r).
\]
This is possible since \(1-r\le r^j\le1\). As r moves from \(r_0\) to 1, \(j\theta-\arg(1-r e^{i\theta})\) goes from 0 to \((j+1)\pi/3\) continuously. At value \(\pi\) take \(\beta=-r e^{i\theta}\). It solves \(\beta^j=1+\beta\) with \(\theta\le\pi/j\), giving
\[
        |\beta|^{2j}\le (1-r_0)^2+\pi^2/j^2<1/9 .
\]
At this root the four-term relation forces \(1\le3|\beta|^\ell\), so \(\ell<j\).

Reduce powers modulo \(X^j-X-1\), writing \(f(n)\) for the remainder of \(X^n\). The remainders have nonnegative integer coefficients by the relation \(X^j=1+X\). Also \(f(d+b)=f(d)+X^\ell-1\), so these two remainders have the same coefficient sum. No reduction can have occurred while multiplying \(f(d)\) by \(X^b\), since each reduction increases that sum by one. Thus
\[
                    (1-X^b)f(d)=1-X^\ell .
\]
This entails \(b\mid\ell\) and \(f(d)=1+X^b+\cdots+X^{\ell-b}\). Necessarily \(d\ge j\), and the last reduction gives two adjacent positive coefficients, so \(b=1\). For \(d\ge 2j\) two initial rounds of reduction yield a coefficient at least two even after full reduction, from \(2 f(d-2j+1)\). For \(d=2j-1\) we get \(1+X+X^{j-1}\), too high. The only remaining possibility \(f(d)=X^{d-j}(1+X)\) gives \(d=j,\ell=2\).

For \(2\le j\le11\), we may use \(|\beta|^j<3/4\) instead: the even case is immediate, and the same construction for odd \(j\ge5\) has \(r_0>3/4\) and \((1-r_0)^2+\pi^2/j^2<9/16\). For \(j=3\) the nonreal roots have modulus \(\alpha^{-1/2}\), with \(\alpha>1.32\). Consequently \(\ell<4j\). Also \(\alpha^j>2,\ \alpha-1>1/(2j)\), so
\(\alpha^{d-\ell}<1/(\alpha^b-1)<2j<\alpha^{5j}\), giving \(d<9j\). The following complete integer check gives exactly (4) and the main triple:

```python
def reduction(u):
    # x^u = 1+x. A vector is in ascending monomial order.
    xp=[]
    for n in range(13*u):
        if n<u:v=tuple(int(j==n) for j in range(u))
        else:v=tuple(a+b for a,b in zip(xp[n-u],xp[n-u+1]))
        xp.append(v)
    hit=[]
    for l in range(1,4*u):
        for d in range(l,9*u):
            for b in range(1,l):
                if all(xp[0][j]+xp[d+b][j]==xp[l][j]+xp[d][j] for j in range(u)):
                    hit.append((l,d,b))
    return hit

def small():
    for u in range(2,12):
        hits=[(2,u,1)]
        if u==3:hits+=[(3,5,1),(5,5,2),(5,8,1)]
        assert reduction(u)==hits
    print('small divisibility: 2..11')

def val(seq,X):
    return sum(X**i*c for i,c in enumerate(seq))

def Cseq(r,t,s):
    a=[0]*max(r,t+s)
    for i in range(r):a[i]+=1
    for i in range(s):a[i+t]-=1
    while not a[-1]:a.pop()
    return tuple(a)

small()
```

## 3. Translating the short list

Apply §2 first to the larger cap u since \(L_u\mid G_*\). In the main case \(G_*=(1-X)L_u\), (3) also gives \(F_*=(1-X)L_v\). For \(v\ge2\) each of these four-term expressions requires all three nonconstant jumps, counting multiplicity. Nothing from (1) has therefore been truncated. In (1) for G,
\[
                        \{r,t\}=\{2,u\},\qquad t+s=u+1.
\]
This proves (A) as signed interval data, with the corresponding formula for F. The positive interval really begins a run at k: a mark at \(k-1\) would occur also on the other tree and could not be followed by its next mark at \(k+t\) with \(t\le u\). Both runs are interior since \(k\ge K,\ M-k>K\) and their local shifts and lengths keep them clear of the endpoint runs. The same argument applies to the next exceptions. For \(v=1\), \(F_*=1-X\); this means a single positive site after division by \(1-X\) up to the next ignored jump.

If the exceptional case u=3 occurs with \(v=2\), apply the same lemma to \(F_*\) first; j=2 allows only the main case and hence forces the main case on G. It remains to take \((u,v)=(3,1)\). Direct division in (3) gives the following polynomials \(F_* /(1-X)\) in the order listed in (4):
\[
                     1+X^2,\quad 1+X^2+X^3,\quad 1+X^2+X^3+X^5 .
\]
The last is impossible since (1) has at most two positive intervals. The other two force a positive run of length 3 or 4 with a single missing point at offset 1. More precisely all three jumps have to be present in \(F_*\), so on the right the second tree starts that run at k and the first has a singleton at \(k+1\). On the left the possible \((r,t,s)\) are \((3,5,1),(5,3,3)\) for the first case and \((5,5,2)\) for the second. This completes the classification.

## 4. Replay

The independent companion runtrade.py substitutes the divisibility table and enumerates all length-K signed interval masks as in (1), using both modular energy conditions, for \(2\le u\le6,\ 1\le v<u\). Of 218,849 tests, 17 pass: precisely the 15 main forms and the two listed exceptions. It also compares 221,400 actual binary mark lists with \(2\le u\le5\), interior run lengths in \(\{2,4,7\}\), and one to four such runs. No ties there. These wider checks are not used as evidence for an unrestricted assertion.
