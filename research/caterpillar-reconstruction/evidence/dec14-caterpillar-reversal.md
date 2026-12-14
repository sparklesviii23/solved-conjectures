# A reversal theorem from the two forward and two reverse prime tests

This is partial progress on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. It controls reversing an arbitrarily large central block of a caterpillar, rather than comparing all pairs of caterpillars. The interior degrees and exterior degrees need not be bounded.

## 1. Setup and statement

Use the outward rooted fragments \(U,V\) from §1 of dec14-caterpillar-star-edge.md. The positive child counts \(a_i\) give \(a_i-1\) leaves and one next site except at the last site, which has \(a_i\) leaves. A fragment may be a single vertex (empty profile). Write \(a'_i\) for the second profile and \(m\) for the greater length; pad by zeros. Join the two roots by a path of \(d\ge1\) edges, and place \(\ell_0,\ldots,\ell_d\ge0\) additional leaves at the path vertices, including the roots. Compare this tree with the one obtained by reversing just the additional leaf list. The degree of a root includes any additional leaves placed there.

**Theorem.** Suppose \(\ell_0-\ell_d\) is prime to 6, and at least one longest fragment has positive length and terminal child count prime to 6. If the full principal specializations agree, both fragment lengths equal \(m\), and there is an integer vector \(w=(w_1,\ldots,w_m)\) with
\[
              a'-a=L^{\mathsf T}Lw,\qquad
              L=6I+5S+S^2,\quad (Sw)_i=w_{i-1},
              \quad w_0=w_{-1}=0,
\]
\[
             w_1=w_2=0,\qquad 3\mid (2w_m+w_{m-1}).
\]
For \(m=1\) interpret missing entries as zero. Thus either the profiles are identical (the reflection is an isomorphism), or:

1. the first and last nonzero profile differences are both divisible by 6;
2. the maximum absolute profile difference is at least 25.

In particular, across arbitrarily many equal or unequal sites, differences of size at most 24 cannot produce a nontrivial example under the stated hypotheses. The local stencil itself is proved without computation. The last numerical consequence uses a 197-state integer certificate given below; 25 is sharp for the stated stencil test only.

## 2. Forward and reverse quantities

For \(p=2,3\) set \(t=-1/p\), \(x_i=p^{-1}\sum_{j\ge i}a_j t^{j-i}\), and \(k_{p,i}=x'_i-x_i\). The full invariant fixes the evaluations of the unordered distance polynomial at both \(t\)'s (dec14-caterpillar-binary.md §1). By sorting pairs according to the three pieces, their difference on reversing the middle equals, up to sign,
\[
       (R_U(t)-R_V(t))\,t A(t),\quad
       R_U(t)=1+\sum_i a_i t^i=1-x_1,\qquad
       A(t)=\sum_{j=0}^d(\ell_j-\ell_{d-j})t^j.
\]
The spine of the middle contributes zero to its own endpoint difference. As \(v_p(A(t))=-d\) by hypothesis, \(x_1=x'_1\) and \(k_{p,1}=0\). The reduced denominator exponent of \(x_1\) is \(m\) in each prime, so the other profile also has length \(m\) and terminal weight prime to 6. The recurrence \(a_i=px_i+x_{i+1}\) yields integral \(k_{p,i}\). For \(m=1\) the claim is immediate; now suppose \(m\ge2\).

We will prove
\[
  3^m\mid\sum_i k_{3,i}(-3)^{i-1},\qquad
  2^{m-1}\mid\sum_i k_{2,i}(-2)^{i-1}.                                  \tag{1}
\]
In fact the prime-three statement uses only four colors at color-usage marker 1 with both terminal and middle differences prime to 3.

## 3. Expansion with two exterior vectors

Take a palette \(J\) of \(p+1\) distinct colors from \(0,1,2,3\). Let \(C_c=c-\bar c_J\), \(\sigma^2\) their mean square. Use the series variable \(z\), and weights \(Y_c=\exp(p C_c z)\), \(T_c=p^{-1}\sum_{a\ne c}Y_a\). Each is \(p\)-integral as a power series: \(v_p(j!)\le j-1\) for \(j\ge1\) and \(C_c\) is \(p\)-integral.

For \(U\), let \(f_{U,c}\) be the expected product of its vertex weights \(Y\) times the indicator of root color \(c\), under a uniform proper coloring of \(U\) by \(J\). Equivalently sum over path colors with root fixed to \(c\), using \(Y\) at each path site and \(T\) per ordinary leaf, then divide by \((p+1)p^{m-1}\). Write \(f_U=\sum_c f_{U,c}\), \(L_U=\sum_c C_c f_{U,c}\) (the matrix \(L\) in the statement is unrelated). Write \([j]\) for coefficient in degree \(j\). Then
\[
 f_{U,c}(0)=\frac1{p+1},\quad
 [1]f_{U,c}=\frac{p C_c R_U(t)}{p+1},\quad
 [1]f_U=0,\quad
 [1]L_U=[1]L_V=p\sigma^2 R_U(t)=:\lambda .
\]
The first derivative formula uses the color transition on a centered function, which is multiplication by \(t\).

Let \(M_{ce}\) sum over colors of the middle path with endpoints fixed to \(c,e\), using \(Y\) at **internal** path sites and \(T\) for each additional leaf, divided by \(p^d\). Set \(K=M-M^{\mathsf T}\) and
\[
                 E_J(z)=\sum_{c,e} f_{U,c} K_{ce} f_{V,e}.
\]
Thus \(E_J\) is the difference of the two full expected products divided by \(p+1\), as follows by counting the normalizations and gluing the fixed endpoint colors. It has \([0]K=0\), \(p^dK\) integral, and
\[
           [1]K_{ce}=\beta(C_c-C_e),\qquad
           \beta=-A(t)/(p+1),\quad v_p(\beta)=-d.                          \tag{2}
\]
Indeed the first-order expression is linear in all \(C\)'s and alternating in the fixed endpoint colors, so is proportional to their difference. The row sum is \(-C_c A(t)\), by conditioning at the left root and observing \([1]T_c=-C_c\). The internal path terms cancel under reflection.

The exterior vector coefficients agree through degree one. By antisymmetry,
\[
 [3]E_J=\beta\, [2](L_U-L_V),                                               \tag{3}
\]
\[
 [4]E_J=\beta\big([3](L_U-L_V)-\lambda [2](f_U-f_V)\big)
       +\sum_{c,e} [2](f_{U,c}-f_{V,c})\, [2]K_{ce}/(p+1).                 \tag{4}
\]
The coefficients below degree three vanish. This expansion uses only one scalar expectation in four colors and the sum over palettes in three colors, not values at independently prescribed palettes.

## 4. Four colors

For \(p=3,\ J=0123\), \(E_J=0\) follows from the scalar polynomial equality. Every \(3^{m-1} f_{U,c}\) is 3-integral, as is the corresponding \(V\) quantity. Hence all terms in (4) except the one containing \(\lambda\) have valuation at least \(1-m-d\). Since \(\sigma^2=5/4\) and \(v_3(\lambda)=1-m\), we obtain
\[
                          v_3([2](f_U-f_V))\ge0 .                          \tag{5}
\]

## 5. Three colors, including the palette-aggregation correction

For \(p=2\) the invariant supplies the sum over the four triples because it supplies the terms using exactly three colors, and a term using exactly two colors occurs twice in this sum. The actual number of vertices in the glued tree is denoted by \(n\). After centering the colors, the available relation is
\[
               \sum_{|J|=3}\exp(2 n\bar c_J z)\, E_J(z)=0.
\]
The coefficients of \(E_J\) are symmetric homogeneous polynomials of the corresponding degree in the three centered colors. With their sum zero, in degrees three and four each such polynomial is a multiple respectively of \(\mu_3\) (the mean cube) or \(\sigma^4\). This follows by the elementary symmetric generators in degrees 2 and 3. Thus \([3]E_J=u\,\mu_3(J)\), \([4]E_J=v\,\sigma^4(J)\), with common rational constants \(u,v\). Now
\[
 \mu_3(013)=20/27,\quad \mu_3(023)=-20/27,\quad
 \mu_3(012)=\mu_3(123)=0,
\]
\[
 \sigma^2(012)=\sigma^2(123)=2/3,\quad \sigma^2(013)=\sigma^2(023)=14/9 .
\]
The degree-four coefficient gives \((464/81)v-(40n/81)u=0\), hence
\[
                       [4]E_{012}=\frac{3n}{58}[3]E_{013}.                \tag{6}
\]

A direct bound for (3) in palette \(013\) is \(v_2([3]E_{013})\ge3-m-d\). Indeed
\[
 [2]L_U=2\mu_3(013)\sum_{v,w\in U}t^{s(v,w)},
\]
where \(s(v,w)\) counts the edges in the minimal subtree spanning root, \(v,w\). Condition at the median of these three vertices: the three centered factors transmit independently along the disjoint interiors, giving this formula also when a pair of vertices coincides. Here \(s(v,w)\le m+1\), by the path of \(m\) sites and at most two leaves; \(s(v,v)\le m\). Each off-diagonal unordered pair occurs twice, so the signed sum has valuation at least \(-m\). The claimed bound follows from \(v_2(2\mu_3(013))=3\) and (2). Hence by (6),
\[
                         v_2([4]E_{012})\ge 2-m-d .
\]

In palette \(012\) all terms in (4) other than the one containing \(\lambda\) have valuation at least \(2-m-d\) as well. To see the extra factor of two relative to the naive bound, reduce \(2^{m-1}f_{U,c}\) and \(2^d K\) modulo two. In \(Y_c,T_c\) the colors 0,2 have identical weights after reduction. In the vector of the three exterior entries the 0,2 coordinates are therefore equal. The coordinate 1 vanishes: when the root is fixed to 1, the next site must be 0 or 2 since \(m\ge2\), and exchanging 0 and 2 throughout pairs those assignments. Consequently the reduced \(L_U\), after the same scaling, is zero. Also the row sums of the reduced \(2^d[2]K\) agree on colors 0 and 2. This gives the claimed extra factor in the last contraction in (4), as well as in the term with \(L_U-L_V\). As \(v_2(\lambda)=2-m\), (4) proves
\[
                          v_2([2](f_U-f_V))\ge0 .                          \tag{7}
\]

## 6. From centered coefficients to the stencil

Use (5) and (7) for palettes \(0123\) and \(012\), respectively. In either palette let \(n_U\) be the number of vertices of \(U\). Orthogonal color innovations at the vertices give
\[
 [2]f_U=\frac{p^2}{2}\sigma^2
 \left((1-x_1)^2+(1-t^2)(n_U-m+\sum_{i=2}^m(1-x_i)^2)\right).
\]
Explicitly, subtract \(t\) times the parent color from each centered nonroot color. These variables are orthogonal to all earlier colors in any parent-before-child order, each with variance \((1-t^2)\sigma^2\). The coefficient in the sum is 1 at a leaf and \(1-x_i\) at site \(i\), by summing transmissions to descendants. The root variance is \(\sigma^2\). Since \(x_1=x'_1\), the other count and linear differences are integers and \((p^2/2)\sigma^2(1-t^2)\) is 5 or 1 respectively. We conclude that \(\sum_i((x'_i)^2-x_i^2)\) is integral at \(p\). This is congruent modulo integers to \(2x_1\sum_i k_{p,i}(-p)^{i-1}\), using \(x_i\equiv(-p)^{i-1}x_1\bmod1\). As \(v_p(x_1)=-m\), this is exactly (1).

Put \(l=k_2-k_3\) in vector notation and let \(S^\top\) denote the forward shift. From \((2+S^\top)k_2=(3+S^\top)k_3\),
\[
 k_3=(2+S^\top)l,\quad k_2=(3+S^\top)l,\quad
 a'-a=L^\top l,\quad l_1=l_2=0.
\]
Write \(L_p=\sum_i l_i(-p)^{i-1}\). Then \(p\sum_i k_{p,i}(-p)^{i-1}=5L_p+l_1\). Thus \(3^{m+1}\mid L_3,\ 2^m\mid L_2\). By successive division \(l_i=3z_i+z_{i-1}\) with \(z_0=0,\ z_i\) integral, \(3\mid z_m\): indeed the prefix sums through \(j\) are \(3z_j(-3)^{j-1}\). Since \(L_2=\sum z_i(-2)^{i-1}-z_m(-2)^m\), the same argument gives \(z_i=2w_i+w_{i-1}\) with \(w_0=0\), \(w_i\) integral. This is precisely \(l=Lw\), \(3\mid(2w_m+w_{m-1})\). The first nonzero entry of \(l\) is divisible by 6 and occurs no earlier than position 3. The first nonzero profile difference equals this entry, and the last is 6 times the last nonzero entry of \(l\).

## 7. Finite consequence and replay

If \(\|a'-a\|_\infty\le24\), successive inversion of each of the four triangular factors \(2I+S,3I+S,2I+S^\top,3I+S^\top\) gives \(\|w\|_\infty<24/(1\cdot2\cdot1\cdot2)=6\), by finite geometric series. Therefore every entry belongs to \([-5,5]\). For a partial vector, retain the last four entries \(a,b,c,d\) (local names only), starting at the two virtual initial zeros followed by the two required zeros. Append \(e\in[-5,5]\) only when
\[
                  |6a+35b+62c+35d+6e|\le24.
\]
This is the next interior coordinate of \(L^\top Lw\). At termination check \(3\mid2d+c\) and the remaining two bounds \(|6a+35b+61c+30d|\le24,\ |6b+30c+36d|\le24\). A nonzero witness ending in four zeros can be trimmed after two trailing zeros: the last two tests then coincide with the ordinary bounds there and the terminal congruence is automatic. So it suffices to look for nonzero terminal states. This entire reachability certificate is:

```python
Q=[(0,0,0,0)]
seen=set(Q)
for a,b,c,d in Q:
    assert not (any((a,b,c,d)) and (2*d+c)%3==0
                and abs(6*a+35*b+61*c+30*d)<=24 and abs(6*b+30*c+36*d)<=24)
    for e in range(-5,6):
        v=(b,c,d,e)
        if abs(6*a+35*b+62*c+35*d+6*e)<=24 and v not in seen:
            seen.add(v)
            Q.append(v)
assert len(Q)==197
```

At 25 the formal witness \(w=(0,0,-1,2,-2,1,0,0)\) meets the arithmetic tests; this does not give equal coloring polynomials. The companion script independently verifies the moment, transfer and valuation calculations as well as the finite certificate.
