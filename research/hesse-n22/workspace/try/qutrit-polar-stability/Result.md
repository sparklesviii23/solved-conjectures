# Polar stability and an exact-threshold cost criterion

**Theorem.** Write \(t=(1+4\cos(\pi/9))/6,\ T=3+6t,\ r=10^{-4},\ \eta=r^2\). Let \(P_i=v_i v_i^*\) resolve \(\sum p_iP_i=I/3\), with at most nine positive probabilities and unit columns. Suppose that every independent triple with Gram matrix G satisfies
\[
  (\operatorname{tr}\sqrt G)^2\le T+\eta .
\]
Then there are nine positive slots and, up to a common unitary and permutation, their projectors lie within maximum operator distance \(1/50\) of Hesse.

**Consequence for arbitrary geometry.** Let \(A_i\succeq0,\ A_i P_i=0,\ L=\max_i\|A_i\|_{\rm op}\) and s be the sum of the three smallest traces on the positive slots. If
\[
 L(9-T-\eta)\le (1-t)s,
 \tag{1}
\]
a labelled basis has nonpositive total loss at the exact Hesse threshold. For example, \(6L\le(1+8\cdot10^{-9})s\) suffices. This allows small simultaneous changes in traces and directions uniformly over all frames. It does not cover unrestricted costs outside the Hesse neighborhood.

## 1. Determinant bands

Use the notation and identities (2)–(5) of the [sharp polar theorem](../qutrit-sharp-polar/Result.md), including the frame variance \(\nu\), cyclic squared overlaps x,y,z, sum S and determinant D. Put
\[
 U=T+\eta,\quad b=T(T-6)/4,\quad
 f(S)=\frac{(S-3/4+U(U-6)/4)^2}{4U}.
\]
The sharp theorem implies \(\nu\le\eta\). Also \(D\le f(S)\) by the polar assumption, including singular triples. From the same moments,
\[
 0\le 4U\,\mathbb E[D(f(S)-D)]
 \le \tfrac29(b+5\eta/2)^2+(3-2b)\nu-4U(1/12+5\nu^2)
 \le 4\eta .
 \tag{2}
\]
Indeed \(3<b<3.42,\ b^2=3T/2\).

Pad with zeros to nine positions. Splitting the diagonal from \(\mathbb E(x-1/4)^2\) gives
\[
 \nu=\tfrac9{16}\sum_i(p_i-1/9)^2+
 \sum_{i\ne j}p_i p_j(x_{ij}-1/4)^2.
\]
Thus all nine weights lie in \([1/9-4r/3,1/9+4r/3]\subset(.11,.112)\), and for \(\delta_{ij}=|x_{ij}-1/4|\) on distinct labels,
\[
 \sum_{i\ne j}\delta_{ij}^2\le100r^2,\qquad \delta_{ij}\le 10r .
\]
For a distinct triple, \(|S-3/4|\le30r\). Varying U from T to \(T+\eta\) at \(S=3/4\) changes f by at most \(\eta\) using \(0\le b(U)-b\le5\eta/2\), with \(b(u)=u(u-6)/4\). The derivative with respect to S has magnitude below .23 throughout this range. Therefore \(|f-3/8|\le .0007\).

Each unordered distinct triple has probability at least \(6(.11)^3\). Equation (2) gives \(D(f-D)\le25\eta\) on each one. If \(D<.18\), call the triple small. It has \(D\le130\eta\). All others are large, with \(f-D\le140\eta\) and \(.374<D<.376\). For any pair the weighted sum over the third slot is \((1-x)/3\in[.749/3,.751/3]\). Five large choices and the remaining small choices fall short, and seven large choices exceed this interval. Hence every pair belongs to exactly one small triple and six large ones.

## 2. Rounding the cyclic phases

Write \(g_{ij}=v_i^*v_j\), \(z_{ij}=g_{ij}/|g_{ij}|\) for distinct slots. For an oriented triple J use \(\zeta_J=z_{ij} z_{jk} z_{ki}\). Its real part is
\[
 \frac{D+S-1}{2\sqrt{xyz}} .
\]
For a large triple, replacing D by f incurs error at most \(140\eta/.248\). With this replacement the function has partial derivatives of magnitude at most 5 on \([.249,.251]^3\). Indeed \(2\sqrt{xyz}\in[.248,.252]\), the numerator is positive and at most .13, and the two terms in each derivative are of opposite sign with magnitudes at most \(1.23/.248\) and \(.13/(.248\cdot2\cdot .249)\). The value at the center differs from \(1/2\) by at most \(\eta/.248\). Consequently
\[
 |\operatorname{Re}\zeta_J-1/2|\le5(\delta_{ij}+\delta_{jk}+\delta_{ki})+600\eta<.016 .
\]
Approximate the phase by \(e^{\pm i\pi/3}\) using the same sign of imaginary part. Its chordal error \(q_J\) is at most \(7\sum_{ab\subset J}\delta_{ab}+800\eta\), since the arccosine derivative has magnitude below 1.25 in this interval. For a small triple the real part is below \(-.979\). Use the approximation \(-1\), initially giving \(q_J<.21\).

