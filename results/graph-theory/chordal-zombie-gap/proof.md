# The chordal zombie damage conjecture, split into its two claims

Source: Randy Davila, [The Zombie Damage Number of a Graph](https://arxiv.org/abs/2607.16382),
Conjecture 21, version 1. The universal equality is true; the proposed
1/2 coefficient in front of connected domination is false. In fact the proposed bound
fails on a 12-vertex chordal graph. The correct sharp bound is
`dmg(G)=zdmg(G)<=gamma_c(G)-1`.

## Ordinary cop and zombie have the same damage on a chordal graph

Use the classical subtree representation of a chordal graph: each vertex x is assigned
a nonempty connected subtree T_x of a finite host tree T, and distinct graph vertices
are adjacent if and only if their subtrees intersect. One construction is to take the
clique tree of maximal cliques and let T_x be the set of maximal cliques containing x.
This is a standard characterization of chordal graphs (F. Gavril, 1974).

Run an optimal ordinary cop virtually against the same survivor as the real zombie.
Start the two pursuers at the same vertex. At the beginning of any nontrivial turn the
zombie z and survivor s are at distance at least two (otherwise capture is immediate).
Maintain the invariant that T_c, for virtual cop c, is outside the component R of
T minus T_z containing T_s.

Let P be the unique shortest host path from T_z to T_s, from a in T_z to b in T_s.
The first edge of P identifies R: it is the component of T minus a pointing toward b.
Let c' be the virtual cop's next position. Its subtree intersects T_c even when the
cop passes. If T_c' meets T_s, it must contain a because it meets both R and its
complement. Thus c' is a graph neighbor of z and of s. (It cannot equal s, since
T_s is disjoint from T_c.) Then the zombie may move to c', a legal geodesic move;
the two pursuers coincide, so the invariant holds whenever the next survivor position
is nonadjacent.

Otherwise T_c' is disjoint from T_s. Choose a graph neighbor z' of z whose subtree
extends furthest along P toward b, and let t be its furthest point on P. Such a subtree
covers at least the first edge of P: the union of subtrees along any graph path from
z to s is connected and contains both endpoints, so some subtree covers that host edge.
It intersects T_z at a and is therefore usable. In particular t is strictly after a,
and T_z' contains a and t.

This choice is geodesic. For a shortest graph path z,x_1,x_2,...,x_d=s, pick a point
q in T_{x_1} intersect T_{x_2}. The projection of q onto the host path P is no further
than t. Indeed, if T_{x_1} meets P, it contains that projection; otherwise it lies in
one off-path component whose attachment to P is a, because T_{x_1} meets T_z.
The connected union of T_{x_2},...,T_s contains q and b, hence t. Some x_i with i>=2
therefore intersects T_z'. Moving via z' to x_i and then to s yields a route no
longer than the original shortest graph path. Minimality of d shows that moving to
z' decreases graph distance by exactly one.

If t precedes b, T_c' cannot enter the component of T minus t containing b:
since T_c' meets the complement of R, entering that component forces it to contain
a and a point of P beyond t. It would then itself be a neighbor of z with a greater
extent, contradicting maximality. For any next survivor position s' still nonadjacent
to z', its subtree meets T_s and avoids T_z', so it is in the b-side component,
as desired. If t=b, T_c' is in the a-side component of T minus b because it is
disjoint from T_s and contains some point outside R. A next survivor subtree
disjoint from T_z' but meeting T_s must be on a different side of b: T_s itself
has no points on the a-side. Since b is in T_z', the invariant holds again.

In both cases c' does not occupy the current survivor vertex. A survivor move that
remains nonadjacent to the real zombie stays legal against the virtual cop by the
separation just proved. If instead it ends adjacent to the zombie and is captured
on the next turn, copy only the current damage by passing in the virtual game,
then stop coupling. Hence every damaging turn can be copied, and the optimal
ordinary cop's upper bound applies to the zombie. The reverse inequality is immediate
because every zombie strategy is an ordinary cop strategy.

## Corrected universal upper bound

