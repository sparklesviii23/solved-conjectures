# Every finite-dimensional Jacobi–Jordan algebra is supersolvable: an answer to a question of Agore and Militaru

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore and Militaru asked whether every finite-dimensional solvable Jacobi–Jordan (JJ) algebra over an algebraically closed field of characteristic zero is supersolvable. We note that the answer is yes, in a stronger form: over any field of characteristic different from $`2`$ and $`3`$, every finite-dimensional JJ algebra is supersolvable. The argument is short: JJ algebras are nilpotent (Burde and Fialowski, via Albert’s theorem on Jordan nil algebras), and a nilpotent algebra has a chain of ideals with one-dimensional steps. With the results of the source, every such algebra is an iterated one-dimensional crossed product.

## Question

A JJ algebra is a vector space $`A`$ with a commutative bilinear product $`xy`$ that satisfies the Jacobi identity $`(xy)z+(yz)x+(zx)y=0`$ \[1\]. An $`n`$-dimensional algebra $`A`$ is *supersolvable* if there is a chain of ideals $`0=I_0\subset I_1\subset\dots\subset I_n=A`$ with $`\dim I_{j+1}/I_j=1`$ \[1, Definition 3.6\].

<div class="conjecture">

**Conjecture 1** (\[1, Remark 3.10\]). Let $`k`$ be an algebraically closed field of characteristic zero and $`A`$ a finite-dimensional solvable JJ algebra. Is $`A`$ supersolvable?

</div>

## Answer

<div id="lem:nil" class="lemma">

**Lemma 2**. *Let $`\operatorname{char}k\ne2,3`$. A JJ algebra is a Jordan algebra with $`x^3=0`$ for all $`x`$.*

</div>

<div class="proof">

*Proof.* With $`x=y=z`$ the Jacobi identity gives $`3x(xx)=0`$, so $`x^3=0`$. With $`y=x`$ it gives $`x^2z=-2(xz)x`$ for all $`x,z`$. Applying this with $`z`$ and with $`zx`$: $`(x^2z)x=-2((xz)x)x`$ and $`x^2(zx)=-2(x(zx))x=-2((xz)x)x`$. So $`(zx^2)x=(zx)x^2`$, which is the Jordan identity. ◻

</div>

<div id="thm:BF" class="theorem">

**Theorem 3** (Burde–Fialowski \[2, Lemma 2.5\]). *Over a field of characteristic different from $`2,3`$, a finite-dimensional JJ algebra is nilpotent.*

</div>

This follows from Lemma <a href="#lem:nil" data-reference-type="ref" data-reference="lem:nil">2</a> and Albert’s theorem that a finite-dimensional Jordan nil algebra over a field of characteristic not $`2`$ is nilpotent.

<div class="theorem">

**Theorem 4**. *Let $`\operatorname{char}k\ne2,3`$. Every finite-dimensional JJ algebra $`A`$ over $`k`$ is supersolvable. In particular the answer to the question is yes.*

</div>

<div class="proof">

*Proof.* Let $`A^1=A`$ and $`A^m=\sum_{i+j=m,\ i,j\ge1}A^iA^j`$. Each $`A^m`$ is an ideal, since $`A\cdot A^m\subseteq A^{m+1}`$ and the product is commutative. By induction, $`A^{m+1}\subseteq A^m`$: for $`i+j=m+1`$ one of $`i,j`$, say $`i`$, is at least $`2`$, and $`A^iA^j\subseteq A^{i-1}A^j\subseteq A^m`$. By Theorem <a href="#thm:BF" data-reference-type="ref" data-reference="thm:BF">3</a>, $`A^N=0`$ for some $`N`$. If $`A^{t+1}\subseteq V\subseteq A^t`$ is any subspace, then $`AV\subseteq A^{t+1}\subseteq V`$, so $`V`$ is an ideal. Refine each step $`A^{t+1}\subseteq A^t`$ by a complete flag of subspaces. The result is a chain of ideals with one-dimensional steps. ◻

</div>

<div class="remark">

*Remark 5*. The source notes that a positive answer, together with its Corollary 3.9, reduces the classification of finite-dimensional JJ algebras to iterated one-dimensional crossed products \[1, Remark 3.10\]. The proof above uses no algebraic closure and no solvability hypothesis. The answer is a direct consequence of known results and is probably known to experts.

</div>

## References

\[1\]  
A. L. Agore and G. Militaru, *Algebraic constructions for Jacobi–Jordan algebras*, arXiv:2105.14722.

\[2\]  
D. Burde and A. Fialowski, *Jacobi–Jordan algebras*, Linear Algebra Appl. 459 (2014), 586–594; arXiv:1404.5435.
