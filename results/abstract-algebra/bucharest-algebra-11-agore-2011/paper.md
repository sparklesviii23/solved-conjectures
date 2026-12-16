# Not every idempotent-cube solution of the quantum Yang–Baxter equation comes from a Sweedler comodule: an answer to Problem 4.5 of Agore, Caenepeel and Militaru

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Agore, Caenepeel and Militaru showed that a right comodule over the Sweedler coring $`A\otimes A`$ gives a solution $`\Omega`$ of the quantum Yang–Baxter equation (QYBE) with $`\Omega^3=\Omega`$, and asked whether every such solution arises in this way. We show that the answer is no. Every solution that arises from a comodule fixes a nonzero vector of the form $`n\otimes n`$. So $`\Omega=0`$ and, in characteristic different from $`2`$, the invertible solution $`\Omega=-\tau`$ (minus the flip) do not arise. We also give a structure lemma that characterizes the solutions that arise, and a census over $`\mathbb F_2`$ in dimension $`2`$.

## Question

Let $`A`$ be a $`k`$-algebra. A right $`A\otimes A`$-comodule (comodule over the Sweedler coring) is a right $`A`$-module $`V`$ with a linear map $`\rho:V\to V\otimes A`$, $`\rho(v)=v_{[0]}\otimes v_{[1]}`$, such that (2) $`v_{[0]}v_{[1]}=v`$, (3) $`\rho(v_{[0]})\otimes v_{[1]}=v_{[0]}\otimes1\otimes v_{[1]}`$, and (4) $`\rho(va)=v_{[0]}\otimes v_{[1]}a`$ \[1\]. Then
``` math
\begin{equation}
\label{eq:17}\tag{17}
\Omega(v\otimes w)=w_{[0]}\otimes v_{[0]}w_{[1]}v_{[1]}
\end{equation}
```
is a solution of the QYBE $`\Omega^{12}\Omega^{13}\Omega^{23}=\Omega^{23}\Omega^{13}\Omega^{12}`$ with $`\Omega^3=\Omega`$ \[1, Theorem 4.1\].

<div class="conjecture">

**Conjecture 1** (\[1, Problem 4.5\]). Let $`V`$ be finite-dimensional and $`\Omega\in\operatorname{End}(V\otimes V)`$ a solution of the QYBE with $`\Omega^3=\Omega`$. Does there exist an algebra $`A`$ and a right $`A\otimes A`$-coaction on $`V`$ such that $`\Omega`$ is given by <a href="#eq:17" data-reference-type="eqref" data-reference="eq:17">[eq:17]</a>?

</div>

## Structure of comodules

<div id="lem:str" class="lemma">

**Lemma 2**. *Let $`V`$ be a right $`A\otimes A`$-comodule and $`N=\{v\in V:\rho(v)=v\otimes1\}`$. Then $`\theta:N\otimes A\to V`$, $`n\otimes a\mapsto na`$, is a linear isomorphism, and $`\Omega(na\otimes mb)=m\otimes nba`$ for $`n,m\in N`$, $`a,b\in A`$.*

</div>

<div class="proof">

*Proof.* Surjectivity: write $`\rho(v)=\sum_ix_i\otimes a_i`$ with $`(a_i)`$ linearly independent. Condition (3) gives $`\sum_i\rho(x_i)\otimes a_i=\sum_ix_i\otimes1\otimes a_i`$, so $`x_i\in N`$, and $`v=\sum_ix_ia_i`$ by (2). Injectivity: by (4), $`\rho(na)=n\otimes a`$ for $`n\in N`$; so $`\sum_jn_ja_j=0`$ with $`(n_j)`$ independent in $`N`$ gives $`\sum_jn_j\otimes a_j=0`$ and all $`a_j=0`$. The formula follows from $`\rho(na)=n\otimes a`$ and <a href="#eq:17" data-reference-type="eqref" data-reference="eq:17">[eq:17]</a>. ◻

</div>

Conversely, for a vector space $`N`$ and an algebra $`A`$, $`V=N\otimes A`$ with $`(n\otimes a)c=n\otimes ac`$ and $`\rho(n\otimes a)=n\otimes1\otimes a`$ is such a comodule. So $`\Omega`$ arises from a comodule if and only if there are $`N`$, $`A`$ and a linear isomorphism $`\theta:N\otimes A\to V`$ with $`\Omega(\theta(n\otimes a)\otimes\theta(m\otimes b))=\theta(m\otimes1)\otimes\theta(n\otimes ba)`$.

<div id="cor:fix" class="corollary">

**Corollary 3**. *If $`V\ne0`$ and $`\Omega`$ arises from a comodule, then $`\Omega(n\otimes n)=n\otimes n`$ for every $`n\in N`$, and $`N\ne0`$. Moreover $`\operatorname{rank}\Omega=\dim N\cdot\dim V\ge\dim V`$.*

</div>

<div class="proof">

*Proof.* Take $`a=b=1`$ in the lemma. $`N\ne0`$ because $`V\cong N\otimes A`$. The image of $`\Omega`$ is $`\theta(N\otimes1)\otimes V`$. ◻

</div>

## Answer

<div class="theorem">

**Theorem 4**. *The answer to Problem 4.5 is no. For every $`V\ne0`$:*

1.  *$`\Omega=0`$ solves the QYBE, satisfies $`\Omega^3=\Omega`$, and does not arise from a comodule;*

2.  *if $`\operatorname{char}k\ne2`$, the invertible map $`\Omega=-\tau`$, $`\tau(v\otimes w)=w\otimes v`$, solves the QYBE, satisfies $`\Omega^3=\Omega`$, and does not arise from a comodule.*

*Also every solution with $`0<\operatorname{rank}\Omega<\dim V`$ does not arise.*

</div>

<div class="proof">

*Proof.* (a) is clear from Corollary <a href="#cor:fix" data-reference-type="ref" data-reference="cor:fix">3</a>. (b) The flip satisfies the QYBE: both sides permute the three tensor factors by the transposition of the first and third factor. The QYBE is homogeneous of degree $`3`$, so $`-\tau`$ satisfies it too, and $`(-\tau)^3=-\tau`$. If $`-\tau`$ arose from a comodule, Corollary <a href="#cor:fix" data-reference-type="ref" data-reference="cor:fix">3</a> would give $`-n\otimes n=n\otimes n`$ for some $`n\ne0`$, which is impossible when $`\operatorname{char}k\ne2`$. The last claim is the rank bound. ◻

</div>

## Computation

The script `code/enum.py` enumerates all $`2^{16}`$ endomorphisms $`\Omega`$ of $`V\otimes V`$ for $`V=\mathbb F_2^2`$. It finds $`228`$ solutions of the QYBE with $`\Omega^3=\Omega`$; exactly $`13`$ of them arise from comodules (the flip and the transports of the unital $`2`$-dimensional algebras), and $`215`$ do not.

## References

\[1\]  
A. L. Agore, S. Caenepeel and G. Militaru, *The center of the category of bimodules and descent data for non-commutative rings*, arXiv:1108.3176.
