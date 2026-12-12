# Necessary conditions at the universal visibility

## Active bases

**Exact analytic lemma.** Let v be the largest visibility valid for every finite qutrit measurement. Suppose 29/40 ≤ v ≤ 3/4. There is a contact system as in the [unrestricted reduction](../qutrit-joint-envelope/Result.md), with at most nine positive probabilities. Write
\[
 \alpha=(1-v)/3,\quad s_i=\operatorname{tr} A_i,\quad
 C_i=A_i-\alpha s_i I,\quad S_i=\alpha I+v P_i,\quad
 M=\sum_i p_i s_i,\quad B=\max_i s_i.
\]
Every labelled orthonormal basis has nonnegative loss. Some mixture of bases of loss zero gives effect \(3p_i S_i\) for label i. For \(D_{ji}=C_j-C_i\) we have
\[
 \operatorname{tr}(D_{ji}^2 S_i)
 \le v^2(s_j+2B)\operatorname{tr}(A_j P_i).
 \tag{1}
\]
In particular a zero cross cost forces equality of the two costs. Also
\[
 \sum_i p_i\operatorname{tr}(D_{ji}^2 S_i)
 \le v^2\left(s_j^2/3+s_j M-
 \sum_i p_i s_i\operatorname{tr}(A_jP_i)\right).
 \tag{2}
\]

**Proof.** Each finite simulation set is compact and convex, so the endpoint is feasible. Take a sequence of strict failures decreasing to v. The linked reduction gives at most nine contacts in each. Fix the number along a subsequence and normalize the mean trace to one. The binary bounds on maximum divided by minimum trace give uniform upper and positive lower bounds. Pass to a convergent subsequence of all scalar and matrix entries and discard zero-probability contacts. All basis losses are nonnegative by continuity. The POVM with effects \(3p_iP_i\) is simulable after depolarization at v. Its loss is zero since \(\operatorname{tr}(C_iS_i)=0\) for each i. Every basis of positive mixing weight must have zero loss.

Fix one such basis with unit columns \(u_a\) assigned labels \(i_a\). For any label j set
\[
 d_{ja}=\langle u_a,(C_j-C_{i_a})u_a\rangle .
\]
Changing only that label gives \(d_{ja}\ge0\), and \(\sum_a d_{ja}=v s_j\). For \(a\ne b\), put \(i=i_a,\ k=i_b\). Variations in the two-column plane with the original labels show that \(\langle u_b,(C_k-C_i)u_a\rangle=0\) by stationarity in both complex directions. Give the first varying column label j and the second label k. The loss is the quadratic form on the unit first column of a two-by-two matrix with diagonal \(d_{ja},d_{jb}+d_{ka}\) and lower off-diagonal \(\langle u_b,D_{ji}u_a\rangle\). Indeed the second projection is the fixed plane projection minus the first. Nonnegative loss implies positive semidefiniteness. Bounding both off-diagonals of \(D_{ji}\) in column a this way gives
\[
 \|D_{ji}u_a\|^2
 \le d_{ja}\left(vs_j+\sum_{b\ne a}d_{i_b a}\right)
 \le v d_{ja}\left(s_j+\sum_{b\ne a}s_{i_b}\right).
\]
Using \(s_{i_b}\le B\), averaging over columns of label i and using \(\operatorname{tr}(D_{ji} S_i)=v\operatorname{tr}(A_jP_i)\) proves (1). Positive definiteness of \(S_i\) gives the zero cross cost conclusion since the linear map \(A\mapsto A-\alpha\operatorname{tr}(A)I\) is invertible. Instead sum the last bound over a first. The resulting upper bound is
\[
 v^2s_j\left(s_j+\sum_b s_{i_b}\right)-v\sum_a s_{i_a}d_{ja}.
\]
Average, divide by three and use the same moment identities to obtain (2).

## Projected constraint

**Exact consequence.** Put \(x=\operatorname{tr}(P_i P_j)\), \(u=1-x>0\), \(s=s_i,t=s_j\), \(a=\operatorname{tr}(A_iP_j)/u\), \(b=\operatorname{tr}(A_jP_i)/u\), \(\Delta=s-t\). In the plane the two compressed costs are a and b times rank-one projections, with squared overlap x. Their normal entries are \(s-a,t-b\). Dropping the plane-to-normal terms gives
\[
 \operatorname{tr}\big((A_i-A_j)^2\big)\ge
 F=a^2+b^2-2xab+(\Delta-a+b)^2 .
\]
Also \(\operatorname{tr}(A_i^2P_j)\ge u a^2\). Expand (1) with i and j exchanged to get
\[
 \alpha F+vu a^2-2\alpha v\Delta u a-\alpha^2\Delta^2
 \le v^2(s+2B)u a ,
\]
and its reflected version. Coincident contacts give zero cross costs directly.

