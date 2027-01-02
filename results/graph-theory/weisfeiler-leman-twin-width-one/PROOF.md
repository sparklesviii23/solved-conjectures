# A proposed proof that colored graphs of twin-width at most one have WL dimension two

**Status.** Research argument for independent review. This is a mathematical proof draft, without a proof-assistant verification or claim of priority.

**Claim.** Ordinary two-dimensional Weisfeiler–Leman refinement identifies every finite simple vertex-colored graph whose underlying graph has twin-width at most one, even against unrestricted finite simple vertex-colored graphs. The dimension bound is tight.

A permutation graph has two linear orders of its vertices such that two vertices are adjacent exactly when their relative orders disagree. In what follows 2-WL uses the joint multiset of pairs of colors over each intermediate vertex. This is the convention corresponding to three-variable counting logic.

## 1. Stable colors

Write $c(x,y)$ for the stable 2-WL color. Compare graphs by using a shared dictionary for initial atomic types and then for refinements, always ranging over intermediate vertices within the graph in question. Stop when the partition of the pooled ordered pairs no longer splits. If 2-WL does not distinguish the two graphs, pair-color multiplicities agree. Equal pair colors determine equal atomic types, reverse colors, endpoint diagonal colors, and multisets

$$
\{\!\{ (c(x,z),c(z,y)) : z\in V \}\!\}.
$$

Indeed reversal follows by induction from the update rule. Diagonal types isolate $z=x$ and $z=y$. In particular diagonal colors determine degrees and counts of neighbors in each diagonal color. A fixed pair color defines a biregular relation between its two endpoint diagonal classes, since the outgoing and incoming counts are read at the corresponding diagonal pairs.

For any root $r$, the partition into cells of constant $c(r,x)$ is equitable. For each cell it gives the number of neighbors of a member in each other cell and in its own cell, by the displayed multiset at $(r,x)$. The rooted cell sizes are determined at $(r,r)$. Thus if one such rooted partition is discrete, the whole graph is identified. Pick a root of matching diagonal color in the other graph and match vertices by the unique equal rooted colors. The cell counts and atomic types make this a color-preserving isomorphism.

## 2. A directed near-twin color has valency one in some direction

**Lemma.** Let $G$ be a permutation graph without twins, meaning that no two vertices have the same neighbors outside the pair. Suppose $a,b$ differ on exactly one vertex outside the pair. Then either $b$ is alone in its rooted cell at $a$, or $a$ is alone in its rooted cell at $b$.

**Proof.** Complement the graph if necessary so that $a,b$ are nonadjacent. Complementation preserves the 2-WL partition up to relabeling, and reversing one of the two orders in a permutation representation gives a representation of the complement. Swap the names if necessary to have $N(a)\subsetneq N(b)$ with sizes $d,d+1$.

Let $R$ be all ordered pairs of color $c(a,b)$. Its left and right diagonal classes $L,H$ are disjoint by degree. Every $(l,h)\in R$ is a nonedge with

$$
N(h)=N(l)\cup\{w(l,h)\},\qquad w(l,h)\notin N(l).
$$

All these exceptional vertices belong to one diagonal class $W$, since the multiset at $(l,h)$ singles out the unique vertex adjacent to $h$ but not to $l$ and gives its diagonal color.

Suppose that both valencies are at least two. Consider a connected component $C$ of the undirected bipartite graph of $R$ with an edge. Along every edge, the neighborhoods outside $W$ agree. Hence all vertices in $C$ have identical neighborhoods outside $W$. Every vertex of $C\setminus W$ consequently has no neighbors in $C$, by absence of loops.

In fact $C$ is independent in $G$. If $W=L$, each low vertex in $C$ has its neighborhood contained in that of an incident high vertex, which has no neighbors in $C$. If $W=H$, an edge in $G[C]$ would join two high vertices $h,h'$. For every low vertex $l$ incident to $h$ in $R$, we would then have $N(l)=N(h)\setminus\{h'\}$ since $l$ has no neighbors in $C$. At least two such low vertices exist, contradicting absence of twins. For any other $W$ the assertion already follows from $C\cap W=\varnothing$.

Order $C$ by either of the two permutation orders. They agree on $C$, and each vertex of $G$ sees an interval in $C$ since its neighbors there are the elements lying before it in exactly one order. In particular for $p<q<s$ in $C$,

$$
N(p)\cap N(s)\subseteq N(q).
$$

Each high vertex $h$ with two distinct incident low vertices $p,s$ satisfies $N(p)\cup N(s)=N(h)$, since the two $d$-sets are distinct subsets of the same $(d+1)$-set. Moreover $h$ must lie strictly between $p,s$. For example, $p<s<h$ would give $N(p)\subseteq N(s)$, impossible by equal sizes and absence of twins. The reversed case is identical.

