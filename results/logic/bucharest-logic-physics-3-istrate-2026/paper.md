# Reachability for the annihilating random walk: the graph case is decidable in linear time, and a duality for hypergraphs

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Istrate, Bonchiş and Marin ask for the complexity of deciding whether a configuration $`w_2`$ of the annihilating random walk on a connected hypergraph is reachable from $`w_1`$ (Open problem 1 of \[1\]). We settle the graph case, the case in which every hyperedge has size two: $`w_2`$ is reachable from $`w_1`$ iff $`w_2=w_1`$, or $`w_1\ne0`$, $`|w_2|\le|w_1|`$ and $`|w_2|\equiv|w_1|\pmod2`$. So graph reachability is decidable in linear time. For hypergraphs we show that the moves that can be undone generate a group of $`\mathbb F_2`$-transvections. We give a polynomial-time conjugation closure that computes the orbits as components of a guarded flip graph. We prove that reachability is decided by a linear-algebra criterion whenever this closure is full; this covers an explicit combinatorial class and, conjecturally, all twin-free hypergraphs with hyperedges of size $`\ge3`$ and minimum degree $`\ge2`$. The complexity for arbitrary hypergraphs remains open.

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

## Hypergraphs: a transvection group and a polynomial criterion

We regard a configuration $`x\in\mathbb F_2^V`$ as a $`2`$-colouring of $`V`$. A hyperedge is *bichromatic* if it contains both colours.

<div id="tv" class="lemma">

**Lemma 3** (transvections). *For $`i,j\in e`$ let $`\tau_{ij,e}(x)=x+(x_i+x_j)\mathbf 1_e`$. Then $`\tau_{ij,e}`$ is either the identity or a move, and it is an involutive transvection of $`\mathbb F_2^V`$, since $`(e_i+e_j)(\mathbf 1_e)=0`$. A move $`x\to x+\mathbf 1_e`$ is of the form $`\tau_{ij,e}(x)`$ unless $`x|_e=\mathbf 1_e`$ (a *deletion*). Hence the moves that can be undone are the applications of $`\Gamma=\langle\tau_{ij,e}\rangle`$: flip a bichromatic hyperedge. Reachability consists of $`\Gamma`$-orbits linked by one-way deletions.*

</div>

<div class="proof">

*Proof.* If $`x_i\ne x_j`$, then $`e`$ has a lit vertex, so $`x\to x+\mathbf 1_e`$ is a move. If $`x|_e\notin\{0,\mathbf 1_e\}`$, choose $`i\in e`$ lit and $`j\in e`$ unlit. A move from $`x`$ with $`x|_e=0`$ is impossible. ◻

</div>

For a functional $`\psi`$ with $`\psi(u)=0`$ write $`t_{\psi,u}(x)=x+\psi(x)u`$. For each hyperedge $`f`$ let $`\Phi_f=\{\psi:\ t_{\psi,\mathbf 1_f}\in\Gamma\}`$. This is a subspace, since $`t_{a,u}t_{a',u}=t_{a+a',u}`$. It contains the even functionals supported on $`f`$.

<div id="conj" class="lemma">

**Lemma 4** (conjugation rule). *If $`a\in\Phi_f`$, $`b\in\Phi_g`$, $`b(\mathbf 1_f)=0`$ and $`a(\mathbf 1_g)=1`$, then $`b\in\Phi_f`$.*

</div>

<div class="proof">

*Proof.* $`t_{b,\mathbf 1_g}\,t_{a,\mathbf 1_f}\,t_{b,\mathbf 1_g}=t_{a+b,\mathbf 1_f}`$, and $`t_{a,\mathbf 1_f}t_{a+b,\mathbf 1_f}=t_{b,\mathbf 1_f}`$. ◻

</div>

