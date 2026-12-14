# Filled joins: arbitrary adjacent positive pendant counts

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Continue the four-color gauge problem of gauge.md and gomega.md with their exact hypotheses. All comparisons are at the scalar $P(q,1)$. Write $A=(J-I)\operatorname{diag}(1,q,q^2,q^3)$, $B_c=\sum_{i\ne c}q^i$, $T_f=A B^f$. For an ordered word $W$ of nonnegative pendant counts, $T_W$ is the ordered product. For phases $h,t\in\{0,1\}$ use fixed labeled eigenbases $P_h,P_t$ for $T_h,T_t$. Each word starts differently from h and ends differently from t.

**Theorem.** If one word has at most one zero letter, its class
$P_h^{-1}T_WP_t$ up to arbitrary nonsingular diagonal row and column scalings determines the ordered word against all rivals. There is no restriction on how many letters it has or the values of the positive letters. Thus rays.md §6 can use even one such join between the selected long runs. The size and direction conditions of that result remain in force; the unrestricted scalar question is not resolved here.

## 1. An oriented local obstruction

Consider a supposed first difference
\[
         f_1\cdots f_p\, a\,V\quad\hbox{versus}\quad
         f_1\cdots f_p\, b\,V',\qquad a<b .
\]
The earlier results gauge.md, inventory.md, dif.md and adic.md give $p\ge1$, identical inventories, $a\ge9$, $3\mid a$, $3^{\nu_3(b-a)}\ge a$. From plucker.md, after the first index of the common prefix not congruent to h modulo 3, all *later* prefix letters are multiples of three. Each word contains a positive letter strictly after the disagreement, by reverse stripping and the inventory. In particular the smaller side contains a b later. The first positive letter of V is at least 3 by dif.md.

We first prove impossibility under these local conditions:
* All $f_i$ are positive.
* V starts with a positive letter c. In the special case $h=0,f_1=1,c=3$, the letter of V immediately after c is positive as well.

For h=0 remove the initial A by spectral row scaling. For h=1 remove the initial $T_1$ instead, which is legitimate since $f_1\ge2$. Put $m_1=f_1-h>0$, $m_i=f_i$ for $2\le i\le p$, $m_{p+1}=a$, $N=\sum m_i$. We use
\[
             \epsilon=p\bmod 2,\qquad T=\sum_{i=1}^{p+1}(-1)^{i-1}m_i.
\]
Here T without subscript is an integer. Near a primitive cube root $\omega$, work in $z=q^3-1$, $q=\omega(1+z)^{1/3}$, $\beta=1+q+q^2=z/(q-1)$. Use $\mathrm P=(1,2)$ and $\mathrm Q=(0,3)$ for the two coordinate pairs.

## 2. Differential of the image graph

Use the two fixed terminal columns of gomega.md §1, and graph $G:\mathrm P\to\mathrm Q$ of their span under the suffix to their left. Every needed graph is regular there, including across arbitrary strings of zeros in the unexamined tail. Each $B^f$ acts by
\[
 G\longmapsto \beta^f\operatorname{diag}(q^f,1)G
                           \operatorname{diag}(B_1^{-f},B_2^{-f}).
\]
An A acts near the zero graph by
\[
 G\longmapsto J_2+S G R_G,\quad
 S=\begin{pmatrix}-2&-q^3\\-1&-2q^3\end{pmatrix},\quad
 R_G=(V_0+C G)^{-1},\quad V_0=\begin{pmatrix}0&q^2\\q&0\end{pmatrix},
 \quad C=\binom11(1,q^3),
\]
where $J_2$ is all ones. Indeed these are the block formula and Schur complement for A. The differential on a rank-one matrix $u r$ is
\[
                         (S-SG R_G C)u\, rR_G .                 \tag{1}
\]

