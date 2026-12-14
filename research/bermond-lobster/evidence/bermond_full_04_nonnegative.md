# Nonadjacent decorated sites, without a degree or spacing cap

**Theorem (finite symbolic proof).** Take a nonempty finite path. At each path vertex independently do nothing (E) or attach a single new neighbor, with any number c ≥ 0 of further leaves at that new neighbor (H_c). Require that no two sites with a new neighbor are adjacent along the path. The resulting lobster is graceful. In particular, any number of the decorated sites can be direct-leaf-only sites (D = H_0). The gaps between decorations can have either parity and there is no bound on gap length, path length or width.

This strengthens the earlier positive-width isolated theorem, not the general conjecture. A site cannot simultaneously carry a direct leaf and a true head or carry two heads. Additional leaves at a head remain unrestricted. The argument combines the fixed-side width method of lane 05 with mixed cuts extending the lane 02 approach, and with direct starters. No priority claim is made.

Replay the self-contained checker with `node bermond_full_04_nonnegative.js` (a modern version with Array.prototype.at, no packages). Its finite calculation handles parameter classes and proves closure of an induction, not a search through all small trees. All notation and the justification of the reductions are given here.

## 1. Ports

A row places the two colors independently at ranks 0 through one less than their sizes. Each edge has score the sum of its ranks. Require all scores from 0 through the number of vertices minus 2 once. The input p is the first spine rank. The output q is the last spine corank (maximum minus rank in its own color). These ranks give an α labeling: if the starting color has size a, give its ranks x the labels a−1−x and give other ranks y the labels a+y.

Given an ordinary graceful previous segment on labels 0 through m ending at p or m−p, complement it if needed to end at m−p and shift its labels up by a. Use a−1−x on the new starting color and m+a+1+y on the opposite color. The joining edge has length m+1 and all new internal lengths are m+2 plus score. The new exit is q or its complement. This also works for a single E row at 0→0. Hence rows may be appended at matching ports. A starter may instead be ordinary graceful.

Only ports 0,1,2,3 are needed internally. Index 4 is an exterior marker: an unconstrained start or finish, or sometimes literal rank/corank 4 where that endpoint lies on a fixed axis. It is never used at an internal join. For a whole row or a first row, every permitted entry was allowed; a final row need only exist, regardless of its exit.

## 2. Simultaneous cuts

These rows use words of at most nine letters with two or three decorated letters, counting D, no two adjacent. Begin with zero or one child per positive-width head, exactly zero at D. At each positive-width head of rank h choose a cut i in the **other** color (before rank i, including either end). Its score cut is i+h. To add arbitrary children insert their ranks at the cut, shifting later ranks. The finite verifier `auditCuts` checks:

* The seed ranks and edge scores are permutations of the required intervals. At any old edge with rank x in the cut color, x<i iff its score is below i+h.
* A specified first rank is before each cut of that color; a specified last rank is at or after each such cut.
* There is no cut at D. On one color, cuts are distinct and their score cuts are strictly ordered in the same way. On opposite colors, for cuts (i,h),(j,g) with i+h<j+g, require h<j and g≥i. Score cuts never coincide.

These tests suffice for *simultaneous* insertions. An old edge moves up by the total lengths of the insertions preceding its score. In an inserted band at cut i the child ranks are increased by the previous insertions on that color. Its parent rank h is increased by exactly the previous insertions on the other color, by the crossed test. The new scores therefore fill precisely that score band. Both ports are preserved when required. The generator `rows` need not find every possibility: every row used is independently checked. In particular the search bound 6 on the smaller color size does not bound the resulting trees.

## 3. One fixed color: the width cones

The implementation in `cones`, `valid`, `gen`, `gen4`, `makeTable` and its wrappers follows the even-spacing proof of lane 05. Here it applies to a **factor** of the word, not the whole word. Use k=1,2,3 or 4 sites in color A with an intervening E in B between consecutive sites. An A site is H or a vacancy (just a bare site). Optional exterior E letters in B are indicated by bits l,r. If there are v vacancies, the fixed B ranks are 0 through N=2k−2+l+r−v. The single unaccompanied vacancy is supplied directly. Otherwise record the ranks of the heads (−1 at vacancies), then the internal E ranks. The first/last exterior B ranks, if present, are p and N−q respectively. These must use every B rank once.

