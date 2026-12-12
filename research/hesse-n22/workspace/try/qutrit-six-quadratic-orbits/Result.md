# Quadratic cost products on all six contacts

**Numerical result.** At $V=0.79313$ the joint tests below did not produce a positive certificate. The small test, the larger test and the added spectral restriction all gave estimates near zero. This does not imply infeasibility or exhibit a counterexample. At $0.74$ the smaller control gave a positive estimate before a numerical factorization failure. No certificate is claimed here.

## Construction

As in the [six-contact orbit program](../qutrit-six-orbit/Result.md), average over all injections into six slots. Use $A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr}A_i$, $u_i=3a_i$ with $\sum u_iP_i=3I$, and normalize $\sum u_i s_i=9$. The costs have arbitrary ranks on their supporting planes. The loss of each basis is assumed positive at $\alpha=(1-V)/3$.

[words2.py](words2.py) represents products of cyclic traces by cutting each trace at its ray projectors. For a term containing a vertex with weight exponent one and no other occurrence of that index except one of $1,P_i,s_i$, sum over the still available choices by subtracting occupied indices from the corresponding totals $9,3I,9$. This rule applies outside the three fixed labels in the ternary balance identities. The conjugate and permutation reductions act on both cost symbols and ray symbols.

[poly2.py](poly2.py) uses the linear tests with Gram matrices built from products of overlap edges and vector or operator terminals. Operator tests include
$K A_j K^*$ and $K(s_j(I-P_j)-A_j)K^*$ where $K$ is a ray polynomial. Scalar trace factors are also allowed. The ternary terms require the original matrix completeness and equal trace identities, with the costs left in the identities.

[products2.py](products2.py) uses the [two-dimensional determinant test](../qutrit-loss-products/Result.md). Fix one column $P_h$ labelled $i$ and use labels $j,k$ on its orthogonal plane. With $B_j,B_k$ the plane compressions of the costs and $g=\operatorname{tr}(A_iP_h)-\alpha(s_i+s_j+s_k)$, every unit vector in the plane has positive quadratic form for
\[
  (g+\operatorname{tr} B_k) I_2+B_j-B_k .
\]
Its determinant is $g(g+\operatorname{tr}(B_j+B_k))+\operatorname{tr}(B_jB_k)+\det B_j+\det B_k$. Tests use all triples of local slots including repeated labels. Products also include distinct binary losses, their pairings with costs, positive plane evaluations, and covariance matrices of scalar and Hermitian expressions.

The [optional variance condition](program.py) follows from the [exact weighted average theorem](../qutrit-six-average-spectrum/Result.md). A strict six-contact obstruction has $\sum u_i(2\lambda_{\max}(A_i)-s_i)>9(3/10)$. By Cauchy and the two plane eigenvalues,
\[
       \sum_i u_i(2\operatorname{tr}A_i^2-s_i^2)>9(3/10)^2.
\]

## Checks and searches

[check2.py](check2.py) checks 1,500 contractions on a physical frame and all 54 determinant expressions by direct two-dimensional matrix compression, averaged over the assignments of the slots. [audit.py](audit.py) checks the linear identities and all 2,583 positive blocks of the small model on one physical frame at $\alpha=0$. All of these checks are floating point.

[Contraction and determinant checks](check.log) · [Block checks](audit.log) · [Counts](count.log) · [Larger local blocks](count6.log) · [0.74 control](control.log) · [Small 0.79313](small.log) · [Larger 0.79313](all6.log) · [Added variance inequality](var6.log)

Run from here with the earlier numerical modules and NumPy and SciPy. The compilation command is for macOS. Use a copy for discovery to preserve the saved logs.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
python check2.py
COUNT=1 python program.py 3 8 6 4 4
MASK=111 COMPL=1 FULL=1 COUNT=1 python program.py 3 8 6 4 6
VIS=1 FULL=1 COMPL=1 python audit.py 3 8 6 4 4
VIS=.74 MASK=111 FULL=1 COMPL=1 IT=55 SAVE=control python program.py 3 8 6 4 4
FULL=1 COMPL=1 SAVE=small python program.py 3 8 6 4 4
MASK=111 COMPL=1 FULL=1 IT=52 SAVE=all6 python program.py 4 10 8 6 6
MASK=111 COMPL=1 FULL=1 BIAS=.30 IT=55 SAVE=var6 python program.py 4 10 8 6 6
~~~
