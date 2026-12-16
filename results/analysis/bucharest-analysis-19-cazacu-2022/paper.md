# The magnetic $`L^p`$ Hardy inequality with remainder fails for $`1<p<2`$

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cazacu, Krejčiřík, Lam and Laptev proved, for $`2\le p<d`$ and a nonzero closed magnetic field $`B`$, an $`L^p`$ Hardy inequality with remainder $`c(p)\int|\nabla_A(u|x|^{(d-p)/p})|^p|x|^{p-d}`$, and asked whether it remains valid for $`p\in(1,2)`$. It does not: for every $`p\in(1,2)`$, every $`d\ge2`$ and every compactly supported $`B`$ (with zero total flux when $`d=2`$), no constant $`c>0`$ works. Outside a ball containing the support of $`B`$ the potential is a gradient, a gauge transformation removes it, and radial test functions reduce the inequality to a one-dimensional one that trapezoidal profiles violate, with ratio $`O(L^{p-2})`$.

## The question

Let $`\mu_{p,d}=((d-p)/p)^p`$ and $`\nabla_A=\nabla+iA`$. \[1, Theorem 1.2\]: for $`2\le p<d`$ and $`B\ne0`$ smooth and closed there is $`c(p)>0`$ such that for all $`A`$ with $`dA=B`$
``` math
\begin{equation}
\label{e}
\int|\nabla_Au|^p-\mu_{p,d}\int\frac{|u|^p}{|x|^p}\ \ge\ c(p)\int\Bigl|\nabla_A\bigl(u|x|^{\frac{d-p}{p}}\bigr)\Bigr|^p|x|^{p-d}.
\end{equation}
```

<div class="conjecture">

**Conjecture 1** (\[1, Remark 1.1\]). Is Theorem 1.2 valid for $`p\in(1,2)`$? What is the optimal constant in <a href="#e" data-reference-type="eqref" data-reference="e">[e]</a>?

</div>

## Reduction

Let $`\operatorname{supp}B\subset\{|x|<1\}`$, and if $`d=2`$ assume $`\int B=0`$. Then $`A`$ is closed on $`\Omega=\{|x|>1\}`$, and exact there ($`H^1(\Omega)=0`$ for $`d\ge3`$; zero circulation for $`d=2`$): $`A=\nabla\varphi`$ on $`\Omega`$. For real radial $`f`$ with support in $`\{|x|>2\}`$ put $`u=e^{-i\varphi}f`$. Then $`\nabla_Au=e^{-i\varphi}\nabla f`$ and $`\nabla_A(u|x|^\gamma)=e^{-i\varphi}\nabla(f|x|^\gamma)`$, $`\gamma=(d-p)/p`$, so <a href="#e" data-reference-type="eqref" data-reference="e">[e]</a> for $`u`$ is the non-magnetic inequality for $`f`$. Write $`f(r)=r^{-\gamma}v(\log r)`$. Since $`p(\gamma+1)=d`$, a direct computation gives, with $`t=\log r`$ and $`|S^{d-1}|`$ factored out,
``` math
\text{LHS}=\int\bigl(|v'-\gamma v|^p-\gamma^p|v|^p\bigr)dt,\qquad \text{RHS}/c=\int|v'|^p\,dt .
```
For compactly supported $`v`$, $`\int p\gamma^{p-1}|v|^{p-2}v\,v'\,dt=\gamma^{p-1}\int(|v|^p)'dt=0`$, hence $`\text{LHS}=\int G(v,v')\,dt`$ with
``` math
G(a,b)=|\gamma a-b|^p-|\gamma a|^p+p|\gamma a|^{p-2}\gamma a\,b\ \ge0
```
by convexity of $`|\cdot|^p`$. $`G`$ is $`p`$-homogeneous, and for $`|b|\le|\gamma a|/2`$ Taylor’s formula gives $`G(a,b)\le\frac{p(p-1)}2(|\gamma a|/2)^{p-2}b^2`$ (here $`p<2`$).

## The counterexample

<div class="theorem">

**Theorem 2**. *Let $`1<p<2`$. For $`L\ge1`$ let $`v_L`$ be the trapezoid equal to $`t/L`$ on $`[0,L]`$, $`1`$ on $`[L,L+1]`$, $`(2L+1-t)/L`$ on $`[L+1,2L+1]`$, $`0`$ elsewhere (shifted to $`t>\log2`$). Then $`\text{LHS}(v_L)=O(L^{-1})`$ and $`\text{RHS}(v_L)/c=2L^{1-p}`$. Hence the ratio is $`O(L^{p-2})\to0`$, and <a href="#e" data-reference-type="eqref" data-reference="e">[e]</a> holds with no $`c>0`$.*

</div>

<div class="proof">

*Proof.* On the plateau $`G(1,0)=0`$. On a ramp $`a=s/L`$, $`|b|=1/L`$ ($`0\le s\le L`$), so $`G=L^{-p}G(s,\pm1)`$. For $`s\ge2/\gamma`$ the Taylor bound gives $`G(s,\pm1)\le Cs^{p-2}`$; for $`s<2/\gamma`$, $`G(s,\pm1)\le C'`$. Thus each ramp contributes at most $`L^{-p}(C''+CL^{p-1}/(p-1))=O(L^{-1})`$. The right side is $`2L\cdot L^{-p}`$. ◻

</div>

The test functions $`u=e^{-i\varphi}|x|^{-\gamma}v_L(\log|x|)`$ are Lipschitz with compact support, so they lie in the form domain. `code/ratio.py` evaluates both sides numerically and finds $`\text{ratio}\cdot L^{2-p}`$ constant (e.g. $`0.750`$ for $`p=1.5`$, $`d=3`$).

## Limits

The optimal constant in <a href="#e" data-reference-type="eqref" data-reference="e">[e]</a> for $`p\ge2`$ is not addressed. Whether <a href="#e" data-reference-type="eqref" data-reference="e">[e]</a> can hold for $`p<2`$ for magnetic fields with no field-free exterior region is not addressed; the theorem as stated (for all $`B\ne0`$) fails.

## References

\[1\]  
C. Cazacu, D. Krejčiřík, N. Lam, A. Laptev, Hardy inequalities for magnetic $`p`$-Laplacians, arXiv:2201.02482.