Thus the leftmost vertex of $C$ is low, say $l$. Choose two incident high vertices $h_1<h_2$. Choose a second low vertex $l'$ incident to $h_1$. We have $l<h_1<l'$. If $l'<h_2$ then $N(l)\subseteq N(l')$, impossible. If $h_2<l'$ then $h_1<h_2<l'$ implies $N(l')\subseteq N(h_2)$. Together with $N(l)\subseteq N(h_2)$ this gives $N(h_1)\subseteq N(h_2)$, again impossible. This proves the lemma by biregularity. $\square$

## 3. Propagation along a contraction sequence

A module is a nonempty vertex set seen uniformly by each vertex outside it. A graph is prime if its only modules are singletons and the full set. In a contraction sequence, the current vertices are parts of a partition of the original vertices. A red edge denotes a pair of parts between which the adjacency is mixed. A width-one sequence has red degree at most one everywhere.

Use two structural results from Ahn, Jacob, Köhler, Paul, Reinald and Wiederrecht, [*Twin-width One*, STACS 2025, Lemma 7 and Theorem 8](https://doi.org/10.4230/LIPIcs.STACS.2025.6). Graphs of twin-width at most one are permutation graphs. For a prime graph of twin-width one there is a contraction sequence with exactly one red edge at every stage having between two and $n-1$ parts.

Let $G$ be prime of order at least four and twin-width at most one. There are no twins, so its first contraction cannot be red-free. Take a sequence as above. The first contracted pair $a,b$ has exactly one distinguishing vertex $w$. By Section 2 we can root at one of $a,b$ so that both are singleton cells of the rooted partition. Then $w$ is a singleton too, by equitability.

At every intermediate stage, write $A,B$ for the ends of the sole red edge. All other parts are singletons, since any part not incident with red is a module. We prove that every element of $A\cup B$ is a singleton cell of the original rooted partition. The first stage was proved above.

* When $A$ merges with $B$, either this is the end or there is exactly one new vertex $w'$ outside their union that distinguishes $A$ from $B$. Every outside vertex sees each part uniformly. Equitability with respect to the singleton cells already obtained singles out $w'$.
* When an outside vertex $x$ is absorbed into $A$, the old mixed adjacency to $B$ persists. Thus $x$ agrees with $A$ on every vertex outside $A\cup B\cup\{x\}$. Let $D$ be its rooted cell. It misses $A\cup B$. Every vertex of $A\cup B$ sees $D$ uniformly by equitability. For each other cell $F$ outside $A\cup B$ with $F\ne D$, a fixed element of $A$ sees $F$ uniformly. Hence $x$ sees all or none of $F$. Equitability gives the same extreme count to every element of $D$. This makes $D$ a proper module, so $D=\{x\}$. Interchange $A,B$ for absorption into $B$.
* Two outside vertices cannot merge with each other. The old red edge would remain and the new pair would have to be a proper module.

At the two-part stage the rooted partition is therefore discrete. Section 1 proves identification against arbitrary opponents. Graphs on at most three vertices are handled directly, for instance the degree sequence fixes the graph and each degree class admits all permutations of its vertices as automorphisms, so vertex colors are handled by counting within degree classes.

## 4. Lifting to all graphs

The modular lifting needed here is also the subject of Section 4.2 of Heinrich, Lichter, Pakhomenko and Raßmann, [*Weisfeiler-Leman on graphs of small twin-width*](https://arxiv.org/abs/2601.05892). We give a separate argument to make the treatment of arbitrary opponents explicit.

### Detecting the blocks

Connectedness of a pair is determined by its stable color. Starting from equality and adjacency, the multiset in Section 1 permits successive doubling of the path length bound. The same works for the complement. Thus if $G$ or its complement is disconnected, both indistinguishable graphs have this property on the same side, and the respective component partition is recognizable on pairs.

Suppose now that both $G$ and its complement are connected and $|G|>1$. The maximal proper modules partition the vertices. Indeed, intersecting modules have a module as their union. If two distinct maximal ones intersect, their union must cover the graph. The three nonempty regions consisting of their intersection and their two differences have either all cross edges present or all absent by the module property, contradicting connectedness on both sides. Since a union of blocks forming a module in the quotient is itself a module, this partition has prime quotient.

Here is how to recover membership in the same maximal module from pair colors. Fix $r$ and form a digraph on $V\setminus\{r\}$ with an arc $y\to z$ for distinct $y,z$ exactly when $z$ distinguishes $r$ and $y$, that is, when $rz$ and $yz$ differ in adjacency. A set $U$ containing $r$ is a module precisely when $U\setminus\{r\}$ is closed under outgoing arcs. Indeed the smallest module containing $r,y$ consists of $r$ together with the vertices reached from $y$. Consequently $r,y$ lie in different maximal modules exactly when $y$ reaches the entire digraph, allowing paths of length zero.

This digraph has a unique source strongly connected component $S$. To see this, split the vertices into neighbors and nonneighbors of $r$. Between two vertices on opposite sides, exactly one directed arc is present. Every source component must meet both sides. A source component wholly on the neighbor side would have every possible edge in $G$ to the rest of $G$, since a missing edge into that component from a vertex other than $r$ gives an incoming arc. This contradicts connectedness of the complement. One wholly on the nonneighbor side similarly contradicts connectedness of $G$. Two source components are now impossible because of the arcs across sides. By the acyclic condensation into strongly connected components, $S$ consists precisely of the vertices reaching the whole digraph.

The cells of $c(r,\cdot)$ excluding $r$ are equitable for this digraph, both for incoming and outgoing arcs. Indeed each cell is on a single side, and arc counts follow from ordinary neighbor counts, cell sizes, and the exclusion of loops. Form the directed graph of cells by placing an arc whenever the corresponding arc count is positive. The cells meeting $S$ are strongly connected and reach all cells by projection. Hence they lie in the unique source component $T$ of the cell graph. For every cell arc $D\to F$, put $p_D=|S\cap D|/|D|$ and define $p_F$ similarly. Among all arcs from $D$ to $F$, a fraction $p_D$ start in $S$, and a fraction $p_F$ end in $S$, by the two equitability properties. No arc enters $S$ from outside, so $p_F\le p_D$. Along arcs inside $T$ equality holds by strong connectivity, whence no arc inside $T$ leaves $S$ either. From $S$ every vertex of every cell in $T$ is reachable, and such a path cannot leave $T$ and return. Therefore $S$ is exactly the union of the cells in $T$.

The cell graph is determined by the rooted color data of Section 1. This proves that a stable pair color decides whether the pair belongs to the same block, consistently between indistinguishable graphs.

### Passing to subgraphs and the quotient

Write $E$ for the equivalence relation of being in the same block in any of these cases. Blocks are modules. Their sizes can be read from any member's diagonal color, by counting the incident pair colors in $E$.

Let $G,H$ be indistinguishable by 2-WL and assume $G$ has twin-width at most one. Induct on $|G|$. Width at most one passes to induced subgraphs by intersecting the parts of a contraction sequence with the chosen vertices, deleting empty parts and repeated stages. A quotient by modules is an induced subgraph up to isomorphism by taking a representative in each block.

For a pair in $E$, its global color determines every round of 2-WL restricted to its block. In the update, keep exactly the intermediate vertices with the first pair in $E$, then apply induction on the round. Moreover the diagonal color of one member determines the whole histogram of global pair colors in its block. First count the diagonal types inside the block by the row at that member. Then sum the outgoing pair-color counts in $E$ for each diagonal type, weighted by its multiplicity in the block. Hence equal diagonal colors across the two graphs yield indistinguishable colored blocks. Induction on graph size identifies them up to isomorphism. The same conclusion holds for repeated diagonal colors within $H$ by comparison to an occurrence in $G$. Counting vertices by block type and dividing by the block size gives equal block multiplicities.

For component or complement-component partitions, arbitrary matching of isomorphic blocks gives the desired isomorphism. In the connected and coconnected case, color each quotient vertex by the colored isomorphism type of its block. For every round of 2-WL on the quotients, the color of a pair of blocks is determined by the global stable color of any representatives. Initially this follows by $E$, uniform cross adjacency, and the block types just recovered. For the update, use the global multiset at the representative pair. Replace its two colors by their corresponding quotient colors in the previous round and weight each entry by the reciprocal of the intermediate vertex's block size. This counts every intermediate block exactly once. Likewise the histogram on quotient pairs follows by weighting representative pairs inversely by the product of their two block sizes. The quotients are therefore 2-WL indistinguishable. Section 3 applies directly to the prime quotient of $G$ with these colors. Matching corresponding blocks by colored isomorphisms lifts the resulting quotient isomorphism to $G\cong H$.

## 5. Tightness

The equally colored graphs $2K_3$ and $C_6$ are indistinguishable by 1-WL, as both are 2-regular of order six. The former has twin-width zero and they are nonisomorphic. For a witness of twin-width exactly one on the side to be identified, add an isolated component $P_4$ to each graph. This preserves 1-WL equivalence. The path has no twins and admits a width-one sequence by successively contracting from one end. The first graph with the path added has twin-width one by contracting components independently. This gives the lower bound under the identification convention in the question. $\square$

## 6. Reproducible finite checks

From the directory containing this file, run

```sh
g++ -O3 -std=c++17 check.cpp -o /tmp/wl-check
/tmp/wl-check
```

The checker uses uncolored inputs and exact pair signatures. It enumerates all 33,856 labeled simple graphs on four to six vertices and all 46,224 permutation diagrams on four to eight vertices with the first order fixed. Distinct diagrams can describe isomorphic graphs, and the two input sets overlap.

For connected and coconnected inputs, it compares the module found using reachability on rooted cells to the union of proper modules containing the root, enumerated directly. It also checks for a discrete row on prime graphs that admit a width-one sequence, using exhaustive partition search with red degree at most one. For permutation inputs without twins, it additionally tests the near-twin lemma on every qualifying pair. All checks passed, including 25,496 such pairs. The counts in [results.txt](results.txt) concern the finite tests only. These computations serve as consistency checks and play no role in the general argument.
