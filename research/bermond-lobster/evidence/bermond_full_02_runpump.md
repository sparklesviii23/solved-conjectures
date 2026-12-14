# Two-sided width-independent insertion at a bare terminal

H_c is one site with one head carrying c leaf children; E is a bare site. S is a single H, V a nonempty even-length run of H's, and O an odd-length run of at least three H's. All widths c are independent integers ≥3 in the table. These are α rows: rank the colors independently starting at zero so edge sums cover 0 through order minus two. The entrance p is the first rank and exit q the final corank on their respective colors. A reversed row with both rank sets complemented exchanges the ports. Rows concatenate at matching ports: shift each rank axis in the new row by the previous number of ranks on that axis. The bridge score is then previous order minus one.

## 1. Table

    E V E               2→2
    E O E               2→3
    E V E S E           2→1
    E V E O E           2→1
    E S E O E           2→1 and 2→2
    E O E O E           2→1 and 2→2
    E V E S E S E       2→1 and 2→3
    E V E S E O E       2→1

The companion JS file is a standalone finite certificate for the bounded seeds with unbounded widths. It does not assume the existence of an α row on arbitrary whole words.

## 2. Defect removal

For p≥2, define a left defect at the first site E=A_p. The A ranks are unchanged. On the B ranks and scores replace p−2 by −1. A right defect is the reversal-complement version using **nominal** color sizes and score maximum throughout. In particular at p=2 the right defect moves the extreme rank and score one step higher. In the table we use only p=2 defects, including both simultaneously. Cutoffs must be inside the nominal ranges and disjoint at opposite ends.

Insert H_c H_d between E and its old neighbor. For the old row shift A ranks up by d+2 and B by c+2; the old bare E is now the H_d site. The new starting E has rank A_p. Set

    H_c site B_{c−p}, head A_0, children B[0,c) except B_{c−p}, plus B_{c+p};
    H_d site A_{d+p+2}, head B_c, children A[1,d+1] except A_p.

Here c≥p and d≥p−1. Ranks fit: the shifted opposite color starts at c+1 and omits c+p. The new H_c star pays [0,c) and c+p; E-to-H_c pays c; H_d star pays [c+1,c+d+1] except c+p, plus c+d+p+2; the site-to-site edge pays c+d+2. These fill [0,c+d+2] and c+d+p+2, while old scores shift by c+d+4, losing their left defect. Any right defect is preserved. Reversal and complement give the corresponding right operation.

After the first such insertion, arbitrary further ones are possible at p=2 when c≥3: B_0 is a leaf at A_0, so move this single rank to −1. That creates exactly the needed left defect. More generally, for a repeat at p≥2 only B_{p−2} needs to be a leaf at A_0, which the insertion ensures if c≠2p−2. At p=1 the analogous ordinary insertion needs no preliminary defect: shift as above, use the same new-site formulas, and c+p=c+1 was already vacant. The new scores then simply cover [0,c+d+3].

Thus an ordinary left seed is used when adding zero pairs, a left-defective one for one or more pairs at p=2. The same convention applies independently at the right; p=1 always permits arbitrary pair additions. For the above table use the base word V=HH, O=HHH. In the cases E S E O E at 2→2 and E O E O E at 2→2, a right-only defective base is obtained from the left-only one on the reversed word E H H H E H E; for both defects the seed is E H E H H H E. For E V E O E at 2→1, use E V E S E and the p=1 terminal operation. The last line follows the same way. The verification loops at the end of the file give the required combinations.

## 3. Checking the finite rank certificates

Run `node bermond_full_02_runpump.js` with modern Node.js. A line w ld rd p q N means N width profiles were covered for word w, with 0/1 left and right defect flags and ports p,q. All 16 checks returned successfully: 3 profiles for each EHHE, 13 for each EHHHE and EHHEHE, 79 for the other rows. Here are details so the script need not be trusted as a search oracle.

In every bounded word exactly one head K has children on the short axis B; the n=1,2 or 3 other heads have children on the long axis A. The starting site is on side 0=A or 1=B. The search tries zero to three children at K (zero to two in EHHEHEHE). The final multiplicity at K can be any number ≥3 via an independently checkable cut, even for a seed using zero.

The rank list s gives B ranks in vertex creation order. The A vertices are read in physical rank order. A positive letter i is the i-th created A site or head, a negative letter −i a child of the i-th head on B. The distinct B ranks of their neighbors form the column stencil. End defects use the sorted modified ranks, not nominal positions. For every generated row, mixedAudit reconstructs the incidence lists, checks every rank and score by direct sorting against the required intervals with the stated replacements, checks ports, and tests the following two enlargements. The search itself merely proposes certificates.

1. At the cut y before B rank y, a new B column may be inserted as a child of K, shifting later B ranks. The old incidence at ranks x,z in A,B is checked for z<y iff x+z<rank(K)+y. Hence a new score slot opens exactly at rank(K)+y. Cuts stay outside the defective end bands, and protect any required B port.
2. At specified boundaries j between A columns a word of child-only columns can be inserted. The insertion stays outside all end defects and protects the A ports. The verifier directly recomputes all edge sums after *one* insertion and checks the resulting interval. This suffices for arbitrary repetitions and combinations. Indeed all columns before the boundary are unchanged, all later ones translate uniformly by the word length. Equivalently the running occupancy mask, with bit t marking a previously paid score at current boundary coordinate plus t, returns to the same value after the word. To see this without assuming the generator, fill any omitted low score by a permanent sentinel. The complement of the shifted suffix scores inside the enlarged score interval then gives precisely the old prefix translated at the boundary (and all lower positions filled). In particular the suffix, expressed relative to its origin, determines this mask uniquely. A missing top score, if any, translates with that suffix. Neighboring inserted words may therefore be taken independently, retaining their order by boundary.

For compatibility of the two enlargements, a loop before or at K requires *all* B ranks of preceding A columns and the inserted word to be below y; a loop after K requires every following rank and its own ranks to be at least y. These are the firstHigh and lastLow tests. When inserting before K the K score cut moves by the word length, as do subsequent scores; every inserted low column lies below the moved cut. When inserting after K neither K nor its score cut moves and all shifted columns lie at or above it. Hence the B cut remains valid, and may be grown last.

## 4. Infinite-width test

The profile and period tests gen, makeTable are the checks used in 04_nonnegative, originating in the lane 05 row scheme. A component of width 3 is fixed; larger ones are coded by 4 or 5 according to parity. Record all comparisons i<j, width(i)≤width(j). Sort the large indices by increasing width with ties broken by original index. Their minimum feasible vector is obtained greedily from 4 or 5, increasing each by twos until at least its predecessor, strictly greater if index order descends. Every actual vector is this minimum plus nonnegative combinations of the vectors adding 2 to one sorted suffix of large indices. The minimum never exceeds 5+2(n−1), so gen enumerates every profile.

For suffix coefficients 0,1,2,3 independently, check that the corresponding vector is a proposed row's base multiplicity plus a nonnegative combination of its loop vectors. For every coefficient 2 or 3 require twice the corresponding suffix vector also to be a combination of the *same* loops. The bounded cases now prove the full orthant, since each coefficient ≥2 is a 2 or 3 plus a nonnegative even number. The recursion I subtracts only componentwise affordable nonzero vectors and starts at zero. Its digit encoding uses a radix strictly larger than all target components. Thus every successful test yields a constructive row.

This is a local gluing lemma, not a completeness claim for the full grammar.
