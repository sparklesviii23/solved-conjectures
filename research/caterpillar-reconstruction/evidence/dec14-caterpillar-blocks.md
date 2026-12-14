# Arbitrary leaf blocks with sufficiently long intervening paths

A partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The color-usage variable **is retained**. Companions in this folder are dec14-caterpillar-five.md (§1 content), tail.md (§§1–2 spectral bounds), finite.md (§§2–4 triple palettes and Wronskians), and lattice.md (precursor for unit blocks).

Write a caterpillar in canonical nonleaf-spine order as
\[
 B^{e_0} A^{d_1} B^{e_1}\cdots A^{d_r}B^{e_r},
 \qquad e_i,d_j\ge1.
\]
Each B attaches one pendant leaf; A advances one edge on the nonleaf spine. Here \(L=\sum e_i\) is the number of leaves and \(M=\sum d_j\). These two numbers are determined by the invariant by five §1. The word is unique up to reversal.

**Theorem.** Let
\[
 N=8\cdot4^L,\quad E=1000N\big(100(L+1)+100N\big),\quad
 H=10E+100(L+1),\quad R_0=(2L)!\,H^{2L},\quad
 C_L=L R_0(E+1)^L.
\]
Whenever \(r\ge1\) and every \(d_j>C_L\), the full four-color principal specialization distinguishes this caterpillar from **all other caterpillars**, with no assumed restrictions on the rival. In particular all block sizes can be independent, even equal to one, and the separations can be arbitrary integers above a threshold \(\exp(O(L^2))\). The case \(r=0\) is a star and immediate from \(M=0\).

The central result below is the inverse problem for grouped spectral amplitudes, §§2–7: arbitrary positive integer directions, arbitrary signed offsets, arbitrary positive block sizes. There is no magnitude requirement for this inverse problem. The large-spacing bound is used only in §1 to obtain the grouped data from the two given univariate polynomial identities. Nothing here proves the conjecture without a spacing condition.

## 1. Why the spectral amplitudes can be grouped

Use the full palette 0123 and the sum of all four triple palettes; both are known, the latter from the coefficient of \(t^3\) plus twice that of \(t^2\). On a palette J, set
\(x_c=q^c,\ D=\operatorname{diag}(x),\ S=\sum x_c,\ A=\mathbf1 x^{\mathsf T}-D,\ B=SI-D\), and evaluate between \(x^{\mathsf T}\) and \(\mathbf1\). Write \(\lambda_i\) for the eigenvalues of A and
\[
 r_i=(1/(\lambda_i+x_c))_c,\quad
 \mu_i=(r_i^{\mathsf T}D r_i)^{-1},\quad
 K_i(e)=r_i^{\mathsf T}D B^e\mathbf1,\quad
 Z_{ij}(e)=r_i^{\mathsf T}D B^e r_j,\quad H_i(e)=\mu_i Z_{ii}(e).
\]
Use each eigenprojector \(\mu_i r_i r_i^{\mathsf T}D\) for the corresponding power of A. The coefficient at a sequence \(\xi=(\xi_1,\ldots,\xi_r)\) of modes is
\[
 C_\xi=K_{\xi_1}(e_0)K_{\xi_r}(e_r)
   \prod_{j=1}^r\mu_{\xi_j}
   \prod_{j=1}^{r-1}Z_{\xi_j,\xi_{j+1}}(e_j).                \tag{1}
\]
The full term is \(C_\xi\prod_j\lambda_{\xi_j}^{d_j}\).

First we exclude a short positive gap on the rival. There are at most \(L-1\) gaps on either side. By the common total M, at least one rival gap exceeds \(R_0(E+1)^L\). Among the L intervals \((R,(E+1)R]\), \(R=R_0(E+1)^j,\ 0\le j<L\), one is empty of rival gaps. Fold all rival gaps \(\le R\) into the adjacent B blocks and expand only the other powers of A; expand all the target gaps. For this step use **only the four-color scalar**. As in lattice §1, after clearing the projector denominators the polynomial coefficient outside each eigenvalue monomial has weight at most \(50(L+1)R\); there are at most N terms. Tail §1 gives exponent differences at most ER in each minimally linearly dependent set. Thus every one-mode identity holds separately. In that identity compare 3-adic contents at \(q=1+3z\) on the branch with constant term 3, as in tail §2. Each endpoint K and interior H of a folded motif has content its B count, by five §1. The total content is therefore L plus the sum of the expanded gaps, apart from a common factor \(\mu\). This forces the expanded rival gaps to sum to M. Hence there were no folded gaps, and every spacing on either side is \(>R_0\).

