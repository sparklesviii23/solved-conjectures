# Erdős Problem #691 · When do the multiples have density one?

Given $A\subseteq\{1,2,\ldots\}$, let $M_A$ be the set of positive integers divisible by at least one element of $A$. Find a necessary and sufficient condition on $A$ for

$$
 \lim_{x\to\infty}\frac{|M_A\cap[1,x]|}{x}=1.
$$

The question is recorded in [Thomas Bloom's catalogue, Problem #691](https://www.erdosproblems.com/691) and [Erdős Ledger](https://erdosledger.com/). The catalogue cites Paul Erdős, *Some unconventional problems in number theory*, Astérisque **61** (1979), 73–82, p. 77.

The [proof](PROOF.md) treats arbitrary sets. It gives a positive-term test using a quotient of two finite harmonic sums, with zero terms allowed. Theorem 2 concerns the cutoff in this particular series.

The classical theorem of Davenport and Erdős already characterizes density one by finite union densities. Here the calculation at step $j$ only needs divisibility tests through a fixed positive power of $j$ after the pairwise quotients have been formed. The problem also has a literature on intervals with specified growth. No assumption on intervals or on the gaps in $A$ is used here.
