# Rounding two moment bounds to Hesse

**Exact computer-assisted theorem.** Use $\nu,R,\sigma$ from the [conditional variance theorem](../qutrit-polar-conditional-variance/Result.md), with probabilities $\sum p_iP_i=I/3$ and at most nine positive weights. If
\[
 \nu+R\le 9/4000000,
\]
there are exactly nine labels. After relabeling and a common unitary, the sum of the nine squared operator distances of the projectors to Hesse is below $1/25$. Hence arbitrary complementary costs pass the contact inequality at $v_H=(1+4\cos(\pi/9))/6$ by [the Hesse cone theorem, part 2](../qutrit-hesse-cone/Result.md). This uses a second moment statistic in addition to the design defect. The [SIC stability theorem](../qutrit-sic-tangent-spectrum/Result.md) uses the design defect alone.

**Uniform consequence.** For any finite resolving family, with no bound on its size, the contact inequality holds at $v_H$ if there exists $s_*>0$ such that
\[
 \boxed{\quad\sum_i p_i\left[(s_i/s_*-1)^2+(b_i/s_*)^2\right]\le1/4000000.\quad}
\]
Here $s_i=\operatorname{tr}A_i$, $b_i$ is the eigenvalue gap on the plane, $A_i\succeq0$ and $A_iP_i=0$. In particular a strict separator must have RMS variation above $1/2000$ for every common reference. This does not exclude arbitrary costs.

Indeed take a vertex minimizing the displayed linear function of the weights at fixed reference on the resolution polytope. The support has at most nine elements by the dimension of Hermitian matrices. On that support apply the rounding theorem if $\nu+R\le9/4000000$. Otherwise $9\sigma^2\le\nu+R$ and the conditional variance theorem applies. Either basis is available for the original family.

For $n\le8$ positive probabilities a larger RMS cap $\sqrt{(9-n)/(18(n-1))}/3$ suffices by the variance theorem alone. On real traceless Hermitian matrices the operator $\sum_i p_i|P_i-I/3\rangle\langle P_i-I/3|$ has trace $2/3$, squared Hilbert–Schmidt norm $\operatorname{tr}(N^2)=1/18+\nu$, and rank at most $n-1$ by the resolution identity. Apply Cauchy to its eigenvalues.

## Replay

The first two commands check the new inequalities. The others replay dependencies. All require only standard Python 3.10+ with assertions. Keep the adjacent experiment directories in place.

~~~sh
python3 -IS bands.py
python3 -IS constants.py
python3 -IS ../qutrit-hesse-cone/check.py
python3 -IS ../qutrit-volume-coercivity/verify.py
python3 -IS ../qutrit-polar-conditional-variance/verify.py
python3 -IS ../qutrit-polar-conditional-variance/constants.py
~~~

[New checks](proof.log) · [cone replay](cone.log). The proof sharpens the rounding step of [polar stability](../qutrit-polar-stability/Result.md) for a different hypothesis.

## 1. Two determinant ranges

Set $t=3/2000$ and pad with zero weights to nine slots. The exact identity
\[
 \nu=\tfrac9{16}\sum_i(p_i-1/9)^2+\sum_{i\ne j}p_i p_j(x_{ij}-1/4)^2
\]
follows by expanding and using $\mathbb E x=1/3$. Thus $.109<p_i<.114$ and with $\delta_{ij}=|x_{ij}-1/4|$ on distinct pairs,
\[
 \sum_{i<j}\delta_{ij}^2\le6.5^2\nu,\qquad
 \sum_{J} d_J^2\le29.8^2\nu,\qquad d_J=\sum_{ij\subset J}\delta_{ij}.
\]
Here $J$ denotes an unordered triple of distinct indices. The second bound uses Cauchy and seven occurrences per pair. In particular $\delta_{ij}<.01$ and $|s_J|\le d_J<.017$, where $s_J=x+y+z-3/4$. Each unordered triple has probability at least $1/129$, so $\sum_J D_J R_{0,J}\le129 R$.

[bands.py](bands.py) checks for $|s|\le .017$ that
\[
 .002\le D\le .30\ \Longrightarrow\ D R_0\ge .0004,\qquad
 D\ge .30\ \Longrightarrow\ .4(D-3/8)^2\le DR_0+s^2/20 .
\]
It uses the [same Bernstein operations](../qutrit-polar-conditional-variance/Signs.md), now on $U=3+6X,\ w=Y/3$ with $0\le X,Y\le1$, $D=Uw^2$, $s=2Uw-U(U-6)/4$ and $12Uw\le(U-3)^2$. The second test has a zero with zero gradient at $U=T,\ w=(T-6)/8$, by the double zero of $R_0$. The Hessian check handles its containing box. Since $129t^2<.0004$, every triple is small ($D<.002$) or large ($|D-3/8|<.028$).

