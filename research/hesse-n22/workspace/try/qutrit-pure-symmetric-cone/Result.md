# An exact symmetric face of the pure-anchor quadratic test

**Theorem.** Use the [pure-anchor formulation](../qutrit-pure-anchor-envelope/Result.md) at $V=0.79313$, $\alpha=(1-V)/3$. This result concerns a local test function. In the following family the new function is at least $3/1000$ whenever **all** assignments of an orthonormal basis have nonnegative shifted loss. The two examples that [defeated earlier functions](../qutrit-pure-quadratic-guard/Result.md) belong to the family. The proof does not cover arbitrary local triples.

Normalize the three prices to sum to one. In an orthonormal basis $e_0,e_1,e_2$ let
$$
 A_0=t[e_0],\qquad A_\pm=a[h_\pm]+b[e_2],\qquad t+2a+2b=1,\quad t,a,b\ge0,
$$
where $[u]=uu^*$,
$$
 h_\pm=\sqrt{1-x}e_0-\sqrt{x}e^{\pm i\phi/2}e_1,\qquad
 0\le x\le0.637415,\quad r=\cos\phi,\quad 0\le\phi\le\pi .
$$
Here the two ordinary rays have equal squared overlaps with the anchor axis. Their horizontal components span the same complex line. The complementary costs have matching spectra and no off-diagonal entries in the indicated bases.

The function is the same 435-term [restriction](../qutrit-pure-quadratic-guard/certify.py) as in the two earlier negative results, using [new coefficients](coeff.json) divided by $10^{10}$. Specifically, use the function **score** with the arguments $x,r,t,a,b$, this coefficient vector and $\sqrt{x(1-x)}$. Without the price normalization the lower bound is $3/1000$ times the squared sum of the three prices.

## 1. A continuum of ternary basis tests

Write $d=\sqrt{2x(1-x)(1-r)}$ and
$$
 M=t[e_0]+bI_2-a\begin{pmatrix}
 1-x &-\sqrt{x(1-x)(1+r)/2}\\
 -\sqrt{x(1-x)(1+r)/2} &x
 \end{pmatrix}.
$$
For each real unit vector $y$ in the first two coordinates and $z\in[0,1]$, take the plane effects
$$
 E_0=(1-z^2)yy^T,\qquad
 E_\pm=\tfrac12\left(I_2-E_0\pm z\begin{pmatrix}0&-i\\ i&0\end{pmatrix}\right).
$$
They sum to $I_2$. The last two have determinant zero because $\det(I_2-E_0)=z^2$ and $E_0$ is real. Thus the three effects are positive of rank at most one. Form a two-by-three matrix with their ket representatives as columns and complete its two orthonormal rows to a unitary. This produces an actual basis with these compressions, also when $E_0=0$.

For the better ordering of the two ordinary labels the total shifted loss is
$$
 a-\alpha-ad z+(1-z^2)y^T M y .
$$
Indeed their compressed difference is purely imaginary off the diagonal, with modulus $ad$. The last coordinates of the two ordinary columns have total squared amplitude $1-z^2$. Thus nonnegative loss requires
$$
 h=a-\alpha\ge0,\quad \Delta=h^2-a^2d^2\ge0,\quad
 M+F I_2\succeq0,\qquad F=(h+\sqrt\Delta)/2 .                    \tag{1}
$$
The first two conditions follow at $z=1$. The last one follows by taking the infimum of $(h-ad z)/(1-z^2)$ on $0\le z<1$. This infimum equals $F$, since $h-ad z-F(1-z^2)=(2Fz-ad)^2/(4F)$ for $F>0$ and $ad\le2F$. The result holds by direct inspection for $F=0$. In particular the determinant condition is
$$
 \det M+(1-2a-\alpha)F-a^2d^2/4\ge0 ,
$$
using $F^2-hF+a^2d^2/4=0$.

## 2. Binary tests

For a label of price $p$ assigned once and another of price $q$ assigned twice, the matrix $A_i-A_j+gI$ with $g=(V+\alpha)q-\alpha p$ must be positive semidefinite. For the two ordinary labels this gives $(V(a+b))^2\ge a^2 d^2$. For the ordinary and anchor labels, respectively in that order or the reverse, let $\sigma=1$ or $-1$. The necessary scalar and plane determinant inequalities are
$$
 g+\sigma b\ge0,\qquad g(g+\sigma(a-t))-atx\ge0 .
