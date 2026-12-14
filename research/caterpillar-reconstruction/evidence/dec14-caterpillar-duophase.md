# Two alternating phases of arbitrary long lengths

A partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Write the numbers of pendant leaves at the vertices of the canonical nonleaf spine as a word in nonnegative integers, with positive first and last letters. This determines the caterpillar up to reversal.

**Theorem.** For an absolute constant C, every word
\[
                   1\; 0^{d_1} 1^{d_2} 0^{d_3}\cdots 1^{d_{r-1}}0^{d_r}\;1,
       \qquad r\ge3\ {\rm odd},\qquad d_i>\exp(Cr^2)
\]
is distinguished among **all** caterpillars by the four-color specialization already at \(t=1\). The exponents here are run lengths. In particular, the word can have independently long occupied and bare stretches with no upper bounds and an unbounded number of both. No degree, word, or spacing conditions are imposed on a rival. The theorem does not settle general reconstruction.

Part I (§§1–4 below) proves exact reduction of an arbitrary rival to the same type and grouping of the scalar into directional amplitudes. Part II (dec14-caterpillar-duoinverse.md) proves that this grouped inverse problem always has a unique solution up to reversal. The proof combines two different transfer matrices; in contrast with a one-background spacing theorem, short spacings within a group of occupied sites are allowed for arbitrarily many sites in a row.

## 1. Energy and projection

Write \(x_c=q^c,\ c=0,1,2,3,\ S=\sum x_c,\ B_c=S-x_c\),
\(K=J-I\), where J is the all-ones matrix, \(G_e=\operatorname{diag}(x_c B_c^e)\), \(T_e=K G_e\). With \(\langle f,g\rangle=f^\top K^{-1}g\), every \(T_e\) is self-adjoint, and the scalar for the word \(\ell_0\ldots\ell_M\) is
\[
 F=\left\langle {\bf1}, T_{\ell_0}\cdots T_{\ell_M}{\bf1}\right\rangle .
\]
By dec14-caterpillar-five.md §1 this determines M and \(\sum\ell_i\), hence the two charges
\(S_0=\sum(1-\ell_i),\ S_1=\sum\ell_i\).

As in dec14-caterpillar-dark.md §1, put \(b_i=\deg(v_i)-1=\ell_i+1-[i=0]-[i=M]\). The scalar determines \(b^\top Rb\) for \(R_{ij}=(-1/3)^{|i-j|}\): take the color-sum variance under uniform proper four-colorings. The covariance of two vertices is the one-color variance times \((-1/3)^{\rm distance}\) by conditioning along the path; at distance two count \(\sum\binom{b_i+1}2\), at distance \(j+2>2\) count \(\sum b_i b_{i+j}\). Extend b by zeros outside its interval. The Fourier multiplier of R is \(8/(10+6\cos\theta)\), so subtracting \(1/2\) gives a function bounded above and below by positive constants times \(1-\cos\theta\). Parseval yields
\[
 b^\top Rb-\tfrac12(3\sum b_i-2(M+1))
 =\tfrac12\sum_{i=0}^M(b_i-1)(b_i-2)+\Theta\big(\sum_{i\in\mathbb Z}(b_{i+1}-b_i)^2\big).
\]
Both terms are nonnegative. The target costs \(O(r)\), so the rival also has only \(O(r)\) maximal runs of zeroes and ones, and the sum of all letters exceeding one is \(O(r)\). This eliminates the dependence on the total number of leaves in the spacing bound.

For \(s=0,1\) use the positive Perron root \(\lambda_s\) of \(T_s\) and set
\[
 g_{s,c}=x_cB_c^s,\quad v_{s,c}=1/(\lambda_s+g_{s,c}),\quad l_s=G_s v_s,\quad
 \mu_s=1/(v_s^\top l_s),\qquad z_s^2=\lambda_s\mu_s.
\]
Here \(\sum l_{s,c}=1,\ K l_s=\lambda_s v_s\), and \(\psi_s=z_s v_s\) has unit norm in the given bilinear form. The projector acts by \(f\mapsto\psi_s\langle\psi_s,f\rangle\).