Read A vertices in rank order, using +i for A site i and −i for a child of its head (indices starting at 1). Each column uses the ranks of all its B neighbors: the head and adjacent spine neighbors for a site, or the head alone for a child. Before column j all scores below j have been paid once. The mask M records earlier scores ≥j, minus j. For the set S of neighbor ranks require S disjoint from M and 0 in their union. The new mask is the union shifted right one bit. The initial mask is empty and the final one must be the low N bits. Thus all edge sums are exactly right. A child-only word at a designated boundary can be inserted arbitrarily often if its mask returns to the same value. Multiple such insertions are independent. They are permitted only where they preserve required A endpoint positions relative to their respective ends. `valid` checks these properties and each base/signature count. Accepted height vectors include the base b plus the monoid of loop count vectors, including zero loop copies.

For a height record 0,1,2,3 exactly, otherwise mark it 4 or 5 according to parity. A vacancy is coded 6 but compared as 0. Also record every comparison x_i≤x_j for earlier i, later j. Among the large indices sort heights increasingly with ties broken by increasing index. Starting at 4 or 5 of the appropriate parity, increase each to the least consistent height, strictly above its predecessor if their indices decrease. This gives the minimum vector for that profile. The largest minimum component is at most 5+2(k−1), so the finite `gen` searches include all profiles. All real height vectors with that profile are the minimum plus nonnegative combinations of the increments adding two on each suffix of the sorted large indices. This follows by removing the even excess in each successive minimum and subtracting it from that full suffix. A D site has a genuine off-path vertex, unlike a vacancy, and is recorded as 0 rather than 6.

For k≤3 test the corners in which each suffix coefficient is 0,1,2,3. At each corner require one checked row whose loop monoid contains that corner minus its base, and also twice each suffix increment whose coefficient is 2 or 3. Any larger coefficient reduces to 2 or 3 modulo two, so this suffices unboundedly. For k=4 with vacancies remove the first vacant coordinate and make the same test on three coordinates: the omitted count and every retained loop are zero there, and row validity is checked on all four sites. At most one of l,r is used in this case. For k=4 without a vacancy, only l=0 is used, requiring one row whose loop monoid contains the minimum minus base and all suffix increments. Membership is by recursive nonnegative coordinate subtraction of nonzero periods. Accepted corner tests check bounds before crediting a difference. Radices 29 (three counts at most 27) and 16 (four counts at most 11) suffice. These are only sufficient tests: a declined profile supplies no row.

Two additional checks make the same projection when a height is zero rather than vacant.

* `both` visits the two orientations of the four-site pattern with l+r=1. At the first D, retain its head in B but project out its zero height. Verify the old row on four sites and remove any period using that coordinate, as above. Apply the full three-coordinate corner test.
* `alternating` gives 1→0 for H_a E D E H_b E D E H_c whenever a≥1 and b,c≥4. Here k=5 and l=r=0. Project out the second and fourth zero counts, exactly as in the preceding case. The three remaining heights have 72 possible profiles; all must pass. The requirement on a is independent of the values and ordering of b,c.

## 4. Mixed rows

A rank row can combine the width cones on one side with one independent insertion cut on the other. The checker uses short words with no D, with two or three positive-width sites and length at most eight, and also H E H E H E E H E at 1→1. Choose the variable side A with one or more positive-width sites and exactly one other positive-width site, in B. Its head K is in A. Start with 0 or 1 child at K, so B has fixed size; the single insertion extends that height. As before the fixed-side ranks are a permutation and all A labels are supplied by the column words and loops. For the additional named rows below there may be a D and the opposite head may have width zero, in which case its seed uses zero.

Proof of the mixed-row test: denote the initial A rank of K by k and the B insertion cut by y. For each old edge incident with B rank z and A rank i require z<y iff i+z<k+y. For each loop beginning at boundary j before or at K (j≤k), require every earlier column strictly before j, and the loop itself, to use only B ranks <y. For each loop after K require every column at or beyond j, and the loop itself, to use only B ranks ≥y. Inserting a loop on the left moves both K and later columns equally, so the only old comparisons whose truth could change are for earlier columns. Their scores stay below the threshold, as do the new columns. On the right K is unchanged, and the later and newly inserted scores stay at or above the threshold. These properties survive simultaneous repetitions, as the left loops remain on the left and the right ones on the right. Now insert as many extra children of K at y as requested; this fills precisely the required new score interval. Preserve specified A ports as in §3 and B ports by keeping the initial B rank before y and terminal B rank at or beyond y whenever applicable.

`auditMixed` reconstructs the row from the word and checks every seed rank, score, port, cut and loop. In these rows fixed vertices on each side are indexed in an interleaved traversal: visit a site, then its head if present, then any fixed seed child, then the next site. Positive column symbols are A vertices numbered from 1; negative symbols are the A children of successive B heads. `makeTable` applies the corner test from §3 on the one through three variable widths.

