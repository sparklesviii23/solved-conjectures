# Three odd runs with a singleton middle run and at least one longer outer run

Use E for a bare site, H_c for a site with one extra neighbor (the head) and c further leaf children of the head. H with no subscript permits any c≥1 independently. A zero subscript means one direct leaf, not a bare site.

**Claim.** For any positive odd r,s with max(r,s)≥3 and any b≥0, E H^r E H_b E H^s E has an α row 1→1. This simplifies and strengthens 04_virtual. The row convention and two-site pump are those in 04_runs. The insertion argument uses the 05 mask method with the independent-axis cut as in 02_mix.

Reverse the word if necessary so r≥3; reversing the order and complementing ranks in both colors preserves 1→1. By the pump it suffices to give the following row:

    E H_x H_d H_y E H_b E H_c E   with x,y,c≥1 and d,b≥0.

Start in A. A rank and B rank are each independent intervals from zero. Scores on edges are sums of the two ranks; they must be precisely 0 through the order minus 2. First use d=0. The A spine ranks in order are 1,r,s,t,7 (here r,s are ranks, not lengths of runs). The A heads at H_x,H_y,H_b,H_c have ranks u,v,f,g, respectively. Read B vertices in increasing rank order. The four B spine vertices are X,Y,Z,W in occurrence order on the spine, K is the B head attached to A rank r, and x,y,b,c denote leaf children of u,v,f,g respectively. Thus a column of each type has the following A neighbors:

    X:{1,r,u} Y:{r,s,v} Z:{s,t,f} W:{t,7,g} K:{r}
    x:{u} y:{v} b:{f} c:{g}.

The table gives the seven digits rstuvfg, cut h, base B word, and insertions. Each j:p permits any number of copies of the word p just before the original zero-based position j, including the end.

    3460258 2 XKxYZW 5:cbb 3:y 6:c 0:x
    2580436 3 XYKcbZcyW 0:x 8:c 5:bcb 3:y
    2430685 3 XYKWcbbbZ 9:b 5:y 0:x 6:ccb
    3460285 2 XKxYWbybZ 9:b 7:cbc 3:y 0:x
    2560438 3 XYKcZbW 3:y 0:x

**Finite checks.** The listed A ranks together with 1 and 7 are 0 through 8. Every special B vertex occurs once. Starting with M empty, for each B column let S be the listed neighbor set, check disjointness from M and 0 in the union, and replace M by the union minus 0 with every element decreased by one. Each row ends in {0,…,7}. All 18 insertions return to the same M at their specified positions. Hence any repetitions preserve the required scores: before column j all lower scores are filled, M is the set of already used scores at least j with j subtracted.

Let k be the B rank of K. On every base edge (i,t) with i in A and t in B check

    i<h iff i+t<h+k.

For a listed insertion at j≤k, all incidences in the prefix strictly before j and the insertion have A ranks <h. For an insertion at j>k, all incidences in the suffix from j and the insertion have A ranks ≥h. These checks preserve the equivalence under repetitions. Indeed before K only the earlier columns fail to move together with K and their sums remain below the increased threshold. After K only later columns shift and their sums stay above it. Inserted letters lie strictly on the corresponding side of both cuts. These finite checks are implemented in proof() in the companion.

Consequently raising all A ranks from h onward by d and inserting the d children of K at h,…,h+d−1 fills exactly the opened interval of scores. Since 1<h≤7 the ports remain 1→1.

**Coverage.** x and y are unrestricted positive in each row by single-letter insertions. The following selection accounts for all b≥0,c≥1 without search; all remaining deficits are single letters.

* b=c=1: row 5.
* b=2k and c≥k: row 1 with k copies of cbb.
* b=2k+1 and c≥k+2: row 2 with k copies of bcb.
* Otherwise, if c=2j+1 take row 3 with j copies of ccb, requiring b≥j+3. If c=2j take row 4 with j copies of cbc, requiring b≥j+2. To check these bounds, for even b the remaining case has k>c. For odd b, c≤k+1 and k≥1 because b=c=1 was removed. Thus for odd c one has j≤k/2 and 2k+1≥j+3 (also at k=1 since j=0); for even c one has j≤(k+1)/2 and 2k+1≥j+2.

Apply 04_runs §2 at the first and last E, retaining the required innermost H in each outer run. This proves the claim. In particular it does not settle two singleton outer runs with a singleton middle run: for three odd widths an equal-port 1→1 α row there is impossible. Indeed A has 7 vertices, endpoints of ranks 1 and 5, the other two bare sites have degree 2, and all three heads have even degree. Thus the sum of A contributions to scores is even, and the B contribution differs by an even number from the sum of all B ranks. If N is the B size, the required difference of sums would be 6N+15, which is odd. This only rules out the indicated port choice.

**Replay.** Run python3 bermond_full_04_outer.py with assertions. The finite proof checks have 5 rows and 18 insertions. Separately 30,000 expanded examples check all 4,801,079 edge sums.
