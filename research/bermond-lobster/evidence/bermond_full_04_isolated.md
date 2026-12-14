# Isolated heads with arbitrary gaps and arbitrary positive widths

**Theorem (finite symbolic certificate).** On a finite path let a letter E be a bare vertex. Let H_c mean one vertex of the path with exactly one additional neighbor, a head adjacent to c further leaves. Each c is any **positive integer**, independently and without an upper bound. No two H letters are adjacent. Then the resulting tree is graceful. Every bare gap may have either parity, and bare tails of any size are allowed. The empty string is ignored.

This is a sufficient class, not the full conjecture. It does not include extra direct leaves, multiple heads at a site, or runs of adjacent H letters. It combines the equal-color width method of lane 05 with a mixed cut in the spirit of lane 02, simultaneous cuts and new initial rows. There is no claim of priority. The complete finite checker is `bermond_full_04_isolated.js`; no other files, precomputed databases or packages are required. Use Node.js (modern version with Array.prototype.at). The checker is a proof by finite case analysis and induction, not a labeled-tree sample search.

## 1. Ports

A row places the two colors independently at ranks 0 through one less than their sizes. Each edge has score the sum of its ranks. Require all scores from 0 through the number of vertices minus 2 once. The input p is the first spine rank. The output q is the last spine corank (maximum minus rank in its own color). These ranks give an α labeling: if the starting color has size a, give its ranks x the labels a−1−x and give other ranks y the labels a+y.

Given an ordinary graceful previous segment on labels 0 through m ending at p or m−p, complement it if needed to end at m−p and shift its labels up by a. Use a−1−x on the new starting color and m+a+1+y on the opposite color. The joining edge has length m+1 and all new internal lengths are m+2 plus score. The new exit is q or its complement. This also works for a single E row at 0→0. Hence rows may be appended at matching ports. A starter may instead be ordinary graceful.

Only ports 0,1,2,3 are needed internally. Index 4 is an exterior marker: an unconstrained start or finish, or sometimes literal rank/corank 4 where that endpoint lies on a fixed axis. It is never used at an internal join. For a whole row or a first row, every permitted entry was allowed; a final row need only exist, regardless of its exit.

## 2. Simultaneous cuts

These rows use words of at most nine letters with two or three H letters, no two adjacent. Begin with zero or one child per head. For each head of rank h choose a cut i in the **other** color (before rank i, including either end). Its score cut is i+h. To add arbitrary children insert their ranks at the cut, shifting later ranks. The finite verifier `auditCuts` checks:

* The seed ranks and edge scores are permutations of the required intervals. At any old edge with rank x in the cut color, x<i iff its score is below i+h.
* A specified first rank is before each cut of that color; a specified last rank is at or after each such cut.
* On one color, cuts are distinct and their score cuts are strictly ordered in the same way. On opposite colors, for cuts (i,h),(j,g) with i+h<j+g, require h<j and g≥i. Score cuts never coincide.

These tests suffice for *simultaneous* insertions. An old edge moves up by the total lengths of the insertions preceding its score. In an inserted band at cut i the child ranks are increased by the previous insertions on that color. Its parent rank h is increased by exactly the previous insertions on the other color, by the crossed test. The new scores therefore fill precisely that score band. Both ports are preserved when required. The generator `rows` need not find every possibility: every row used is independently checked. In particular the search bound 6 on the smaller color size does not bound the resulting trees.

## 3. One fixed color: the width cones

The implementation in `cones`, `valid`, `gen`, `gen4`, `makeTable` and its wrappers follows the even-spacing proof of lane 05. Here it applies to a **factor** of the word, not the whole word. Use k=1,2,3 or 4 sites in color A with an intervening E in B between consecutive sites. An A site is H or a vacancy (just a bare site). Optional exterior E letters in B are indicated by bits l,r. If there are v vacancies, the fixed B ranks are 0 through N=2k−2+l+r−v. The single unaccompanied vacancy is supplied directly. Otherwise record the ranks of the heads (−1 at vacancies), then the internal E ranks. The first/last exterior B ranks, if present, are p and N−q respectively. These must use every B rank once.