## Floating-point experiments

Only the preceding implications are proved. The following finite searches sample a possible endpoint v=3/4. A smaller endpoint would require its own bounds or uniform control in v.

* [Active pair cuts](active.py) approximate the two quadratic regions by support lines and intersect with the binary polygon. With minimum trace .4 and upper bounds B from 1.4 to 4, every one-class fit lost its margin by the second iteration. See [1.4](f1.4.log) and [4](f4.log). The code retains a zero vertex on empty intersections in some paths, so the sampled relaxation can be loose.
* [Visibility scan](../qutrit-visibility-range/range.py) with the full binary polygon and 418 geometries lost the one-class margin at .735 for [degree two](../qutrit-visibility-range/v2.log) and .74 for [degree four](../qutrit-visibility-range/v4.log). These degrees refer to powers of the centered pair overlap.
* [Fixed class moments](../qutrit-class-mass/mass.py) use the total low-class probability r and its weighted trace t. For example, summing the indicator of a low third label gives \(r-p\chi_i-q\chi_j\), and weighting it by the third trace gives \(t-ps\chi_i-qt\chi_j\). The [one-class scan](../qutrit-class-mass/summary.log) failed at intermediate masses .28, .39 and .42. At .333333 the LP solver failed. The [two-class fit](../qutrit-class-mass/bt.log) at r=.28 and t=.14 reached .007714 with a .000318 violation. Adding active cuts gave [.007720](mix.log) with a .000241 violation. The [418-geometry run](full.log) with three low labels, r=.39 and t=.23 ended at .003956 with remaining violation .0000394. None is a certificate. Free class-count coefficients or exact class pruning can produce spurious margins when a discrete grid misses the exact mass. The replay disables those coefficients and pruning.
* [Quadratic costs](../qutrit-cost-quadratic/quadratic.py) add terms multiplied by directed cross costs and use a relaxed matrix of second moments of the twelve cost coordinates with a constant. The [moment check](../qutrit-cost-quadratic/momentq.log) agrees to about 1.4e−15. [Vertex-only fitting](../qutrit-cost-quadratic/a.log) on an incomplete polygon was misleading. Its [iteration 8 coefficients](../qutrit-cost-quadratic/interim.npz) had margin .07224 but [adding interior samples](../qutrit-cost-quadratic/interior.log) gave −.94231 with those coefficients held fixed. The [refit](../qutrit-cost-quadratic/cont.log) checks all chords between full polygon vertices and the interior stationary point at sampled overlaps. It lost the margin after five updates. Five of 418 local solver instances were omitted. The failure of a search gives no physical counterexample.

## Replay of numerical diagnostics

Run from this directory with NumPy, SciPy, highspy and Clarabel. LP and SDP iterates depend on numerical tolerances. The archived vector reproduces the interior test directly. To generate the continuation cuts use nine steps of quick.py, corresponding to the iteration 8 snapshot. The longer original ran 23 steps.

~~~sh
export PYTHONPATH=../qutrit-cost-quadratic:../qutrit-class-mass:../qutrit-trace-lift:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
for t in 1.4 1.6 2 3 4
do
 TOP=$t SAVE=f$t python active.py .75 .4 6 9
done
RELAX=1 FREE=1 SAVE=active COL=2 FOCUS=1 python mix.py .4 .8 .28 .14 2 5 140 10
RELAX=1 FREE=1 SAVE=full COL=2 python mix.py .4 .8 .39 .23 3 5 418 14
(cd ../qutrit-visibility-range && sh run.sh 2 2 && sh run.sh 4 4)
(cd ../qutrit-class-mass && sh free.sh && RELAX=1 FREE=1 SAVE=bt COL=2 FOCUS=1 python mass.py .4 .8 .28 .14 2 5 140 10)
cd ../qutrit-cost-quadratic
python momentq.py
python interior.py interim.npz 6
FOCUS=1 SAVE=q STYLE=directed python quadratic.py .4 5 66 25
PRE=q.npz RAND=2 SAVE=frozen STYLE=directed python quick.py .4 6 418 9
LOAD=frozen.npz SAVE=cont STYLE=directed python continuous.py .4 6 418 18
~~~