Fold the target's two singleton ends. Start a budget \(B_0=\exp(C_0 r^2)\), large enough to dominate the exceptional letters and run count and the grouping bound in §4. On the rival successively fold any maximal 0 or 1 run of length at most \(D_0\) times the current budget, adding its length to the budget, until no such run remains; all exceptional letters are folded from the start. Folded sites merely become part of exact intervening words, without changing the list of other maximal runs. The final budget \(B_*\) is at most \(B_0(1+D_0)^{O(r)}\). Fix the absolute \(D_0\) sufficiently large as below, and then C large enough that all target internal runs are longer than \(D_0B_*\), and at least one run survives on the rival by the common M.

In the two scalar formulas, replace each surviving \(T_s^d\) by \(\lambda_s^d\) times its projector and divide by \(\lambda_0^{S_0}\lambda_1^{S_1}\). These two replaced expressions agree **exactly**. Here is the norm argument, extending dark.md §2. On \(3/2\le q\le2\) both matrices have simple nonzero eigenvalues by secular interlacing (their g entries are distinct: for \(s=1\), \(g_i-g_j=(x_i-x_j)(S-x_i-x_j)\)). The subdominant moduli relative to each Perron root are uniformly bounded by some \(\eta<1\), since each square matrix \(T_s^2\) has strictly positive entries. Expansion over modes bounds the replaced difference by
\(\exp(O(B_*))\eta^{D_0 B_*}\), since long powers cancel against the denominator apart from normalized eigenvalue ratios, except for charges of the folded sites. Every replaced expression lies in \(\mathbb Q(q,\lambda_0,\lambda_1)\), and is a sum of at most \(\exp(O(B_*))\) products of \(O(B_*)\) factors from a fixed finite set (use projector entries, not their square roots). Thus a fixed integer polynomial raised to an \(O(B_*)\)-th power clears denominators and gives an integral element over \(\mathbb Z[q]\). Its field norm is an integer polynomial of degree \(O(B_*)\) by polynomial growth of each fixed conjugate factor at infinity. All clearing factors and conjugate products are bounded by \(\exp(O(B_*))\) on this interval. The norm is therefore bounded by \(\exp(O(B_*))\eta^{D_0 B_*}\), with constants independent of \(D_0\). A nonzero integer polynomial of degree n has supremum at least \(n!/(4n)^n\) there by the n-th finite difference (at least 1 for constants). This proves the identity.

## 2. Independent branches and projected words

For either matrix the quartic is \(y^4-e_2(g)y^2-2e_3(g)y-3e_4(g)\). The bare quartic is irreducible over \(\mathbb C(q)\) by dec14-caterpillar-tail.md §1. Its cubic resolvent at \(q=2\) is \((y+70)(y^2+768)-240^2\), which has no root modulo 31. The occupied quartic for \(T_1/q\) specialized at \(q=2\) and its cubic resolvent are irreducible modulo 19 and 11 respectively by dec14-caterpillar-dual.md §1. These tests suffice over \(\mathbb Q(q)\) by monicity and Gauss' lemma. Both Galois groups thus have order divisible by four and three and are \(A_4\) or \(S_4\). At \(q=0\) the roots have respective leading terms
\[
 T_0:\ \pm q^{1/2}, -2q^2,-3q^3/2;\qquad T_1:\ \pm q,-2q^2,-3q^3/2.
\]
Each lift is simple after substitution on the indicated scale. Thus conjugating \(q^{1/2}\) to \(-q^{1/2}\) swaps two bare roots and fixes all occupied roots. Its conjugates generate \(S_4\) on the first factor since the bare action contains \(A_4\), transitive on unordered pairs. Consequently the two actions are independent. They can in particular send the two projected branches independently to P (the positive leading branch) or D (the \(-3q^3/2\) branch). P is the positive root on the positive axis near zero; no analytic continuation prescription is needed.

