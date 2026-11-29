# Davila Conjecture 20: exact zombie damage on connected cographs

Source: https://arxiv.org/html/2607.16382v1#S7. Assume the graph is connected
and has no universal vertex. For any nonempty module graph H write
q(H)=min_x (|H|-|N_H[x]|). Write F(J) for the sum of the two smallest
q-values among the co-components (components of the complement) of a
connected cograph J of order >=2. Claim: zdmg(G)=F(G).

The canonical cotree alternates joins and disjoint unions. Indeed a
nontrivial cograph or its complement is disconnected, but not both; apply
the same fact recursively to each induced piece. Thus the children of a
join node J are its co-components H, which are either singletons or
disjoint unions of at least two connected children C. Across children
of a join all possible edges are present. Across children of a union none
are present. In a connected J, q(J)=min_H q(H), because a vertex can only
have nonneighbors inside its own child H. For a connected component C
of a disconnected child H,
                       q(H) <= |H outside C|+q(C)
by minimizing over just the vertices of C.

**Upper bound.** Choose fixed vertices x,y of minimum internal degree
deficit in the two co-components realizing F(G). Start at x and capture
whenever immediately possible; otherwise alternate x and y. A survivor
not immediately capturable is in the same co-component as the zombie
but not adjacent to it. Both the old zombie and survivor are adjacent
to the other fixed endpoint, so each step is geodesic. Every damaged
vertex is among the nonneighbors of x or y at the beginning of a
zombie turn. Their total is F(G).

**Lower bound.** Set K=F(G). At a survivor decision, retain the set D of
vertices that have already been damaged, and R=K-|D|, assumed positive.
At initial placement all co-components of G are available in the
following sense: if the zombie is at z in H, the survivor may pick any
nonneighbor of z in that H. At a later decision use the join node J
where the last zombie move arrived in a child H different from the child
containing the survivor's preceding vertex. We call this J the active
scope. The survivor can now reach any vertex of H in one step, since
the old survivor is in a different child of J; in particular any
nonneighbor of z in H is available. We will show how to maintain the
invariant
                  F(J) >= K - |D outside J| = R + |D intersect J|
for the active join and all its join ancestors. Initially J=G, D empty.

Call H high if q(H)-|D intersect H| >= R/2. At most one child of the
active J is not high: for distinct H_1,H_2 the sum of their two deficits
is at least F(J)-|D intersect J|>=R. Also the invariant and R>0 imply
F(J)>|D intersect J|, but this alone does not exclude a universal
vertex in J; in our play every active J below G was entered only by
the high descent below, which guarantees q(J)>0, and q(G)>0 by hypothesis.
Thus all children H of any active J have q(H)>0, so are disconnected
and have at least two nonempty connected components.

Given current zombie z in H, let C be its connected component in H.
- If H is not high, select any vertex of H outside C.
- If H is high and H outside C contains an undamaged vertex, select
  one such vertex.
- If H is high but all vertices of H outside C have been damaged,
  shrink the decision scope to C *without making a move yet*. Indeed
  q(C)>=q(H)-|H outside C|>=R/2+|D intersect C|>0. Therefore C is
  nontrivial, has no universal vertex, and F(C)>=2q(C)>=R+|D intersect C|.
  At the new scope every child H' is high, since q(H')>=q(C) and
  |D intersect H'|<=|D intersect C|. We can restrict our choices to
  nonneighbors of z in C, since they were already available inside H.
  Apply the high rule in this smaller scope until a fresh outside-C
  vertex is selected. Each descent strictly reduces the scope size,
  and the maintained q>0 precludes a singleton, so this must terminate.

When a selection is made, z and the chosen survivor s belong to distinct
connected components of a disconnected child H of the final decision
scope J. They are distinct nonadjacent vertices. In the full G their
distance is 2 (G is a nontrivial join), so the next zombie move cannot
capture, and goes to a common neighbor z'. No vertex in H is a common
neighbor, because z and s lie in different connected components there.
By the cotree, z' and s lie in different children of J or of a strict join
ancestor J' of J. Every path from J to the root through join ancestors
has been kept in the scope invariant: descent uses a direct join child
of a union child, so no join is skipped. Thus the next decision's active
scope is J or one of these ancestors, and all its required inequalities
still hold after updating D (each right side K-|D outside J'| is
nonincreasing). The survivor damages s when making the next move;
we may include s in D at that decision because the zombie has already
moved without capture and the strategy specifies a safe move. If this
achieves K, any legal pass completes the score instead. Initially D is
still empty; selecting an undamaged s here guarantees precisely one
new damage by the next decision.

It remains to exclude indefinite play below K with no new damage.
After damage stops increasing, every selection must come from a low
child of the active scope: a high child necessarily yields a fresh choice,
possibly after a finite high descent. In an interval with only low
choices, the scopes can only stay put or ascend, never descend. A strict
ascent can happen only finitely often. If the scope stays the same
after a low choice, the zombie has moved to a different child there,
which must be high since at most one is low. That yields new damage,
a contradiction. In fact between fresh selections there are at most
the height of the cotree plus one low choices. Thus the threshold K
is reached in finite play against every zombie strategy and every
initial position. Together with the upper bound this proves the
stated equality for all connected cographs with no universal vertex.