Starting from the even functionals on each $`f`$ and applying Lemma <a href="#conj" data-reference-type="ref" data-reference="conj">4</a> until nothing changes is a polynomial-time linear-algebra computation (`code/lclosure.py`). Write $`\Phi_f`$ for its result and $`K_f=\Phi_f^\perp`$. Since $`\Gamma`$ is generated by the $`t_{\psi,\mathbf 1_f}`$ with $`\psi\in\Phi_f`$, *the $`\Gamma`$-orbits are exactly the connected components of the graph with edges $`x-x+\mathbf 1_f`$ for $`x\notin K_f`$*. Always $`\Phi_f\subseteq\Psi_f:=\{\psi:\psi(\mathbf 1_f)=\psi(\mathbf 1_V)=0\}`$, because $`\Gamma`$ fixes $`\mathbf 1_V`$. We call the closure *full* if $`\Phi_f=\Psi_f`$ for every $`f`$.

<div id="full" class="theorem">

**Theorem 5**. *Let $`H`$ be connected with full closure. Then $`w_2`$ is reachable from $`w_1`$ iff $`w_2=w_1`$, or $`w_1+w_2\in\operatorname{span}\{\mathbf 1_e\}`$, $`w_1\ne0`$ and $`w_2\ne\mathbf 1_V`$. In particular, reachability is decidable in polynomial time for every such $`H`$, and fullness itself is checkable in polynomial time.*

</div>

<div class="proof">

*Proof sketch.* Necessity: $`0`$ has no move out, $`\mathbf 1_V`$ has no move in, and every move stays in the coset. For sufficiency, if $`x\notin K_f=\langle\mathbf 1_f,\mathbf 1_V\rangle`$, some $`\psi\in\Psi_f`$ has $`\psi(x)=1`$, so $`x+\mathbf 1_f\in\Gamma x`$. Thus inside a coset, every non-constant $`x`$ reaches $`x+\mathbf 1_f`$ whenever that is non-constant. The Cayley graph of the coset with these steps stays connected after deleting the two constant vectors: a path through $`0`$ or $`\mathbf 1_V`$ is rerouted around it through a third hyperedge. The case $`w_1=\mathbf 1_V`$ is handled by a first deletion, and the case $`w_2=0`$ by a last deletion from some $`\mathbf 1_f`$. `code/thm_check.py` compares the criterion with exhaustive search on $`1000`$ connected hypergraphs with full closure ($`n\le7`$, all hyperedge sizes), with no mismatch. ◻

</div>

<div class="proposition">

**Proposition 6** (an explicit sufficient condition). *Suppose that for every hyperedge $`f\ne V`$ the pieces $`g\setminus f`$ of the hyperedges $`g`$ that split $`f`$ ($`g\cap f\ne\emptyset\ne f\setminus g`$) cover $`V\setminus f`$ and form a connected hypergraph. Then the closure is full, so Theorem <a href="#full" data-reference-type="ref" data-reference="full">5</a> applies.*

</div>

<div class="proof">

*Proof.* If $`g`$ splits $`f`$, some even functional on $`f`$ is odd on $`g`$, so by Lemma <a href="#conj" data-reference-type="ref" data-reference="conj">4</a> every pair inside $`g\setminus f`$ lies in $`\Phi_f`$. The pairs inside $`f`$ and inside these connected pieces span $`\Psi_f`$. ◻

</div>

<div id="prop" class="theorem">

**Theorem 7** (propagation along overlaps). *Let $`K_f=\Phi_f^\perp`$ and $`L_f=\{z\in K_f: z|_f=0\}`$. Call hyperedges $`f,g`$ *overlapping* if $`f\cap g\ne\emptyset`$, $`f\not\subseteq g`$ and $`g\not\subseteq f`$. For overlapping $`f,g`$ and $`v\in g\setminus f`$, the map $`z\mapsto z+z(v)(\mathbf 1_f+\mathbf 1_V)`$ is linear from $`L_f`$ to $`L_g`$ with kernel $`\langle\mathbf 1_{V\setminus f}\rangle`$. Hence $`d(f)=\dim L_f-1`$ is constant on the connected components of the overlap graph, and $`d(f)=0`$ iff $`\Phi_f=\Psi_f`$.*