For a folded word W of length m and letter sum L put \(C(W)=\lambda_0^{m-L}\lambda_1^L\), \(T_W=\prod_{e\in W}T_e\) in order. The replaced expression is the product of two end factors \(E_s(W)=\langle {\bf1},T_W\psi_s\rangle/C(W)\) with W read from the outside, and interior factors \(H_{st}(W)=\langle\psi_s,T_W\psi_t\rangle/C(W)\). An interior W either is empty with \(s\ne t\), or begins with a letter not s and ends with a letter not t. A nonempty end W begins with a positive letter and ends with a letter not s. On the target both ends are \(E_0(1)\) and every interior factor is \(H_{01}(\varnothing)=H_{10}(\varnothing)\).

We compare orders at zero on the four independent choices of branches, ignoring the signs of square roots consistently (they cancel in the products). Write \(o_{PD}\), for example, for the order using P on \(T_0\) and D on \(T_1\). On branch D for either s,
\[
 \mu_s\sim q^3/4,\quad z_s^2\sim-3q^6/8,\quad l_s\to(1,1,1,-2).
\]
For \(a\ne0,\ a\ge-s\), put \(u_{s,a}=B^a l_s\), with diagonal B understood. Then \(u_{s,a,0}\sim q^a\), and the leading terms of \(Ku_{s,a}\) are
\[
          (q,q^{-1},q^{-1},q^{-1})\ (a=-1),\qquad
          (-a q,-1,-1,2)\ (a>0).                              \tag{1}
\]
Indeed \(\sum_{c>0}l_{s,c}=1-l_{s,0}=O(q^2)\), and the linear coefficients of \(B_1,B_2,B_3\) are \(0,1,1\).

On DD the empty interior amplitude has order zero and leading magnitude one, by \(H_{01}=z_0 z_1 l_0^\top v_1/\lambda_0\); the empty end \(z_s/\lambda_s\) also has order zero. A one-letter interior has order zero and leading magnitude one by dominance of color 3 in \(z_s z_t v_s^\top G_e v_t/C(e)\). A two-letter interior with letters \(s+a,t+b\) has
\[
        H=\frac{z_s z_t}{C(W)} u_{s,a}^\top K u_{t,b}.
\]
Its order is zero with leading magnitudes \(2/3,1,1+\max(a,b)/6\), respectively for two negative shifts, two positive shifts, and mixed shifts. In fact the nonzero-color sum tends to \(-6\), with corrections \(2,0,-\max(a,b)\) from color zero by (1), and prefactor magnitude \(1/6\).

For a one-letter end \(E_s(e)\) the shift \(a=e-s\) is positive. Its order on DD is one for \(a\ge2\), and three or two for \(a=1\) with \(s=0,1\) respectively. Indeed its numerator is \(z_s\sum_c u_{s,a,c}\). At \(a=1\) the sum is \(\lambda_s\sum_c x_c v_{s,c}\), by \(l_{s,c}=1-\lambda_s v_{s,c}\) and \(\sum l_{s,c}=1\). This is exactly \(\lambda_0\) for \(s=0\), and has order two for \(s=1\).

All longer interiors (\(m\ge3\)) and ends (\(m\ge2\)) have strictly negative DD order. Remove both extremes of an interior, or just the innermost extreme of an end. Sum over proper color paths on the remaining k vertices. The factors at the exposed colors are (1), one per removed extreme; each remaining vertex has orders \((e,1,2,3)\) with positive leading coefficients. The prefactor has order \(-3k\). A minimum path cannot start or end with color 3, since replacing it by 1 or 2 avoiding its only neighbor reduces order. Thus by (1) every minimum path has the same leading sign, even if \(k=1\) and both factors apply at the same vertex. Alternating colors 1 and 2 shows strict negativity. Hence the maximum total order six, attained by the target, forces **both ends to be exactly \(E_0(1)\)** and every interior to have length at most two.

## 3. Removing the remaining folded interiors

