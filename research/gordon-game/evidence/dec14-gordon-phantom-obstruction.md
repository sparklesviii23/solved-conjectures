# A reachable obstruction to thin joint deletion in Gordon's game

Private 2026-12-14 checkpoint. This is not a counterexample to Isbell.

Notation as in dec14-gordon-phantom.md. At current signed location s, unused colors D and unused signed destinations Y, a legal d has y=s−d in Y; delete d and y and move to y. A joint deletion b in D∩Y removes b from both but **holds s fixed**. It represents a legal prepended color b after translating virtual locations by b. P denotes a loss for the player to move; N a win.

In a hypothetical White win all one-letter boards P have every joint deletion N. Their shape, up to scaling, is
s=k, D=H∪{k}, Y=H∪{−k}, H=−H=F_p∖{0,±k}.
It does NOT suffice to retain the symmetry, exchanged ±k endpoints, and a nonempty H. For every prime p≥29, take

    k=4, H=±{2,3,5,6,10}.

This is a P board with every joint deletion N. Every reachable test d+y=s here involves only integers of absolute value at most ten. Thus |d+y−s|≤30, with 29 impossible (no magnitude nine). Modular tests reduce to ordinary integer arithmetic. The adjacent standard-library replay uses no pruning, symmetry, or memoization. It computes the full list of winning colors recursively in 3,167 calls, including the independent tests of each reply:

    whole []
    responses to first d:
    −6 : 4
    −2 : 3, 4
     2 : −3, 4, 5
     6 : −5, 2, 4
    10 : −3, 4
    winning d after deleting b:
    −10 : −6
     −6 : −2
     −5 : −2, 6
     −3 : 10
     −2 : 10
      2 : −2, 6
      3 : −2
      5 : −6, 10
      6 : −6, 2, 10
     10 : −2, 6

In particular a common reply d'=k to every legal opener is enough here. As k=ΣD, −k≠0 is outside −Y, and D,Y exclude 0, the board is reachable from the initial position for every sufficiently large prime by §1 of dec14-gordon-universal.md (q=0,r=11). More generally scale the entire example by any nonzero λ to avoid the colors, visited destinations and endpoint of an arbitrary q-move opening with q+12≤√p; at most 23q forbidden factors. The holes after scaling automatically have the simultaneous prepended interpretation just described. Reachability is cooperative, not forced play, and H is not the full initial H.
