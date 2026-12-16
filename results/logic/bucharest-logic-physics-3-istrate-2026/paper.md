# Reachability for the annihilating random walk: the graph case is decidable in linear time, and a duality for hypergraphs

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Istrate, Bonchiş and Marin ask for the complexity of deciding whether a configuration $`w_2`$ of the annihilating random walk on a connected hypergraph is reachable from $`w_1`$ (Open problem 1 of \[1\]). We settle the graph case, the case in which every hyperedge has size two: $`w_2`$ is reachable from $`w_1`$ iff $`w_2=w_1`$, or $`w_1\ne0`$, $`|w_2|\le|w_1|`$ and $`|w_2|\equiv|w_1|\pmod2`$. So graph reachability is decidable in linear time. For general hypergraphs we prove a complement duality and record what fails. The complexity for general hypergraphs remains open.

## The model

Let $`H=(V,E)`$ be a connected hypergraph. A configuration is $`w\in\mathbb F_2^V`$; we write $`|w|`$ for its number of ones and $`\mathbf 1_e`$ for the indicator of $`e\in E`$. A move (Definition 18 of \[1\]) chooses a live vertex $`i`$ ($`w_i=1`$) and a hyperedge $`e\ni i`$ and replaces $`w`$ by $`w+\mathbf 1_e`$. So $`w\to w+\mathbf 1_e`$ is allowed iff $`w|_e\ne0`$. Reachability $`w_1\Rightarrow w_2`$ is the reflexive–transitive closure. Lemma 6 of \[1\] gives the necessary condition $`w_1+w_2\in\operatorname{span}\{\mathbf 1_e\}`$, and Theorem 15 of \[1\] shows that it is not sufficient, even on graphs.

## Duality

<div class="lemma">

**Lemma 1**. *Let $`\bar w=w+\mathbf 1_V`$. Then $`w\to w'`$ is a move iff $`\bar w'\to\bar w`$ is a move. Hence $`w_1\Rightarrow w_2`$ iff $`\bar w_2\Rightarrow\bar w_1`$.*

</div>

<div class="proof">

*Proof.* Let $`w'=w+\mathbf 1_e`$. Then $`\bar w=\bar w'+\mathbf 1_e`$, and the move $`\bar w'\to\bar w`$ is allowed iff $`\bar w'|_e\ne0`$, i.e. iff $`w'|_e\ne\mathbf 1_e`$, i.e. iff $`w|_e\ne0`$. ◻

</div>

In particular $`0`$ is the only configuration with no move out, and $`\mathbf 1_V`$ is the only configuration with no move in.

## Graphs

<div id="graph" class="theorem">

**Theorem 2**. *Let $`G`$ be a connected graph with $`n\ge2`$ vertices. Then $`w_1\Rightarrow w_2`$ iff $`w_2=w_1`$, or $`w_1\ne0`$, $`|w_2|\le|w_1|`$ and $`|w_2|\equiv|w_1|\pmod 2`$.*

</div>

<div class="proof">

*Proof.* A move along $`e=\{u,v\}`$ with $`w_u=1`$ either slides the particle from $`u`$ to $`v`$ (if $`w_v=0`$) or annihilates both particles (if $`w_v=1`$). So $`|w|`$ never increases and its parity is invariant, and $`0`$ has no moves. This proves necessity.

Sliding. For $`1\le k\le n`$ and $`k`$-sets $`A,B\subseteq V`$, $`B`$ is reachable from $`A`$ by slides only. Slides are reversible: a slide $`u\to v`$ is undone by the slide $`v\to u`$. It suffices to work in a spanning tree $`T`$. We induct on $`n`$; the case $`k=n`$ is trivial. Let $`\ell`$ be a leaf of $`T`$ with neighbour $`p`$, and $`T'=T-\ell`$. If $`\ell\notin A\cup B`$, or $`\ell\in A\cap B`$, apply induction in $`T'`$ to $`A\setminus\{\ell\}`$ and $`B\setminus\{\ell\}`$. If $`\ell\in A\setminus B`$, then $`k\le n-1`$; by induction in $`T'`$, move the $`k-1`$ particles of $`A\setminus\{\ell\}`$ onto a $`(k-1)`$-subset of $`V(T')\setminus\{p\}`$, slide $`\ell\to p`$, and finish in $`T'`$, which contains $`B`$. The case $`\ell\in B\setminus A`$ follows by reversibility.

Annihilation. If $`2\le|w|\le n-1`$, slide the particles onto a connected set of vertices, which contains an edge, and annihilate two adjacent particles. If $`|w|=n`$, every move annihilates two particles. Hence from $`w_1\ne0`$ every count $`|w_1|-2j\ge0`$ is reached, and by sliding every configuration of that count is reached. ◻

</div>

So on graphs reachability is decided by comparing two counts. `code/graph_check.py` verifies Theorem <a href="#graph" data-reference-type="ref" data-reference="graph">2</a> exhaustively on all $`27475`$ connected labelled graphs with $`n\le6`$ ($`1.1\times10^8`$ pairs), and the duality on $`241`$ random connected hypergraphs with $`n\le7`$.

## Hypergraphs: what changes

With hyperedges of size $`\ge3`$ the count can grow, and no monotone invariant like $`|w|`$ exists. In random connected hypergraphs with all hyperedges of size $`\ge3`$ and $`n\le8`$ (`code/hyp.py`, 335 hypergraphs), the following held in every case: $`w_1\Rightarrow w_2`$ iff $`w_2=w_1`$, or $`w_1+w_2\in\operatorname{span}\{\mathbf 1_e\}`$, $`w_1\ne0`$ and $`w_2\ne\mathbf 1_V`$. Here the excluded configurations $`0`$ and $`\mathbf 1_V`$ are the sink and the source of the duality above. This rule is false in general. In Theorem 15(a) of \[1\] (three triples sharing one vertex $`c`$), $`\bar w_2=\mathbf 1_{\{c\}}`$ can reach only the four configurations $`\mathbf 1_{\{c\}}`$ and $`\mathbf 1_{e\setminus\{c\}}`$, because private vertices lie in a single hyperedge. Hence, by duality, $`w_2`$ has only three proper ancestors. Such small closed sets come from vertices of degree one. The complexity of reachability for general hypergraphs (polynomial, NP-hard, or PSPACE-hard) remains open.

## References

\[1\]  
G. Istrate, C. Bonchiş, M. Marin, Interactive particle systems on hypergraphs, drift analysis and the WalkSAT algorithm, arXiv:1909.12353 (v2, 2026).
