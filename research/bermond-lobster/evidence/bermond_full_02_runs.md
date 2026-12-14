# Every pattern of adjacent heads, when every true width is at least three and bare sites are isolated

Use H_c for one spine site with one additional head, the head having c leaf children; E for a bare spine site. There are no other vertices. A run is a nonempty string of H's. Use S for a singleton run, V for any positive even length, O for any odd length at least three. In patterns written as lists of run types, exactly one E goes between each two runs, with no implicit E at either end.

**Theorem.** Every

    R₁ E R₂ E … E R_k,      k≥1,

where each R_i is any run, and all widths c are arbitrary independent integers ≥3, has an α-labeling.

This is not a complete solution of Bermond's conjecture. In particular the theorem makes no claim for arbitrary strings involving consecutive bare sites, more than one head at a site, or extra direct leaves. The proof is a finite certificate covering unbounded widths and arbitrarily long words. Run the companion file with modern Node.js and no dependencies. It includes the 04_outer templates, the 05 column principle and the end insertion from 02_runpump; their relevant proofs are included here. Only positive certificates are used: a search need not be complete, and absent table entries assert no impossibility.

## 1. Ranks and insertions

Assign consecutive ranks starting at zero separately on the two colors. Require the edge sums to be all the integers from zero through the order minus two. The labels are the first-color ranks and the total order minus one minus the second-color ranks. They indeed cover all labels with strict color separation, and the differences are the order minus one minus the scores.

The ports of a row are the first spine rank p and the last spine **corank** q (class maximum minus rank). Reversing the word and complementing both rank lists exchanges p and q. Concatenate rows at matching ports by shifting each new rank axis by the number of old ranks on that axis. Old scores stay unchanged, new scores shift by the old order, and the joining edge has score the old order minus one. The endpoint corank remains q at the new end. A lone E has ports 0→0.

A single H_c accepts p and returns c−p for 0≤p≤c: use the only opposite rank for its head. A pair H_c H_d passes each p=1,2,3 unchanged. The first site and second head have A ranks p,0; the second site and first head have B ranks d+1−p,d+1. Give remaining ranks to the corresponding child leaves. The bridge has sum d+1 and the head edges pay all other sums. Thus one may lengthen a naked terminal run by arbitrary pairs at these three ports. A run containing a width 3 in an odd position can also exchange ports 1 and 2 using that single site between pairs.

For a row beginning with E=A_p, p=1 or 2, use the following insertion. At p=1 use an ordinary row. At p=2 use a **defective** row: in the opposite rank list and the score set, replace 0 by −1, retaining nominal class sizes and maxima. Shift old A by d+2 and old B by c+2. Turn old E into H_d; immediately before it put a new E and H_c. Use

    E=A_p; H_c site B_{c−p}, head A_0,
           children B[0,c) except B_{c−p}, plus B_{c+p};
    H_d site A_{d+p+2}, head B_c, children A[1,d+1] except A_p.

At p=1 the new ranks simply fill the two low intervals. At p=2 the shifted old B has c+1 but omits c+2, exactly the exchange in the displayed list. The H_c edges pay [0,c) and c+p; its link to E pays c. The H_d edges pay [c+1,c+d+1] except c+p, plus c+d+p+2; the site-to-site edge pays c+d+2. This matches the shifted old scores, since for p=2 the old scores start at c+d+3 but omit c+d+4. The result is ordinary in both cases, preserving both ports. For a repeat at p=2 move the new B_0 leaf at A_0 to rank −1, which creates exactly the required defect: c≥3 ensures B_0 is a leaf. Consequently a leading E with p=1 allows any number of pairs immediately after it; at p=2 a defective seed allows any *positive* number. Reverse and complement for the trailing version. A p=1 insertion can be applied after an opposite defect has been removed.

## 2. Certifying rank rows

### The single-axis table d, and four-owner d4

In H E H … E H, with optional E at the left/right indicated by bits l,r, all H sites and children are on A. The opposite B consists of the heads and the E's. The verifier valid checks the B ranks in order (heads, then intervening E's, with exterior E ranks fixed by p,q), and the A word in increasing rank order. A positive letter j+1 denotes site j, a negative letter −j−1 a child of head j. Each letter pays its column index plus the B ranks of its neighbors.

For consecutive scores, maintain the mask of previously used scores at least the column index, measured from that index. At a column require its stencil disjoint from this mask and their union to contain 0. Take the union and shift it down one place. The final mask must be precisely 0,…,Bmax−1. This proves the rank and score property directly. A child-only word returning to the same mask may be inserted repeatedly; the verifier additionally requires insertions not to shift a specified initial A rank or final A corank. Multiple returning words are independent even at the same boundary. Codes 0–3 denote exact ports. A code 4 is used only for a free end: a fixed literal 4, where required by the generator, is also sufficient for that use.

