# Arbitrary positive runs with one or at least four intervening bare sites

Use the notation of 02_runs. A site H_c has a single additional neighbor with c leaf children. A site E is bare. There are no other attachments.

**Theorem.** Any word

    R₁ E^{j₁} R₂ E^{j₂} … E^{j_{m−1}} R_m   (m≥1)

in nonempty runs R of consecutive H sites, with independent widths c≥3 and each j∈{1}∪[4,∞), has an α-labeling.

This is a finite symbolic proof, not a bounded-order check. It extends 02_runs, allowing arbitrary longer gaps except lengths 2 and 3. It does not resolve the general lobster conjecture. No priority claim is made. The companion standalone modern Node.js program regenerates the entire local bank and checks the larger induction. Read this as a supplement to 02_runs.md, whose §§1–5 apply unchanged to blocks containing no additional gap token. Only certified entries are used; no completeness of local searches is claimed.

## 1. Alphabet

Retain the previous V (positive even number of H sites), O (odd number at least three), S (singleton, actual width remembered as in 02_runs). Still put one bare E between successive tokens. To represent a longer gap j, insert one extra token Z_{j−2} between those two runs. Z_i means i consecutive bare sites; Z14 stands for any i≥14. The external alphabet adds Z2 through Z14, only after a run and never twice successively. Stopping is required only after a run. The internal recursions will also use Z0 and Z1; this does not by itself certify external gaps of 2 or 3.

Each contiguous list of at most four tokens, together with optional leading and trailing bare sites indicated by bits l,r, has a 5-by-5 port permission matrix as before. Only ports 0 through 3 may be internal; 4 is an exterior marker. The ordinary contribution from a suffix without Z is exactly as in 02_runs. The optional E's are independent of all letters in the list. For instance l=r=0 on S Z2 V means H EEEE H^{even}, without an exterior E.

## 2. Additional single-color and mixed rows

The single-color column rule in 02_runs §2 also applies when some potential H sites are themselves bare: leave out the corresponding head and its children. This use of virtual positions is the lane 04 isolated-word construction. In the sequence of n potential sites separated by E's, with l and r extra E's, let Vmask mark the bare potential sites. The short-axis maximum is 2n−2+l+r−popcount(Vmask). In cones and valid, a missing head has value −1 and contributes no stencil bit. The mask test and child loops are the same as before. The verifier treats a missing head as having formal width zero (tag 6); this is not a direct leaf. All actual heads have width at least three.

* makeV handles n≤3 and at least one omission. makeV4 handles n=4 with at least one omission and not both exterior E's. Drop the first omitted coordinate, which is identically zero in bases and loops, before use of makeTable. Further omissions retain tag 6. The first omitted position indexes the resulting table, so no two different actual patterns are conflated. The one bare site of ports 0→0 may also be used at free input.
* findGap tests each possible alignment of the potential sites. The indices read as potential sites must account for every actual H in the reduced word and there must be at least one omitted head. Thus this is just a different partition of that same word. S widths use their actual profiles; a terminal O is represented by one H, of arbitrary width, taking an intersection of the applicable profiles including all possible comparisons. The remaining pairs may be added only at a naked positive port 1,2,3 or immediately after an exterior E at port 1 by 02_runs §1 (or the reversed operation). For a single O represented by one H either end suffices. A literal bare prefix of length greater than one is not treated as a single E for this purpose.
* For H E^7 H at 1→1, verifyOdd uses five potential sites with the three interior heads absent, dropping those identically zero coordinates. For H E^6 H at 1→1 use sheet with a cut for the second head and the usual variable first bundle. Only these two longer two-site values are needed as extra entries.
* pairTable(j), j=4,5, certifies H E^j H H with either or both optional exterior E's. It applies sheet with the side that places two of the three bundles on the long axis, intersecting all 13 width profiles. The terminal pair can be lengthened to V by naked pairs when r=0 and q=1,2,3, or via the E insertion when r=1 and q=1. The first H may similarly grow to O with l=0 and p=1,2,3, or l=1 and p=1. In addition, H E H E^j H H at 0→1 without exterior E's is checked by sheet on the three long-axis bundles (all 79 profiles) and a cut on the remaining bundle. Lengthen the last pair at 1. Use also the matching reversed rows.

All sheet uses here are ordinary, not defective. The column, cut and profile arguments are precisely those in 02_runs §2. In particular the short-axis base is no larger than three, so each concrete width is at least the base. No width on that axis is artificially bounded.

## 3. Three further formulas

Ranks are listed on the two color classes starting at zero; a spine list on A alternates with the list on B, starting with A. Intervals in this section are inclusive.