Read A vertices in rank order, using +i for A site i and −i for a child of its head (indices starting at 1). Each column uses the ranks of all its B neighbors: the head and adjacent spine neighbors for a site, or the head alone for a child. Before column j all scores below j have been paid once. The mask M records earlier scores ≥j, minus j. For the set S of neighbor ranks require S disjoint from M and 0 in their union. The new mask is the union shifted right one bit. The initial mask is empty and the final one must be the low N bits. Thus all edge sums are exactly right. A child-only word at a designated boundary can be inserted arbitrarily often if its mask returns to the same value. Multiple such insertions are independent. They are permitted only where they preserve required A endpoint positions relative to their respective ends. `valid` checks these properties and each base/signature count. Accepted height vectors include the base b plus the monoid of loop count vectors, including zero loop copies.

For a height record 1,2,3 exactly, otherwise mark it 4 or 5 according to parity. A vacancy is coded 6 but compared as 0. Also record every comparison x_i≤x_j for earlier i, later j. Among the large indices sort heights increasingly with ties broken by increasing index. Starting at 4 or 5 of the appropriate parity, increase each to the least consistent height, strictly above its predecessor if their indices decrease. This gives the minimum vector for that profile. The largest minimum component is at most 5+2(k−1), so the finite `gen` searches include all profiles. All real height vectors with that profile are the minimum plus nonnegative combinations of the increments adding two on each suffix of the sorted large indices. This follows by removing the even excess in each successive minimum and subtracting it from that full suffix. Extra zero-height profiles generated in the table need not be used.

For k≤3 test the corners in which each suffix coefficient is 0,1,2,3. At each corner require one checked row whose loop monoid contains that corner minus its base, and also twice each suffix increment whose coefficient is 2 or 3. Any larger coefficient reduces to 2 or 3 modulo two, so this suffices unboundedly. For k=4 with vacancies remove the first vacant coordinate and make the same test on three coordinates: the omitted count and every retained loop are zero there, and row validity is checked on all four sites. Either l=0 or r=0 is used in this case, adding the l=1,r=0 direction. For k=4 without a vacancy, only l=0 is used, requiring one row whose loop monoid contains the minimum minus base and all suffix increments. Membership is by recursive nonnegative coordinate subtraction of nonzero periods. Accepted corner tests check bounds before crediting a difference. Radices 29 (three counts at most 27) and 16 (four counts at most 11) suffice. These are only sufficient tests: a declined profile supplies no row.

## 4. The additional mixed bridge

Use the word

    H_d E E H_a E H_b E H_c E.

It has a 1→1 row whenever b is odd, a≥(b+1)/2 and c≥2, with d arbitrary positive. In particular the two profiles 455000 and 555000 of (a,b,c) suffice here: three zero comparison bits say a>b>c. Only these profiles are used.

First set d=0, keeping its head K. Assign the five spine vertices in the fixed color B the ranks 1,0,4,3,6 in order. The heads of H_a,H_b,H_c are B ranks 5,2,7. In A the special symbols 1,2,3,4,5 represent K, the first bare site, H_a,H_b,H_c respectively. Letters a,b,c represent individual children of those latter heads. Use A word

    321 (abb)^u cb4 a^v ca5 c^w,
    u=(b−1)/2, v=a−1−u, w=c−2.

Thus each height is correct. The neighbor sets for 1 through 5 are {1}, {1,0}, {0,5,4}, {4,2,3}, {3,7,6}. The base `321cb4ca5` passes the mask test of §3; before positions 3,6,9 (zero based) the loops `abb`, `a`, `c` respectively return to their starting masks. These checks are in `verifyBridge`.

K is always A rank 2. Exactly the old incidences with B rank at least 2 have score at least 4: check the first three symbols directly, and every later symbol uses only B ranks at least 2. Shift all such B ranks up d and place the children of K in B ranks 2 through d+1. This fills the resulting score gap 4 through d+3 and preserves the ports. The first width need not be remembered by the recognizer.

## 5. Ordinary starters

With the first H of width a, let m be the number of edges of the starter. Unless otherwise stated put all remaining labels on the children of that head. Each output below means a label or its complement. The following formulas are checked by direct subtraction:

