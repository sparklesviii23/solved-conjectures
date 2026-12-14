# A shelling with the chosen rung vertex: the second extension

Target: Agarwal–Basak–Dubey–Ghosh, arXiv:2612.16996v1, Question 9.3. This is the analytic relative-shelling step for sets containing a prescribed vertex x. The companion finite graph replay is comb_ladder_01_relative.py. That replay is a regression test, NOT an ingredient of this proof.

## 1. Two stages and the marking criterion

Write m=n−1≥4, d=k−2, so 1≤d≤2m−5, and let h=2m−d−2≥3. Cut the ladder at rung 0 with vertices x,y. The other m columns form an open two-row strip. Put a for the row of the neighbor of x at the left end and t for the row of its neighbor at the right end (a or b according to the twist). Grid masks are empty ., singleton a or b, and full X.

Use disconnected k-sets, complements of facets. A list passes the shell test if for each earlier set A and incoming set B, some earlier set differs from B by replacing one element by a member of A∖B. First take the Q sets: x but not y, and d+1 grid elements disconnected with x. A shelling is given in comb_ladder_01_root.md. Next take the P sets: both x,y and d grid elements disconnected with that rung. Below identify P and Q sets with their grid parts. We exhibit an order appending P to Q.

Call a grid (d+1)-set U live if connected with just x. Only live sets containing some B∈P, called incident, need attention. Initially they are unmarked; mark U when the first B⊂U of P is listed. For an incoming B∈P the uncovered additions are precisely u outside B for which B+u is unmarked live:

* A nonlive B+u supplies the earlier swap deleting y.
* A marked B+u contains a previously listed P set, necessarily the desired swap.

Thus it is legal to list B if there is at most one uncovered addition: an earlier P set evidencing failure would have to be a swap itself, while an earlier Q set would have to equal B+u for that one addition, contrary to liveness.

A second legal move has exactly two uncovered additions u,v provided that T=B+u+v is pristine (contains no earlier P set) and robust (every single deletion leaves a live set). Indeed the grid parts of any counterexample would be contained in T, contradicting either condition. These are the only two actions used. After all incident live sets are marked, append any unlisted P sets in any order.

## 2. Breaks and canonical owners

Use auxiliary singleton columns 0 and m+1 of masks a and t representing x. On this word, a break is a nonempty maximal interval of empty columns or a junction of consecutive nonempty disjoint masks. Columns are individually connected, and successive occupied columns communicate exactly when the masks intersect. Since the two auxiliary ends represent the same root, connectedness with x is equivalent to having at most one break. With the full rung x,y the same criterion holds after ignoring the junctions at either boundary. Call all nonignored breaks real; a gap touching the boundary is still real. Thus P requires at least two real breaks.

Call T a necklace if all m ordinary columns are occupied, it has size d+2 and no junction, including at the boundaries. It has exactly h ordinary singleton columns, at positions s₁<…<s_h. A mark of the necklace (hereafter called a *pendant*, not a live-set mark) is an ordinary full column c whose two neighbors are identical singletons, allowing auxiliary neighbors. Its pivot is the vertex at c on their common row. A necklace without pendants is robust: deleting a singleton creates one gap; deleting one rail of a full column creates at most one junction. If h>m there are no necklaces, and the first stage below is empty.

We first mark incident live U with one real junction, or one empty column whose neighbors intersect, with one exception:

* Defer all U with h=3, column 1 equal to a and column 2 empty. This includes the incompatible case.

Give each nondeferred U in the first stage a unique necklace owner T.

* For the junction at i,i+1, fill column i to X.
* For an empty column fill it with a singleton in the common row of the adjacent masks. If both adjacent columns are full, choose b.

Order the necklaces lexicographically by the tuple of singleton positions and then by the tuple of their rows, with a<b. Other possible necklace completions of such U are earlier: at the junction one can instead fill its right column, moving the singleton one column left; a free gap can instead use a. Hence any robust T has no previously listed P subset when its group starts: otherwise for a listed B⊂T, each of its two distinct live cofaces in T would already be marked. Any such coface marked in a previous group has owner no earlier than T, impossible. The construction below always marks only the specified new cofaces, so this argument applies inductively.

Here are the possible deletion slots of a necklace T for the first stage; a slot denotes the vertex w such that T−w is to be marked. Use index j for singleton position s_j.