For every small triple \(i,j,k\) and every fourth slot l, all three triples on the right of
\[
 \zeta_{ijk}=\zeta_{ijl}\zeta_{jkl}\zeta_{kil}
\]
are large by the pair counts. Their rounded product is an odd sixth root of unity within distance \(.21+3(7\cdot30r+800\eta)<1\) of \(-1\), and hence is \(-1\). This gives \(q_{ijk}\le q_{ijl}+q_{jkl}+q_{kil}\). Squaring and averaging over the six choices of l gives
\[
 \sum_{\rm small} q_J^2\le\tfrac32\sum_{\rm large}q_J^2 .
\]
Each large triple occurs at most three times in the sum before averaging, once per pair. All sums here use unordered triples, since reversal conjugates the rounded phase too.

There are at most 84 triples and each pair occurs seven times. By Cauchy–Schwarz and the triangle inequality in Euclidean norm,
\[
 \left(\sum_{\rm large} q_J^2\right)^{1/2}
 \le 7\sqrt{3\cdot7\cdot50}\,r+800\sqrt{84}\eta <230r .
\]
Choose a slot h minimizing the sum of squared errors over triples through it. The sum over ordered distinct i,j different from h of \(q_{hij}^2\) is then at most \((2/3)\sum_J q_J^2\le(300r)^2\).

## 3. Recovering a true Hesse Gram matrix

Rephase so \(g_{hi}>0\) for every \(i\ne h\). Now \(z_{ij}=\zeta_{hij}\) away from h. Write G for the full nine-column Gram matrix. Construct H with diagonal 1, all off-diagonal moduli \(1/2\), positive h row and column, and the rounded phases just obtained elsewhere. Because \(|\sqrt{x_{ij}}-1/2|\le\delta_{ij}/.99\),
\[
 \|H-G\|_F\le11r+150r<.017 .
\]
The frame identity gives \(G\operatorname{diag}(p)G=G/3\) and \(\|G\|_{\rm op}<3.01\). Therefore
\[
 \|H^2-3H\|_{\rm op}
 \le12r(3.01)^2+(2\cdot3.01+.017+3)\cdot .017 <1/4 .
\]
Each entry of \(H^2-3H\) lies in \(\tfrac14\mathbb Z[e^{2\pi i/3}]\), whose shortest nonzero modulus is \(1/4\) by the integer norm. Thus \(H^2=3H\) exactly. H is Hermitian of trace nine and is the Gram matrix of a three-dimensional frame W with \(WW^*=3I\). Each distinct triple has cyclic phase an odd sixth root of unity, hence determinant zero or \(3/8\). The [equality classification](../qutrit-sharp-polar/Result.md) identifies W as Hesse.

It remains to align actual columns. Let V contain the rephased original columns, \(P=H/3\), \(C=VW^*/3\), and let A be a unitary polar factor of C. Since \(VV^*\succeq I/(3\max p_i)\succ2I\),
\[
 \|V(I-P)\|_F\le \|G-H\|_F/\sqrt2 .
\]
Indeed \(V^*V(I-P)=(G-H)(I-P)\). Also
\[
 \|C-A\|_F\le\|C^*C-I\|_F=\|W(G-H)W^*/9\|_F\le\|G-H\|_F/3 ,
\]
using \(|s-1|\le|s^2-1|\) for singular values. The terms in \(V-AW=V(I-P)+(C-A)W\) have orthogonal row supports. Thus \(\|V-AW\|_F^2\le(1/2+1/3)(.017)^2<(1/50)^2\). Each projector distance in operator norm is at most the corresponding column distance. This proves stability.

## 4. Costs

In the stable case apply the [local theorem for arbitrary costs](../qutrit-hesse-local/Result.md), statement 2. Otherwise an independent triple has squared polar trace above \(T+\eta\). Its assigned total squared sine error is less than \(3-(T+\eta)/3\). The total cost is at most L times this error. Condition (1) makes this at most \((1-t)s/3\), as required. Since \(9-T=6(1-t)\), the simpler sufficient condition follows from \(T>31/4\).

The stability proof is analytic. The consequence also uses the exact local finite calculation. The optional [rational comparisons](constants.py) cover the numerical constants above. See [log](exact.log). From this directory use

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/constants.py"
python3 -IS "$D/../qutrit-hesse-local/verify.py"
~~~
