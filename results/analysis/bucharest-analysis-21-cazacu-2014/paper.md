# The multipolar Hardy constant $`N^2/n^2`$ fails for a convex domain

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cazacu proved that the optimal constant in the multipolar Hardy inequality with all poles on the boundary is $`\mu^\star(\Omega)=N^2/n^2`$ when $`\Omega`$ is a ball, the exterior of a ball or a half-space, and asked whether the same holds for convex domains. The answer is negative. For $`N=n=2`$, the square $`Q=(-1,1)^2`$ with the poles $`(0,\pm1)`$ has $`\mu^\star(Q)<1=N^2/n^2`$. The proof is one explicit polynomial test function; the Dirichlet integral is computed exactly, and the potential integral is bounded below by an exact rational lower Riemann sum. By domain monotonicity the same strict inequality holds for every convex domain, smooth or not, that contains $`Q`$ and has $`(0,\pm1)`$ on its boundary.

## The question

Let $`\Omega\subset\mathbb R^N`$ be open and $`a_1,\dots,a_n\in\partial\Omega`$ distinct, $`n\ge2`$. Cazacu \[1\] studies
``` math
V(x)=\sum_{1\le i<j\le n}\frac{|a_i-a_j|^2}{|x-a_i|^2|x-a_j|^2},\qquad
\mu^\star(\Omega)=\inf_{u\in\mathcal D^{1,2}(\Omega)\setminus\{0\}}\frac{\int_\Omega|\nabla u|^2\,dx}{\int_\Omega Vu^2\,dx}.
```
\[1, Theorem 1.3\] gives $`\mu^\star(\Omega)=N^2/n^2`$ for balls, exteriors of balls and half-spaces. \[1, Theorem 1.4\] gives $`(N-2)^2/n^2<\mu^\star(\Omega)\le N^2/(4n-4)`$ for smooth bounded $`\Omega`$. In \[1, Section 5\] the author asks whether Theorem 1.3 is valid for convex domains.

## Why the method of \[1\] needs a sphere

The lower bound in \[1, Section 4\] uses a weight $`f>0`$ in $`\Omega`$ with $`S(f,a_i):=-\Delta f\,|x-a_i|^2+2N\nabla f\cdot(x-a_i)-2Nf=0`$ for every $`i`$. For $`f(x)=\gamma|x|^2+\beta\cdot x+\alpha`$ a direct expansion gives $`S(f,a)=-2Nf(a)`$. So such an $`f`$ works exactly when all poles lie on the zero set of $`f`$, a sphere or a hyperplane, and $`\Omega`$ lies on one side of it. For a square with the poles at the midpoints of two opposite sides no such sphere or hyperplane exists: a ball through $`(0,\pm1)`$ either misses a corner of the square or contains the segment between the poles, and the line through the poles cuts the square. This suggests a test.

## The counterexample

<div class="theorem">

**Theorem 1**. *Let $`N=n=2`$, $`Q=(-1,1)^2`$, $`a_1=(0,1)`$, $`a_2=(0,-1)`$. Then $`\mu^\star(Q)<1=N^2/n^2`$. More precisely, $`\mu^\star(Q)\le 0.9901`$.*

</div>

<div class="proof">

*Proof.* Here $`V(x,y)=4/\bigl((x^2+(y-1)^2)(x^2+(y+1)^2)\bigr)`$. Let $`u=(1-x^2)(1-y^2)P(x,y)`$ with $`P=\sum c_{ij}x^{2i}y^{2j}`$ and the fifteen rational coefficients $`c_{ij}`$ listed in `code/cert.py` (they approximate the lowest eigenvector of a Galerkin problem in this basis). Then $`u\in H^1_0(Q)=\mathcal D^{1,2}(Q)`$.

*Dirichlet integral.* $`\int_Q|\nabla u|^2`$ is the integral of a polynomial over a square, computed exactly: $`G=1941900248850304/262573639453125\approx7.39564`$.

*Potential integral.* $`u`$ and $`V`$ are even in $`x`$ and in $`y`$, so $`\int_QVu^2=4\int_{[0,1]^2}Vu^2`$. On a rectangle $`[x_0,x_1]\times[y_0,y_1]\subset[0,1]^2`$ every monomial $`x^{2i}y^{2j}`$ is increasing in both variables and $`(1-x^2)(1-y^2)`$ is decreasing, which gives an exact rational enclosure of $`P`$ and a lower bound for $`u^2`$. The distances $`|x-a_1|^2\le x_1^2+(1-y_0)^2`$ and $`|x-a_2|^2\le x_1^2+(1+y_1)^2`$ give a lower bound for $`V`$. Summing area times these lower bounds over an adaptive quadtree of $`59\,509`$ rectangles, in exact rational arithmetic, gives $`\int_QVu^2\ge7.4695`$.

Hence $`\int_Q|\nabla u|^2/\int_QVu^2\le0.9901<1`$. ◻

</div>

<div class="corollary">

**Corollary 2**. *Let $`\Omega\supset Q`$ be any domain with $`(0,\pm1)\in\partial\Omega`$, for instance a smooth convex domain obtained from the rectangle $`(-2,2)\times(-1,1)`$ by rounding its corners inside $`\{|x|>1\}`$. Then $`\mu^\star(\Omega)\le\mu^\star(Q)<1`$.*

</div>

<div class="proof">

*Proof.* Extend $`u`$ by zero; $`V`$ depends only on the poles. ◻

</div>

So \[1, Theorem 1.3\] does not extend to convex domains, already for two poles in the plane. For $`n=2`$ the upper bound $`N^2/(4n-4)=N^2/n^2`$ of \[1, Theorem 1.4\] is therefore not always attained, even for smooth convex domains.

## Numerical value

A Galerkin computation in the basis $`(1-x^2)(1-y^2)x^{2i}y^{2j}`$, $`i+j\le d`$, gives $`1.098,\ 0.982,\ 0.956,\ 0.945`$ for $`d=0,2,4,6`$ (`code/num.py`, floating point, not used in the proof). So $`\mu^\star(Q)`$ is probably near $`0.94`$ or below.

## Limits

Only $`N=n=2`$ is treated. The value of $`\mu^\star`$ for convex domains, and for which convex domains $`\mu^\star=N^2/n^2`$ holds, are not determined here.

## Replay

`python3 -I code/cert.py` (exact, about 1 minute); `code/num.py` needs NumPy and SciPy.

## References

\[1\]  
C. Cazacu, New estimates for the Hardy constants of multipolar Schrödinger operators, arXiv:1402.5933 (2014).
