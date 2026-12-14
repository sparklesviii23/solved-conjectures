# Fourth moments for the adjacent swap obstruction

Notation and §3's reversal factorization as in dec14-caterpillar-root.md. All degree bounds in this note concern only a **single swap**; none is a bound on the unresolved full conjecture.

Consider two canonical words \(uBAv,\ uABv\), and suppose their full \(t\)-polynomials agree. The following are sufficient for whole-word reflection:

1. Both trees have maximum degree \(\le18\) and the two far endpoint pendant counts (as defined below) are prime to 3.
2. Both trees have maximum degree \(\le26\) and those two counts are prime to 6.

More precisely, the counts in the hypotheses are those of the **fragments** \(U=u^{\rm rev},V=v\) at their far ends; compare the endpoint convention below. No endpoint constraint is needed for the degree-six result of the preceding note.

### Endpoint convention and radial data

Both fragments are nonempty and end in B, since both full words must start and end in B. Their canonical decompositions from the cut are \(B^{\ell_1}A\cdots A B^{\ell_m}\) with \(\ell_m>0\); \(\ell_1=0\) is allowed for \(m\ge2\). Here \(m\) counts the formal spine sites of the fragment, including its root even if a leaf. The endpoint condition is on \(\ell_m\) of each fragment; when \(m=1\) the two full words differ by one in this outside endpoint count, so the smaller value is the fragment convention.

For a fragment \(X\) write \(n_X=|V(X)|\), \(m_X\) for the site count, \(R_X(y)\) for its root distance polynomial, and \(\mathcal D_X(y)\) for the unordered pair distance polynomial. Put \(b_i=\ell_{i+1}+1-[i=0]-[i=m_X-1]\), and \(B_X(y)=\sum_{i=0}^{m_X-1}b_i y^i\). Then
\[
 R_X(y)=1+y+y B_X(y).
\]
For each \(p=2,3\) put \(\theta=-1/p\). The variance argument gives \(R_U(\theta)=R_V(\theta)\) since the middle BA has unequal endpoint profiles at either point. Under the unit condition at \(p=3\), \(v_3(R_X(-1/3))=-m_X\), so \(m_U=m_V=m\). If \(m=1\) the radial data already suffice. Assume \(m\ge2\), write \(d=m-1\), and let \(P=B_U-B_V\). Its coefficient height is at most \(\Delta-2\), since the coefficients of \(R_U,R_V\) in degrees 1 through \(m\) lie in \([1,\Delta-1]\). Indeed, each root has at least one continuation spine edge outside the fragment, and every nonroot internal site has two spine neighbors. The shared radial values also give \(P(-1/2)=P(-1/3)=0\).

### Fourth coefficient comparison

Let \(J\) run over all \((p+1)\)-element subsets of \(\{0,1,2,3\}\). Let \(\mu_J,v_J\) be the mean and variance of its labels, and set
\[
 f_{X,J}(z)=\frac{e^{-p n_X\mu_J z}}{(p+1)p^{n_X-1}}F_J(X;e^{p z}),\quad
 g_{X,J}=f_{BX,J}-f_{X,J}
\]
where \(BX\) appends one leaf at the root. Suppress \(J\) on \(f,g\) when unambiguous. Both \(p^d f\) and \(p^d g\) have coefficients in \(\mathbf Z_{(p)}\): divide each leaf factor by \(p\), leaving constant 1; for higher terms \(v_p(p^{j-1}/j!)\ge0\) since \(v_p(j!)\le j-1\). The mean denominator is prime to \(p\). For \(p=2\), the coefficients of \(2^d f\) and \(2^d g\) are even: in every triple, interchange the two labels of the same parity. Their exponentials coincide modulo 4 as series in \(z\), so the corresponding leaf factors divided by two coincide modulo two. A proper spine coloring of \(m\ge2\) cannot use just the remaining singleton color; thus the interchange pairs all terms modulo two.

The exact adjacent-swap identity, summed over the available palettes, says
\[
 0=\sum_J e^{p N\mu_J z}(g_{U,J}f_{V,J}-f_{U,J}g_{V,J}),
 \qquad N=n_U+n_V+1.
\]
This follows since the proper four-palette polynomial and the sum over triples are known. The centered \(f\)'s have constant one, linear coefficient zero. Write \(A_X=n_X+2\mathcal D_X(\theta)\), \(H=1+2\theta R_U(\theta)=1+2\theta R_V(\theta)\). Uniform proper coloring covariances give
\[
 [z^2]f_X=p^2 v_J A_X/2,\qquad [z^2]g_X=p^2 v_J H/2,
\]
as the new leaf's distances to the old vertices are their root distances plus one. The fourth coefficient is therefore
\[
 0=[z^4]\sum_J e^{pN\mu_J z}(g_U-g_V) + \frac{p^4}4\Big(\sum_J v_J^2\Big)H(A_V-A_U).
\]