Write $G_i$ for the graph on the smaller side just after applying $B^{m_i}$ from the right. Since $c\ge3$, the initial input at a is $J_2+O(z^3)$; because $b-a\ge9$, the other side does not enter the relevant jets. The discrepancy of graphs after the first $B^{m_1}$ is therefore, up to an invertible common series,
\[
                      z^N(u r+O(z^3)),                           \tag{2}
\]
where u and r have both entries nonzero at z=0 (verified below). Start with $u=(1,1)^\top$, $r=(1,1)$, perform the diagonal updates omitting the scalars, and use (1) at each intervening A. Neglected nonlinear terms have relative order at least a. In the special case $h=0,f_1=1$, (2) holds with error $O(z^4)$ and the same initial u; the initial row must be replaced by
\[
      (1,1)-3\xi [c=3]\,z^3(\omega,-\omega^2),\qquad
                      \xi=(\omega-1)^{-6}=-1/27.                \tag{3}
\]
Indeed if $c=3$, the next letter being positive gives graph $\xi z^3(1,1)^\top(-1,1)+O(z^4)$ just after $B^3$. Substituting into the next A gives (3); $c>3$ produces no correction.

Use ratios $v=u_0/u_3,\ x=r_1/r_2$. At zero each A sends $x\mapsto \omega^{-1}/x$ and $v\mapsto(2v+1)/(v+2)$; each f sends $x\mapsto(-\omega^2)^f x$ and $v\mapsto\omega^f v$. All limiting values have absolute value one. Therefore
\[
                      x_0=x(0)=(-1)^T\omega^{-\epsilon-T}.
\]
Set $D=x'(0)/x_0$. Since the logarithmic derivative of $B_2/B_1$ vanishes at zero,
\[
 D=-\epsilon/3+\sum_{\substack{2\le i\le p\\m_i=1}}
                    (-1)^{i-2} E(x_i),\qquad
 E(X)=-\tfrac13(2+\omega X+\omega^2/X),                          \tag{4}
\]
where $x_i$ denotes the limiting row ratio immediately after $B^{m_i}$ (before the A to its left). To verify the correction, $G_i=z(\omega-1)^{-2}(\omega,1)^\top(-1,\omega)+O(z^2)$ for $m_i=1$. Insert this into $R_G=V_0^{-1}-V_0^{-1}CGV_0^{-1}+\cdots$ and take the difference of the two relative variations. A subsequent A reverses its sign.

When all $m_i$ are multiples of three, $v(0)=1$ and
\[
                   d_0=v'(0)=m_1/3+\sum_{i=2}^{p+1}(m_i-3)/3^i
                              >1.                              \tag{5}
\]
This follows directly from $v\mapsto(2v+q^3)/(v+2q^3)$ at the intervening A steps to first order, sending the slope to $(d-1)/3$; the diagonal adds $m_i/3$. For $v(0)\ne1$ put
\[
                          R=(1+2\omega)\frac{v(0)+1}{v(0)-1}.
\]

## 3. Determinant test

The two jets we need are the following. Write $U=m_1$.

* If $v(0)=1$ and $U\ge3$, then $v'(0)\le1$. More precisely, for $x_0=1,-1,\omega,\omega^2,-\omega,-\omega^2$ in order the possibilities are
\[
\begin{array}{c|rrrrrr}
 h=0&1&1/3&1/2&0&\text{none}&2/3\\
 h=1&\text{none}&0&-1/3&1/3&1&-1 .
\end{array}
\]
* If $v(0)\ne1$, then the necessary conditions are
\[
\begin{array}{c|c|c|c}
 h&U&x_0&D\\\hline
0&1&\omega&(1-3R)/6\\
0&2&-\omega&(R-9)/6\\
0&\ge3&-\omega&(R-1)/6\\
1&1&1&-(1+3R)/6\\
1&\ge2&1&-(1+R)/3.
\end{array}                                                     \tag{6}
\]

Here and in §5 the computations are just polynomial determinants of order four, with exact standard-library replay in filled.py. We give the derivation and finite bounds. Write $d_i=q^iB_i^h$,
\[
 L_i=d_i\prod_{j\ne i}(\lambda+d_j),\qquad
 \chi=\prod_j(\lambda+d_j)-\sum L_i .
\]
Evaluating the row L at each root gives a left eigenrow. Let $P=L_1+(L_0,L_3)(G_1)_{*,1}$, $Q=L_2+(L_0,L_3)(G_1)_{*,2}$. Denote by $\mathcal D$ the determinant of the four coefficient vectors in the basis $1,\lambda,\lambda^2,\lambda^3$ modulo $\chi$ of
\[
             P^2,\quad P Q,\quad Q^2,\quad
                             (vL_0+L_3)(P-x Q).                \tag{7}
\]
Then $\mathcal D$ must vanish through order $4+4h$ inclusive, and through order 6 when $h=0,U=1$.