### Mixed table sheet and the defective four-owner table D4R

One head K may have its children on the short axis B. The generator tries bases of zero to at most three children there. Every accepted row is checked by mixedAudit. The spine starts on A for side=0, B for side=1. B ranks are listed in vertex creation order, A vertices in increasing order with positive numbers for non-bundle vertices and negative numbers for the children at each other head in order. The verifier reconstructs ranks, incidences, scores and endpoints by direct sorting. In an initial defect the rank −1 replaces 0 opposite the initial E; the verifier likewise checks the replacement in the score set.

The B cut y grows K: for every old incidence at A,B ranks x,z check

    z<y   iff   x+z<rank(K)+y.

This opens exactly the score at rank(K)+y when a rank is inserted at y as a child of K. It also works for an arbitrary interval there. No port is moved and the cut avoids the low defect. The cut in scores is above 0 in a defective row: if the first E is on A the B cut is positive; otherwise rank(K) could be −1, but the required first B rank 2 forces y≥3.

The permitted A insertions are again words of children, with the end ranks protected. Here the verifier checks the **entire** score set after one insertion. For clarity, that check suffices for arbitrary simultaneous repetition. At cut j before an A column write Q for the polynomial of prefix scores, each score s contributing the monomial X^s; allow negative exponents. If r columns are inserted and their score polynomial in absolute coordinates is L, the identity is

    Q + L + X^r (T−Q) = T',

where T is the target and T' is extended by r at its top. Thus for any right suffix to which the insertion is applied, the prefix correction Q+L−X^r Q equals T'−X^r T, independent of the top endpoint of T, since the low boundary is fixed. Apply the insertions from right to left, with later insertions at the same cut considered part of the suffix. The A cut avoids low rank defects, so suffix ranks shift uniformly. For compatibility with K, a loop at or before K is allowed only with all preceding incidences and the loop below y on B; a loop after K is allowed only with the loop and all following incidences at least y. In the former case rank(K) increases by the loop length and the inserted incidences are below the moved score cut; in the latter case it stays fixed and all inserted incidences are at least the cut. The B cut is therefore still valid when used last.

For D4R there is no K or B growth; the verifier merely ignores that cut. The word is E H E H E H E H, with the first defect and ports 2→2. The reversed row therefore expands the final run with a trailing E at port 2 by any positive number of pairs. This is the crucial four-owner rule.

### All widths, not just sampled widths

For each tuple of n=1,…,4 varying widths (excluding K) encode 3 literally and all larger numbers by 4 or 5 according to parity. Record every comparison a_i≤a_j for i<j in order of increasing j−i and then i. This determines the increasing order of all large components, ties broken by position. Their minimum vector is obtained greedily from 4 or 5 by adding twos until nondecreasing, strictly increasing when the sorted index drops. Every realization is this minimum plus any nonnegative combination of vectors adding 2 to sorted suffixes of large components: the smallest admissible successive differences are 0,1,2 according to parity and tie order. The largest minimum is at most 5+2(n−1); hence gen and gen4 see every possible profile. The counts for n=1,…,4 are 3,13,79,633.

For n≤3, makeTable tests each tuple of suffix coefficients in {0,1,2,3}. It requires one row whose base grows to this vector by its loops and, for each coefficient ≥2, whose loops also realize twice the corresponding suffix vector. This covers all larger coefficients by increasing 2 or 3 by an arbitrary even number. For n=4, makeD4 uses a more restrictive check: one row must reach the minimum and realize every suffix vector. The finite membership recursion I subtracts only nonzero componentwise affordable loop vectors, accepting zero. Small radices do not conflate tuples: with n≤3 every target digit is below 29 (checked), and for n=4 the minimum digits are ≤11 and periods are 2; bases above 11 are discarded in that case. The scope of the test is sufficient, not necessary.


## 3. Lifting the tables to runs

This section explains every added mask beyond the raw tables. The four row arrays at a suffix use neither exterior E, only the right E, only the left E, or both, in that order. All short matrices refer to H as one site; in a mixed row the order of varying widths is the physical order of its H's with K omitted. The all and allOne calls check universal entries directly. Reversals below include rank complementation.

