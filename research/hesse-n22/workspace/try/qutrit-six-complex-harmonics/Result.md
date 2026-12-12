# Conditional projections on complex six-contact frames

**Exact identities, floating-point negative searches.** The target throughout is $V=79313/100000>v_H$. All valid runs below missed a usable positive margin. No infeasibility or upper bound follows.

## Complementary projection

Use the [unit-vector contraction rules](../qutrit-six-orbit/Result.md), $P_j=q_jq_j^*$, $u_j=3a_j$ and $\sum u_jP_j=3I$. For four fixed labels the determinant of their residual $3I-\sum u_jP_j$ is zero, since two rank-one effects remain. For any label subset $J$ the residual has determinant
$$
 \sum_{K\subseteq J,\ |K|\le3}3^{3-|K|}(-1)^{|K|}
       \det G_{K,K}\prod_{i\in K}u_i
$$
by expanding the principal minors of the weighted Gram matrix.

For fixed 0 and 1 set $C=3I-u_0P_0-u_1P_1$. Let $W$ have the four other columns $\sqrt{u_j}q_j$, so $WW^*=C$. Then
$$
 H=\det(C)I_4-W^*\operatorname{adj}(C)W\succeq 0.
$$
For positive definite $C$ this is a scaled complementary projection of rank one. For singular $C$ both terms vanish, since $\operatorname{adj}(C)$ annihilates its range. Thus for column features $f_j$ depending on 0,1 and $j$, the sum
$$
 \sum_{j,k}\sqrt{u_ju_k} H_{jk}f_j f_k^*
$$
is positive. It can be multiplied entrywise inside the sum by another positive Gram kernel. Averaging over the 12 distinct ordered choices gives a separate diagonal contribution with multiplicity $1/3$ relative to the average of four single choices. [residual.py](residual.py) evaluates these identities. The [check](check.log) includes 120 blocks and all 720 permutations of a numerical test frame.

[cc.py](cc.py) adds endpoint products in three weights and the trace pairing with the positive residual, its adjugate and its determinant on a triple. The scalar term of a normal outer product must be included in the adjugate trace. For a scalar shift $t$, this trace is the derivative of the determinant with respect to $t$ at $t=3$.

## Outcomes and correction

The [ordinary harmonic run](pair6.log) and its [repeat with explicit Q](pairq.log) used the same matrix. The [smaller projection test](res3.log) and [larger test](res4.log) failed. In the first Bernstein trial the adjugate calculation omitted the scalar contribution described above. A [misleading positive estimate](complete3.log) was **discarded** when the [independent physical check](audit3.log) found 36 invalid blocks. The switch REJECTED_CONTROL reproduces that bug only for the negative control. Omitting that channel gave a [negative result](complete3b.log). With the corrected adjugate the [audit](audit3b.log) passed on 10,060 blocks and 600 contraction tests. The [corrected search](complete3c.log) and a [combined model](complete4.log) with 15,181 blocks both missed the target.

## Replay

Run in the existing numerical environment with NumPy, SciPy and the earlier solver folders. The compile line is for macOS. No search data are used as proof.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-pair-harmonics:$PYTHONPATH
PAIR=4 D4=3 MASKS=0,3 TENSOR=0,-1,1 python - <<'PY'
import residual as r,check
check.blocks=r.injection
check.test(0,0,0,0)
PY
TD=3 LEV=2 CD=2 MIN=2 python - <<'PY'
import cc,check
check.blocks=cc.extended
check.test(0,0,0,0)
PY
EXT=SBR SAVE=pair6 IT=46 python -c "import pairspin as p;p.setup().fit(4,0,.79313,.4,8,6,4)"
EXT=SBR SAVE=pairq IT=47 Q=2 python -c "import pairspin as p;p.setup().fit(4,0,.79313,.4,8,6,4)"
PAIR=3 D4=3 MASKS=0,3 SAVE=res3 IT=38 python residual.py 3 8 6 4
PAIR=4 MASKS=0 D4=3 ANG=1 LEVEL=1 EXTRA=1 EXT=SBR RAW=45 IT=41 SAVE=res4 python residual.py 4 10 8 6
TD=3 LEV=1 CD=2 MIN=2 TESTS=cd IT=38 SAVE=complete3b python cc.py 3 0 0 0
TD=3 LEV=2 CD=2 MIN=2 IT=38 SAVE=complete3c python cc.py 3 0 0 0
TD=3 LEV=2 CD=2 MIN=2 IT=46 ANG=1 LEVEL=1 EXTRA=1 EXT=SBR D4=3 PAIR=3 MASKS=0 SAVE=complete4 python cc.py 4 10 8 6
~~~

For the deliberate negative control only, the following check must reject the blocks.

~~~sh
REJECTED_CONTROL=1 TD=3 LEV=2 CD=2 MIN=2 python - <<'PY'
import cc,check
check.blocks=cc.extended
check.test(0,0,0,0)
PY
~~~