Fix any connected dominating set D. In the host tree, the union H of the
subtrees T_v for v in D, taken as a union of subgraphs including edges, is
connected and meets every T_s. An ordinary cop starts at any z in D. If the
survivor is adjacent, capture immediately; otherwise T_s is in a component R
of T minus T_z. Let ab be the unique host edge entering R from T_z, with
a in T_z and b in R. Since H contains T_z and meets T_s, it contains ab, so
some T_w with w in D contains both a and b. The cop moves to w, a neighbor
of z because both subtrees contain a.

If the next survivor position s' is nonadjacent to w, its subtree meets the
old T_s and avoids T_w, so it must stay within R: leaving R requires a,
which is in T_w. The new active component of T minus T_w containing T_s'
is likewise contained in R because it cannot leave through a. Inductively
the active components are nested, and each is disjoint from every pursuer
subtree already used. The next pursuer subtree T_w meets the current
component (at b), so w has not yet been used. After the initial vertex,
at most |D|-1 noncapturing moves can occur, and each contributes at most
one damaged vertex. This bounds ordinary damage by gamma_c(G)-1. The
equality already proved transfers the bound to the zombie.

## Counterexample and sharp coefficient obstruction

Fix k>=3. Start with a central clique D of k vertices. For each i in D create a
disjoint rooted tree in which the root's support is D minus {i}. A vertex with
support A of cardinality at least two has one child for each x in A, with support
A minus {x}; singleton supports mark leaves. Each tree vertex is adjacent to
exactly its support in D. Outside D the only edges are the tree edges. For k=3
this graph has 12 vertices.

The graph is chordal: repeatedly eliminate the leaves of the trees, after which
each root can be eliminated, leaving D. A leaf's surviving neighbors are its
parent and its support, a clique because the child's support is contained in
the parent's. D dominates and is connected. In fact the domination number is
exactly k: choose one leaf of support {i} for each i, in distinct trees (take
a cyclic derangement of the k indices). These k leaves have pairwise disjoint
closed neighborhoods, so every dominating set needs at least k vertices.

The ordinary cop can be held to k-1 damage, as can the zombie:
start at any vertex of D; the first nonadjacent survivor has a support of size
at most k-1. Move to a center in that support, a geodesic since D is a clique.
Any move that avoids immediate capture goes to a child with strictly smaller
support: its parent has a superset of the old support, and moving to D or
passing is unsafe. Thus at most k-1 vertices can be damaged.

For the matching lower bound even against a cop, choose as initial survivor the
root whose support omits the initial cop if it starts in D, or a root of a
different tree if the cop starts outside D. Before every damaging turn maintain
that the cop is not adjacent to the current survivor s and is outside its
descendant subtree (including s). If the cop is in D before moving, it is
outside the support of s and cannot move into that descendant subtree, since
descendant supports are subsets of the support of s. If it is outside D, it can
only enter that descendant subtree from its parent by capturing s immediately,
which is impossible by the nonadjacency invariant. Hence the cop's current move
does not capture and ends outside the descendant subtree. If s has a child,
move to a child whose support omits the new cop when the latter is in that
support (and to any child otherwise). The child is nonadjacent to the cop,
because its only graph neighbors outside its descendant subtree are s and its
support, and the cop is neither. At a leaf, pass to record the final damage.
This forces k-1 distinct damaged vertices along the root-to-leaf chain.

Thus dmg=zdmg=k-1 and gamma_c=k; k=3 refutes the stated bound, and the
ratio tends to 1 as k increases. The universal bound above is attained for every k in the witness family.

The exact alternative minimax check `replay.py` tests the
12-vertex case independently. It explicitly builds the action-level finite
game graph for damage thresholds 2 and 3, then computes a least reachability
attractor (unresolved cycles never falsely count as reaching the threshold).
Both versions have value 2. The script separately verifies an elimination
ordering and excludes any two-vertex dominating set.

The coupling holds for any starting vertex and may be used with an arbitrary
fixed set of vertices already damaged. Thus the equality does not rely on
the two pursuers choosing optimal starting vertices differently or on any
finite experiment. The distance proof uses the order of points along the
host path, not any assumption of uniqueness of shortest paths in the chordal
graph.
