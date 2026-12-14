# A bounded local reduction for arbitrary short clusters among two long phases

A transfer result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. It uses the four-color scalar \(F=P(q,1)\) alone. Dependencies: dec14-caterpillar-duophase.md §§1–4 and dec14-caterpillar-duoends.md §1. The conclusion is a reduction, not the full inverse with arbitrary clusters.

Describe a caterpillar by the canonical word of pendant counts \(\ell_i\). Select \(r\ge1\) **maximal** runs of letters 0 or 1, called the long runs. A folded word W is the part before the first long run, between two consecutive selected runs, or after the last; the right end is read backwards. Let \(s,t\in\{0,1\}\) be the adjacent phases, with s used for a single neighboring phase at an end. A folded interior may be empty only if \(s\ne t\); if nonempty its first and last letters must differ from s and t respectively. A folded end is either empty with \(s=1\), or starts with a positive letter and ends with one not equal to s.

Call the following folded motifs neutral:

* At an end: empty with adjacent phase 1, or a single 1 with adjacent phase 0.
* In the interior: empty with distinct adjacent phases; \(11\) with both adjacent phases 0; \(00\) with both adjacent phases 1; \(22\) with both adjacent phases 1.

Give a nonneutral motif W cost \(m+L\), m the number of sites, L the sum of its letters. Let k be the total nonneutral cost, allowing arbitrary nonnegative letters and arbitrary cluster shape on the target.

**Reduction.** For a sufficiently large absolute C, if every selected length is greater than
\[
                            \exp(C(r+k)^2)
\]
then every rival with the same F admits a selection of long runs with

1. total nonneutral cost \(O(k)\);
2. the count of **each** neutral motif differing from the corresponding target count by \(O(k)\), counting the two orientations of a direct phase change together;
3. hence \(r'=r+O(k)\) surviving long runs, with each length large enough for the grouped identities of duophase §4.

The constants in these O bounds are absolute, independent of r. In particular k=0 gives exact neutral counts and no other motifs, including the three types of length-two markers above; this includes arbitrary numbers and orders of adjacent two-site clusters on the target. For fixed k the inventory of possible local motifs is finite even as the number of long stretches tends to infinity. For item 1 one can take \(k'\le 10000k\). If only items 1 and 2 are needed, an exponential threshold \(\exp(C(r+k^2))\) suffices.

## Proof

As in duophase §1 the scalar determines the two charges, and the energy bounds
\[
 \sum(b_i-1)(b_i-2)+\sum(b_{i+1}-b_i)^2
\]
on the rival by \(O(r+k^2)\). Indeed each neutral word has bounded size, and the remaining target letters have total size at most k, so their quadratic charges and incident squared differences contribute \(O(k^2+k)\). Initially the rival can have \(O(r+k^2)\) maximal 0 or 1 runs and its letters exceeding one sum to \(O(r+k^2)\). Start the folding budget at \(\exp(C_0(r+k)^2)\), increasing \(C_0\) enough to dominate these exceptional charges and the grouping bound used at the end. Fold any sufficiently short single rival maximal run, in the sense of duophase §1, until all remaining runs exceed an absolute multiple of the current budget. As there are \(O(r+k^2)\) folds the threshold in the statement suffices. For the ungrouped version start with a sufficiently large multiple of \(r+k^2\). At least one rival run survives by total length.

The normalized projected products agree as algebraic functions, hence on all four branch choices PP, PD, DP, DD. The proof is exactly the norm estimate of duophase §1, since the target's exact folded sites and exceptional leaf factors are \(O(r+k)\) in all. Use the additive grade
\[
                   G=o_{DP}+o_{PD}+15o_{PP}+o_{DD}/3.
\]
By duoends §1 the grade is zero exactly for the listed neutral motifs, and is strictly negative for every other choice. All orders are in \(\frac14\mathbb Z\), so strict negativity implies \(-G\ge1/12\).

For completeness, on a nonneutral motif
\[
                         (m+L)/100\ \le -G \le 64(m+L).           \tag{A}
\]
Here \(m\ge1\). For the upper bound, each branch site cost is nonnegative, the order of the charge denominator is at most \(3(m+L)\), and the components \(z_s v_s\) have order at least \(-1/4\); sum these lower bounds for the four orders with their weights. For the lower bound put \(N=-G\). On an interior of length \(m\ge3\), duophase §2 gives \(o_{DD}\le-3(m-2)/2\) by alternating colors 1,2, and duoends §1 gives
\[
                    G\le 16o_{PP}-2(m-2)+2.
\]
On an end of length at least two the analogous bound is \(G\le16o_{PP}-2(m-1)\). Since \(o_{PP}\le0\), in all cases \(m\le3+N/2\); if \(m=3\) and the motif is interior one even has \(N\ge2/3\) by the integral DD bound. For all motifs \(16o_{PP}\ge-N-4\) by the same inequalities and the explicit length-one and two computations of duophase §3, duoends §1. Also \(o_{PP}\le m-L/2\) by evaluating a path alternating colors 1 and 2, since their summed cost along that path is at most \(3m/2\), the denominator has order \((m+L)/2\), and the attached endpoint-vector orders at 1,2 are nonpositive. Hence \(m+L\le3m+(N+4)/8\). For \(m\le2\) this is at most \(100N\) by \(N\ge1/12\); for \(m\ge3\) the preceding stronger estimates suffice (for \(m\ge4\) use \(N\ge2m-6\)). This proves (A), and additivity gives \(k'\le6400 k\).

Each nonneutral motif has PP, DP, DD orders bounded in magnitude by \(O(m+L)\): for the upper side use \(G\le0\) and the individual lower bounds in the proof of (A). Its leading PP and DD magnitudes have absolute logarithms \(O(m+L)\). Indeed on PP there is no cancellation, and on DD the leading terms after removing the extreme letters are of one sign by duophase §2. There are at most \(4^m\) color paths, their nonzero site leading coefficients have magnitude one, each extreme multiplier from (1) in that note has magnitude between 1 and \(O(m+L+1)\), and the charge prefactors are powers of fixed nonzero constants with exponents \(O(m+L)\). Shorter motifs use the explicit formulas there, including the exceptional singleton end. Thus all these additive statistics may be compared on the neutral portions with error \(O(k)\).

The DD order is three for the singleton end, zero for every other neutral type. This fixes its count up to \(O(k)\), and hence that of the other end. Subtract all end contributions. PP order \(-1/4\) for a direct transition versus zero for the other neutral interiors determines the number of direct transitions within that error. Next use log DD magnitude \(\log(2/3)\) for the \(00\) marker, zero for the other two markers; log PP magnitude \(\log3\) for the \(22\) marker, zero for \(11\); finally DP order four for the \(11\) marker. This proves item 2 including exact equality when \(k=0\).

Now both words have \(O(r+k)\) runs and \(O(r+k)\) total folded sites and leaf factors. The expansion uses the same summands as in duophase §4 with the appropriate fixed folded matrix at each join, and the corresponding linear functional at each end. The two unexpanded words need not have equal long phase totals; the difference in each such total is \(O(r+k)\) by common global charges and the bound on the folded portion. Thus the same Wronskian argument applies, averaging conjugates using **bounded**, instead of zero, sums within each phase of exponent differences. Include the prescribed actual differences of long phase totals on the right-hand side of the linear system, so the two direction totals for each phase are equal in the recession cone. The Cramer bound is then \(\exp(O((r+k)^2))\), smaller than all retained lengths if \(C_0\) was sufficiently large. This proves item 3.

No assertion that the general grouped inverse for arbitrary short words is injective is needed in this reduction.