Now use both scalar comparisons, expanding all A powers. Keep all B factors in the fixed coefficients. By tail §1 and finite §§2–4 the following monomial exponents differ by at most E on any common minimal linear dependence over the constants:
* For the four-color scalar use the four eigenvalues themselves.
* For triples use the two eigenvalue ratios for each of \(012,013,023\), and q. Write \(M=3m+\beta\), \(0\le\beta<3\). As in finite §2 remove the common \(2^m\); for a term of palette \(J\) the two ratio exponents are \(\sum_{\xi_j=i}d_j-m\) for \(i=1,2\), and for the other palettes' ratios they are zero. The q exponent is \((\sum_{c\in J}c)m\); handle 123 as a copy of 012 with the extra exponent \(n=1+L+M\). The factor \(\lambda_3^\beta\) stays in the fixed coefficient. The three cubic splitting fields allow independent transpositions as proved in finite §3.

For clarity about constants, there are at most N terms per comparison. Clearing projector denominators costs at most \(54L\), and fixed factors (initial vector, B powers, bounded root power) cost at most \(9+3L\). Thus the Wronskian estimate \(864N(100(L+1)+86N)\) of finite §4 for triples, and the smaller four-color bound, are below E. This use of finite does not require prescribing a bound on a B exponent other than L.