$$
Only these necessary conditions and (1) are used.

## 3. Exact certificate

Set $u,v,t,p\in[0,1]$, $w=4u/3$, $x=w^2/(1+w^2)$, $r=2v-1$, $a=p/2$, $b=(1-t-p)/2$. The interval for $x$ reaches $16/25$, which covers the required range. For the score use $\sqrt{x(1-x)}=w/(1+w^2)$. Subtract $3/1000$ from the score and multiply by $(1+w^2)^5$. The result is a polynomial of separate degrees at most $(10,6,2,2)$. The free terms have radial degree at most four times one overlap or radical. The remaining radial terms have degree at most two and angular terms have degree at most six. All price terms are quadratic.

[roots.py](roots.py) evaluates the polynomial on the rational tensor grid $i/n$, $0\le i\le n$, for the respective degrees $n$. Inverting the four Bernstein interpolation matrices gives the exact control net. The script rounds all 693 coefficients down in units $2^{-40}$. [shape.cpp](shape.cpp) bisects cells and rounds all de Casteljau means down. If every control is nonnegative, so is the original polynomial. Otherwise the checker may discard a cell only by an outward interval violation of a necessary condition. The four filter counts refer to the basic domain, the binary conditions, the scalar ternary conditions, and the two-dimensional ternary matrix. Integer comparisons correct the initial square root estimate. Hitting the depth cap is a failure.

Run in this directory with the sibling pure-quadratic-guard directory available, using Python 3.10+ and a C++20 compiler supporting signed 128-bit integers.

~~~sh
python3 -IS roots.py | diff -u roots.log -
c++ -O3 -std=c++20 -Wall -Wextra -ftrapv shape.cpp -o shape && ./shape | diff -u shape-exact.log -
c++ -O3 -std=c++20 -DSCALE_BITS=43 -DREVERSE -fsanitize=undefined -fno-sanitize-recover=all shape.cpp -o check43 && ./check43 | diff -u check43.log -
~~~

The [root log](roots.log) records the control range. The [first run](shape-exact.log) visited 35,438,251 nodes. The [second run](check43.log) changed the interval scale to $2^{-43}$, reversed the subdivision order and used an undefined-behavior sanitizer. It visited 27,042,269 nodes. Both passed.

## 4. Numerical discovery and limits

[iterate.py](iterate.py) adds symmetric adversarial points and boundary families to the [lifted local search](../qutrit-pure-quadratic-envelope/Result.md). The [first rounds](sharpen.log) still found negative points, including a parallel pair at $x\approx0.04877$. The revised candidate passed [8,561 retained local tests](facets.log), [1,500 symmetric starts](symmetric.log), [520 unequal-latitude and unequal-price starts](asymmetric.log) on a common line, and [520 starts](shape.log) for (1) and the binary conditions. These are floating-point diagnostics. A start can fail to give a feasible iterate. The [extraction check](extract.log) also evaluates the new function on the two earlier exact obstructions. The exact theorem in Sections 1–3 covers the entire stated symmetric family.

To replay the numerical work in a separate copy with NumPy, SciPy, Clarabel and the sibling search directories, run

~~~sh
export PYTHONPATH=../qutrit-pure-quadratic-guard:../qutrit-pure-quadratic-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library:../qutrit-pure-anchor-envelope
python iterate.py ../qutrit-pure-quadratic-guard/edge sharpen 7 5 6 2 1 4 22 3973 >sharpen.log 2>&1;tail -4 sharpen.log
python ../qutrit-pure-quadratic-guard/symmetric.py sharpen 1500 >symmetric.log 2>&1;tail -4 symmetric.log;python ../qutrit-pure-quadratic-guard/face.py sharpen 834 5 10 facets >facets.log 2>&1;grep '^tested' facets.log
python asymmetric.py sharpen 520 >asymmetric.log 2>&1;tail -6 asymmetric.log
python shape.py sharpen 520 >shape.log
python extract.py
~~~
