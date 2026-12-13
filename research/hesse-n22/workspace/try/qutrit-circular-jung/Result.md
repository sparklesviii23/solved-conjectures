# An exact pair construction for arbitrary balanced phase distributions

Let \(p_i\) be a finite probability law on complex unit numbers \(z_i\), with \(\sum p_i z_i=0\). For a real tilt \(\tau\ge0\), sample an ordered pair of labels, a unit phase \(\gamma\) and a sign \(\sigma\). Give the endpoints respectively the complex values
\[
        (\tau+i\sigma)\gamma,\qquad(\tau-i\sigma)\gamma.
\]
We seek \(\mathbb E\gamma=0\), an expected occurrence count \(2p_i\) for label \(i\), and expected total value \(2F p_i z_i\) on that label.

**Exact.** The factor \(F=\sqrt3/2\) is always possible. The [24 rational pairs](proof.log) \((\tau_0,F)\) also work for every \(\tau\ge\tau_0\). For example \(\tau\ge1/16\) permits \(F=8941/10000\). Smaller nonnegative factors follow by random sign reversal of the phase. The [two-plane measurement proof](../qutrit-balanced-phase-paths/Result.md) uses these guarantees.

## Reduction to three labels

The probability vectors with the given zero first moment form a polytope with three real equality constraints. Its vertices have support at most three by a kernel perturbation. Mixtures preserve all the required expectations. For a law on three phases, each probability is at most \(1/2\) by the triangle inequality. A law on two opposite phases can be padded with a zero probability.

Number vertices modulo three. On edge \(k\) put \(w_k=1-2p_k\) and order its endpoints \(k+1,k+2\). The weights sum to one and give the required counts. Conditional on the edge set
\[
  U_k=\mathbb E\gamma,\qquad V_k=i\,\mathbb E(\sigma\gamma).
\]
The necessary and sufficient condition on each such pair is
\[
            N(U,V)=\frac{|U+iV|+|U-iV|}{2}\le1.                       \tag{1}
\]
Indeed \((U\mp iV)/2\) are the two phase moments on opposite signs. Give each sign sufficient probability for its moment, then realize each normalized moment in the convex hull of the circle. Condition (1) is convex and unchanged on replacing \(U\) by \(-U\). Thus increasing the tilt preserves a solution by shrinking \(U\) inversely. Write \(y_i=p_i z_i\). The other conditions are
\[
 \sum_k w_k U_k=0,\qquad
 w_{i-1}(\tau U_{i-1}+V_{i-1})+
 w_{i+1}(\tau U_{i+1}-V_{i+1})=2F y_i .                             \tag{2}
\]

At zero tilt use \(U=0\). Take three points \(b_k\) with \(b_{i-1}-b_{i+1}=\sqrt3\,y_i\), possible by the zero sum. There is a point \(o\) with \(|b_k-o|\le w_k\). Indeed the pair distances are \(\sqrt3(w_k+w_j)/2\). For positive weights minimize the largest normalized distance to the three centers. Unless this minimum is zero, the origin is in the convex hull of the active radial directions, since otherwise the center can move to decrease them all. Two active directions therefore have angle at least \(120^\circ\). Their separation is at least \(\sqrt3/2\) times the sum of their distances to the center by the cosine rule. This bounds the minimum by one. For a zero weight take its own point as center. Put \(w_kV_k=b_k-o\) with zero on unused edges. This proves the zero-tilt bound.

## Controlling all three-phase laws at positive tilt

Sort the \(w_k\) in increasing order and rescale by the largest weight. Rescale \(y\) by the same factor. Write the new weights as
\[
            w_0=s^2t^2,\quad w_1=t^2,\quad w_2=1,\quad
            0\le s,t\le1,\quad W=1+t^2+s^2t^2.
\]
Rotation and reflection give
\[
 2y_0=1+t^2,\quad
 2y_1=-1+\frac{s^2t^2(t^2-1)+2i s t^2\sqrt W}{1+t^2},\qquad
 y_2=-y_0-y_1 .
\]
This follows from the lengths \(2|y_k|=W-w_k\). Reflection acts by conjugating the phase and reversing the sign. Use \(U_0,U_1,V_0\) as free complex variables and set
\[
\begin{aligned}
 U_2 &= -t^2(s^2U_0+U_1),\\
 V_1 &= s^2V_0-\tau(s^2U_0+U_1)
       + F\left[-1+\frac{s^2(1-t^2)-2is\sqrt W}{1+t^2}\right],\\
 V_2 &= s^2t^2V_0-\tau t^2U_1-2F y_1 .
\end{aligned}
\]
These satisfy (2) including \(t=0\). Only (1) remains.