* **Singles.** V passes ports 1,2,3. A naked run may finish freely at input 1,2,3 by taking pairs and, for odd length, a last star; S also accepts 0. E S and E S E with input 1 have exit 0, and E S E also exit 2. For V and O use EHH and EHHH: input 1 or 2 with a free finish (ordinary and defective seeds for 2), also 1→0,2 for EHHH. EHHE and EHHHE give 1→2,3, also 1→1 for EHHE and 1→0 for EHHHE. Extend immediately after the leading E. These include all entries of fixed at length one and their reversals.
* **Pairs.** With both exterior E's we use 1→1 unless both runs are V: from E H E H E or E H E H H E, with p=1 insertions, and reversals. If the first run is odd, E followed by the pair has ports 1→1 when the second is S of width 3 or is O, and also 1→3 when the second is O. Use E H E H with second width 3, or D1=E H E H H H; extend after the first E and append pairs at the end. If the first run is odd and the second V, use E H E H H at 1→2. For S,V use also E H E H H at 0,2→1; H E H H at 0→1; E H E H H E at 2,3→1. An E before any two runs allows entrance 1 or 2 and a free end: E R E exchanges 1,2, then the remaining run can end freely.
* **Triples S S V and V S S.** For S S V, the profile of the two singletons and the first H in V is used in HEHEHH or EHEHEHH, with exit restricted to 1,2,3 for appended pairs. This includes the constant entries checked at EHEHEHH. For V S S use EHHEHEH and EHHEHEHE with entrance 1, varying the last H of V and both singletons; insert pairs immediately after E. EHHEHEHE at 1→1 also gives the reverse triple with its two exterior E's. When taking a reversed profile a recorded weak inequality can represent a tie: where codes coincide, the reversed lookup intersects both possible orders if the original comparison is weak. Two literal 3's remain equal.
* **Odd triples.** E H E H E H E at ports 1→2 gives the same row after enlarging the first run to O; use reversals too. With one O and two S, the O outermost, the extra 1→1 row with both exterior E's is the 04_outer lemma below.
* **Pure table use.** In everySingle, consecutive H's separated by E are lifted to runs provided that only the outside runs can be O, none V. An outer O without its exterior E may grow via naked pairs only at ports 1,2,3; with the E we allow only port 1 for the insertion here. If there is a single run and only one exterior E, simply insert all its pairs after that E, or at the mirrored end. The intersection over unknown widths allows any required representative. The single-axis four-owner table is used only without a leading E.

For the 04_outer lemma, the five rows in outerRows give E H_x H_d H_y E H_b E H_c E at ports 1→1. They are checked by mixedAudit, with d the independently growing bundle. Thus larger first odd runs are permitted by the p=1 insertion. In each row x,y can be raised arbitrarily to the required values by single-letter loops. The following establishes coverage in b,c (both ≥3 here). If b=2j and c≥j take row 1 with j copies of cbb. If b=2j+1 and c≥j+2 take row 2 with j copies of bcb. Otherwise c=2i+1 uses row 3 with i copies of ccb (b≥i+3), and c=2i uses row 4 with i copies of cbc (b≥i+2). The inequalities follow from c<j in the even case and c≤j+1 in the odd case. Remaining deficits are single letters. The fifth row for b=c=1 is not needed.

## 4. Making adjacent comparisons agree

Additional transitions retain some comparisons of hidden widths in the O's, rather than intersecting over all of them. For every actual input we must have at least one corresponding branch of the verifier. Inconsistent branches are harmless if still proved; a canceled branch needs justification.

For a directed adjacent pair ending in O, use profile k of a,b,c where a is the last width of the first run, and b,c the first and third widths of the O. In particular, when the ordering is reversed these positions are read from the reversed end. Function oc gives the following rows:

1. D0=H E H H H with naked ends, D1 with an added initial E. Keep exits 1,2,3; append pairs to the second run. If the first run is O, restrict the naked entrance to 1,2,3 for preceding pairs; with the initial E use entrance 1 for ordinary insertion or entrance 2 with the defective E H E H H H table d2. With first run S, no such restriction is needed and no defective insertion is made there.
2. With just the final E, hs0=H E H H H E allows output 1 by the end insertion. Output 2 is permitted if the reversed defective hsR=E H H H E H also supplies it. This handles the zero and positive numbers of extra pairs. The reverse compatibility test reverseKeys reverses every comparison, allowing a tie only when both tests say ≤ and the two codes coincide. For O as the first run the naked entrance again must be in 1,2,3.

Function couple tries profiles as follows.

