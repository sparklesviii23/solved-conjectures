# Three quarters when every contact trace is at least 70 percent of the mean

**Exact computer-assisted result.** For a system of at most nine qutrit rank-one contacts \(P_i\) with probabilities resolving \(\sum_i p_i P_i=I/3\), let \(A_i\succeq 0\), \(A_iP_i=0\) and \(s_i=\operatorname{tr}A_i\). Put \(M=\sum_i p_i s_i\). If \(\min_i s_i\ge 7M/10\), there is a basis of projectors \(R_b\) and an assignment of labels \(j_b\), allowing repetition, such that
\[
 \sum_b [s_{j_b}/12-\operatorname{tr}(A_{j_b}R_b)]\ge0 .
\]
This covers arbitrary contact weights. It improves the [previous 4/5 cutoff](../qutrit-three-weights/Result.md). Together with the [lower range](../qutrit-anchor-cover/Result.md) it forces a strict separator at 3/4 to have \(4/13<\min_i s_i/M<7/10\). The restriction is on the dual costs.

## Exact replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify_extra.py" "$D/e70.gz"
python3 -IS "$D/audit_extra.py" "$D/e70.gz"
~~~

The [integer data](e70.gz) give [net](replay70.log) \(1928449420100937/4925812092436480>0.391\) in certificate units. [Additional checks](audit70.log) show zero cancellation residual on the two rational frames, and reject four mutations.

## Proof

A zero cost gives a winning constant assignment. Otherwise suppose all basis scores are strictly negative. Rescale to \(M=1\) and pad with zero weights as in the [contact proof](../qutrit-three-weights/Result.md). At \(V=3/4\) the binary tests give \(s_i\le10s_j\), so in particular \((7/10)M\le s_i\le10M\). Take the three-weight construction with trace interval enabled, degree choices 10, 8, 6, and the [quartic extension](../qutrit-weight-four/Result.md) with its extra degree-six families. For this version the four extra conditional lists include the centered cost trace terms, and the extra row list includes all six terms. All scalar lower and upper tests use \(s_i-(7/10)M\) and \(10M-s_i\). Capacity terms can also be contracted against M. This is implemented by [verify4.py](../qutrit-weight-four/verify4.py) and [verify3.py](../qutrit-three-weights/verify3.py).

The [additional coefficients](verify_extra.py) come first. In the notation of Section 2 of the three-weight proof, for each fixed ordered pair the four quantities
\[
 M\operatorname{tr}(XL),\quad M\operatorname{tr}(YL),\quad M\operatorname{Re}\operatorname{tr}(XYL),\quad Md
\]
sum to zero over the remaining seven choices. Indeed \(\sum_k u_k P_k=3I,\ \sum_k u_k=9\), where \(u_i=9p_i\). Use the first three in the order shown multiplied by \(r^h\), \(h=0,1,2\), followed by the last multiplied by \(r^h,\ h=0,1,2,3\). Repeat this list with the eight multipliers
\[
 1,\ u,\ v,\ uv,\ u^2,\ v^2,\ u^2v,\ uv^2.
\]
These 104 entries precede the 333 quartic coefficients. Their sum vanishes after summing all six orders over all 84 triples. The global right side remains \(84\delta M\). No additional weight powers occur. Use the same positive Gram blocks, ternary corrections, projected error terms and ten monomial charges, including the scalar M charge, as in the linked proofs. Their total is strictly smaller than \(84\delta\) by the displayed rational net. This contradicts strict loss and proves the claim.

## Numerical diagnostics

The [search](e.75-.70-10.log) stopped when a later factorization failed. It returned its best earlier iterate, which was rounded and then checked independently. Neither the solver status nor the residual estimate serves as evidence of exact positivity. The [initial test](base.log) at m=.4 and the [scan](scan.log) also include failed fits. The streamed [degree-five level-two trial](../qutrit-gram-stream/level2.log) finished and did not give .74.

Other floating-point attempts at .75 used the same frame identity in different ways. [One average cost](../qutrit-average-cost/cost.log) and [both averages](../qutrit-average-cost/both.log) introduce traceless parts of \(\sum p_i A_i,\ \sum p_i s_iP_i\). Conditional sums over seven slots now use these matrices. Semidefinite bounds follow from \(0\preceq A_i\preceq s_i(I-P_i)\). Both trials lost their objectives at m=.4. A [marked quartic search](../qutrit-marked-quartic/mid.log) marks one minimum at weight .17, and a [maximum weight search](../qutrit-maximum-mark/high.log) marks a heaviest contact of normalized weight 1.6 with unknown trace. Each uses a weighted Gram test on the 56 triples missing the mark and a separate test on the 28 triples containing it. A pair term may be transferred between the two tests with coefficients 1 and −6 since an ordinary pair has six ordinary and one marked completion. These two attempts did not give certificates. No negative solver result rules out another proof.

## Numerical replay

In a scratch copy with NumPy, SciPy, highspy and Clarabel use the following commands. The scatter helper is for macOS. Omit the compiler command and the DYLIB settings on other platforms.

~~~sh
export PYTHONPATH=../qutrit-marked-quartic:../qutrit-marked-cost:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
TOP=.4 SAVE=base python extra.py .75 .4 12 8 6
sh scan.sh
TOP=1 python pack.py e.75-.70-10.npz gen70.gz .75 .70 10 8 6
(cd ../qutrit-gram-stream && Q5=1 LEVEL=2 IT=95 TOL=1e-10 SAVE=level2 python run.py 2 0 .74 .4 10 8 6 2)
(cd ../qutrit-average-cost && TOP=.4 SAVE=cost MEAN=4 python mean.py .75 .4 10 8 6 && TOP=.4 SAVE=both MEAN=45 D=2 LEVEL=1 python mean.py .75 .4 10 8 6)
(cd ../qutrit-marked-quartic && SAVE=mid python mark4.py .75 1.53 .4 10 8 6)
(cd ../qutrit-maximum-mark && SAVE=high python maxmark.py .75 1.6 .4 10 8 6)
~~~
