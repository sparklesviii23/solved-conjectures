# Erdős Problem #892 · Primitive sequences

Paul Erdős, András Sárközy and Endre Szemerédi ask for conditions under which an increasing sequence of integers can be replaced by a primitive sequence. A primitive set consists of positive integers, with no distinct members $a,b$ such that $a\mid b$.

The following questions use the positive-integer convention in [Thomas Bloom's statement of Problem #892](https://www.erdosproblems.com/892).

1. Given $1\le b_1<b_2<\cdots$, characterize the existence of an infinite primitive sequence $a_1<a_2<\cdots$ with $a_j\le C b_j$ for every $j$ and one finite constant $C$.
2. Is the absence of a relation $\gcd(b_i,b_j)=b_k$ with $i,j,k$ pairwise distinct sufficient?
3. Given positive integers $n_1<n_2<\cdots$, characterize the existence of a primitive set $A$ and one $\delta>0$ with $|A\cap[1,2^{n_i}]|\ge\delta 2^{n_i}$ for all $i$.

[Theorem 1 and Theorem 2](PROOF.md) give the two characterizations. The second question has a prior affirmative answer. [Erdős Ledger](https://erdosledger.com/) records the [proof by Shubham Phal with Gemini](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/erdos-892.lean), with the constant $16384$. Neither characterization uses this result.

The source list for #892 includes P. Erdős, A. Sárközy and E. Szemerédi, *On the solvability of certain equations in sequences of positive upper logarithmic density*, Journal of the London Mathematical Society (1968), 71–78, and P. Erdős, *A survey of problems in combinatorial number theory* (1980).