`specialMixed` also checks the following five explicit rows. Each listed base vector b and the indicated period subfamily are enough; inserting the opposite width is independent by the same test.

* H_a E D E H_b E E H_d admits 2→1 for a≥2 and either b=1 or b≥a, for any d≥0. When b=1 take base (0,1) and period (1,0). When a=3 and b≥3 take (3,1) and (0,1). Otherwise take (2,1). For even a repeat (2,2) exactly (a−2)/2 times. For odd a≥5 first use (3,1), then (2,2) exactly (a−5)/2 times. The second count is at most b; use (0,1) for the remainder.
* H_d E E H_a E H_b E H_c E admits 1→1 for any d≥0 if either a=1, b≥2, c≥0 (base (1,2,0), unit periods at b,c), or a≥2, b≥3, c=1 (base (2,3,1), unit periods at a,b).

One last bridge uses the word

    H_d E E H_a E H_b E H_c E.

It has a 1→1 row whenever b is odd, a≥(b+1)/2 and c≥2, with d arbitrary nonnegative. In particular the two profiles 455000 and 555000 of (a,b,c) suffice here: three zero comparison bits say a>b>c. Only these profiles are used.

First set d=0, keeping its head K. Assign the five spine vertices in the fixed color B the ranks 1,0,4,3,6 in order. The heads of H_a,H_b,H_c are B ranks 5,2,7. In A the special symbols 1,2,3,4,5 represent K, the first bare site, H_a,H_b,H_c respectively. Letters a,b,c represent individual children of those latter heads. Use A word

    321 (abb)^u cb4 a^v ca5 c^w,
    u=(b−1)/2, v=a−1−u, w=c−2.

Thus each height is correct. The neighbor sets for 1 through 5 are {1}, {1,0}, {0,5,4}, {4,2,3}, {3,7,6}. The base `321cb4ca5` passes the mask test of §3; before positions 3,6,9 (zero based) the loops `abb`, `a`, `c` respectively return to their starting masks. These checks are in `verifyBridge`.

K is always A rank 2. Exactly the old incidences with B rank at least 2 have score at least 4: check the first three symbols directly, and every later symbol uses only B ranks at least 2. Shift all such B ranks up d and place the children of K in B ranks 2 through d+1. This fills the resulting score gap 4 through d+3 and preserves the ports. The first width need not be remembered by the recognizer.


## 5. Ordinary starters

Widths here are nonnegative unless explicitly restricted. With the first H of width a, let m be the number of edges of the starter. Unless otherwise stated put all remaining labels on the children of that head. Each output below means a label or its complement. The following formulas are checked by direct subtraction:

* For H alone the head gets 0 and the site can use any 1,…,a+1; complementing gives the other orientation. For H_a E use m=a+2. To give output 0 place H at m, E at 0, head at 1. To give output p in 1,…,min(3,m), put r=min(p,m−p). If r=0 complement the output-0 construction. Otherwise give the head label 0, the H site 2r and final E label r. The two non-child lengths r,2r are the needed omitted values. For E H_a use E at 1, H at 2, head at 0 to give output 2.
* For an initial bare path of 1 through 9 vertices, `pathStarts` exhausts injective label walks, requiring distinct edge differences and finding each exit 0 through min(3,order−1). At completion each walk is graceful.
* EEH_a: m=a+3. Spine (m,0,m−1), head 1 gives output 1. Spine (2,1,3), head 0 gives 3.
* EEH_a E, a≥1: m=a+4. Use (1,2,m,m−2), head 0 for output 2. For a≥2, (1,2,m−1,m−3), head 0 gives output 3.
* EEH_a EE: assign head 0; use (3,2,6,4,1), (4,1,5,3,2), or (2,5,6,1,3) for outputs 1,2,3 respectively. The full spine and the edge to the head give exactly the nonzero spine labels as differences. Use all three if m=a+5≥6; use only the second if a=0.
* EEEEH_a: m=a+5, spine (m,0,m−1,1,m−2), head 2 gives output 2.
* EEH_a E H_1, a≥1: use (3,2,8,5,1), heads 0,6, second head child 4; first head children 7 and 9 through a+7. Output 1. With one additional E use (5,3,9,2,6,1), heads 0,7, second head child 4 and first children 8 and 10 through a+8.
* EEH_a E H_b E, a≥1, b≥2: write h=a+9. Use spine (6,5,h−1,3,h,1), heads 4,0, first head children 7 through h−3, second head children 2,h−2 and h+1 through h+b−2. Spine differences are 1,h−6,h−4,h−3,h−1. Head edges give h−5,h, first children 3 through h−7 and second children 2,h−2 and h+1 upward. Output 1.