</div>

<div class="proof">

*Proof.* For overlapping $`f,g`$ each splits the other, so $`K_f\subseteq K_g+\langle\mathbf 1_f\rangle`$ by Lemma <a href="#conj" data-reference-type="ref" data-reference="conj">4</a>. For $`z\in L_f`$, either $`z`$ or $`z+\mathbf 1_f`$ lies in $`K_g`$, and so is constant on $`g`$. Since $`z=0`$ on $`g\cap f\neq\emptyset`$, $`z`$ is constant on $`g\setminus f`$ with value $`z(v)`$. So $`z+z(v)\mathbf 1_f\in K_g`$ has constant value $`z(v)`$ on $`g`$, and adding $`z(v)\mathbf 1_V`$ gives an element of $`L_g`$. If the image is $`0`$, then $`z\in\langle\mathbf 1_f+\mathbf 1_V\rangle`$. ◻

</div>

<div class="lemma">

**Lemma 8** (witnesses). *Let $`f=e_0,e_1,\dots,e_k=h`$ be a path in the overlap graph, and let $`g`$ overlap $`h`$ with $`u,v\in g\setminus h`$, where $`u`$ and $`v`$ lie in the same edges among $`e_1,\dots,e_k`$. Then $`z(u)=z(v)`$ for every $`z\in L_f`$.*

</div>

<div class="proof">

*Proof.* Transporting $`z`$ along the path adds multiples of $`\mathbf 1_{e_i}`$ and of $`\mathbf 1_V`$, which do not change $`z(u)+z(v)`$. At $`h`$ the transported vector is constant on $`g\setminus h`$. ◻

</div>

<div class="corollary">

**Corollary 9**. *If each component of the overlap graph contains a hyperedge $`f_0`$ for which the witness equalities connect $`V\setminus f_0`$, then the closure is full and Theorem <a href="#full" data-reference-type="ref" data-reference="full">5</a> applies. This holds in particular when the overlap pieces $`g\setminus f_0`$ themselves cover and connect $`V\setminus f_0`$, which is the case $`k=0`$.*

</div>

`code/witness2.py` checks this criterion on random core-class hypergraphs ($`n\le12`$, mostly hyperedges of size $`3`$). It holds in $`6226`$ of $`6227`$ cases, and every time it holds the closure is full. The exception needs witness relations of the form $`z(u)=z(v)+z(w)`$, coming from paths that separate $`u`$ and $`v`$.

#### Core conjecture and evidence.

Let $`H`$ be connected and twin-free (no two vertices lie in the same hyperedges), with every hyperedge of size $`\ge3`$ and every vertex of degree $`\ge2`$. Then the closure is full. We checked this on $`2472`$ random such hypergraphs with $`n\le16`$ (`code/lclosure.py`, `code/lc_big.py`); the explicit condition above covers about $`80\%`$ of them. Each hypothesis is needed for the single-orbit property. Dropping twin-freeness, the degree condition, or the restriction to size $`\ge3`$ produces failures, including the sunflower of Theorem 15(a) of \[1\]. In every hypergraph tested ($`2245`$, all hyperedge sizes), the final $`\Phi_f`$ is spanned by the pairs it contains (`code/pairgen.py`). So $`K_f`$ consists of the colourings that are constant on the classes of a partition of $`V`$ that has $`f`$ as a class. A proof of this block structure, and a reachability algorithm for non-full closures (graph edges, twins, pendant vertices), would settle the open problem. It remains open.

## References

\[1\]  
G. Istrate, C. Bonchiş, M. Marin, Interactive particle systems on hypergraphs, drift analysis and the WalkSAT algorithm, arXiv:1909.12353 (v2, 2026).
