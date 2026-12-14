# A collision needs two independent small relations

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1, using only \(F=P_T(q,1)\). This is a structural partial result, not a full solution. Prerequisites: dec14-caterpillar-separation.md §1, dec14-caterpillar-scale.md §§3–4, and dec14-caterpillar-onepole.md §§1–2.

Let \(m=M+1\ge2\) be the number of nonleaf sites, indexed along the path. Write \(b_i=\deg(v_i)-1>0,\ U=\sum b_i\), \(R=8\cdot3^{m-1}\), \(D=R(15m+8R)\). Put
\(\mathcal V=\{\mathbf1_I-\mathbf1_J: I,J\text{ independent on the path}\}\);
both I and J may independently be empty. Common sites can be canceled. These vectors lie in \(\{-1,0,1\}^m\).

**Theorem.** If the tree has a nonisomorphic caterpillar rival with the same F, then among \(\mathcal V\) are two linearly independent vectors v and u satisfying
\[
                   0< |v\cdot b|\le4D,\qquad |u\cdot b|\le16D.
\]
No assumption on the rival is needed. There is no required scale, separation between neighboring sites, distinctness, or common modulus.

For \(m\ge3,\ U>2\), the fraction of exceptional positive profiles at total U is therefore bounded by
\[
       \min\left(1,\ 
       9^m(8D)(32D+1)\frac{(m-1)(m-2)}{(U-1)(U-2)}\right).
\]
For fixed m the possible exceptional count is \(O_m(U^{m-3})\), as opposed to the earlier \(O_m(U^{m-2})\). In particular this is an obstruction to whole families of competitors on a **single** resonant hyperplane, not a search to a larger tree order. Every collision also needs an unequal-cardinality near equality by the earlier separation theorem.

## More general criterion

Suppose there is a nonnegative integer anchor profile a such that
\(b=a+r\mathbf1_{\{j\}}\) for a single signed integer r and site j. Assume
\[
       v\in\mathcal V,\quad |v\cdot a|\le4D+2|r|\quad\Longrightarrow
                   \quad v\cdot a=0.                                    \tag{1}
\]
Equal sums of a are permitted even at independent sets of **different sizes**. Then F distinguishes this tree from every other caterpillar.

Indeed, in the matched components of separation §1 corresponding b and rival \(b'\) color sums are within \(2D\). Thus every independent set I on the rival has its \(b'(I)\) within \(2D+|r|\) of some anchor sum \(a(J)\), by putting it in a single color and coloring the outside with two other colors. The numerical value of the nearby anchor sum is unique by (1). Call it \(\phi(I)\). For every proper path coloring of the rival the four decoded values equal those of the original anchor on any compared coloring in its component; thus they sum to \(\sum a_i\). Comparing two colorings obtained by using one color on I or two colors on a partition of I (outside colored by the two remaining colors) proves \(\phi(I)=\sum_{i\in I}a'_i\) for \(a'_i=\phi(\{i\})\), as \(\phi(\varnothing)=0\).

Now sum the component identities by their common anchor sums, multiplying each by the monomial in independent color variables y with those exponents. Put \(\delta_i=b'_i-a'_i\), of total r. With the stationary notation in onepole §1 we have
\[
 Z\,\mathbb E\left[ W_{X_j}^r\prod_i y_{X_i}^{a_i}\right]=
 Z\,\mathbb E\left[\prod_i W_{X_i}^{\delta_i} y_{X_i}^{a'_i}\right].
\]
At \(\mathbf y=\mathbf1\) the span formula forces \(\delta=0\) if \(r=0\), and \(\delta=r\mathbf1_{\{j'\}}\) for some \(j'\) otherwise. In the former case apply scale §§3–4 to the positive profiles \(a=b,\ a'=b'\); in the latter apply onepole §2, whose positivity requirement away from the marked site follows at once from that of b and \(b'\). This proves (1)'s criterion.

## Two relations and counting

From a collision choose v with \(0<|v\cdot b|\le4D\), possible by the contrapositive of (1) with \(r=0\). Replace v by its negative if needed so \(s=v\cdot b>0\). Suppose that every u with \(|u\cdot b|\le16D\) in \(\mathcal V\) is proportional to v. If v has a negative coordinate j, take \(r=-s,\ a=b+s\mathbf1_{\{j\}}\). Otherwise v has only positive and zero entries. Every site in its support then gives a singleton vector with value \(\le4D\), so by proportionality v itself is a singleton j; take \(r=s=b_j,\ a=b-s\mathbf1_{\{j\}}\). In either case a is nonnegative and \(v\cdot a=0\). If \(|u\cdot a|\le4D+2|r|\), then \(|u\cdot b|\le4D+3|r|\le16D\), hence \(u\cdot a=0\) by proportionality. This contradicts the criterion.

For counting, to count pairs of independent vectors v,u it suffices to use \(9^m\) possibilities. If \(\mathbf1,v,u\) are linearly independent, fix every entry of b except three giving a nonsingular minor. There are at most \(\binom{U-3}{m-3}\) ways to choose the fixed positive coordinates while leaving a sum at least three. For each of the at most \(8D(32D+1)\) choices of the two dot products and the prescribed total, the remaining three entries are unique. Divide by \(\binom{U-1}{m-1}\).

If the three rows are dependent, write \(\mathbf1=c v+d u\). Picking an invertible two-column minor of \(v,u\) gives \(|c|,|d|\le2\) since entries lie in \(\{-1,0,1\}\). Therefore \(U\le40D\). In this range the displayed upper bound is 1 already, so the counting claim remains valid. 