There are also thirteen short seeds, checked in `verifyExtras`. Table entries give the word (D now denotes a fixed direct leaf), output q, seed values a,b for the adjustable H letters, a label cut x for the second H if present, and the ordinary label vector. Read each spine site followed by its attached neighbor and children, before the next site. The checker verifies graceful labels, exit q and label 0 at the first adjustable head.

When a second adjustable H has head label h, let k=x−h for h<x and k=h+1−x otherwise. The checker requires q<x and the old edges crossing x (exactly one label less than x) to be exactly those of length at least k. Increase all labels at least x by any nonnegative integer Δ and add that many children to h at labels x through x+Δ−1. Their lengths are exactly k through k+Δ−1, so the new tree is graceful with unchanged output and first head still at zero. Now extra children of the first head can be added at successive maxima. If no second adjustable H is present use only this last operation. Thus all widths can grow independently from the seed values.

The entries used in `starter` give:

* E D E H_b E E, b≥1: outputs 2,3.
* E E H_a E E H_b, a≥1: output 1.
* H_a E E H_b: output 2. With an additional initial E, outputs 2,3.
* H_a E H_b, a≥1: outputs 2,3.
* E H_a E H_b: outputs 1,2 if a≥2, and output 3 if a≥1 or b=0.
* E H_a E H_b E D, b≥1: output 3.

## 6. Finite induction over all words

The walk reads tokens E and H_c E with c≥0. These generate exactly the permitted words ending in E. Also test separately the intermediate H_c before appending the E, covering the permitted words ending in H. In particular a failed intermediate completion cannot be hidden by appending another letter.

Keep the last up to eight physical letters, the flags for whether the beginning of the word is still present, and the possible internal output ports at every boundary between or on either side of the stored letters. Initially all four input ports are available. For one new letter, try all rows from §§2–4 on each suffix ending there, fed by that suffix's initial boundary. At the start also permit exterior index 4 and applicable §5 starters. Union all possible outputs. If this is empty, report failure; otherwise save only bits for 0 through 3 for future joins. Even an empty internal mask is possible when a word can finish only at an external marker. This update is `rep` followed by the mask union in `walk`. On a two-letter token if one old letter is dropped before the final E, only the corresponding boundary is also dropped, as the omitted letter would begin a factor of length ten.

Store all width information for the last seven physical letters. For a possible eighth older letter keep just its type E, D or positive H (denoted *). All rows of length at most eight can access all their widths, since the final letter is fresh. In the nine-letter rules, the alternating row checks the initial positive H flag, and the H E E H E H E H E bridge ignores the first height. The extra mixed H E H E H E E H E row is applied only if the first variable width is still present; the intermediate H step of a two-letter token can temporarily retain eight numeric letters before the final E. Ordinary simultaneous cuts depend only on types. Dropping a rule whenever the needed information is absent cannot create an unwarranted output.

Large widths are encoded as 20+2j+parity with j their current zero-based order according to §3. For a new large H try every insertion into that order, independently of its parity, shifting later tags up two. This includes the actual option for any values, ties going after older equal widths. Removing old tags and renumbering the remaining ones loses no used comparison. For every abstract choice the row permissions apply to **all** concrete profiles which realize that choice.

This is a finite graph. For a fixed compressed suffix and beginning flag, an existing componentwise **smaller** vector of internal port sets suffices to discard a larger one in a search for failure: any future abstract token sequence remains available, union transitions are monotone, and failure is downward closed. On insertion, dominated supersets are removed. The checker packs eight four-bit masks into one 32-bit word and a ninth separately, so the bitwise subset tests are exact even when the signed word is negative. No pending state is dropped unless dominated. Starting at the empty prefix and exhausting the antichain without a failure proves all lengths inductively.

Replay: `node bermond_full_04_nonnegative.js`. The result is

    cuts 11760 894 tiny 4276 0 17997 vacancies 1831 6068 41180 44217 29207 23526 four 68534 63375
    zero axis 60267 25340
    alternating 3295 302 72
    mixed 23694 22564
    closure [473598,473598,8060,365900,3535422,[]]

The closure records queued states, queue entries processed including later-dominated ones, suffix keys, undominated expansions, abstract token transitions and failures. This is not a bound on the length of the spine or the size of any head.
