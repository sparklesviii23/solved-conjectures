# Qutrit Hesse audit and replay

**Status, 2026-12-13.** The unrestricted problem is open. The certified general lower bound in this project remains [763/1000](../qutrit-residual-compression/Result.md), below the Hesse upper bound $(1+4\cos(\pi/9))/6$. The new results concern contact inequalities at the upper value.

* [Conditional variance](../qutrit-polar-conditional-variance/Result.md) proves the polar sum bound for at most nine positive resolving probabilities if $9\sigma^2\le\nu+R$. The RMS quantity $\sigma$ combines deviations of the traces from one common reference with the complementary eigenvalue gaps, in units of that reference.
* [Moment rounding](../qutrit-hesse-moment-rounding/Result.md) handles arbitrary costs if $\nu+R\le9/4000000$ on at most nine slots. The combination handles any finite resolving family with $\sigma\le1/2000$. The two conditions do not exhaust the domain. A strict separator on a reduced support would need $\nu+R>9/4000000$ and $9\sigma^2>\nu+R$ for every common reference.
* [Local response](../qutrit-d2-hesse-response/Result.md) gives simultaneous basis choices for a prescribed triple law near Hesse. The exponent restriction there concerns the sampling law.
* [Active counts](../qutrit-active-count-curvature/Result.md) and [second variation](../qutrit-active-count-curvature/Matrix.md) give necessary conditions at a hypothetical first failure. The matrix test uses nondegenerate minimizers. Its numerical diagnostics are separate.

The [12,326 numerical tests](../qutrit-global-triple-correction/Result.md) include overlapping samples. Their success with a hybrid correction does not prove a global bound.

## One-command verification

Use Python 3.10+ and its standard library. In the repository or after extracting [the small arithmetic bundle](n22-moment-checks.zip), run from this directory.

~~~sh
python3 -IS replay.py
~~~

[Runner](replay.py) · [input hashes](SHA256SUMS) · [combined output](replay.log) · [second sign calculation](taylor.log). The runner verifies the input files, copies them to temporary storage and gives every script a fresh empty working directory. The bundle contains the written moment arguments, their arithmetic dependencies, the local response calculation and the count examples. Other linked research notes and floating-point searches remain in the repository. The replay verifies finite arithmetic. The deductions for general frames also require the written arguments. There is no Lean verification of these new results in this bundle.

## Second derivation of the sign checks

[taylor.py](taylor.py) uses no imports from the original proofs. It checks the two [determinant bands](../qutrit-hesse-moment-rounding/Result.md) and [pointwise variance inequality](../qutrit-polar-conditional-variance/Signs.md) by centered power series with finite degree. For the bands it uses $U=6+3X,\ w=(1+Y)/6$ on $[-1,1]^2$. For the variance check use $\zeta=(1+Y)/18,\ w=\zeta g^2$ with $g=(U-3)/2$.

Here is the alternate expansion for the variance. In the notation of the pointwise proof put $J=(1-\zeta g)^2$. Write $A_*=JA$, $B_*=JB'$. For two projected ket columns with incident overlaps $x,y$ and opposite squared overlap $o$, the scaled plane error before removing its trace has coefficients
\[
 m=A_* x-B_*-cJ,\quad n=A_* y-B_*-cJ,\quad q=A_*-aJ .
\]
The two diagonal coefficients multiply the projected ket projectors. The last coefficient multiplies the cross term $C$. Its two off-diagonal entries in the coefficient matrix have modulus $|q|\sqrt{xy}$. Taking trace squared minus four times determinant gives the squared eigenvalue gap directly,
\[
 [m(1-x)+n(1-y)+q(D-1+x+y+o-2xy)]^2-4D(mn-xyq^2).
\]
Add the squared scaled price deviation $[DJT/9-(\zeta g(g+2-x-y+Uw))^2]^2$.

At fixed $U,w$ the sum over marks is symmetric of degree at most four in the deviations of $x,y,o$ from their common mean. Indeed the only possible cubic terms in the trace cancel between the diagonal and cross terms, and the determinant is of degree at most four. By elementary symmetric polynomials with the first elementary symmetric function zero, the mean has form $p+lV+b\eta+fV^2$ with variance $V$ and product $\eta$. Determine the coefficients at deviations $(t,t,-2t)$ for $t=0,\pm1,\pm2$ using $V=2t^2,\ \eta=-2t^3$. These are polynomial substitutions, so they need not represent rays. The checker verifies $f\ge0$ and uses the same proved variance and product ranges as the first calculation. It avoids the expanded coefficients of the first implementation.

## Arithmetic and covering

A polynomial stores integer coefficient centers and a single bound on the sum of absolute coefficient errors, all in units of $10^{-74}$. Products use submultiplicativity of the coefficient one-norm and allow one unit per rounded coefficient. Scalar positive reciprocals use integer bounds. For the sign on $[-1,1]^2$, subtract the sum of absolute nonconstant coefficients and the error radius from the constant coefficient. Upper bounds use the corresponding sum. If a box remains undecided, substitute $(X\pm1)/2$ or $(Y\pm1)/2$, alternating axes. The substitution has coefficient one-norm one, so the carried error cannot increase before rounding. Each shifted monomial contribution is rounded with a one-unit allowance.

At the two Hesse double zeros, the proof of vanishing value and gradient is the same as in the original notes. For each, the checker bounds the Hessian on a square of half-width $2^{-12}$ about the exact center by translating and scaling its entries. A derivative inflates the coefficient error by at most the degree in that coordinate. The translation and scaling have coefficient one-norm below one. The determinant test uses the worst absolute mixed entry and both diagonal lower bounds. A box can use this result only if entirely contained in that square. The checker fails on any unresolved box.