* C_j deletes that singleton. This slot is assigned when a neighbor is a singleton or the chosen row at s_j is b. Exclude a deferred slot.
* L_j deletes the rail on the row of s_j at column s_j−1, when this is an ordinary full column that is not a pendant. Equivalently the predecessor is full and the position two steps before s_j is not a singleton of the same row as s_j.

Exactly these slots give the owner's live sets in this stage, before restricting to incidences. A principal slot f_j is C_j if the predecessor is a singleton (including the auxiliary one); otherwise it is L_j. It exists unless C_j is deferred or there is a pendant immediately before s_j. We may process even slots not initially tested for incidence, since each move used below exhibits a P subset as its witness.

## 3. Pair lemma

Two assigned slots w,w′ are compatible if their indices differ, except that two C slots at adjacent physical positions are incompatible. For any compatible pair,

   B = T−w−w′ belongs to P.

The only live cofaces of B not already assigned to an earlier group are T−w and T−w′.

Indeed, each C makes an empty column and each L makes an internal junction between s_j−1 and s_j. The affected intervals are disjoint: in particular an L requires a full predecessor. The two empty columns, when present, are nonadjacent. Thus these are two distinct real breaks. Each individual L creates only its stated junction, so no additional junction is created by the pair (deletion of a C can only erase adjacent incidences, and two L predecessor columns cannot be adjacent).

Any live completion must repair one break. An L junction can only be repaired by restoring that rail or by filling the junction's right column. The alternative shifts the corresponding singleton one position left in the owner, strictly decreasing its position tuple. If the other break is a C gap, this alternate might expose a new choice of row there but cannot make its neighbors disjoint: the filled right column can only gain rows, and any neighboring changed left column of the junction has retained the original C row, since the L slot did not use a pendant. All other columns are as in T. The owner of the remaining junction, if any, restores its own left column.

A C gap has to be filled in a row meeting both neighbors, since otherwise the other break remains as well as a new junction. The only possible alternative is b→a when both neighbors are full. Indeed the other deletion never changes a neighboring originally singleton mask: adjacent C slots are disallowed and an L removes from a full column. If a neighboring originally full mask is changed by L, it retains the C row by the nonpendant condition. Replacing free b by a strictly lowers the row tuple; another C gap has unchanged neighbors and a remaining L junction still restores on the left.

In all cases the remaining break is real and does not become deferred. For a remaining gap at position 2, a singleton at position 1 could not newly arise: an L slot there would require a singleton at 2 rather than that gap. A surviving singleton at position 1 must have row a. Thus the gap would already have been deferred. This proves the pair lemma.

Consequently two unmarked compatible slots of a pristine robust T can be marked together using B; and any unmarked slot compatible with an already marked slot of the same T can be marked singly.

## 4. Robust groups

With no pendants, f₁ and f_h exist and are compatible because h≥3. Mark them as a pair, then attach every other assigned slot to either one of them. An L can always use the different endpoint index. An interior C can fail to meet both only when the endpoints are C, h=3, and all three singleton positions are consecutive. The first principal slot being C forces s₁=1 in this case, hence the middle C is deferred. Any extra C at an endpoint has the opposite endpoint available. All claims of freshness of the initial pair follow from Section 2.

## 5. Groups having pendants

First mark a slot w singly whenever some pendant at c survives as a pendant in U=T−w, with one restriction: do not use c=m if w=L_j and s_j=m−1. Use B=U−pivot(c). Every L preserves every pendant, since the modified full column itself is not a pendant and cannot be a singleton flank. A C preserves the pendants to which it is not a flank.

Here is the verification of the move. Besides its original real break, B has the two successive junctions c−1,c and c,c+1. At least one of the new junctions is real, so B∈P. Restoring its pivot gives U. Any other live coface must repair two of the three breaks at once. If the original break was a gap, this is impossible. For an L slot, write i=s_j−1 for the left end of its original junction. The case i=c+1 is impossible because c+1 is a singleton flank of the surviving pendant and i was full in T. The only remaining possibility is i=c−2: three successive junctions. Filling c−1 then leaves the junction at c,c+1. By the restriction c<m this is real, with owner obtained by filling c. Compared to T the owner has moved singleton c−1 left to c−2, strictly earlier. Thus the proposed move is legal.

It remains to attach slots not settled in this way.

