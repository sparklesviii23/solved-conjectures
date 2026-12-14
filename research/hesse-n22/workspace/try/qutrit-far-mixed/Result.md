# Optimizing mixed contact costs on the large-defect sweep

**Floating-point results only.** This uses all 6,300 geometries from the [rank-one filter screen](../qutrit-far-sweep/Result.md), without imposing a common filter, pure scores or a spectral floor on the costs. Instead the price and the entire positive semidefinite cost on each orthogonal plane are optimized jointly for the [squared determinant game](../qutrit-volume-transport/Result.md).

For $P_i=[u_i]$, $\sum p_iP_i=I/3$, assign each unordered triple $J$ probability $w_J$ proportional to $\prod_{i\in J}p_i\,|\det[u_i:i\in J]|^4$. Put $m_i=\sum_{J\ni i}w_J$. The reported visibility is
$$
 1-3\max_{A_i\succeq0,\ A_iP_i=0,\ \sum_i m_i\operatorname{tr} A_i=1}
    \sum_J w_J\min_{\text{bases on }J}\sum_{i\in J}\operatorname{tr}A_i R_{i,J}.
$$
Each inner minimum equals the minimum over positive trace-one effects summing to identity by the qutrit ternary lemma. The code uses its SDP dual. Triples of numerical probability at most $10^{-12}$ are dropped and probabilities renormalized for the main solve. Individual triples need not meet the average target. These numbers concern a sufficient contact test rather than the critical visibility of a specific POVM.

| Population | Frames | Lowest visibility found | Frame |
|---|---:|---:|---:|
| All | 6,300 | .793259164 | 6014 |
| $\nu\ge .02$ | 5,840 | .816312221 | 1919 |
| 7 rays, $\nu\ge .02$ | 2,100 | .816312221 | 1919 |
| 8 rays, $\nu\ge .02$ | 1,882 | .822962303 | 4095 |
| 9 rays, $\nu\ge .02$ | 1,858 | .824818678 | 5244 |
| Frames behind the 44 failed filter averages | 10 | .826019912 | 5364 |

The sampling does not bound the continuous minima of these populations. In particular the [flagged tetrahedral example](../qutrit-witness-rank/Result.md) can be split into more labels and has $\nu=5/54$ and threshold about .798452, well below the large-defect sample minimum. This special example is outside the random table.

The [audit](audit.log) compares all design defects with the original screen when its local raw table is present. For each of 21 saved category minima it checks resolution, contact, normalization and PSD numerically, and independently replays the inner optimizations using every triple. The largest visibility discrepancy was below $2.5\cdot10^{-7}$. See the [run](sweep.log) and [full table](scores.csv). In the table cmax is the largest eigenvalue of the traceless-projector covariance, price2 and gap2 are inclusion-weighted second moments of the cost traces and plane eigenvalue gaps, and small_share and large_share give extrema of the smaller plane eigenvalue divided by trace.

## Replay

Run with NumPy, SciPy and Clarabel. The second command reads stored data. The subsequent sweep overwrites these data, so use a separate copy for regeneration. Its two arguments give the number of frames per category and worker count.

~~~sh
. ./env.sh
python3 audit.py
OPENBLAS_NUM_THREADS=1 python3 -u sweepmix.py 300 4
python3 audit.py
~~~