In the variables d and \(d'\) of both trees impose their common total, meaning just \(\sum d_j=\sum d'_j\), and the fixed differences of every pair of the indicated exponents in every minimal dependence. After substituting \(m=(M-\beta)/3\) and multiplying by 3 where needed, all entries and right sides have magnitude at most H. The homogeneous system has a strictly positive integral solution \(a,a'\): as in lattice §1 the affine system in the nonnegative orthant is a pointed polyhedron, its vertices have every coordinate at most \(R_0\) by Cramer, and the actual solution exceeds this in every coordinate. Thus the recession cone has a strictly positive vector, which may be chosen rational and scaled to integers. We may make the common sum of directions a multiple of three.

Write \(\delta=d,\ \delta'=d'\). Assign mass \(w_i=\sum_{\xi_j=i}a_j\) to each mode, and use \(a'\) on the rival. For the four-color comparison every minimal dependence has constant mass vector by construction. For the 013 comparison take any assignment using only one or two of its three modes. Its ratio direction vector \((w_1-T/3,w_2-T/3)\), with \(T=\sum a_j\), is nonzero because a mode is absent. No minimal dependence containing this term can therefore involve another palette, and this vector determines all its masses. Since any relation is a sum of minimal relations, in both 0123 and 013 we have the following identities (for 013 we require only supports of size at most two):
\[
 \sum_{\xi:\,w(\xi)=w} C_\xi \prod_j\lambda_{\xi_j}^{\delta_j}
 =
 \sum_{\xi:\,w'(\xi)=w} C'_\xi \prod_j\lambda_{\xi_j}^{\delta'_j}.          \tag{2}
\]
We have restored any common clearing factors. From now on we use only (2), the common totals \(L,T,\Delta=\sum\delta_j\), strictly positive integral directions and block sizes, and integral offsets, not necessarily positive.

## 2. Local factors and recovery of unordered blocks

For each palette independently center the labels at their mean and set \(x_c=\exp(\gamma_c z)\) with \(\gamma_c=c-\operatorname{mean}(J)\). This multiplies every term of (2) by a common factor by homogeneity. Write \(p=|J|-1\in\{2,3\}\). Near zero the positive mode has \(\lambda_+\to p,\ \mu_+\to p+1\); the p negative modes have
\[
 \lambda_i=-1-\alpha_i z+O(z^2),\qquad
 \mu_i=c_i z^2+O(z^3),
 \quad \sum_c(\gamma_c-\alpha_i)^{-1}=0,\qquad
 c_i=\left(\sum_c(\gamma_c-\alpha_i)^{-2}\right)^{-1}.
\]
These are analytic branches by the simple roots of the limiting secular equation (multiply \(\sum x_c/(\lambda+x_c)=1\) by z). For \(p=3\) the pairs \((\alpha_i,c_i)\) are
\[
 (0,9/80),\quad (\pm\sqrt5/2,1/10),\qquad
 \alpha_i^2-\alpha_j^2=-100(c_i-c_j).
\]
In either palette and for negative modes, put
\[
 k_p(e)=1-\frac{p+1}{p}e,\quad
 f_p(e)=-\frac e p+\frac{p+1}{p^2}\binom e2,\quad
 b_p(e)=\frac1{p^2}\binom e2-\frac{p+1}{p^3}\binom e3+\frac{e f_p(e)}{2p},
 \qquad \kappa_p(e)=f_p(e)/k_p(e).
\]
For different negative modes i,j define
\[
 B_{ij}(e)=\frac{Z_{ij}(e)}{\sqrt{H_i(e)H_j(e)}},
\]
with the square roots positive at zero. The local expansions used below are
\[
 \begin{split}
 H_i(e)&=(S+\lambda_i)^e+\mu_i\big(p^e f_p(e)+O(z)\big),\\
 K_i(e)/p^e&=k_p(e)+\alpha_i f_p(e)z+O(z^2),\\
 B_{ij}(e)&= f_p(e)+(\alpha_i+\alpha_j)b_p(e)z+O(z^2).                 \tag{3}
 \end{split}
\]
For example write \(B=(SI+A)-\mathbf1x^{\mathsf T}\). In \(Z_{ij}\) the term with no rank-one selection is zero off the diagonal and \((S+\lambda_i)^e/\mu_i\) on it. The remaining terms are
\[
 -\sum_{a+b=e-1}(S+\lambda_i)^a(S+\lambda_j)^b
 +\sum_{a+b+h=e-2}(S+\lambda_i)^a(S+\lambda_j)^b F(B^h),
\]
by the first and last selections. Also \(K_i(e)=(S+\lambda_i)^e-\sum_{a+h=e-1}(S+\lambda_i)^a F(B^h)\). Since \(F(B^h)=(p+1)p^h+O(z^2)\) and \(S=p+1+O(z^2)\), expansion gives (3).

Write \(T_k=\sum_{j\le k}a_j,\ D_k=\sum_{j\le k}\delta_j\), with \(T_0=D_0=0\). At each \(0<u<T\) let \(e^+_u\) be the block size at \(T_k=u\), or zero if there is none; \(e^-_u=e^+_{T-u}\). Extend this convention of orientation by setting \(e^+_0=e_0,\ e^-_0=e_r\). The question is to assign the two sides consistently.

For different negative modes i,j divide the left side of (2) at masses \(w_i=u,\ w_j=T-u\) by the one-mode sum at j times \(\mu_i\); these denominators are nonzero since \(k_p(e)\ne0\) for positive e. In the limit the only surviving assignments have exactly two runs of modes, giving
\[
                         f_p(e_u^+)+f_p(e_u^-).
\]
Indeed a switch costs one additional \(\mu\) and its off-diagonal factor in (3); all endpoint ratios tend to 1. The same holds on the rival. The two functions \(f_3(e)=e(2e-5)/9,\ f_2(e)=e(3e-7)/8\) are independent combinations of e and \(e^2\). Thus the unordered pair at each u is known, including multiplicities and zeros, which determines r and the total interior mass \(\sum_{k=1}^{r-1}e_k\). The endpoints' sum is then known by L, and their unordered pair follows from the leading term of the one-mode sum, proportional to \(k_3(e_0)k_3(e_r)\). Indeed the one-mode term divided by \(\mu_i(-1)^\Delta 3^L\) tends to precisely that product.

## 3. Further local information

At an occupied oriented cut of mass u, viewed first from the left, let the local size be \(e=e_k,\ T_k=u\). Define
\[
 X_p=D_k+\kappa_p(e_0)-\frac1p\left(\sum_{0<h<k}e_h+e/2\right).
\]
Use the reversed word for a cut viewed from the right. For the four-color palette only define
\[
 \begin{split}
 g(e)&=e(2e+195)/9=f_3(e)+200e/9,\\
 \Lambda(e)&=-\frac{e(e-1)(2e^2-52e+93)}{27(4e-3)^2},\\
 Y&=100\Lambda(e_0)+\sum_{0<h<k}g(e_h)+g(e)/2 .
 \end{split}
\]
Set \(\ell=\log(-\lambda_i)-\log(-\lambda_j)\). The exact factor of a single switch is \(B_{ij}(e)\) times
\[
 \frac{K_i(e_0)}{K_j(e_0)}
 \left(\frac{H_i(e)}{H_j(e)}\right)^{1/2}
 \prod_{0<h<k}\frac{H_i(e_h)}{H_j(e_h)}
 \left(\frac{\lambda_i}{\lambda_j}\right)^{D_k}.
\]
This last expression has logarithm \(\ell X_p+O(z^2)\) for both palettes, and for the four-color palette its logarithm is
\[
                        \ell X_3+(c_i-c_j)Y z^2+O(z^3).           \tag{4}
\]
To check the quadratic coefficient, put \(C(e)=\binom e2/9-4\binom e3/27\). In the log of the K ratio, after subtracting \(\kappa_3(e)\ell\), the second coefficient is
\((\alpha_i^2-\alpha_j^2)\{C(e)/k_3(e)+\kappa_3(e)(1-\kappa_3(e))/2\}\) by the K expansion above. This is \(100(c_i-c_j)\Lambda(e)\). In the log of the H ratio, after adding \(e\ell/3\), it is
\((c_i-c_j) f_3(e)-\tfrac{2e}{9}(\alpha_i^2-\alpha_j^2)\). This gives g.

Let \(\partial\) mean original minus rival. Sum over all occupied orientations of u, writing simply \(\sum\). Order one of (2) after the division in §2 gives
\[
                       \partial\sum f_p(e) X_p=0                \tag{5}
\]
for both palettes: all unweighted local B factors agree as a multiset. Define
\[
 N_{p,u}=\sum_{1\le l<k<r:\,T_k-T_l=u} f_p(e_l)f_p(e_k).
\]
Three-run assignments of type j,i,j contribute \(c_j N_{p,u}z^2+O(z^3)\), and those of type i,j,i contribute \(c_i N_{p,T-u} z^2+O(z^3)\) after division. More runs have order at least four. In particular, **once the oriented sizes agree**, adding the two quadratic equations with i,j interchanged gives
\[
                      \partial\sum f_p(e) X_p^2=0 .             \tag{6}
\]
Here the log of the single-switch ratio changes sign on interchange, and \(B_{ij}\) does not. This argument also works before full alignment at an individual u if the sum \(N_{p,u}+N_{p,T-u}\) agrees.

For \(p=3\) write \(f=f_3,\ b=b_3,\ N_u=N_{3,u}\). Adding the two equations *without* assuming alignment still gives separately \(\partial\sum f(e)X_3^2=0,\ \partial(N_u+N_{T-u})=0\), since the squared slope differences for the two extremes versus a center-extreme pair are in ratio 4, and the sums of the c's are not. Subtracting the equations instead and using (3)–(5) with \(c_i\ne c_j\) gives
\[
       \partial N_{T-u}+\partial\sum f(e)Y
                          -100\,\partial\sum b(e)X_3=0 .          \tag{7}
\]
In particular all signs in this formula refer to the normalized **positive** factor \(\mu_i\) in §2, not its negative.

## 4. Orientation equations

Write \(x_u=f(e^+_u)-f(e^-_u)\) for \(0<u<T\), and \(x'_u\) on the rival. In particular \(x_{T-u}=-x_u\). Since
\[
 f(i)-f(j)=(i-j)(2(i+j)-5)/9 ,
\]
a nonzero difference is equivalent to unequal sizes. Classify each such u as class I if \(x'_u=x_u\), and class II if \(x'_u=-x_u\). Give the unequal endpoints the analogous class by comparison of sizes. Both interior classes are closed under reflection.

Using the three negative modes in (2) with positive weights \(u,v,w\) of sum T gives
\[
               \partial(x_u x_v+x_v x_w+x_w x_u)=0.               \tag{8}
\]
Indeed the order-six terms are precisely the three-run assignments. For each order of the three labeled modes, the first and last weights, say u and w, contribute a common nonzero factor times \(f(e^+_u) f(e^-_w)\), zero if either cut is unavailable. The common factor includes \(3^L k_3(e_0)k_3(e_r)(-1)^\Delta\prod c_i\). Summing the six orders gives (8) because the paired sums of f agree. This includes repeated weights.

Two consequences will be used. For interior positions put \(U=(x+x')/2,\ V=(x-x')/2\), extending by zero outside \((0,T)\). If \(a\in{\rm I}, b\in{\rm II}\) and \(a+b\not\equiv0\bmod T\), the sum reduced modulo T belongs to class I with value \(x_a\), or to II with value \(x_b\). For \(a+b<T\) this follows from (8) with \(w=T-a-b\); for larger sums reflect. Also
\[
          \partial N_{T-u}=-\sum_{v+w=u}U_vV_w
             =-U_u\sum_{v<u}V_v-V_u\sum_{v<u}U_v.               \tag{9}
\]
The first equality follows by expanding the convolution of the left and right f sequences, with their sum fixed. The second follows by summing (8) for \(v+w=u\), third weight \(T-u\), with \(x_{T-u}=-x_u\). All indices in (9) are interior.

At any unequal size pair at u, temporarily orient the rival so that the sizes \(i=e^+_u,\ j=e^-_u\) agree with the original there. Let
\[
 E_*=\sum_{0<v<u}(e^+_v-e^{\prime +}_v),\qquad
 J_*=\sum_{0<v<u}(f(e^+_v)-f(e^{\prime +}_v)).
\]
The differences in the right-hand sums are \(-E_*,-J_*\). Then (9) gives \(\partial N_{T-u}=-(f(i)-f(j))J_*\), where \(N\) is unaffected by the temporary reversal. With
\[
 K=\kappa_2-\kappa_3,\quad
 \Omega=K(e_0)-K(e'_0)-E_*/6,\qquad
 \Psi=\Lambda(e_0)-\Lambda(e'_0)+2E_*/9 ,
\]
equations (4)–(7) simplify sharply. In taking the endpoint differences here the two endpoint multisets agree, so the right endpoint again gives the opposite difference.

If exactly one of i,j is zero then (5) implies \(\Omega=0\), since the one occupied X coordinate agrees for each p. If both are positive write \(s=i+j\). Let \(U_*,V_*\) be the changes, original minus rival, in the left and right X coordinates for \(p=3\). For \(p=2\) the changes are \(U_*+\Omega,V_*-\Omega\). Solving (5) (determinant \(ij(i-j)/72\)) gives
\[
 U_*=\frac{(2j-5)(3s-7)}i\,\Omega,\qquad
 V_*=-\frac{(2i-5)(3s-7)}j\,\Omega.                         \tag{10}
\]
Substitution in (7) cancels the \(J_*\) terms by (9), giving
\[
 \Psi=\mathcal R(i,j)\Omega,\qquad
 \mathcal R(i,j)=\frac{(3s-7)(2ij-5s+2)}{9(2s-5)}.             \tag{11}
\]
Indeed \(\partial\sum fY=(f(i)-f(j))(J_*+100\Psi)\), and inserting \(b(e)=e(2e^2+6e-17)/162\) gives \(b(i)U_*+b(j)V_*=(f(i)-f(j))\mathcal R(i,j)\Omega\).

In particular, if the endpoints agree after this temporary orientation, **\(E_*=0\)**. The only possible obstruction for positive i,j would be \(\mathcal R(i,j)=-4/3\), equivalent to \(2ij=5s-10+4/(3s-7)\). For \(s=3\) the right side is odd, and for \(s\ge4\) it is not integral.

## 5. All interior sizes must have the same orientation as a first asymmetry

Use the following consequence of (8). Suppose both interior classes occur, the earliest unequal position a is in I, and the first II position is b. Thus \(a<b,\ a+b<T\), since both classes are reflection stable. Then
\[
                 a+b\in{\rm I},\qquad
   \text{the only class II position in }(0,a+b)\text{ is } b .          \tag{12}
\]
For \(0<j<b\) in I the position \(b-j\) lies in I with value \(-x_j\), by the first consequence of (8) applied to \(T-j,b\). Thus the class I values below b sum to zero. If \(b<j<b+a\) were in I, \(j-b\) would be an unequal position below a. If such j were in II, \(j-a<b\) would be in I, forcing \(b-(j-a)<a\) in I. Both are impossible. Finally the convolution in (9) at \(a+b\) equals \(x_a x_b\ne0\); the right side is zero if \(a+b\) is in II, since the earlier I values sum to zero. This proves (12).

If the endpoints are equal, choose the first unequal interior position, if any, to be in I by orienting the rival. If the endpoints are unequal, align them and for the moment suppose the first unequal interior position is in I. In either situation the existence of II is impossible: (12) gives at \(a+b\) a class I pair with aligned endpoints but \(E_*=e^+_b-e^-_b\ne0\), contradicting §4.

It remains to exclude a **first** unequal interior position of class II when endpoints are distinct and aligned. The next section addresses exactly that case.

## 6. An endpoint obstruction

First record one further observable, valid on either palette. In (2) take a negative mode i of mass u, \(0<u<T\), and the positive mode of mass \(T-u\). Divide by the all-positive amplitude. The order-two coefficient determines
\[
 \sum_{0\le l<k\le r:\,T_k-T_l=u}
       w_l w_k(-1/p)^{D_k-D_l},\qquad
 w_k=e_k-\frac{p}{p+1}[k=0\text{ or }k=r].                  \tag{13}
\]
In fact the multiplier is \(c_i(p+1)/p^2\). Only one contiguous negative run can contribute. The mixed transition \(Z_{i,+}(e)/p^e\) tends to \(-e/p\), by the formula in §2 or by expanding \(r_+\) in its entries:
\(r_{+,c}=1/(p+1)-\gamma_c z/(p+1)^2+O(z^2)\) and \(\sum_c\gamma_c/(\gamma_c-\alpha_i)=p+1\). At an endpoint the K ratio tends to \(k_p(e)=-(p+1)(e-p/(p+1))/p\), which gives the stated weights.

Suppose now the endpoints are aligned and unequal, and a is the first unequal interior position, in II. Orient both words with left size \(u_0\) larger than right size \(v_0\). The offsets of all earlier cuts agree in order. Indeed these cuts, if occupied, have the same positive size on both sides. By (5) and the \(p=3\) square identity in §3 their X coordinates agree as an unordered pair. The prior interior sizes are symmetric. A nontrivial swap would require \(\kappa_3(u_0)-\kappa_3(v_0)\) to be an integer, impossible. To check this use
\[
 \kappa_3(e)=-e/6+7/24+7/(8(4e-3)).
\]
Integrality would require \(21(u_0-v_0)/((4u_0-3)(4v_0-3))\) integral. It lies between 0 and 1 if \(v_0\ge3\); if \(v_0=2\) the only possibility is \(u_0=27\), and if \(v_0=1\) it is \(u_0=6\). Neither gives an integral difference of the \(\kappa_3\)'s.

For the application of §4 at a, **temporarily reverse the rival**, so that \(i=e^+_a\) and \(j=e^-_a\) are locally aligned. Now \(E_*=0\) and
\[
 \Omega=K(u_0)-K(v_0)<0,\qquad
 \Psi=\Lambda(u_0)-\Lambda(v_0),\qquad
 K(e)=-\frac{e(e-1)(12e-23)}{12(3e-2)(4e-3)} .
\]
Consequently both i,j are positive. Write
\[
 \tau=\frac{\kappa_3(u_0)-\kappa_3(v_0)}{\Omega}.
\]
We need these elementary rational inequalities:
* K is strictly decreasing, and \(\Psi/\Omega>-3/2\).
* \(\tau<3\) unless \(v_0=1,\ 2\le u_0\le12\).
* If \(\min(i,j)\le2\) then \(\mathcal R(i,j)<-3/2\). For \(v_0=1,\ 2\le u_0\le12\), the only solution of \(\mathcal R(i,j)=\Psi/\Omega\) has \(u_0=3,\ \{i,j\}=\{3,6\}\), and (10) would give a nonintegral change of a true offset, of magnitude \(145/189\) on the size-six side.

Here are details for checking these inequalities. The forward differences at \(e=2+x\) of \(K,\ \Lambda+\tfrac32 K,\ \kappa_3-3K\) have respectively negative, negative, positive numerators coefficientwise in \(x\ge0\) over positive denominators. Check \(e=1\) directly for the first two. For \(v_0=1,\ u_0=13+x\) the difference of \(\kappa_3-3K\) has numerator \((x+12)(12x^2+151x+7)\) over \(12(3x+37)(4x+49)\). With \(\min(i,j)=1,2\) write the larger as the smaller plus \(1+x\); the values of \(\mathcal R+3/2\) are respectively \(-(6x^2+4x+3)/(6(2x+1))\) and \(-(6x^2+28x+41)/(18(2x+5))\). In the finite exception range \(\Lambda(u_0)/K(u_0)<0\) forces \((2i-5)(2j-5)<21\), so it suffices to substitute \(3\le i,j\le13,\ i\ne j\); the companion checker includes the exact arithmetic.

We may thus take \(i,j\ge3,\ \tau<3\). Both positive coefficients in (10), ignoring the written minus sign, exceed 3: e.g. for \(j=3\) the first is \(3+2/i\), and it increases in j. Let the original offsets measured from left and right at a be \(D_L,D_R\). By (10) and the definition of \(\tau\), the corresponding offsets on the temporarily reversed rival are
\[
                     D_L+U,\qquad D_R-V,\qquad U,V>0
\]
with U,V positive integers. Apply (13) at mass \(T-a\). The terms with two interior cuts agree, since each cut measured from its nearest relevant end has mass less than a and those data were already aligned before reversing the rival. The remaining terms give, on multiplying by \((-p)^\Delta\),
\[
 i(-p)^{D_L}(h_p-(-p)^U)
   = j(-p)^{D_R}(h_p(-p)^{-V}-1),\qquad
 h_p=\frac{v_0-p/(p+1)}{u_0-p/(p+1)} .
\]
In particular \(0<h_3<h_2<1\). Rearranging,
\[
 \frac ij=(-p)^{D_R-D_L-U}\frac{F_p(V)}{F_p(U)},\qquad
 F_p(k)=1-h_p(-p)^{-k},\qquad p=2,3.                         \tag{14}
\]
This is impossible. Indeed \(2/3<F_3(k)/F_2(k)<4/3\) at all positive k. A nonzero exponent of \(-p\) must be even and would give a comparison factor at least \(9/4\) or at most \(4/9\), outside the possible ratio range \((1/2,2)\). For exponent zero, \(F_3(k)/F_2(k)\) is injective: its difference from 1 has sign \((-1)^k\) and magnitude
\[
 \frac{h_2 2^{-k}-h_3 3^{-k}}{1-h_2(-2)^{-k}} .
\]
On increasing k by 2 the numerator shrinks by a factor at most \(19/36\), and the inverse denominator grows by a factor at most \(3/2\) (separate the two parities). Thus \(U=V\), forcing \(i=j\), a contradiction.

This excludes the last endpoint obstruction. By §5 the block sizes, including their direction positions, can now be aligned globally. In particular the positive directions agree in order.

## 7. Recovering the offsets

All directions and sizes are aligned. At each unequal pair of sizes the true offsets agree individually, by the two linear equations (5) with the sizes fixed (or one equation when only one member is present). At a pair of equal positive sizes, (5) gives equal sums of the two true offsets viewed from the ends, and (6) gives the same unordered pairs of adjusted X coordinates for each palette.

If \(e_0\ne e_r\), align the larger endpoint on the left. At a first nontrivial offset discrepancy of mass a, the two sizes must be equal and positive. Apply (13) at mass \(T-a\), removing the already known interior terms as in §6. For true offsets \(D_L,D_R\) versus \(D'_L,D'_R\), the two nonzero numbers
\[
 (e_r-p/(p+1))(-p)^{D_L},\qquad
 (e_0-p/(p+1))(-p)^{D_R}
\]
have equal sum and equal product to their primed versions. Thus there is a swap, and \(h_p\) as in (14) is \((-p)^{D'_R-D_L}\) for both p. But \(h_3/h_2\) lies strictly between \(3/4\) and 1: in its numerator comparison \((v_0-3/4)/(v_0-2/3)\ge3/4\), and the other factor exceeds one. No integer power of \(3/2\) lies in that interval. So no such discrepancy exists.

Suppose \(e_0=e_r\). At an equal-size positive pair with an offset discrepancy, the unordered X coordinates must swap for both p. The shift of the left coordinate relative to the right, apart from the true offsets, is then the same for both p. Since that shift is
\(-\sum_{0<v<u}(e^+_v-e^-_v)/p\), it vanishes. Thus **the true offsets agree as an unordered pair** there as well.

For each palette define
\[
 P_p=w_0+\sum_{k=1}^{r-1}e_k(-p)^{D_k}t^{T_k},\qquad
 R_p=w_r+\sum_{k=1}^{r-1}e_k(-p)^{\Delta-D_k}t^{T-T_k}
\]
with endpoint weights as in (13), and t only a formal position variable. Their sum is known, and their product modulo \(t^T\) is known by (13): the coefficient at \(T-u\) is the displayed sum there multiplied by \((-p)^\Delta\). Thus the square of \(P_p-R_p\) is known modulo \(t^T\).

If any interior size pair is unequal, select such a mass \(a<T/2\). Its difference coefficient is nonzero for at least one p, since otherwise the ratio of the two sizes would be simultaneously the same integer power of \(-2\) and \(-3\) (and a missing member cannot give equality). Its coefficient agrees in order with the rival. For that palette the difference has order \(h\le a<T/2\). Factoring the difference of its square and the rival square shows the differences agree up to a common sign modulo \(t^{T-h}\): the factor with noncanceling leading coefficient has order h. The sign is fixed at a. The sum and difference then give all labels at positions up through \(T/2\), measured from both ends. Complementation with \(\Delta\) gives the rest.

If all sizes are symmetric, choose \(p=3\). Vanishing of a difference coefficient at u is now equivalent to vanishing at \(T-u\). If the square is nonzero modulo \(t^T\), the same argument recovers the labels up to one reversal, which preserves all the sizes. If the square vanishes modulo \(t^T\), only the midpoint can be unresolved, and its unordered pair determines the result up to reversal. This proves the grouped inverse and the theorem.

## 8. Replay

The proof is algebraic apart from the small rational comparisons of §6, which also admit direct substitution. The companion dec14-caterpillar-blocks.py uses exact arithmetic for those comparisons and tests the analytic formulas by finite-field truncated series; these series tests are sanity checks, not an order cutoff or a proof by finite sampling.

Expected output with Python 3 and assertions enabled:

    [(3, 6, 3, Fraction(145, 189))]
    (0, 1, 2, 3) [228, 1668, 278, 610]
    (0, 1, 3) [76, 588, 294, 0]

These counts refer to local factor checks, two-negative-mode amplitudes, mixed amplitudes and three-negative-mode amplitudes, respectively, over the series ring modulo 1009 and eighth powers of z. The exceptional rational tuple is exactly the one in §6. 