Two small triples cannot share a pair. With $\Pi$ the projector onto the common pair span, a small triple satisfies
\[
 \Big\|\sum_{i\in J}P_i-\tfrac32\Pi\Big\|_F^2=2s_J+3D_J/(1-x_{\rm pair})<.21^2.
\]
Indeed the third ray has squared normal component $D_J/(1-x_{\rm pair})$. Two such thirds would have projector distance below $.42$ in Frobenius norm, contrary to its square being at least $2(.74)$.

## 2. Phase errors

For the cyclic product of normalized inner products let $\zeta_J$ denote its phase. Its real part is $(D+s-1/4)/(2\sqrt{xyz})$. Round it on a large triple to $e^{\pm i\pi/3}$ with matching imaginary sign and on a small triple to $-1$. Let $q_J$ be the chord error.

For large triples the deviation of the real part from $1/2$ is at most
\[
 4.26|D-3/8|+3.4d_J<.18 .
\]
First change $D$ to $3/8$. The denominator exceeds $.235$. At this fixed determinant the derivative with respect to any overlap is $(1-(1/8+s)/(2x))/(2\sqrt{xyz})$ with $x$ the differentiated variable. Its absolute value is below $3.4$ throughout the segment. Since the real part lies between $.32$ and $.68$, the chord is at most $1.25$ times the real-part error by rationalizing the difference of the imaginary parts. Consequently
\[
 \left(\sum_{\rm large}q_J^2\right)^{1/2}
 \le1.25\left[4.26\sqrt{129R/.4}+4.91(29.8)\sqrt\nu\right]\le208t .
\]
On a small triple $\operatorname{Re}\zeta_J\le-.231/.266$ so $q_J<.52$. For each fourth label the phase on a small triple is the product of the three consistently oriented phases through that label, all large. Their rounded product lies within $.52+3(1.25)(.18)<\sqrt3$ of $-1$ and is an odd sixth root of unity. Hence it is $-1$. Squaring the triangle inequality and averaging over six fourth labels gives $\sum_{\rm small} q_J^2\le(3/2)\sum_{\rm large}q_J^2$, since a large triple is charged at most once per pair.

## 3. Exact lattice rounding

Choose an anchor minimizing the sum of squared phase errors through it. Rephase all the other columns to have negative real overlap with it. For the Gram matrix $G$ of these nine columns, round all pair magnitudes to $1/2$, retaining the negative anchor phases and using the rounded cyclic phases through the anchor elsewhere. Let $H$ have these entries and diagonal one. The ordered sum of squared phase errors is at most $(2/3)\sum_J q_J^2$ by averaging. Since $|\sqrt x-1/2|\le\delta/.989$ and the squared distance between $\sqrt x\,u$ and $v/2$ for unit phases equals $(\sqrt x-1/2)^2+\sqrt x\,|u-v|^2/2$, we obtain
\[
 \|G-H\|_F^2\le 2(6.5t/.989)^2+.255(5/3)(208t)^2<.205^2 .
\]
Put $L=\operatorname{diag}\sqrt{9p_i}$, $G'=LGL$. The resolution implies $G'=3P$ for an orthogonal projector $P$. Every row of $G$ has norm below $1.75$ since $\sum_jp_j x_{ij}=1/3$. The diagonal entries of $L$ lie between $.99$ and $1.014$ and $\|L-I\|_F\le12t/1.99$. Therefore $\|G'-G\|_F<.032$ by expanding $(L-I)GL+G(L-I)$.

Write $E=H-G'$, so $\|E\|_F<.237$. Then $H^2-3H=3(PE+EP-E)+E^2$ has Frobenius norm below $3(.237)+.237^2$, since the linear expression in parentheses retains just the two diagonal blocks up to sign. Its diagonal entries vanish. Every off-diagonal entry multiplied by four is a sum of nine cube roots of unity, since the off-diagonal entries of $2H$ are negatives of cube roots. Such a sum has squared modulus either zero or at least three, by expanding the norm with three integer multiplicities summing to nine. If exactly one conjugate pair were nonzero, commutation with $H$ would fail on a row outside the pair because all entries of $H$ are nonzero. Thus a nonzero residual has squared Frobenius norm at least $12/16$, impossible. This proves $H^2=3H$.

Now $H$ is a rank-three tight Gram matrix with triple determinants zero or $3/8$ by the phases. The [equality classification](../qutrit-sharp-polar/Result.md#4-equality-classification) identifies it as Hesse. Write $H=W^*W,\ G=V^*V$ and $A$ for a unitary polar factor of $VW^*/3$. As in [polar stability, Section 3](../qutrit-polar-stability/Result.md), $VV^*\succ2I$ gives $\|V(I-H/3)\|_F\le\|G-H\|_F/\sqrt2$. On the complementary row support $\|VW^*/3-A\|_F\le\|W(G-H)W^*/9\|_F\le\|G-H\|_F/3$ by the singular values. Thus $\|V-AW\|_F^2\le(1/2+1/3)\|G-H\|_F^2<1/25$. Each squared projector operator distance is bounded by the squared column distance, proving the theorem.
