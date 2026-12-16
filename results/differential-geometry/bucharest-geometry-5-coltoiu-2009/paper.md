# A negative answer to Colţoiu’s Question B for singular Stein spaces

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Colţoiu asked whether an open set on which a proper projection to a Stein space is a Stein morphism must be Stein. We note that the recent counterexample of Kusakabe and Ohsawa to the local Steinness problem gives a negative answer when the base is a singular Stein space of dimension $`4`$, for every projective manifold as fibre. The argument is a direct consequence of their theorem. The case emphasised in the question, a smooth base (in particular a smooth Stein curve), is not answered here.

## Question

<div class="conjecture">

**Conjecture 1** (\[1, Question B\]). Let $`Y`$ be a Stein space (even a smooth Stein curve) and $`M`$ a projective algebraic manifold. Consider the canonical projection $`\pi:M\times Y\to Y`$ and let $`W\subset M\times Y`$ be an open subset such that the restriction of $`\pi`$ to $`W`$ is a Stein morphism. Does it follow that $`W`$ is Stein?

</div>

A holomorphic map $`\pi|_W:W\to Y`$ is a *Stein morphism* if every $`y\in Y`$ has an open neighbourhood $`V`$ such that $`\pi^{-1}(V)\cap W`$ is Stein.

## Answer

<div id="thm:KO" class="theorem">

**Theorem 2** (Kusakabe–Ohsawa \[2, Theorem 1.7\]). *There exist a normal Stein threefold $`Z`$ with exactly one singular point and a connected, locally Stein open subset $`W_0\Subset\mathbb C^*\times Z`$ that is contained in $`(\mathbb C^*\times Z)_{\mathrm{reg}}`$ and is not Stein.*

</div>

Here $`W_0`$ locally Stein means that every point of $`Y=\mathbb C^*\times Z`$ has an open neighbourhood $`V`$ with $`V\cap W_0`$ Stein.

<div class="proposition">

**Proposition 3**. *Let $`Y=\mathbb C^*\times Z`$ and $`W_0`$ be as in Theorem <a href="#thm:KO" data-reference-type="ref" data-reference="thm:KO">2</a>, let $`M`$ be a projective manifold and $`U\subset M`$ a nonempty affine open subset (for example the complement of a hyperplane section). Let $`X=M\times Y`$, $`\pi`$ the projection to $`Y`$, and $`W=U\times W_0`$. Then $`\pi`$ is proper and relatively ample, $`\pi|_W`$ is a Stein morphism, and $`W`$ is not Stein.*

</div>

<div class="proof">

*Proof.* $`\pi`$ is proper because $`M`$ is compact, and the pullback of an ample line bundle on $`M`$ is ample on every fibre. For $`y\in Y`$ choose $`V`$ with $`V\cap W_0`$ Stein; then $`\pi^{-1}(V)\cap W=U\times(V\cap W_0)`$ is a product of Stein spaces, hence Stein. For $`u\in U`$, $`\{u\}\times W_0`$ is a closed analytic subspace of $`W`$ isomorphic to $`W_0`$. A closed subspace of a Stein space is Stein, and $`W_0`$ is not Stein, so $`W`$ is not Stein. ◻

</div>

The projection $`M\times Y\to Y`$ is of the form in both questions A and B of \[1\]. With $`M`$ a point, the proposition is the negative answer of \[2\] to the local Steinness problem. Taking products with polydisks gives counterexamples with $`\dim Y\ge4`$ arbitrary \[2\].

## What remains

The question asks the case of a smooth Stein base, “even a smooth Stein curve”. The base $`Y`$ above is singular. For $`\dim M=1`$ and $`Y`$ a Stein manifold the answer is affirmative by results quoted in \[1\]. For a smooth base and $`\dim M\ge2`$ the question stays open.

## References

\[1\]  
M. Colţoiu, *The Levi problem on Stein spaces with singularities. A survey*, arXiv:0905.2343.

\[2\]  
Y. Kusakabe and T. Ohsawa, *Holomorphic interpolation and the Levi problem*, arXiv:2611.10807.
