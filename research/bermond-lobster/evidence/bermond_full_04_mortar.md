# Arbitrarily many isolated vacancies between unrestricted positive runs

Lane 04. Internal proof candidate, 14 December 2026. The companion 04_mortar.py is a finite language-inclusion certificate. This is the same signed-coordinate machine as 04_positiveprefix, 04_children and 03_anyzero §1, with new forward and reverse transitions. No assertion on trees outside regimes to which this matching lemma is applied.

**Lemma.** Give nonnegative integer quotas c_i at i=0,…,N−1 with sum M, and seek an assignment of inputs 0,…,M−1 to owners with those quotas such that their images
    F_{2u}(x)=x+u,          F_{2u−1}(x)=M−1−x+u
permute the input interval. Write P for an arbitrary positive integer, R for an integer at least two. Suppose the quota list belongs to
    (P* R⁶ 0 R)* P* R⁶.
Each occurrence has its own value; the star allows an arbitrary number of copies, including none. Thus every vacancy has its own six preceding rich entries and one following rich entry, and there are six terminal rich entries disjoint from these. Then a permutation exists if and only if
    Σ c_i (ceil(i/2)+(M+1)[i odd]) ≡0 (mod 2).

Necessity follows by summing differences between outputs and inputs modulo two. For sufficiency we explain the invariant, language and finite check.

## 1. Common state language

Use the ordinal t=2x if 2x<M, and t=2(M−1−x)+1 otherwise. With actual owner i one marks forward output J=(i+t)/2 for equal parities, and for differing parities marks backward output f=(t−i−1)/2, meaning physical output M−1−f. Some partial paths may be invalid for the eventual size; acceptance excludes them.

For each positive quota consume its extras followed by one site step S. Pair all extras in chronological order into X,E (a final X may remain). After i site advances and r completed pairs the origins for t,J,f are i+2r,i+r,r. S increases them by 1,1,0, X by zero, E by 2,1,1. A vacancy step H also advances 1,1,0 but counts against the quota at i−2, pledged when that preceding site was processed. Thus that preceding site's extra count is reduced by one. All H used below have such a donor.

A state stores the three relative occupied-coordinate sets, each as its finite symmetric difference from the strict negative ray, and the integer debt vector indexed by offset from i, meaning nominally consumed requests minus actual assignments. At offset b, a t-mark at offset a gives the relative J or f formulas with i,t replaced by b,a. A used mark is forbidden; a shift by k changes a mask V to {v−k:v in V Δ [0,k)}. The debt is updated by actual and nominal owner choices, then shifted on any site advance. An accepted path requires zero debt, excluding all use of out-of-bounds owners. The numerical bounds, phase rejections, pruning of states unable to reach terminals and antichain reductions only discard options.

Write p for the xor of the extra parities c_j−1 by j modulo four, rotated to put current owner i at bit zero, identifying a code with its complement by taking the smaller integer. Each X or E toggles bit zero, each ordinary S rotates right, each H toggles bits zero and two before rotation, accounting both for the hole and the borrowed extra. The phase (between pairs or unmatched X) is the parity of the code weight. At the end with phase w=0,1 the origins are M−w,N+r,r. Require t mask [0,w), and J occupancy at u opposite to f occupancy at w−1−u, since both are that same physical output. This includes the permanent negative rays, so no out-of-range assignment is accepted. The mask widths make the finite terminal check sufficient. The four residue and two phase checks in the file verify that the scalar applies precisely for p∈{0,3} if w=0 and p∈{1,7} if w=1.

## 2. Crossing from the positive part to a bridge

Read all sites of a positive segment. If it has an unpaired last extra, include exactly the first extra of the first rich entry, thereby completing the pair. There is always such an extra. In this case the residual first rich entry may have quota one; no other quota of the six has been changed. There is no hole charged to this first entry, since the first possible hole is six steps later. The processed part is now a sequence of individual S's and complete pairs X S^k E with k≥0. The cut may occur immediately after E, not necessarily S.