* For H alone the head gets 0 and the site can use any 1,…,a+1; complementing gives the other orientation. For HE take head 0, site 2p and final E at p, giving output p=1,2 whenever 2p≤m=a+2. For m=3 the p=1 choice also gives output 2 by complementation.
* For an initial bare path of 1 through 9 vertices, `pathStarts` exhausts injective label walks, requiring distinct edge differences and finding each exit 0 through min(3,order−1). At completion each walk is graceful.
* EEH_a: m=a+3. Spine (m,0,m−1), head 1 gives output 1. Spine (2,1,3), head 0 gives 3.
* EEH_a E: m=a+4. Use (1,2,m,m−2), head 0 for output 2. For a≥2, (1,2,m−1,m−3), head 0 gives output 3.
* EEH_a EE: assign head 0; use (3,2,6,4,1), (4,1,5,3,2), or (2,5,6,1,3) for outputs 1,2,3 respectively. The full spine and the edge to the head give exactly the nonzero spine labels as differences. Here m=a+5≥6.
* EEEEH_a: m=a+5, spine (m,0,m−1,1,m−2), head 2 gives output 2.
* EEH_a E H_1: use (3,2,8,5,1), heads 0,6, second head child 4; first head children 7 and 9 through a+7. Output 1. With one additional E use (5,3,9,2,6,1), heads 0,7, second head child 4 and first children 8 and 10 through a+8.
* EEH_a E H_b E, b≥2: write h=a+9. Use spine (6,5,h−1,3,h,1), heads 4,0, first head children 7 through h−3, second head children 2,h−2 and h+1 through h+b−2. Spine differences are 1,h−6,h−4,h−3,h−1. Head edges give h−5,h, first children 3 through h−7 and second children 2,h−2 and h+1 upward. Output 1.

## 6. Finite induction over all words

The walk reads tokens E and H_c E. These generate exactly the permitted words ending in E. Also test separately the intermediate H_c before appending the E, covering the permitted words ending in H. In particular a failed intermediate completion cannot be hidden by appending another letter.

Keep the last up to eight physical letters, the flags for whether the beginning of the word is still present, and the possible internal output ports at every boundary between or on either side of the stored letters. Initially all four input ports are available. For one new letter, try all rows from §§2–4 on each suffix ending there, fed by that suffix's initial boundary. At the start also permit exterior index 4 and applicable §5 starters. Union all possible outputs. If this is empty, report failure; otherwise save only bits for 0 through 3 for future joins. Even an empty internal mask is possible when a word can finish only at an external marker. This update is `rep` followed by the mask union in `walk`. On a two-letter token if one old letter is dropped before the final E, only the corresponding boundary is also dropped, as the omitted letter would begin a factor of length ten.

The last seven physical letters suffice for conditioned widths: the fixed-color rules use at most eight letters, and the exceptional nine-letter rule in §4 ignores its first width. Preserve the H/E type of the eighth letter. Large widths are encoded as 20+2j+parity with j their current zero-based order according to §3. For a new large H try every insertion into that order, independently of its parity, shifting later tags up two. This includes the actual option for any values, ties going after older equal widths. Removing old tags and renumbering the remaining ones loses no used comparison. For every abstract choice the row permissions apply to **all** concrete profiles which realize that choice.

This is a finite graph. For a fixed compressed suffix and beginning flag, an existing componentwise **smaller** vector of internal port sets suffices to discard a larger one in a search for failure: any future abstract token sequence remains available, union transitions are monotone, and failure is downward closed. On insertion, dominated supersets are removed. The checker packs eight four-bit masks into one 32-bit word and a ninth separately, so the bitwise subset tests are exact even when the signed word is negative. No pending state is dropped unless dominated. Starting at the empty prefix and exhausting the antichain without a failure proves all lengths inductively.

Replay: `node bermond_full_04_isolated.js`. The result is

    cuts 1149 152 tiny 4276 0 17997 vacancies 1831 6068 33184 37300 29207 23526 four 68534 63375
    closure [186479,186479,4750,125590,1141578,[]]

The closure records queued states, queue entries processed including later-dominated ones, suffix keys, undominated expansions, abstract token transitions and failures. This is not a bound on the length of the spine or the size of any head.
