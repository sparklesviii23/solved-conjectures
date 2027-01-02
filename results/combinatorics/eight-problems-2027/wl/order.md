# A direct interval-order argument for the WL proof

The near-twin argument in Section 2 of the main proof uses just one consequence of a permutation representation. Here is a derivation directly from a contraction sequence, to remove the need for the external permutation-graph theorem. It suffices to do this in the prime case. Taking complements preserves width and primeness, so the argument applies also after the complementation in Section 2.

**Lemma.** In a prime graph of twin-width one on at least four vertices, any independent set $C$ admits a linear ordering in which the neighborhood of each vertex meets $C$ in an interval, possibly empty.

A part with no red incident edge is a module and therefore a singleton at any stage with at least two parts. Between the first contraction and the stage with two parts, the number of red edges cannot decrease. Merging endpoints of distinct red edges would give two red neighbors. A mixed pair remains mixed when just one end is enlarged by a singleton. On merging the two ends of a red edge, the new proper nonsingleton part must acquire a red neighbor. The first merge has one red edge by primeness and width, and the two-part stage has at most one. Hence there is exactly one throughout.

Write $A,B$ for the current red pair. Maintain lists of $C\cap A$ and $C\cap B$, with the first list followed by the second. Require

1. every vertex of $A\cup B$ sees an interval in the concatenation,
2. each vertex of $A$ sees a prefix in the second list, and each vertex of $B$ a suffix in the first.

Empty lists and empty prefixes or suffixes are allowed. Interchanging the parts and reversing the concatenation preserves the invariant. Initially $A$ is a merged pair and $B$ its unique distinguishing vertex. If both members of $A$ are in $C$, put the one adjacent to $B$ last. Then $B$ cannot belong to $C$. Otherwise each list has length at most one. The invariant follows.

**Absorption.** Suppose a singleton $x$ is merged into $A$. It sees each of $A,B$ uniformly. If $x\notin C$, no list changes, and its own neighbors consist of zero, one or both whole lists. Suppose $x\in C$.

* If $x$ misses $B$, put it at the far left of the first list. Vertices of $B$ still see suffixes of this list. If the first list was nonempty, independence forces $x$ to miss $A$ as well. If the first list was empty, the vertices of $A$ previously saw prefixes of the second, so adding a new neighbor at the far left preserves intervals.
* If $x$ sees $B$, the second list is empty by independence. Append $x$ to the first list. All vertices of $B$ extend their suffixes by one. Vertices of $A$ miss $x$ if the first list was nonempty, and otherwise only a single position is present.

In both cases $x$ itself sees no member of $C$. The other absorption direction follows by reversal.

**Merging the red pair.** Unless the sequence ends, the new red neighbor is a singleton $z$ that sees exactly one old part in full. By reversal let that part be $B$. Take the old concatenation as the first list for $A\cup B$, and the list for $z$ as the second. If $z\notin C$, it sees exactly the suffix contributed by $B$. If $z\in C$, the old $B$ list was empty, and each vertex in $B$ saw a suffix of the old $A$ list. These suffixes extend to $z$. Vertices in $A$ do not see $z$. This proves both requirements.

Two outside singletons cannot merge because the existing red edge would remain and the new proper part would have no red neighbor. This exhausts the transitions. At the two-part stage the lists cover $C$, which proves the lemma.

Consequently, in the main proof one may specialize Section 2 to prime width-one graphs, derive independence of the component of the near-twin relation as there, and order that component by this lemma. The remainder of the proof uses only the interval property.