* For O,O use both directions. The overlapping entries of k and the reverse profile are the adjoining two widths in reverse order; check their codes and comparison, allowing equality. Other correlations are not required. For the last O alone, also retain EHHH at the first and third widths with outputs 1,2,3 followed by pairs. Field F[4] is here repurposed as the flag for a naked 1↔2 exchange when one of those two widths is 3.
* For S,O or O,S read from the S end. Keep every k with the given S code. Also allow the ordinary two-owner d rows with widths a,b, using the first site of O and extending at the naked 1,2,3 or exterior-E 1 end. Reverse the arrays in the O,S case. For S,O keep the same 1↔2 flag if b=3. In both directions the marker retained is the code of b and the comparison a≤b.
* For each fixed marker it is enough to keep componentwise minimal arrays and flag contributions. All further tests at that step use only the marker, and later comparisons use only the saved marker or its extension below. Thus a discarded branch has a retained branch with no more possible outputs and the same comparison information.

In triple, for O S S the preceding O,S marker gives the code for the last width of O; if the first singleton was greater, this forces the forward comparison to be true. Otherwise the forward comparison may be either (allowing ties). For S S O the new S,O marker gives the first width of O and the exact second comparison. Keep all compatible three-owner profiles, applying the single-axis table and the appropriate naked or exterior-E restrictions from §3. In O S S save this complete three-owner profile as the next marker.

In four, for O S S S or O S S O the saved profile supplies the first three entries and their comparisons. For S S S O or O S S O the current S S O triple does the same at the right. Intersect the allowed table masks over the compatible four-owner profiles. An empty list of profiles excludes that branch; it cannot exclude the actual one, since the actual four widths always provide a witness. Finally in O S S O and S S S O, if **all** compatible reversed profiles have the defective D4R row, add 2→2 without a leading E and with a trailing E. To see this, use the last H of the left run and first H of the right run, three separators and the final E. The last run is O, so use the reversed defect to add at least one pair before the final E. Extra pairs at the naked entrance pass 2 unchanged. This entry is not asserted for four arbitrary singleton widths.

These tests use only the comparisons specified. For example the O at the start of O S S O is represented by its last width in both the triple and the four-owner row. Ties in the reversed four-owner test are handled as in reverseKeys. Forgetting unshared correlations may weaken the certificate, not strengthen it: each actual chain admits its own coherent choices, or smaller arrays with the very same retained comparison data.


## 5. Finite induction on the run word

After each run i compute A_i, the set of output coranks after that run, and B_i, the analogous set after additionally taking its next E (or a hypothetical E when testing a possible continuation). Only bits 0,1,2,3 can pass to the next row. A bit 4 may also certify a free final end; discard it after testing that the run word can terminate. The initialization has only B₀, a special mask 32 accepting any first port, including the free initial port. There is no A₀, hence no leading E is assumed.

Specifically before processing i, keep the last up to seven entries of

    B₀,A₁,B₁,…,A_{i−1},B_{i−1}.

Compile the rows of §§2–4 for each suffix of j+1 runs ending at i (0≤j≤3). With x=0 or 1 denoting a leading E and y=0 or 1 a trailing E, the input mask needed is the one 2j+x positions before the latest retained entry, if present: it is B_{i−j−1} for x=0 and A_{i−j−1} for x=1. For each input port in that mask OR in its output mask, to A_i when y=0 and B_i when y=1. This is the function act. When A_i contains 0 include 0 in B_i also by a bare site. All these possibilities come from genuine concatenations. A nonempty A_i suffices for the current word. Then append the two ordinary masks with only bits 0 through 3, dropping the oldest two entries if needed.

The alphabet of run descriptions is finite. Retain the last up to three runs; V,O are letters, a singleton width of 3 is literal, a singleton width greater than 3 has code 20+2j+parity, where j is the zero-based ordinal among the retained large singleton widths in increasing order, ties earlier first. Function extend inserts either parity in every possible position of this order or appends one of V,O,3; function norm reranks after dropping the oldest if necessary. This includes every actual continuation. The comparison markers of §4 are retained as indicated there.

The graph is closed by a queue, retaining an antichain for each word description, marker and flag for the initial sentinel. Before seven entries, the descriptor length determines the mask-list length, and thereafter the length is always seven. The newest at most six entries are represented in 24 bits and the oldest entry separately; the verifier checks the packing identity. At fixed descriptor and marker the transition choices are independent of the masks, and the operations on masks are monotone by inclusion. Thus if one state has a subset of the masks of another componentwise, only the smaller (harder) state is needed. This is the comparison in push; a removed state not yet processed is skipped. All states are finite and the union of upward closures of retained sets strictly increases with each successful push. It follows by induction that a failed termination of any actual finite word would imply a failed termination in a branch of this check.

Running

    node bermond_full_02_runs.js

recomputes the local certificates and ends with

    local certificates checked
    [ 'OK', 27427, 645493, 711, 378 ]

respectively the number enqueued including initial and subsequently dominated states, transitions from live states, distinct antichain keys, and distinct compiled transition programs. No step had an empty A_i. This proves the stated theorem.
