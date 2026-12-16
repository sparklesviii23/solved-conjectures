# A Jacobi algebra that is Frobenius as an associative algebra and as a Lie algebra, but not as a Jacobi algebra

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore and Militaru asked whether there exists a finite dimensional Jacobi algebra which is Frobenius both as an associative algebra and as a Lie algebra, but which is not Frobenius as a Jacobi algebra. We give such an algebra of dimension $`4`$ over any field of characteristic different from $`2`$ and $`3`$: the algebra $`k[x,y]/(x^2,y^2)`$ with the bracket $`[f,g]=f\,E(g)-g\,E(f)`$, where $`E=x\partial_x-y\partial_y`$. The answer to the question is therefore affirmative. A short script checks all identities with exact arithmetic.

## The question

All algebras are commutative, associative and unital over a field $`k`$. A *Jacobi algebra* is such an algebra $`A`$ with a Lie bracket $`[-,-]`$ that satisfies
``` math
\begin{equation}
\label{eq:leib}
[ab,c]=a[b,c]+[a,c]b-ab[1,c]\qquad(a,b,c\in A)
\end{equation}
```
\[1, Definition 2.1\]. The algebra $`A`$ is Frobenius as a Lie algebra if it has a nondegenerate bilinear form $`B`$ with $`B([a,b],c)=B(a,[b,c])`$ \[1, Section 1\]. By \[1, Theorem 2.16\], $`A`$ is Frobenius as a Jacobi algebra if and only if it has a nondegenerate *integral*: a linear form $`\nu`$ with
``` math
\begin{equation}
\label{eq:int}
\nu([a,b]c)=\nu(a[b,c])\qquad(a,b,c\in A),
\end{equation}
```
where nondegenerate means that $`\nu(ax)=0`$ for all $`x`$ implies $`a=0`$.

<div class="conjecture">

**Conjecture 1** (Question in \[1, Section 2\]). Does there exist a finite dimensional Jacobi algebra $`A`$ which is Frobenius both as an associative algebra and as a Lie algebra, but is not Frobenius as a Jacobi algebra?

</div>

## The example

Let $`\operatorname{char}k\ne2,3`$ and $`A=k[x,y]/(x^2,y^2)`$, with basis $`1,x,y,xy`$. Let $`E=x\partial_x-y\partial_y`$. Then $`E(x^2)=2x^2`$ and $`E(y^2)=-2y^2`$, so $`E`$ is a derivation of $`A`$, with $`E(x^iy^j)=(i-j)x^iy^j`$. Define $`[f,g]=f\,E(g)-g\,E(f)`$.

<div class="theorem">

**Theorem 2**. *$`(A,[-,-])`$ is a Jacobi algebra. It is Frobenius as an associative algebra and as a Lie algebra, but it is not Frobenius as a Jacobi algebra.*

</div>

<div class="proof">

*Proof.* *Jacobi algebra.* The bracket is bilinear and antisymmetric. For any derivation $`E`$ of a commutative algebra, a direct expansion shows that the cyclic sum $`\sum_{\mathrm{cyc}}[[a,b],c]`$ equals $`\sum_{\mathrm{cyc}}\bigl(aE(b)E(c)-bE(a)E(c)\bigr)+\sum_{\mathrm{cyc}}\bigl(bcE^2(a)-acE^2(b)\bigr)`$, and both cyclic sums vanish. Since $`[1,c]=E(c)`$, the right side of <a href="#eq:leib" data-reference-type="eqref" data-reference="eq:leib">[eq:leib]</a> is $`abE(c)-acE(b)-bcE(a)`$, and this is $`abE(c)-cE(ab)=[ab,c]`$.

*Brackets.* On the basis, $`[1,x]=x`$, $`[1,y]=-y`$, $`[x,y]=-2xy`$, and $`xy`$ is central. Thus the Lie algebra is the four dimensional diamond (oscillator) algebra.

*Associative Frobenius.* The form $`\nu_0(f)=`$ (coefficient of $`xy`$ in $`f`$) gives the nondegenerate pairing $`(f,g)\mapsto\nu_0(fg)`$, because $`A`$ is a complete intersection.

*Lie Frobenius.* Let $`B(1,xy)=B(xy,1)=1`$, $`B(x,y)=B(y,x)=-2`$, and $`B=0`$ on the other pairs of basis elements. Then $`\det B\ne0`$ because $`\operatorname{char}k\ne2`$. For example, $`B([1,x],y)=B(x,y)=-2=B(1,-2xy)=B(1,[x,y])`$. The remaining $`63`$ triples of basis elements are checked in the same way, see `code/verify.py`.

*No nondegenerate integral.* Let $`\nu`$ satisfy <a href="#eq:int" data-reference-type="eqref" data-reference="eq:int">[eq:int]</a>. Take $`b=c=1`$: then $`[a,1]=-E(a)`$ and $`[1,1]=0`$, so $`\nu(-E(a))=\nu(a\cdot 0)=0`$. With $`a=x`$ and $`a=y`$ this gives $`\nu(x)=\nu(y)=0`$. Take $`a=x`$, $`b=y`$, $`c=1`$: then $`\nu([x,y])=\nu(x[y,1])=\nu(xy)`$, and $`[x,y]=-2xy`$, so $`-2\nu(xy)=\nu(xy)`$, that is $`3\nu(xy)=0`$. Since $`\operatorname{char}k\ne3`$, $`\nu(xy)=0`$. Hence $`\nu`$ is a multiple of the coefficient of $`1`$, and $`\nu(xy\cdot f)=0`$ for all $`f`$. So $`\nu`$ is degenerate. By \[1, Theorem 2.16\], $`A`$ is not Frobenius as a Jacobi algebra. ◻

</div>

<div class="remark">

*Remark 3*. The example was found by a random search over brackets $`[f,g]=P(f_xg_y-f_yg_x)+fE(g)-gE(f)`$ on $`k[x,y]/(x^a,y^b)`$, with linear algebra over $`\mathbb F_{1000003}`$ (`code/jac.py`). No example occurs on $`k[x]/(x^n)`$ for $`n\le4`$ in that search. The script `code/verify.py` checks the theorem over $`\mathbb Q`$ with exact integer and rational arithmetic.

</div>

## Replay

    python3 -I code/verify.py   # prints ALL CHECKS PASSED
    python3 -I code/jac.py 2 2 3000 1

## References

\[1\]  
A. L. Agore and G. Militaru, Jacobi and Poisson algebras, J. Noncommut. Geom. 9 (2015), arXiv:1406.3529.