* An L slot remaining can occur only with the sole pendant at m and s_h=m−1. Then f₁ exists, has already been marked by the pivot rule and is compatible; use it.
* If C_j remains, every pendant has s_j as a flank. Choose index ℓ with |ℓ−j|≥2. Then f_ℓ exists, is not deferred if chosen at an endpoint, and preserves every pendant. It was marked by the pivot rule: the only possible exception of that rule would require a sole pendant at m with j=h, for which we take ℓ=1. The pair is compatible. Concretely take ℓ=1 if j≥3 and ℓ=h if j≤h−2 and the former choice does not apply.
* The only index not covered by that choice is h=3,j=2. Process it last. If s₁>1, then L₁ is available, since a pendant at 1 would not flank s₂. This slot was marked by the pivot rule and is compatible with C₂. If s₁=1, the nondeferred C₂ has s₂≥3; C₁ is compatible and has already been marked by the preceding cases.

This completes all first-stage groups, without using a two-mark move except for robust necklaces.

## 6. Remaining live sets

(a) No real break. If a live set U of this kind is incident to P, deleting a vertex to produce P must create two real breaks. A singleton deletion makes at most one. The only possibility is deleting a pivot with both flanks ordinary, creating two internal junctions. Use that P set. Any alternate live coface must fill one outer flank and retain the opposite internal junction, so is already marked. This also works in the presence of an original boundary junction.

(b) Deferred sets. For h=3, a set U with column 1 equal to a and column 2 empty has just one more singleton, at some i in 3,…,m. Visit these in decreasing order of i. If i=m the row must be t; delete it. The new gap at m is nonadjacent to the old gap, and can be repaired there only with t. Repair at 2 instead leaves a gap at m with a full neighbor and the auxiliary t, already processed. If i<m delete the matching rail in the full column i+1. Besides the old gap there is now a real junction i,i+1. Restoring the deleted rail gives U; filling i instead moves the singleton right, already processed if live. Repairing 2 leaves the real junction, also already processed if live. These are the only possible live completions. Extra boundary mismatches can only remove possibilities.

(c) One incompatible gap not covered in (b). Its two neighbors are opposite singletons, possibly including a virtual neighbor. Choose an arm of length at least two, which exists as m≥4. The occupied arm is read from its auxiliary end toward the gap. There is a singleton since the gap's neighboring mask on this arm is one. In each fixed gap class choose the same arm and process by increasing position of its first singleton from the auxiliary end. If this position is 1, delete that singleton. The new gap is separated from the old gap, and restoring at the new gap requires the same row as the auxiliary end. The old gap has unchanged incompatible neighbors, so cannot be repaired. Otherwise delete the matching rail in the full column immediately preceding the first singleton on the arm. Besides the old gap this creates an internal junction. The only alternative live completion fills the first singleton, shifting it toward the auxiliary end. This is earlier in the same arm order, or the remaining gap is no longer incompatible and was covered previously. A boundary mismatch caused by the deletion does not add possibilities.

(d) A gap of length at least two. A live set with such a gap consists of two possibly empty attached arms. If both arms are all-full or length at most one, there is no incidence: deleting one vertex cannot create a disconnected component away from the full rung. Otherwise choose the first arm (left then right) having length at least two and some singleton. Use the same order and deletions as in (c). The old wide gap cannot be bridged by one addition. For a position-1 deletion the only repair is to restore that singleton. Otherwise the only alternative live coface shifts the first singleton one step toward the anchor of the chosen arm, preserving its eligibility and the choice of arm. Both deletions produce P by separating a nonempty subarm.

Every move exhibits a P member with at least one previously unmarked live coface, so it never repeats a listed P member. All incident cofaces have now been marked. Section 1 completes the extension.

## 7. Scope and replay

This argument plus comb_ladder_01_root gives a shell order for all disconnected k-sets containing x, in both ladder types. Append the avoiding-x portion by comb_ladder_05_link, using comb_ladder_01_open in the indicated terminal cases, to obtain the proposed full answer. The other modules have their own finite certificates. This file's argument itself uses no unbounded computational assumption.

Run python3 comb_ladder_01_relative.py 9 with assertions enabled. Across both twists, m=4…9 and all the indicated d, the graph-based regression covers 96 instances, 595,900 P members and 48,688 incident live cofaces. It checks 1,808 robust seeds, 6,751 robust attachments, 13,111 pivot operations, 2,738 other pendant-group attachments, 3,893 no-real cases, 96 deferred, 4,879 incompatible and 13,604 wide. It tests the full live-coface count and robust/pristine requirements directly from graph adjacency. The finite replay merely checks the construction for the indicated range.