Cancel the matching end amplitudes. On P use the following leading terms, obtainable by substitution:
\[
\begin{array}{c|c|c|c}
 s&\lambda_s& z_s^2 & l_s\ \text{entrywise}\\\hline
0&q^{1/2}&q^{1/2}/2&(1,q^{1/2},q^{3/2},q^{5/2})\\
1&q&2q^2&(1/2,1/2,q,q^2)
\end{array}
\]
For an interior factor define
\[
                     \Psi=o_{DP}+o_{PD}+15o_{PP}.
\]
For the empty transition the orders \(o_{PP},o_{DP},o_{PD}\) are \(-1/4,2,7/4\), so \(\Psi=0\). Use the expression in §2 or its transpose: on DP, \(v_0^\top l_1\sim-1/(2q)\); on PD, \(l_0^\top v_1\sim1/q\). Its PP leading magnitude is \(1/2\).

For length one or two, the orders of the z and charge prefactors contribute zero to \(o_{DP}+o_{PD}-o_{PP}-o_{DD}\), as they are sums of single-phase orders. When \(s=t\) the same is true of the entire expression. Since \(o_{DD}=0\), in such cases \(\Psi=16o_{PP}\).

* For a singleton e between equal phases \(o_{PP}=-|e-s|/2<0\). Between unequal phases we can take \(s=0,t=1\) and \(e\ge2\). Here \(o_{PP}=1/4-e/2\), while the raw \(v_0^\top G_e v_1\) has orders \(-1/2,-3,-1,0\) on PP, DD, DP, PD. In the mixed cases use \(u_{0,e}^\top v_1\) on DP (leading \(-1/(2q)\)) and \(v_0^\top u_{1,e-1}\) on PD (leading \(-1\), from the correction \(-q/\lambda_0^2\) to \(v_{0,1}\)). Thus \(\Psi=16o_{PP}+5/2<0\).
* For length two \(W=(s+a,t+b)\) put \(\delta_s=(1-s)/2\). Positivity and distinct adjacent colors give
\[
 m_0=\min(a+\delta_t,b+\delta_s,1+\delta_s+\delta_t),
 \qquad o_{PP}=-1/2+(s+t)/4 +m_0-(a+b)/2.                  \tag{2}
\]
For equal phases this is nonpositive with equality only at \(H_{00}(11),H_{11}(00),H_{11}(22)\), of respective PP leading magnitudes \(1,1,3\). For \(s=0,t=1\) take \(a\ge1\), \(b=-1\) or \(b\ge1\). The raw product \(u_{0,a}^\top K u_{1,b}\) has orders \(m_0,0,0,1/2-[b=-1]\) on PP, DD, DP, PD by (1). In particular on DP the leading coefficient is \(-(a+1)/2\) for \(b=-1\), \(-1/2\) otherwise. Now \(o_{PP}<0\), and \(\Psi=16o_{PP}+1/2-[b=-1]-m_0\le16o_{PP}<0\).

Thus only empty transitions and the three equality types in (2) survive. The PP order fixes the count of empty transitions, so these may also be canceled. The DD leading magnitude excludes \(H_{11}(00)\). The PP leading magnitude then excludes \(H_{11}(22)\). Finally \(H_{00}(11)\) has DP order four (the numerator has order six and the denominator order two), so these too are absent. This proves the rival has **exactly the target form**, with the same r, all its internal run lengths greater than \(D_0B_*\).

## 4. Directional grouping

We give the details to make the implicit growth rate independent of any fixed-length cutoff. Expand each full scalar as a sum over assignments \(\xi=(\xi_1,\ldots,\xi_r)\) of one of four modes to every internal run. With \(s_j=[j\text{ is even}]\) the terms are
\[
 L_{\xi_1} L_{\xi_r}
 \prod_{j=1}^{r-1}\langle\psi_{s_j,\xi_j},\psi_{s_{j+1},\xi_{j+1}}\rangle
 \prod_{j=1}^r\lambda_{s_j,\xi_j}^{d_j},\qquad
 L_i=\langle {\bf1},T_1\psi_{0,i}\rangle.
                                                               \tag{3}
\]
The \(\psi\)'s use the same projector convention as above, now on each branch. The whole coefficient is rational in q and the roots because square roots occur in pairs. It can equivalently be formed from the r eigenprojectors. After multiplying all terms by common denominators, the polynomial coefficients multiplying the eigenvalue monomials have degree \(O(r)\) in q and the roots.

