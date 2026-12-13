# Proof notes

## 1. Encode the tree

For a tree of order one, assign the label zero. Otherwise choose a longest path among the paths at distance at most two from every vertex. Its ends are leaves: an edge to a vertex outside the path would extend it without losing the distance property. Use one end as a cap. Each internal path vertex has at most two neighbors outside the path. Call these neighbors heads. Each head has at most three children, and each child is a leaf.

The letters `0,1,2,3,4,5,6,7,8,9` encode head-size pairs `00,01,02,03,11,12,13,22,23,33`, respectively. Letters `a,b,c,d` encode one head of size `1,2,3,0`, respectively. Letter `e` encodes no head. A head size is the number of its children. The word starts after the cap. The endpoint marked for induction is the last spine vertex. An additional bare endpoint can be encoded by a final `e`.

## 2. Certificate rows and block joins

A block with $m$ vertices has ranks $0$ to $h-1$ on a color class of size $h$, used once each. Its $m-1$ edge rank sums are $0$ through $m-2$ exactly once. The input is the first spine rank. The output is the maximum rank in the last spine vertex's class, minus the rank at that vertex.

A block key is one input digit, the word, and one output digit. A tree key is one final-label digit followed by the word. A colon separates the key from the label data. Each label is one character from `0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+`, with indices starting at zero. Emit each spine vertex, then its first head and its children, then its second head and its children, when present. A tree row emits the left cap first. A block row has no cap. White space separates rows.

Reversing the spine order and complementing ranks within both classes interchanges the input and output. The edge sums are complemented in $0$ through $m-2$, so the reversed block is also valid.

For a bridge join, let a graceful prefix of order $I$ end at its label $p$. The first class of the new block contains its first spine vertex, whose rank is $p$. Write $d$ for the size of the other class. Add $d$ to each old label. On the first class use $d+I+$ rank, and on the other class use $d-1-$ rank. The old differences are $1$ through $I-1$. The bridge difference is $I$. Each new internal difference is $I+1+$ the rank sum. The three label intervals are disjoint and fill $0$ through $I+m-1$. If the last vertex is in the first class, complement all labels in this interval. In either case the last label is the output. For a block with no prefix use $I=0$ and omit the bridge and its input condition.

For a shared-vertex join, a prefix with end label zero can share this vertex with a block whose input is zero. Complement the old labels in $0$ through $I-1$, then add $d$. Use $d+I-1+$ rank on the first new class and $d-1-$ rank on the other. The shared label is $d+I-1$ and is the only overlap. The new differences are $I+$ the edge rank sums. Apply the same final complement rule in the interval $0$ through $I+m-2$. In particular, a two-head site can be split: retain one head at the end of the prefix and include the other at the start of the block. The prefix is smaller even if no new spine vertex is added.

## 3. Bare runs and the induction invariant

For every port $p$, the empty run preserves $p$. A path of $m$ bare vertices has a block from $p$ to $p$ when $m$ is at least $2p+1$, except possibly $m=4p+1$ for positive $p$. These are sufficient conditions, not necessary conditions for this proof.

For $p=0$, use increasing ranks along each color class. For positive $p$ and $2p+1\le m\le4p$, set $r=\lfloor (m-1)/2\rfloor-p$. Then $0\le r<p$ and $m>4r+1$. The result for $r$ and the complement of both rank classes give the result for $p$. In a path, the first and last classes are either the same class or have equal size, so the two complemented ports agree. For $m\ge4p+2$, write $m$ as a sum of lengths between $2p+1$ and $4p$. The intervals of sums with at least two summands overlap or are adjacent. Join their blocks.

Write $D=\{eb,0b,da,dc\}$. Induct on the total number of vertices to obtain the following labels for a capped word $W$:

- An endpoint label of zero if $W$ is not of the form $\delta e^h$ with $\delta\in D$.
- Each of the endpoint labels $1,2,3,4$ in separate labelings if $W=\delta e^h$.

The cap alone gives the base case. With an end label zero, add a bare vertex with the next largest label, then complement all labels to restore end label zero. In the exceptional cases, the checker verifies the explicit rows for $0\le h\le2p$ at each positive port $p$. Write a larger $h$ as one of these base lengths plus a multiple of $2p+1$. Append the corresponding number of preserving blocks. These observations also allow trailing bare vertices to be removed during the main check.

## 4. Why the finite check suffices

Let $F$ be the set in `data/frontier.txt`. After removing the trailing bare run, a non-path input is $e^m T$ with $m\ge1$ including the cap, where $T$ starts and ends with an ornament.

**If $T\in F$.** The checker finds right blocks $e^jT$ from port $p$ to zero with $0\le j\le13$ and $1\le p\le4$. Use one after a preserving path of length $m-j$, when possible, or directly if $m=j$. For all $m\ge j+4p+2$ the preserving path is available. The checker verifies all smaller $m$ with either a compatible right block or an explicit tree row. It omits a zero check only when the word is one of the exceptions in $D$. Longer exceptional tails were covered in Section 3.

**If $T\notin F$.** Take the shortest suffix $u$ that starts with an ornament and is not in $F$. It is a single letter $x$, or $x e^k t$ with $t\in F$. The prefix before $u$ includes the cap. Write its word after the cap as $V$. Two options for a left block are to take the whole first site $x$ or, for a two-head site, to retain one head in the prefix and share the site with the block. The available options depend on the prefix:

1. Ordinary: the whole site can use port zero; a split can use port zero when its retained prefix is nonexceptional.
2. Exceptional prefix $V=\delta e^h$: the whole site can use any positive port. A split can use zero, since adding a retained head gives a word of length at least three ending with an ornament.
3. Exceptional retention: $V$ itself is nonexceptional but some retained prefix would be exceptional. Then $V$ is one of the single letters $d,e,0$. Allow only the nonexceptional splits. In this context an explicit tree row may replace the whole segment through $x e^i$ and provide the positive port for a later join.

For an extension $x e^k t$, the checker searches for a left block through $x e^i$, a right block on $e^j t$, and a preserving path of length $k-i-j$ at their common positive port $p$. The allowed left choices include $i\le12$ for block rows and $i\le9$ for the explicit replacement tree rows in the third context. Every $k\ge i+j+4p+2$ is covered by the same selected pair of blocks. The verifier checks this threshold and every smaller $k$. If a join is unavailable, it checks a direct compatible block, or the exceptions below. It checks the single-letter case directly.

In the second context a block on $e^s u$ can look back into the trailing bare run of the exceptional prefix. If $h\ge s$, the shorter exceptional prefix supplies the required positive port. If $h<s$, the checker requires a direct zero-label tree row for each of the four possible $\delta$ and each $h<s$. The checker uses $0\le s\le7$. In the third context a direct zero-label tree row can cover the entire input $e V u$. Each use of induction has fewer vertices, including a split that leaves one head in the prefix and puts the other in the block.

All ranks, sums, labels, differences, ports, finite contexts and threshold checks are exact. The checker searches only the supplied certificate rows. It does not assume that a search found every possible row. The three cases above and the sufficient path condition exhaust the induction for arbitrary word lengths. The induction, together with the verified certificate, proves the degree-four result.
