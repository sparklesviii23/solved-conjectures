# Separating a heaviest contact

**Exploratory floating-point work at 3/4.** Four checks below did not produce an unrestricted proof. They neither certify a ceiling for these methods nor exhibit a physical counterexample. Retain the [29/40 result](../qutrit-joint-envelope/Result.md).

## 1. Mixed polynomial check

Use the [trace classes](../qutrit-cost-colors/Result.md). For each unordered color pattern, symmetrize the polynomial matrices only over permutations preserving the colors. Include nonnegative scalar sums of squares times each trace difference \(s_i-(l_i/h_j)s_j\) where the class intervals are \([l_i,h_i]\). Use a Gram matrix search and linear-program separation for the pair bounds, as in the 29/40 search.

Fixing the sampled coefficients did not work. The degree-eight [test](../qutrit-trace-sos/c8.log) reported apparent infeasibility and the degree-ten [test](../qutrit-trace-sos/c10.log) encountered numerical errors. The degree-eight [joint search](../qutrit-trace-sos/j8.log) lost its margin after 12 updates. Row selection, floating-point rank decisions and inaccurate solves all preclude rigorous conclusions.

## 2. Deleting pairs containing the normal label

Use the notation of the 29/40 proof with normalized mean one. For each unordered pair use a fixed upper estimate Q on the minimum plane cost times \(1-x\), using the same estimate throughout. Define
\[
 P_i=\alpha s_i+\tfrac32\sum_{j\ne i}p_j(\alpha(1-x_{ij})s_j-Q_{ij}),
 \qquad U=\sum_i p_iP_i=2\alpha-3\sum_{i<j}p_ip_jQ_{ij}.
\]
This P is a scalar score, distinct from the ray projector. With label i always assigned to the remaining normal, the total estimated score is \(U-vs_i/3\). Conditional on i first, it is \(P_i-(1/2-\alpha)s_i\) because the normal has mean half the complementary projector. Remove every pair containing i, accounting for both orders. Under strict separation the remaining estimated score satisfies
\[
 U-vs_i/3-2p_i(P_i-(1/2-\alpha)s_i)\le 0.
\]
Thus a lower endpoint on U gives a further row constraint, while an upper endpoint gives a constraint on the total plane estimate. In this [scan](../qutrit-pair-deletion/study.log) of point values, m=.4 and both .08 and .09 lost their margins. Positive trial values still had unresolved triple violations. These are sample points, with no interval claim.

## 3. Marking one maximal weight

Mark a label of probability r and trace s0. All other probabilities are at most r, ties allowed. The sum of q over marked partners is r for ordinary labels and zero at the marked label. Include this as a separate moment at each node and fix total marked mass to r. There is no marked-marked edge. There are just two triple patterns, unmarked and singly marked. Keep separate coefficients for both orders of a mixed edge. On an unmarked edge, allow the final ten scalar or two-label terms to have extra coefficients when the third index is marked. They then sum to r times the term, with third trace s0. The terms linear in L must still be shared across the third index.

* Simply capping the largest weight [failed near .12](cap.log). Marking a contact with r=.2 and s0=m=.4 gave a [sampled margin](p.log) near +.00640, retaining [+.00613](testp.log) in the finer pair LP. The triple residual still exceeded tolerance. A [short weight sweep](sweep.log) used only five exchange iterations.
* At r=.17, m=.4, the [s0=.59 case](m.59.log) lost the sampled margin. The [s0=1 case](m1.0.log) was unresolved. At r=.2 and s0=.4 the degree-eight [Gram search](h8.log) lost its margin. The finite grid uses a small floating offset to mark a possible tie.
* At each pivot we also added kernels positive semidefinite in its two neighbors, using products of projection inner products and the cost contractions of YZ, YXZ and their difference, where X is the pivot. In the distinct sum the missing equal-neighbor term is charged back as a negative diagonal. The [120 added directions](../qutrit-conditional-squares/q.log) did not yield a positive margin at m=.4.

## Replay

From this directory use Python with NumPy, SciPy, highspy and Clarabel. The saved p.npz is a diagnostic coefficient vector, with no certificate status.

~~~sh
export PYTHONPATH=../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
(cd ../qutrit-trace-sos && python bench.py 6 8 10 && python conecheck.py 8 && python conecheck.py 10 && SAVE=trial python joint.py 8 .4 6 50 .85)
(cd ../qutrit-pair-deletion && sh study.sh)
sh cap.sh
sh loop.sh
SAVE=trial python heavy.py .2 .4 .4 5 418 12
SAVE=m.59 python heavy.py .17 .59 .4 5 418 9
SAVE=m1.0 python heavy.py .17 1.0 .4 5 418 9
python testgrid.py p .2 .4 .4 5 6 8
SAVE=h8 python heavygram.py .2 .4 .4 5 8 25
(cd ../qutrit-conditional-squares && SAVE=q python squares.py .4 6 15)
~~~
