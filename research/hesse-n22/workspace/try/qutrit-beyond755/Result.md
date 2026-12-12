# Universal qutrit projective simulation at 19/25

**Theorem, exact and computer-assisted.** Every finite measurement \((E_i)\) on \(\mathbb C^3\) admits a convex mixture of labelled orthonormal-basis measurements giving
\[
 \boxed{\frac{19}{25} E_i+\frac{2}{25}\operatorname{tr}(E_i)I}.
\]
Thus \(v_3\ge 19/25=0.76\), improving [151/200](../qutrit-three-quarters/Above.md). There are no hypotheses on the weights, ranks, phases or finite number of outcomes. Optimality of Hesse is still open.

## Two-file replay

Use [replay.py](../qutrit-three-quarters/replay.py) and [v760.gz](v760.gz). From this directory use Python 3.10+ and the standard library only.

~~~sh
D="$PWD"
R="$D/../qutrit-three-quarters"
cd "$(mktemp -d)"
python3 -IS "$R/replay.py" "$D/v760.gz" 19/25
~~~

## Proof

Use [Sections 1–8 of the general argument](../qutrit-three-quarters/Result.md) with \(V=19/25,\ \alpha=2/25,\ R=21/2\). The binary argument therefore gives \(s_i\le(21/2)s_j\). The conditional matrix squares still use all seven completions of an ordered pair, with the repeated-completion terms entering the triple calculation and the other terms entering the quartet calculation. No term in the 290 signed coefficients uses a trace interval. The new [integer data](v760.gz) give [exactly](standalone760.log)
\[
 \begin{aligned}
 84\delta &=220551059295/274877906944,\\
 D_3 &=273331917656739/98516241848729600,\\
 D_4 &=81843430625451/1759218604441600,\\
 84\delta-D_3-D_4&=14837787123729201/19703248369745920>0.
 \end{aligned}
\]
This contradicts the sum of (7) and (8) of the linked proof for any strict separator, since the mean trace M is positive. The contradiction proves the theorem.

The [original encoding](k760.gz) and [first implementation](../qutrit-four-kernels/verifyk.py) give the [same fraction](replay760.log). The [negative controls](audit760.log) reject corrupted inputs. In particular removing all conditional blocks makes this particular certificate fail. The two checkers verify the same solution using different algebraic representations.

## Alternative certificate with a free pair term

There is a [second set of coefficients](affine760.gz) with a slightly more general proof. In type zero of Section 5 replace the column \(\sum_{k\in K}u_k f_k\) by
\[
 b_0(i,j)+u_i b_1(i,j)+u_j b_2(i,j)+\sum_{k\in K}u_k f_k .
\]
The three b terms are built from the two fixed rays only. This is still an outer square. The data attach a tag to each generator, empty for an ordinary completion and \((0,0),(1,0),(0,1)\) for the respective b terms. The [extended checker](affine_check.py) checks that the tagged terms use only i and j, and that type one remains unchanged.

For each product with exactly one b term, insert the corresponding extra powers on i and j and the single power \(u_k\) on the third slot into the ordinary triple calculation. For a product with two b terms the third power is zero, and division by seven averages over its seven possible placements. Both cases retain the factor \(u_i u_j\). Products with neither b term are handled by the original checker using the principal submatrix of the full Gram matrix. Positive definiteness is checked on the full block. Nonnegativity is used after summing all the parts. The [second exact net](affine760.log) is \(1137500628808064973/1379227385882214400>0\). This certificate is optional.

## Cross-checks

~~~sh
D="$PWD"
R="$D/../qutrit-three-quarters"
K="$D/../qutrit-four-kernels"
cd "$(mktemp -d)"
python3 -IS "$R/audit.py" "$D/v760.gz" 19/25
python3 -IS "$K/verifyk.py" "$D/k760.gz"
python3 -IS "$D/affine_check.py" "$D/affine760.gz" 19/25
~~~

## Numerical history

**Floating point.** The [first fit](k760.log) and [pair-augmented fit](a760.log) provide candidates. A [phase-sector expansion](phase.py) adds degree-four column groups with total absolute phase charge three and extra normals. Its [trial at .765](p765.log) lost its margin. This is a failure of a search and gives no upper bound.

Use a scratch copy with NumPy, SciPy, highspy and Clarabel. Omit the compiler command and DYLIB assignment away from macOS.

~~~sh
export PYTHONPATH=../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
UNIT=2 MINORS=1 SAVE=k760 IT=66 TOL=1e-7 python ../qutrit-four-kernels/kernels.py 4 0 .76 .4 12 10 6
python ../qutrit-four-kernels/packk.py k760.npz gen760.gz 4 0 .76 .4 12 10 6
python3 -IS ../qutrit-three-quarters/export.py gen760.gz explicit.gz
SAVE=p765 IT=56 TOL=1e-7 python phase.py .765
SAVE=a760 IT=72 TOL=8e-8 python affine.py .76
python affine_pack.py a760.npz pair.gz .76
~~~