The first automaton is the paired-extra verifier of 04_children. In a pair it permits ordinary moves or defers the X match at the original owner. In the latter case, after a of the k site steps it marks J offset 0, and after all k it marks t at offset 2a−k before E. This is precisely the original-owner match at t=i+2r+2a; the two postponed marks use the same debt convention. No deferred marks survive the boundary. For lengths k>8, each of 9 through 16 is tested requiring a repeatable eight-step S loop in the ordinary case or a repeatable four-step loop in each S portion in the deferred case. Inserting the loops preserves all three masks, all debts, 2a−k and the signature. This covers every k, not a cutoff in the word length.

In the code, step(s,k) for k<0 emits a single S; for k≥0 it emits the described X S^k E choices. The new positive-side antichains below are closed under every such option without any positive-side stopping condition; all actual stops occur in a bridge. Although the finite graph is pruned with respect to its own terminal states and occupancy bounds, this only discards potential solutions. The second graph includes the extra letter J, a borrow from one preceding index, when building its live-state superset, but the grammar here never spends a J.

Start the positive closure at the empty state, keeping inclusion-minimal subsets at each code. When the code is zero and the empty state belongs to the subset it suffices to keep only the empty state. The 646 original queued cases produce the empty reset and 94,113,92 groups at codes 3,5,6. The initial positive-side check also verifies additional terminal properties not needed here. A boundary set is projected to the second graph by keeping exactly the states with identical masks and identical debt there. This preserves the origins and the absence of an unpaired extra or deferred mark. Every projected family is checked nonempty.

## 3. Bridge, stop and return

The second machine reads six site steps S. At the first, the residual multiplicity may be only one as explained above. At step five, i.e. offset 4 of the six, pledge one extra if a vacancy follows: H at offset 6 will spend it. Thus we allow e≥0 extras before these two S's, and require e≥1 before the other four. For the terminal bridge the fifth multiplicity need not be reduced; the same e≥0 check includes all e≥1. A fixed control and code at a common offset need only retain the inclusion-minimal subsets: applying any word of transitions is monotone. At each site the script tries all repeated extras until the resulting set at some e≥2 contains a set at an earlier positive e with the same code; all larger e are covered by that inclusion and repeated application of the same X/E sequence. The finite search bound 100 is checked by an assertion and imposes no bound on quotas.

There are two possibilities after the sixth S:

1. Stop. At each compatible code check that the set contains an accepting state.
2. Perform H. If the new code has odd weight, finish the pending X with an E at the following rich letter. Either way the following letter remains positive. Include its remaining part at the start of the next positive segment. No obligation is outstanding. At that cut project back into the first graph by the same literal mask and debt equality. Check that the projection is nonempty and in phase zero.

The script closes positive antichains, projects across the bridge, checks the stops, projects the post-H sets back and adds uncovered families to positive closure. Earlier queued families do not need to be retested when another family shrinks, since its new subset only makes coverage easier. At the end of each round it compares the **entire** canonical lists of (code, state subset) pairs. On equality every permitted transition is covered and every permitted stop has been checked, so induction proves the claim for arbitrarily many gaps. The cap of six rounds is also asserted, not assumed. Terminal masks with zero debt give the assignment by the invariant in §1.

## 4. Replay

Run 04_mortar.py with Python 3.10+ and assertions on. Ordinary graph 13,142 raw, 7,890 live; bridge graph 30,072 raw, 22,058 live. Round one: 300 projected families, 2,720 bridge cases, 454 terminal checks, 76 return groups. Positive closure increases from 646 queued cases to 1,423, with minimal counts 20,271,276,286 at codes 0,3,5,6 plus the reset state. Round two: 846 projected families, 4,468 bridge cases, 744 terminal checks, 77 return groups. No addition to positive closure; equality passes. Counts refer to the finite language inclusion, not to sampling or exhaustive enumeration up to a maximum word length.