1. **E H_x E^6 H_y H_z, ports 1→1.** Use

       A spine: 1,3,4,2,6                           B spine: x−1,x,x+4,x+3,x+z+4
       H_x head A0, children B[0,x−2] and B_{x+1}
       H_y head B_{x+z+5}, children A[7,y+6]
       H_z head A5, children B_{x+2} and B[x+5,x+z+3].

   The classes have sizes y+7 and x+z+6 with all ranks present. The x-star including the initial E link pays [0,x+1]. The next seven links pay x plus 2,3,4,8,6,5,9. The z-star pays x+7 and [x+10,x+z+9], the link between the final H sites pays x+z+10, and the y-star pays [x+z+11,x+y+z+11]. Insert pairs just after the E and at the naked right end and reverse-complement to obtain V E^6 J E at 1→1 for J=S or O.

2. **E H_x E^7 H_y E, ports 1→2.** Use

       A spine: 1,4,6,2,3,5                         B spine: x−2,x−1,x+2,x+4,x+6
       H_x head A0, children B[0,x+1] except x−1,x−2
       H_y head A7, children B[x+3,x+y+4] except x+4,x+6.

   All ranks occur once. The two stars with their respective exterior links pay [0,x+1] and [x+10,x+y+11]. The intervening links pay x plus 2,3,5,8,4,6,7,9. Prepending a V at 1 gives the code's V S Z5 S with trailing E.

3. **E H_x E^8 H_y E, ports 2→1.** Use

       A spine: 2,3,1,6,4,y+6                       B spine: x−1,x+3,x+2,x+1,x+6,x+5
       H_x head A0, children B[0,x] except x−1
       H_y head B_{x+4}, children A5 and A[7,y+5].

   All ranks occur once. The first star with its exterior link pays [0,x+1]; intervening links pay x plus 2,6,4,3,8,7,5,10. The other star pays x+9 and [x+11,x+y+10]; the last two links pay x+y+11,x+y+12 in reverse order. Reverse-complement for S Z6 S with both exterior E's, 1→2.

## 4. Splits and peeling

Function fixed additionally permits:

* Split V into its first and last H, with no E between these two representatives, requiring the matched port to be 1,2,3. Any remaining even number of H sites can be placed between them unchanged at this port. Split O as one H and a V, in either order, using any matched port 0 through 3; this time there are no intervening sites to add. The leading exterior E stays with the first part and the trailing one with the second. The star symbol internally stands for an unknown singleton. At the start of every call to fixed the large tags are renumbered consecutively in their inherited order, since a subword can omit arbitrarily placed values. allS intersects its basic permissions over all width possibilities, by inserting it as 3 or in every position and parity in the current large-width order, including among the other unknowns. Further split rules are used only where their displayed type conditions hold.
* A block of only bare sites passes a listed port unchanged by the bb masks. verifyBare checks each permission of positive length through 16, by actual ranks and sums, using either concatenation or direct generation. Length zero means bypassing a row with matching ports. All lengths ≥10 pass ports 0,1,2: the five successive bases 10 through 14 can be lengthened by 5 (at 0 or 2), or by arbitrary 3 and 4 increments at 1, since every length ≥6 is a sum of 3's and 4's. 
* With at least one other token and an exterior Z_i, its i bare sites plus its one neighboring separator and the corresponding optional outer E supply e=i+1+bit bare sites. Remove m=e−j≥1 from the exterior at a passing port. The j remaining bare sites are represented by q optional outer E's (q=0 or 1, q≤j), and if j>q a smaller Z_{j−q−1} token with its one separator. Only j−q<i+1 is allowed. For Z14 use d=i+1=15 as the minimum, j≤4, so all possible peeled lengths are at least 11. These reductions either shorten the description or replace the exterior Z by a smaller one. Run splitting also terminates, since O is split to a V and an unknown, then V can only split to unknowns.

## 5. Closure

The marked two-, three- and four-run refinements do not cross a Z and are as in 02_runs §4. The same inductive test of §5 there applies, with Z considered an extra token in the suffix history. In particular the seven retained masks still suffice for four-token rows. A temporary empty unextended output immediately after Z does not count as a failure, because an actual complete word in the theorem ends at a run. The antichain argument and stable handling of ties are unchanged. No test depends on unrecorded parts of a run.

The companion file is standalone. Run

    node bermond_full_02_gaps.js

The final line is [ 'OK', 104643, 2171978, 3636, 2549 ], in order enqueued states, live transitions, antichain keys and compiled programs. A failed closure or failed local certificate triggers an error.