For \(p=3\) the first term has valuation at least \(-d\). The single palette variance is 5, while \(v_3(H)=-m-1\), so \(v_3(A_V-A_U)\ge -2\).

For \(p=2\) assume both far endpoint counts odd as well. The first term has valuation at least \(2-d\): besides the factor two proved for each \(2^d g\), the complementary palette \(3-J\) gives exactly the same centered series with \(z\) negated, and \(e^{2N\mu_J z}\equiv1\bmod 2\); hence one more factor two in pairs. The four variances are \(2/3,2/3,14/9,14/9\), so \(\sum v_J^2=464/81\) has valuation four, and \(v_2(H)=-m\). Consequently \(v_2(A_V-A_U)\ge-3\).

### Conversion to reverse divisibility

Put \(C_X(y)=\sum_{i<j} b_i b_j y^{j-i}\). Even when the fragment root is a leaf, the ordinary path count gives
\[
 \mathcal D_X(y)=(n_X-1)y+y^2\left(\sum_i\binom{b_i+1}{2}+C_X(y)\right).
\]
The bounds just obtained imply \(v_3(\Delta C(-1/3))\ge0\) and, in case 2, \(v_2(\Delta C(-1/2))\ge-2\). Use
\[
 B_X(\theta)B_X(\theta^{-1})=\sum_i b_i^2+C_X(\theta)+C_X(\theta^{-1}).
\]
Subtract for the two words. Since \(B_U(\theta)=B_V(\theta)\) has valuation \(-d\) for a unit endpoint and \(C_X(-p)\) is integral, this gives
\[
 3^d\mid P(-3),\qquad 2^{\max(0,d-2)}\mid P(-2)\quad\text{in case 2}.
\]

### Small exact height certificates

In either case \((1+2x)(1+3x)\mid P(x)\) over \(\mathbf Z\), by the two radial roots. Therefore \(40\mid P(-3)\). Since the height is at most 24,
\(|P(-3)|<36\cdot3^d\). Coprimality with 3 forces \(P(-3)=0\). Write
\[
 P=K T,\qquad K=(1+2x)(1+3x)(3+x)=3+16x+23x^2+6x^3.
\]
For any nonzero finite integer polynomial \(T\), \(\|T\|_\infty<\|P\|_\infty/4\). Indeed use the Laurent expansions of the inverses of the first two factors on the unit circle in negative powers and the third in nonnegative powers. Their absolute sums are respectively \(1,1/2,1/2\). The product bound is strict for finite \(P\), since infinitely many terms in the absolute-sum estimate sample zero coefficients.

In case 1 the coefficients of \(T\) have absolute value at most three. Make the last nonzero coefficient \(T_j>0\) by changing sign. Then the height bound 16 on \(P\) forces successively
\(T_j=1,\ T_{j-1}=-2,\ T_{j-2}=3\):
from \(6T_j\), \(23T_j+6T_{j-1}\), then \(16T_j+23T_{j-1}+6T_{j-2}\). But the next coefficient is \(3-32+69+6T_{j-3}\ge22\), impossible. Hence \(P=0\).

In case 2 the absolute coefficients of \(T\) are at most five. Since \(K(-2)=15\), the divisibility above forces \(T(-2)\) divisible by \(2^{\deg T+1}\), because \(d\ge\deg P=\deg T+3\). This small finite check suffices: scan \(T_i\) in increasing order, retaining previous three digits and a carry \(c\) initially zero. Require \(T_i+c\) even, then replace \(c\) by \(-(T_i+c)/2\). This is precisely the divisibility through position \(i\), as the updated carry is \(\sum_{j\le i}T_j(-2)^j/(-2)^{i+1}\). Test the absolute height bound 24 on each newly determined coefficient of \(K T\). At any nonzero final digit also test the three final output coefficients (padding \(T\) with zeros but no further carry requirements). A finite search with \(|c|\le5\) and 11 choices at each step finds no terminating nonzero word; see dec14-caterpillar-quartic.py. This is an automaton certificate for **unbounded length**, not a truncation.

Thus \(P=0\) in both cases. The oriented words agree by their radial polynomials, so the full words are reflections.
