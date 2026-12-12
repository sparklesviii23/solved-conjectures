# Three quarters for minimum trace at most 4/13 of the weighted mean

**Exact computer-assisted theorem.** Take any at most nine positive rank-one qutrit contacts with probabilities \(p_i\) satisfying \(\sum_i p_iP_i=I/3\), and positive semidefinite costs \(A_i\) with \(A_iP_i=0,\ s_i=\operatorname{tr}A_i\). If
\[
 13\min_i s_i\le 4\sum_i p_i s_i ,
\]
then there is a labelled orthonormal basis, with projectors \(R_b\) and possibly repeated labels, satisfying
\[
 \sum_b(s_{j_b}/12-\operatorname{tr}(A_{j_b}R_b))\ge0 .
\]
This removes the weight restriction for this trace range. A strict counterexample to the [unrestricted 3/4 target](../qutrit-joint-envelope/Result.md) would have a larger minimum relative trace on the active contacts. This is a restriction on the separator, with no assertion that the weights of an arbitrary input POVM are the active contact weights.

## Exact replay

Use the standard library with Python 3.13 or a compatible interpreter. Keep the sibling sources in place.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py"
python3 -IS "$D/audit.py"
python3 -IS "$D/negative.py"
~~~

The [replay](replay.log) checks [six rectangles](cover325.json), their coverage and all six integer Gram certificates. The smallest certified margin exceeds 0.19 in its certificate units. The [audit](audit.log) reconstructs 576 evaluations using the Bernstein coefficients and the direct shift expression. It also checks rejection of a gap, a bad row and a negative multiplier. The acceptance arithmetic is rational, with decimals only for display. This is a mathematical proof with computer-checked inequalities.

## Proof

Use the [marked minimum proof](../qutrit-anchor-lift/Result.md) including Sections 1–3. The zero-trace case wins immediately. Assume strict loss and normalize the minimum trace to \(s_0=1\). Write \(a=p_0\), \(T=\sum p_i s_i\). For any ordinary label set \(p=p_i,\ s=s_i,\ X=P_i,\ Z=P_0,\ x=\operatorname{tr}(XZ),\ d=\operatorname{tr}(A_iZ)=s y,\ z=\operatorname{tr}(A_0X)\). Binary assignments give
\[
 -J I\preceq A_i-A_0\preceq K I,\qquad K=(10s-1)/12,\quad J=(10-s)/12 .
\]
In particular \(z\le J\). Sum with ordinary weights. Completeness gives \(\sum p_i z=1/3\), so
\[
 13/4\le T\le6-9a,\qquad 0\le a\le11/36.
\]
Thus a rectangle on \(a\in[l,h]\) need only reach \(T=6-9l\). [replay.py](replay.py) checks consecutive closed intervals beginning at zero and extending through 11/36.

The Gram checks are unchanged from the marked proof. In particular every rectangle has \(a\) at least the reference weight, and the checker discards both trace slacks that used the reference total. The [new row check](row.py) strengthens the final lower bound of Section 3 using nonnegative scalar terms. The ten initial slacks are
\[
 K-d,\quad J-z,\quad (1-x)(1-s+K)+d-z,\quad (1-x)(s-1+J)+z-d
\]
and, for \(r=1/3,2/3,1\), the two terms
\[
 K(1-(2r-r^2)x)+r^2xz-d,\qquad
 J(1-(2r-r^2)x)+r^2xd-z.
\]
The two middle normal-direction inequalities follow by testing the binary difference on the normal line to the pair. For the last six, compress \(KI-A_i+A_0\) to their plane. When \(x<1\), nonnegative determinant gives \((K+z)d\le K^2(1-x)+Kz\). Completing a square gives the displayed bounds, including the exchanged inequality from \(JI+A_i-A_0\). See the [two-ray derivation](../qutrit-direct-fiber/Result.md). At \(x=1\) both d and z vanish. All ten slacks can be multiplied by either p or \(1/3-p\), and either x or \(1-x\).

A further slack is \(g=(1-3l)(1-3p)-9lpx\). Indeed \(3pX+3aZ\preceq I\) by completeness. The determinant of the identity minus the two-column Gram matrix gives this inequality with a in place of l, which implies it at \(l\le a\). Multiply g by x or \(1-x\), and one of \(s-1,10-s,d,(1-x)s-d,z,1-x-z\). These are nonnegative by trace bounds and support.

At each of the six parameter Bernstein coefficients, the checker **adds** a linear combination of these 52 products to the proposed affine lower bound on the row, before checking that the result lies below the penalized row. All 52 multipliers are checked nonnegative. They are constant across p,s,x,y,z for that coefficient. The additions therefore imply the required affine lower bound at every feasible point. The augmented inequalities are still affine separately in p,s,y,z and of degree at most four in x after substituting 0 or \(1-x\) for y and z. The endpoint and Bernstein checks remain valid, with \(16\cdot2\cdot5\cdot6=960\) inequalities per rectangle. The weighted sums and strict contradiction are exactly as in the marked proof.

## Search record and negative tests

**Exact rejection.** An initial last rectangle had a positive floating fit but failed once the two omitted-trace slacks were dropped. Its [net](first.log) is below −741. The [negative replay](negative.log) checks the last row of the [first table](first.json) with the same code. For the replacement [nocost.py](nocost.py) zeroes those columns during the search. Only the six files named in cover325.json enter the theorem.

**Floating point.** [Search](search.log), [additional weights](fill.log), [search without omitted-trace columns](bare.log), [fit before charges](fit325.log) and [initial fit](fitfirst.log). In the related [lifted exchange test](../qutrit-anchor-lift/test.log) the last-round residual remained positive for each of four parameter choices. These finite samples do not certify a sign. To repeat the searches, use NumPy, SciPy, highspy and Clarabel. From this directory use a scratch copy to keep the archived data unchanged.

~~~sh
export PYTHONPATH=../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
sh search.sh
sh fill.sh
sh bare.sh
SAVE=trial python fitall.py 3.25 b0-3.1.gz b.05-3.2.gz b.1-3.15.gz b.15-3.1.gz b.2-3.05.gz c.25-3.gz
SAVE=initial python fitall.py 3.25 b0-3.1.gz b.05-3.2.gz b.1-3.15.gz b.15-3.1.gz b.2-3.05.gz b.25-3.gz
(cd ../qutrit-anchor-lift && sh test.sh && sh full.sh)
~~~

The optional compiler command builds the macOS acceleration library. Other systems can omit that command and the DYLIB assignment in the search scripts.
