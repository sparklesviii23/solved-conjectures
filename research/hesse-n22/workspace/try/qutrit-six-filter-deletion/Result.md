# Higher four- and five-contact bounds for the deletion argument

**Exact computer-assisted results.** For $n=4,5$ take at most $n$ qutrit rank-one projections satisfying $\sum a_i P_i=I$ with $a_i\ge0$. For any positive semidefinite costs $A_i$ satisfying $A_iP_i=0$ there is an orthonormal basis with projectors $R_b$ and a labelling, allowing repetition, such that
\[
       \sum_b\operatorname{tr}(A_{i_b}R_b)
               \le [(1-V_n)/3]\sum_b\operatorname{tr}A_{i_b}.
\]

| Contact slots | $V_n$ | Positive Gram matrices | Proof artifacts |
|---|---|---|---|
| 4 | $416667/500000=0.833334$ | 1,591 | [Integer data](four.gz) · [Proof log](four-exact.log) · [Audit](four-audit.log) |
| 5 | $199/250=0.796$ | 5,195 | [Integer data](five.gz) · [Proof log](five-exact.log) · [Audit](five-audit.log) |

These are contact results. They are used in conjunction with separate arguments for a rank-two effect when establishing unrestricted bounds for the same number of outcomes. In particular this alone does not permit the filtering argument with an arbitrary five-outcome theorem at 0.796. The [four-outcome result at 0.815](../qutrit-four-filter-primal/Result.md) includes all ranks.

## Verification

The [counting proof for four through nine slots](../qutrit-support-descent/Result.md#counting-proof) applies unchanged. Duplicate a positive contact at zero additional weight if necessary. Use $u_i=3a_i$ and $M=\sum u_i\operatorname{tr}(A_i)/9$. The target before charging the two residuals, in units of $M$, is $3(n-1)(n-2)\delta/2$. Each integer file gives a sum of positive tests and exact zero identities. The [original verifier](../qutrit-support-descent/replay.py) checks the blocks and all coefficients with the indicated slot count and visibility. The remaining positive margins after both deductions are respectively
\[
 \frac{4017166589024847546418294142933}{61083765526839097819136000000},
 \qquad
 \frac{36786855151624173833}{2871044762448691200}.
\]
Thus strict loss on every labelling is impossible.

Run from here with Python 3.10+ and its standard library. The first two Python calls prove the two results. The remainder includes [four-slot](four-contraction.log) and [five-slot](five-contraction.log) checks of 582 transfers. The original auxiliary contraction example needs at least five slots. [contraction4.py](contraction4.py) instead uses two four-slot rational examples consisting of a reflection pair, a third planar ray and a flag. Each has a direct check of its frame equation.

~~~sh
set -e
D=../qutrit-support-descent
python3 -IS "$D/replay.py" four.gz 416667/500000 4
python3 -IS "$D/replay.py" five.gz 199/250 5
python3 -IS "$D/audit.py" four.gz 416667/500000 4
python3 -IS "$D/audit.py" five.gz 199/250 5
for f in four five
do
  python3 -IS "$D/angles.py" "$f.gz"
  python3 -IS "$D/masses.py" "$f.gz"
done
python3 -IS contraction4.py four.gz
python3 -IS "$D/contraction.py" five.gz
~~~

## Numerical discovery

The [four-slot fit](r4.log) used degrees 8, 6, 4 and the [five-slot fit](a796.log) used 12, 10, 6. The four-slot model uses degree four also in two side blocks. The earlier discovery exporter expected at least degree six there. [pack4.py](pack4.py) enumerates the corresponding smaller row lists for numerical export. The stand-alone proof checks the explicit list in the resulting file without the exporter. See [four-slot counts](four-pack.log) and [five-slot counts](five-pack.log).

Use the usual numerical dependencies and sibling folders in a scratch copy. The compilation command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
D=../qutrit-support-descent
CONTACTS=4 SAVE=r4 IT=60 TOL=1e-7 python "$D/spherical.py" .833334 8 6 4
CONTACTS=4 SIDE=4 python pack4.py r4.npz four.raw.gz four.gz .833334
CONTACTS=5 SAVE=a796 IT=76 TOL=1e-7 python "$D/spherical.py" .796 12 10 6
CONTACTS=5 python "$D/pack.py" a796.npz five.raw.gz 4 0 .796 .4 12 10 6
python3 -IS "$D/export.py" five.raw.gz five.gz
~~~