For clarity, at $h=0$ use the three ordinary rows and the dark row near $-1$ of gomega.md §2. The polynomial L on that dark row has Q entries of order one and P entries of order two. Divide its restriction by $z^2$. At $h=1$ divide both small rows by $z^2$: their L entries all have order two; both big rows are units. These scalings give four regular projected rows, at least three with distinct limiting lines, and none zero, by gomega.md. The Vandermonde determinant on the four eigenvalues has order 0 for h=0 and order 1 for h=1.

By the diagonal-gauge hypothesis the matrix of these rows for the other graph equals its counterpart times an invertible two-column basis change on the right and row scalings on the left. In both cases the three rows with distinct lines can be taken to have variation $O(z^N)$, so normalize the basis change to $I+O(z^N)$ (use their invertible minors). The fourth row varies by at worst $O(z^{N-1})$. Taking determinants of each row against its original value eliminates row scaling to first order: after division by $z^N$ the determinant of the variation against the original row must be one common quadratic form in the two original entries, with error $O(z^{N-1})$. This last bound follows by multiplying the $O(z^N)$ basis error by an $O(z^{N-1})$ row scaling error before division. The variation (2) yields the fourth vector of (7) up to a common unit and sign. After row scaling the error in that column from (2) is at worst $O(z^2)$ for h=0 and $O(z^3)$ for h=1, or $O(z^3)$ at the special h=0 jet. Restoring the row factors and dividing by the Vandermonde multiplies the determinant by a unit times $z^{4+3h}$. This proves the asserted vanishings.

For the first two test coefficients (orders $3+4h,4+4h$), take
\[
      G_1=\beta^U(q^U,1)^\top (B_1^{-U},B_2^{-U})
\]
in (7). For h=1 the baseline graph is needed only through order one; for h=0 only through order two, because of the extra factor $z^{-1}$ on the dark row. The error of this substitution has order at least $U+m_2$. In the only delicate case $h=0,U=1$, plucker.md forces $m_2$ divisible by three, and in fact every subsequent letter through a is a multiple of three. For $U\ge3$ the baseline graph can equally be set to zero. Thus it suffices to use $U=1,2,3$. With constant v,x the determinant is bilinear-affine, and its initial coefficient is a nonzero multiple of $(v-1)(x-x_*)$ for the $x_*$ in (6). Substitute $v=1+z d_0$ or $x=x_*(1+zD)$ into the next coefficient to obtain the tables. Function low() checks the four bilinear coefficients, the six unit choices, and (6) by two evaluations in v after the linear denominator is cleared.

## 4. Eliminating the ordinary cases

When all reduced letters $m_i$ are multiples of three, (5) contradicts §3 immediately.

First let $h=0$ and some $m_i$ be a nonmultiple. By plucker.md there is only one such index i. Let $\sigma=1$ or $-1$ according to residue $1$ or $-1$ of $m_i$. Then $R=\sigma 3^{i-1}$ since the ratio $(v-1)/(v+1)$ is divided by three by each A at zero. If $i=1,U\ge2$, $x_0=-\omega$ requires $\sigma=-1$ for $\epsilon=0$ or $\sigma=1$ for $\epsilon=1$. In each case $D=-\epsilon/3$ contradicts (6), also for $U=2$. If $i\ge2$, (4) gives $|D+1/6|\le3/2$, and more precisely at most $7/6$: at the sole possible $m_i=1$, propagation back from $x_0=-\omega$ through earlier multiples gives $x_i=\pm\omega$. Thus $E=-1$ or $-1/3$. This excludes $i\ge3$ by (6); for $i=2$ the only possible correction in (4) is negative, whereas $m_2=1$ requires $D=1/3$ by (6). Without correction $|D+1/6|=1/6$. The leftover $i=1,U=1$ will be excluded in §5.

