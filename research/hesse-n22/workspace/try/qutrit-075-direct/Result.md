# Unrestricted qutrit projective simulation at 3/4

**The unrestricted bound at \(3/4\) remains open.** The four branches survived the targeted search. This run proves a directional inequality that passes anisotropic Hesse and gives a two-sided minimax certificate on the hardest frame in the strict-region search. The project's unrestricted certified floor remains \(177/250=0.708\). [Earlier unrestricted result](../qutrit-075/Result.md)

## Adversarial search and exact replays

The search made 8,266 nine-contact evaluations, including repeated seeds. In 6,651 evaluations the fitted costs satisfied all the requested scalar restrictions. Across the full search, volume-polar failed in 311 evaluations. The optimized conditional pair with a fixed default passed in every one. These are numerical counts. No tuple certified to defeat B1–B4 was found. The separate Weyl search used 5,898 objective evaluations. [Search data and scoring](search/Search.md) · [Weyl search](fixture/wh_search.py)

Surplus below means **allowed cost minus actual cost**, with \(\sum c_i s_i=3\). The following are rigorous results for rational physical tuples constructed from the saved inputs.

| Fixture | B1 surplus | Best fixed-default B2 surplus |
| --- | ---: | ---: |
| Hardest strict-region search frame, saved costs | \([0.01000197,0.01000215]\) | \([0.01000205,0.01000206]\) |
| Heterogeneous search, one eligible low-pole label | \([0.00862571,0.00862588]\) | \([0.00862574,0.00862575]\) |
| Search targeting B1 failure | \([-0.06491539,-0.06491521]\) | \([0.53433748,0.53433749]\) |
| Weyl-seeded, rationalized frame | \([0.02022169,0.02022170]\) | \([-0.03564266,-0.03564265]\) |

On the Weyl-seeded rays each conditional leakage operator is bounded above by \((1551/20000)Q_i<Q_i/12\). Thus B1 passes for arbitrary complementary costs and traces there. On the rationalized B1-failure tuple both B2 and a verified pinching axis pass. [Exact replay transcript](replay.txt)

**Worst over all costs on the hardest strict-region frame.** Keeping just its nine rational contact rays, allowing arbitrary cost traces and orientations, and using only B1 and optimized B2, the infimum of the better surplus lies in **\([0.005706378,0.00571280]\)**. The lower bound is one rational mixture valid simultaneously for all costs. The upper bound uses a separate physical tuple on the identical rays. Its costs were optimized without the search's scalar cutoffs. The mixture continues to pass for every physical contact tuple whose matched rays lie within projector operator distance \(150873/50000000=0.00301746\) of those rays. Separate positive-radius certificates cover two other saved geometries. [Fixed-frame minimax theorem and radius proof](Fixed-frame.md) · [Exact mixture](fixture/minimax_lower.json) · [Upper-bound tuple](fixture/minimax_upper.json)

## Coupling directional loss to pair failure

Write \(K_i\) for the leakage **conditional on inclusion**. B1 fails precisely when \(\sum c_i\operatorname{tr}(A_iK_i)>1/4\). In the previously certified weighted-polar profile the conditional trace obeys \(\operatorname{tr}K_i\le2(1-7577/10000)/3\). It is half the trace that controls an isotropic unit-trace cost. Put \(\mu_i=c_i s_i/3\), \(\alpha_i=1-2e_i\), \(d_i=\lambda_{\max}(K_i)-\lambda_{\min}(K_i)\) on the complement, and \(r_i\) the squared overlap of the dominant cost and leakage eigenrays there. Diagonalizing both two-dimensional blocks gives the following necessary condition for B1 failure:
\[
 \sum_i\mu_i\alpha_i d_i(2r_i-1)>
 \tfrac16-\sum_i\mu_i\operatorname{tr}K_i\ \ge\ 77/15000.
\]
Degenerate eigenvalues contribute zero to the alignment term. The restriction is on a weighted sum across labels.

A new per-triple upper bound uses three overlaps, the Gram determinant and the two pair costs involving the selected label, with its trace and complementary determinant. Its affine variant uses the very same pair-cost variables as B2. On the archived \(e_i=79/200\) Hesse tuple the directional bound is **below \(747/10000\) at every label**; its affine version is below \(3/40\). Both clear \(1/12\). A five-ray exact example checks the indirect contribution through a third ray. [Directional bound and affine coupling](coupling/Coupling.md)

The strengthened reducing-line test uses the certified qutrit-only floor \(h=793253/10^6\). At \(S=\sum c_i s_i=3\) it passes when \(J(F)\le43253/1586506\) for some axis. Reweighting the flag gives the frame-only exclusion **\(\max_i c_i\ge992831/10^6\)** together with the elementary binary test. The pure-pole argument now includes weighted triple tests and a test using top-cost rays as candidate axes. [Exact conditions and proofs](blocks/Blocks.md)

## Remaining quantifier

For a physical frame and costs outside the earlier certified gates, a baseline portfolio failure would require **all** of the following on that same tuple:

1. The true volume loss exceeds \(1/4\), hence the weighted alignment inequality above holds.
2. The surplus for every pivot and every fixed default is strictly negative, using the optimized plane axes and the retained normal term. The finite fixed-frame SDP in the proof note tests the B1/B2 part over all costs.
3. Every axis has \(J(F)>(h-3/4)S/(6h)\) for the strengthened un-reweighted pinching gate. A surviving tuple also fails the reweighted and binary sufficient tests and has \(\max c_i<992831/10^6\).
4. Every eligible conditioned low-pole subframe fails its \(3/4\) test. The additional actual-cost tests must fail as well. On heterogeneous tuples the maximum and minimum secondary spectral fractions may come from different labels.

More explicitly, the baseline B4 failure condition on every nonempty chosen subset \(G\) is
\[
 (1-2e_G)^2\,\frac{16 k_G(k_G+8)}{21(k_G+2)^2}< (3/4+e_G)^2,\qquad e_G=\max_{i\in G}e_i .
\]
Here \(k_G\) is the best condition ratio of the selected auxiliary frame on the complements of the dominant cost rays; set \(k_G=0\) if no positive definite sum exists. At \(e_G=1/2\) the inequality holds automatically. The previous gates further require \(m>1953/10000\), \(\sum_i\mu_i\alpha_i>77/2423\), \(\max_i e_i>e_*\), and \(\min_i e_i<23/48\), with \(e_*=(4/\sqrt{21}-3/4)/(1+8/\sqrt{21})\). Joint trace/anisotropy and rotated-Hesse exclusions still apply.

This gives exact inequalities defining the remaining test, together with certified exclusions. The nonemptiness of their intersection and the worst four-branch margin over **all** frames are undetermined. A proof that this intersection is empty would settle the requested lower bound. A tuple in the intersection would defeat the portfolio and would still require a global labeled-basis test to disprove the physical bound. [Baseline scalar gates](../qutrit-075/Result.md) · [Subset and axial predicates](blocks/Blocks.md)

## Reproduce

Run from any empty directory using the absolute path to the [standalone verifier](verify_075_direct.pyz):

~~~sh
python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-075-direct/verify_075_direct.pyz"
~~~

The archive includes the qutrit reducing-line data, rational mixtures, physical tuples, and arithmetic routines. Search and fitting use separate numerical tools. [Isolated replay](replay.txt)
