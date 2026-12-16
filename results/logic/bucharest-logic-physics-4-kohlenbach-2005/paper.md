# No unbounded convex set has the uniform approximate fixed point property

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Kohlenbach and Leuştean introduced the uniform approximate fixed point property (UAFPP) and asked whether some unbounded convex subset of a hyperbolic space has the UAFPP for all nonexpansive self-maps. It does not. In every hyperbolic space in their sense, a nonempty convex set has the UAFPP for nonexpansive maps if and only if it is bounded. The maps used are contractions towards a far point.

## The question

A hyperbolic space $`(X,\rho,W)`$ \[1\] is a metric space with $`W\colon X\times X\times[0,1]\to X`$ satisfying (W1) $`\rho(z,W(x,y,\lambda))\le(1-\lambda)\rho(z,x)+\lambda\rho(z,y)`$, (W2) $`\rho(W(x,y,\lambda),W(x,y,\tilde\lambda))=|\lambda-\tilde\lambda|\rho(x,y)`$, (W3) $`W(x,y,\lambda)=W(y,x,1-\lambda)`$, (W4) $`\rho(W(x,z,\lambda),W(y,w,\lambda))\le(1-\lambda)\rho(x,y)+\lambda\rho(z,w)`$. $`C\subseteq X`$ is convex if $`W(x,y,\lambda)\in C`$ for $`x,y\in C`$. $`C`$ has the UAFPP for a class $`\mathcal F`$ of maps $`C\to C`$ if for all $`\varepsilon,b>0`$ there is $`D>0`$ such that for all $`x\in C`$ and $`T\in\mathcal F`$ with $`\rho(x,Tx)\le b`$ there is $`x^*\in C`$ with $`\rho(x,x^*)\le D`$ and $`\rho(x^*,Tx^*)\le\varepsilon`$ \[1, Section 3\].

<div class="conjecture">

**Conjecture 1** (Open Problem at the end of \[1). \] Are there unbounded convex subsets of some hyperbolic space which have the UAFPP for all nonexpansive mappings $`T\colon C\to C`$?

</div>

## The answer

<div class="theorem">

**Theorem 2**. *Let $`C`$ be a nonempty convex subset of a hyperbolic space. Then $`C`$ has the UAFPP for nonexpansive mappings if and only if $`C`$ is bounded.*

</div>

<div class="proof">

*Proof.* If $`C`$ is bounded, $`D=\operatorname{diam}C`$ and $`x^*=`$ any approximate fixed point (which exists by the approximate fixed point property of bounded convex sets \[1\]) work; in fact only the existence of approximate fixed points is needed, and it is classical for bounded convex subsets of hyperbolic spaces.

Let $`C`$ be unbounded, fix $`x\in C`$, $`b>0`$, $`\varepsilon=b/2`$, and suppose $`D`$ is as in the definition. Choose $`y\in C`$ with $`r:=\rho(x,y)>\max(2D,b)`$ and put $`\lambda=b/r\in(0,1)`$, $`T(z)=W(z,y,\lambda)`$. Then $`T(C)\subseteq C`$ by convexity. By (W4) with $`z=w=y`$: $`\rho(Tz,Tz')\le(1-\lambda)\rho(z,z')`$, so $`T`$ is nonexpansive (indeed a contraction) and $`Ty=W(y,y,\lambda)=y`$ by (W1). By (W1) with $`z=x`$, $`W(x,y,0)=x`$, so (W2) gives $`\rho(x,Tx)=\lambda r=b`$. If $`\rho(x^*,Tx^*)\le\varepsilon`$ then $`\rho(x^*,y)\le\varepsilon+\rho(Tx^*,Ty)\le\varepsilon+(1-\lambda)\rho(x^*,y)`$, so $`\rho(x^*,y)\le\varepsilon/\lambda=r/2`$ and $`\rho(x,x^*)\ge r-r/2>D`$. This contradicts the choice of $`D`$. ◻

</div>

In particular the answer to the question is negative for every hyperbolic space, including normed spaces and CAT(0) spaces, and also for unbounded but directionally bounded sets, which have the (non-uniform) approximate fixed point property \[1\].

## Remark

The argument uses only (W1), (W2) and (W4). The non-uniform AFPP for unbounded sets is a genuinely different question; the uniformity in $`x`$ is what fails.

## References

\[1\]  
U. Kohlenbach, L. Leuştean, The approximate fixed point property in product spaces, arXiv:math/0510563 (2005).
