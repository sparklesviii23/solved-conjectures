# Matrix costs on distinct triples

See [local SDP and proof of its constraints](../qutrit-matrix-game-six/Result.md) and [combined numerical report](../qutrit-matrix-price-order/Result.md). Here a frame has $\sum a_i P_i=I$ with six contacts. The triples are ordered, uniformly sampled without replacement. Conditional on $i,j$,

$$
  D_k=a_k P_k-(I-a_iP_i-a_jP_j)/4
$$

has mean zero. [terms.py](terms.py) tests this identity against the cost at $i$ using matrix entries determined by the pair. Polynomial multipliers use the overlap and both resolving weights.

For the signed terms, fix $i$ and use a matrix feature $F_j$ on each of the five other positions. Averaging over distinct $j,k$ gives

$$
 \mathbb E\left[-\operatorname{Herm}(F_jF_k^*)-
       (F_jF_j^*+F_kF_k^*)/8\right]
 =-\frac1{20}\left(\sum_j F_j\right)\left(\sum_j F_j\right)^*\preceq0 .
$$

This also holds for Hilbert space Gram factors of the angular kernels. Applying $X\mapsto\operatorname{tr}(X)I-X$ on the two-dimensional plane preserves order. See [test.log](test.log) for independent direct checks of signs on three complete frames.

The physical sampling filter checks $a_i\ge0.1295$ and $\sum_{\rm triple}a_iP_i\preceq I$ within tolerance, rescaling some weights before rejection. This leaves an enlarged triple space. There is no requirement that six costs extending the triple exist. The unfiltered control even drops the residual matrix test. The [equal-weight physical](eqphysical.log), [unfiltered](equnfiltered.log) and [unequal-weight physical](weighted.log) margins all failed [fresh tests](fw.log). The equal-weight theorem already has an [independent exact certificate](../qutrit-six-weight-window/Result.md). The [adaptive](adapt.log) and [higher weight degree](deepen.log) fits lost their margins.