[proof.py](proof.py) reads a full quadtree for each pair \((\tau,F)\). At a leaf the six real free coordinates are bilinear interpolants of four integer vectors divided by the recorded unit. Equation (1) on edge zero follows by convexity from these vertices. For the other edges the program clears the positive denominator \(1+t^2\). In a cell \(s=(i+x)/m,\ t=(j+y)/m\) enclose the square root of \(Z=m^4W\) by
\[
 \frac{Z+ab}{a+b}\le\sqrt Z\le\frac{Z+((a+b)/2)^2}{a+b},
\]
where \(a,b\) bracket \(\sqrt Z\) on the cell by rounding at opposite corners. Both sides follow by factoring the corresponding quadratics in \(\sqrt Z\). The numerators and denominator at either substitution are polynomials of bidegree at most \((3,5)\) in \(x,y\). The checker converts to Bernstein coefficients using
\[
 [x^i y^j]_{\text{monomial}}\ \longmapsto\
 \frac{\binom{k}{i}\binom{\ell}{j}}{\binom{3}{i}\binom{5}{j}}
\]
at control index \((k,\ell)\), with a common factorial scale. The displayed conversion refers to the monomial itself. For homogeneous controls \(u=a+ib,v=c+id,h>0\), it tests \(N(u,v)\le h\) by
\[
 R=a^2+b^2+c^2+d^2\le2h^2,\qquad (R-h^2)h^2\le(ad-bc)^2.
\]
These are equivalent by squaring (1). Convexity in the homogeneous variables proves the test on each box and throughout the square-root enclosure. An [interior check](audit.log) evaluates the controls at \((2/5,3/7)\) on each of the 774 leaves, checks the original balance equations at both square-root endpoints and uses the two squared moduli directly for (1).

## Exact obstruction for this pair rule

The [floating trial](miss.log) at \(\tau=11/40,\ F=0.9812\) failed. In fact the indicated distinct-pair scheme cannot guarantee \(F=0.979\). Take \(p=(5/12,5/12,1/6)\),
\[
 y=(\sqrt6/6+i/12,-\sqrt6/6+i/12,-i/6),\qquad h=(1,-1,-2i).
\]
Pair (2) with the real functional \(\operatorname{Re}\sum_i\bar h_i(\cdot)_i\). For each pair \(i,j\), the maximum is bounded by the larger modulus of \((\tau+i\sigma)\bar h_i+(\tau-i\sigma)\bar h_j\) over the two signs. With the required pair masses \(2/3,1/6,1/6\) this gives
\[
 2F(\sqrt6+1)\le4+\sqrt{(2+\tau)^2+(1+2\tau)^2}.
\]
The [integer check](audit.py) gives \(F<0.979\). This only constrains the displayed pair construction.

## Replay

~~~sh
python3 -IS proof.py
python3 -IS audit.py
~~~

For the floating point discovery use NumPy, SciPy and Clarabel in a separate copy.

~~~sh
python couple.py
python field.py
python make.py 100 8707 200 8754 250 8777 300 8800 350 8822 400 8844 450 8866 500 8888 550 8909 600 8930 625 8941 650 8951 700 8972 750 8993 800 9014 900 9055 1000 9096 1100 9136 1250 9197 1500 9297 1750 9398 2000 9499 2250 9602 2500 9706
~~~

The [initial pair search](couple.log), [field tests](field.log), [first certificate](first.log) and [full construction](make.log) distinguish search from verification. Earlier numerical tests of two-plane libraries are in [paths.log](paths.log), [simple.log](simple.log) and [step.log](step.log). Reproduce those by setting PYTHONPATH to the adjacent qutrit-path-measurements directory and running the matching Python files. The zero-tilt library reached only about 0.790 at a difficult endpoint in that search. No upper bound on the physical visibility follows.