Now suppose $h=1$. Let k be the last nonmultiple of three in the reduced prefix, with residue $\sigma=\pm1$. If $k=1$, (6) requires $x_0=1$, hence $\sigma=-1,\epsilon=1$. But then $U\ge2,R=-1$, so (6) requires $D=0$, contradicting (4). If $k\ge2$, plucker.md gives $m_1\equiv0$, $m_2,\ldots,m_{k-1}\equiv1$ modulo three. Let
\[
            \psi(y)=\frac{y+3}{3-3y},\qquad
                 A_*/B_*=\psi^{k-2}(\sigma)
\]
in reduced integer projective coordinates. In the variable $(v-1)/((1+2\omega)(v+1))$ each step across an A then a residue-one letter is precisely $\psi$, and the last step at $m_1$ merely divides by three. Thus $R=3B_*/A_*$, with $3\nmid A_*$ since the matrix $(\begin{smallmatrix}1&3\\-3&3\end{smallmatrix})$ preserves this property. This also verifies $v(0)\ne1$. So $x_0=1$. Propagating back across the residue pattern shows $x_i=\pm\omega^2$ for $2\le i\le k$, and $3E(x_i)$ is 0 or $-4$. Consequently
\[
                   -1-3B_*/A_*=3D\equiv-\epsilon\pmod4,\qquad
                              |3D|\le4(k-1)+1.                 \tag{8}
\]

Here is an elementary cutoff. Write $M=(\begin{smallmatrix}1&3\\-3&3\end{smallmatrix})$, $Q_*(A,B)=3A^2-2AB+3B^2$. It satisfies $Q_*(M v)=12Q_*(v)$. Only 2 and 3 divide $\det M$; no 3 divides the evolving first entry. The gcd of $M^n(\sigma,1)^\top$ divides $2^{n+1}$: indeed $(M/2)^{-1}$ has trace $2/3$, determinant $1/3$, so all its powers have 2-adic denominator at most two by Cayley–Hamilton. Therefore
\[
                       Q_*(A_*,B_*)\ge3^{k-2}.
\]
But (8) gives $|A_*|=1,\ |B_*|\le4k/3$. This is impossible at $k\ge8$ since $3^{k-2}>3+8k/3+16k^2/3$. At $k=2,\ldots,7$ direct substitution of the two signs and $\epsilon=0,1$ contradicts (8) or $T\equiv-\epsilon\pmod3$ (function small()).

## 5. The exceptional bare-phase derivative

Here $h=0,m_1=1$ and every later $m_i$ is a multiple of three. Thus $v(0)=\omega$ and (6) gives $x_0=\omega$. Hence $\epsilon=1$ and $T\equiv4\bmod6$. We need (7) at two more orders. Put
\[
                      d=\sum_{i=2}^{p+1}(m_i-3)/3^i.
\]
The inputs to (7) can be taken as
\[
\begin{split}
 v&=q(1+z)^d+O(z^3),\\
 x&=q^{-1}(B_2/B_1)^T(1+\zeta z^3)+O(z^4),\\
 G_1&=\beta(q,1)^\top
     ((1+\omega z^3[m_2=3]/9)/B_1,(1-\omega^2 z^3[m_2=3]/9)/B_2)
                                                      +O(z^5),\\
 &\hspace{20mm}27\zeta\in4\mathbb Z+\{0,3\}.                  \tag{9}
\end{split}
\]
For v through degree two omit all $G_i=O(z^3)$ at the A steps. The logarithm of the ratio before the final factor q is odd in $\log(1+z)$ by reciprocal symmetry of $(2v+1+z)/(v+2(1+z))$ under $(v,1+z)\mapsto(v^{-1},(1+z)^{-1})$. Its slope is exactly d. The baseline $G_1$ follows from (3) applied to $m_2$. For x the diagonal and unperturbed swaps give $q^{-1}(B_2/B_1)^T$. An interior $m_i=3$ adds a relative order-three correction from $r R_{G_i}$ equal to
\[
                 -2\xi(\omega+x_i\omega^2)(1+1/x_i)
\]
before subsequent sign reversals, since $G_i=\xi z^3(1,1)^\top(-1,1)+O(z^4)$. Here $x_i=\pm1$ or $\pm\omega^2$, so this gives zero or $4\xi$. The initial correction (3) gives $3\xi[c=3]$ with its sign reversed because p is odd. This proves the last condition of (9).