In a minimal linear dependence over constants among the at most \(N=2\cdot4^r\) nonzero terms from both words, every pair of monomial exponent vectors differs in each of its eight entries by at most \(\exp(O(r))\). For detail, work over the joint splitting field of the two quartics over \(\mathbb Q(q)\), of degree at most 576. Use the Wronskian derivation in tail.md §1, multiplying \(d/dq\) by all eight roots and all eight characteristic-polynomial derivatives evaluated at the respective roots. This raises polynomial degree by at most an absolute constant, also giving polynomials of bounded degree for the logarithmic derivatives of the roots. Divide each Wronskian column by its eigenvalue monomial. Every minor now has degree \(O(N(r+N))\). For a minimal relation of k terms all minors omitting one term and using rows of orders \(0,\ldots,k-2\) before division are nonzero constant multiples (the Wronskian test by reduction to distinct Taylor orders at a regular point). These constant multiples, being ratios in the splitting field, are algebraic constants; conjugation sends them to nonzero constants as well. Thus the ratios of the monomials, up to constants, are ratios of two nonzero polynomials of degree \(O(N(r+N))\) under every conjugation. A polynomial expression of this degree in q and the integral roots has order at zero at most \(O(N(r+N))\): its norm is a polynomial of this degree up to an absolute factor by growth at infinity and no conjugate has a pole at zero.

By §2 this bounds the scalar product of a difference vector with every independent conjugate of \((1/2,1/2,2,3;1,1,2,3)\). Its four entries in each phase have sum zero by common phase totals. In each factor the projection is at least doubly transitive, so averaging over the permutations putting a chosen entry at the final position, and all permutations of the other factor, bounds the chosen entry by this same order of magnitude. This proves the claim.

On the \(2r\) lengths impose the common phase totals (sums on the two sides equal, not prescribed) and all differences of the eight exponents within each minimal dependence, with their actual right sides. Coefficients and right sides are bounded by \(\exp(O(r))\). In the nonnegative orthant the resulting pointed polyhedron has every vertex coordinate at most \(\exp(O(r^2))\) by Cramer's rule. Set \(C_0\) in §1 large enough that every actual coordinate exceeds this. The recession cone contains a strictly positive vector: in every coordinate some recession ray must be positive by the vertex-plus-rays decomposition, so sum these rays. The data are rational, so after scaling we get strictly positive integer directions \(a_j,a'_j\).

These directions define a grouped variable for each mode, with vector mass
\[
                w_i=\sum_{\xi_j=i} a_j\,{\bf e}_{s_j}\in\mathbb Z_{\ge0}^2 ,
                                                               \tag{4}
\]
using the ordinary horizontal and vertical unit vectors for phases 0 and 1 respectively. Use the rival directions in its terms. Every minimal dependence has constant mass list by construction. Any dependence is a sum of minimal ones by elimination of coefficients. Thus at **every fixed mass list** the sums of (3) agree separately. These identities use the true lengths d in the powers, not the directions. They pass to expansions near \(q=1\) with any consistent labeling of the roots. A zero term can be ignored; in fact no factor in (3) vanishes identically by the local expansions in the companion inverse.

The grouped inverse (dec14-caterpillar-duoinverse.md) applies and gives equality of the actual lengths up to reversal. Its proof requires no spacing hypothesis on the true lengths. Combined with §§1–3 this proves the theorem.

### Supplementary replay

Run dec14-caterpillar-duophase.py under Python 3 with assertions enabled. It checks the local factors in both notes, not by testing all caterpillars. The second line counts one-interval, two-negative, three-negative first-variation, and three-negative symmetric second-variation comparisons by direct series expansions modulo 1009. Expected:

    branch motifs [3248, 1625, 2, 26, 196]
    inverse jets [735, 1668, 1110, 510]