In (7) the omitted orders of (9) do not affect degrees five and six. For x this uses the initial determinant order three. For v it uses in addition that the coefficient of v at degree three vanishes at $x_0=\omega$. For the graph the dark normalization loses one power of z. Substitution gives
\[
 [z^5]\mathcal D=729(2+\omega)(d-(2T+1)/9).
\]
After setting this to zero,
\[
 [z^6]\mathcal D=81\omega\left(2(T+2)^2/9-3-27\zeta\right).
\]
The replay high() checks these identities by finite interpolation. Indeed v matters only through degree two (degree at most two in d), x through degree three (degree at most one in T after fixing $T\bmod6$, since $B_2/B_1$ has zero linear variation), and the last correction is affine in $\zeta$. Accordingly four T values, three d values and two $\zeta$ values suffice, with four T values also after substitution for d. Both values of the indicator in (9) are checked. Vanishing requires $27\zeta\equiv1\bmod4$, contradicting (9). This completes the oriented local obstruction.

## 6. At most one zero

With no zero this follows directly, since the inventories agree. More generally the letters of V and V' immediately after a first mismatch are either both zero or both positive, and if either is three then both are three. To see this, use the unscaled characteristic-three chart gauge.md §§1–2 with the small terminal branch there. Strip the common prefix on L and let y be the normalized projective inverse image for V. The image for V' is proportional to
\[
 N_0\operatorname{diag}(B_i^{b-a})(y-\theta\mathbf1),\quad
              \theta=u_a^\top y=y_0+O(q^{a-3}),
\]
where $N_0=I-\mathbf1\mathbf1^\top$. At 1,2,3 these diagonal factors are $1+O(q^a)$ by adic.md. Thus the displayed image is $y+O(q^{a-3})$. The lines in gauge.md (7), the order of coordinate 0 in the first line, and the linear coefficient for H in inventory.md §2 distinguish all of 0,1,2,3 from the other possibilities. Both tails are nonempty by the equal inventory and the reversed stripping rule.

Suppose each word has one zero. There cannot be an immediate zero after the smaller disagreement, since dif.md (iii) excludes exactly one initial zero before its next positive. Thus the immediate letters are positive on both sides. If either common end segment before the first disagreement viewed from that end contains the zero, work from the opposite end. There the common segment contains only positive letters. Even the last condition of §1 is then automatic: a common 3 immediately followed by the zero in the smaller word would leave no room for the required further disagreement before the common zero. So this case is impossible.

Otherwise both common end segments are positive. The obstruction §1 must fail from each direction, forcing both of the smaller sides to have a 3 and then the zero immediately after the corresponding mismatch. If these are the same word, the two 3's have exactly the single zero between them. If they are different words, we also need that the zero after the 3 is common. In the preceding $q=0$ chart, stripping the common 3 via $A_3$ loses only three powers of q by gauge.md (7), and the original agreement has order at least $a-3\ge6$. The resulting order at least three still detects the zero letter. This proves that the common middle between the two extreme disagreements must be $3,0,3$.

This is impossible directly in the characteristic-three $w=q-1$ chart of dif.md §2. Use the vector $D_*=(1,0,0,-1)^\top$, normalizing the 0-minus-3 difference to two. From the left, $a\equiv3\bmod9$ by dif.md (iii), since the smaller side starts with a positive after the disagreement. Thus $A_aD_*$ has paired bright coordinates of order at least nine, by $(q^a-q^3)/(q^a+q^3)$. The actual inverse vector for V agrees with it through degree six: in dif.md (3) the input to $A_a$ has paired coordinates $O(w^{b+1})$, and the loss is at most a, with $b-a\ge9$. In contrast, for a suffix $3,0,3,\ldots$ the rightmost 3 gives coordinates $O(w^5)$ by dif.md §2. The inverse zero step then gives $-w^3(1,1)+O(w^4)$. The inverse 3 fixes $D_*$ exactly and sends this perturbation to exact order six. Indeed the two dark diagonal entries are identical, the dark difference is preserved after scaling by their common value, and the inverse subtracts the average of the two dark-coordinate perturbations up to $O(w^4)$ before multiplication of each bright coordinate by a unit times $w^3$. This dark average equals the sum of the two bright coordinates in characteristic three; it is not their nonzero common value. This contradiction proves the theorem.
