# Localizing a contact certificate by the second design moment

**Exact conditional theorem.** Let at most nine unit rays satisfy \(\sum p_iP_i=I/3\) with \(p_i\ge0\). Write \(x_{ij}=\operatorname{tr}(P_iP_j)\). If
\[
 \nu=\sum p_i p_j x_{ij}^2-\frac16\ \ge\ \frac{153}{2500},
\]
then for arbitrary \(A_i\succeq0,\ A_iP_i=0\) a labelled orthonormal basis has nonpositive loss at \(v=191/250\). Equivalently, a strict contact obstruction at this visibility would have \(\nu<0.0612\). The restriction is on the contacts of a possible separator. The unconditional bound remains [763/1000](../qutrit-residual-compression/Result.md).

## Proof

Use the [contact setup and counting proof](../qutrit-three-quarters/Result.md) with \(u_i=9p_i,\ s_i=\operatorname{tr}A_i,\ M=\sum u_i s_i/9\), filling empty slots to nine as there. A strict obstruction would imply \(s_i>0,\ s_i/s_j\le R=632/59\), since \(\alpha=59/750\). Use the [pooled ternary effects](../qutrit-aggregate-bases/Result.md), [angular kernels](../qutrit-conditional-harmonics/Result.md), and [residual bounds](../qutrit-residual-compression/Result.md) with this same v. The signed target sums to \(84\delta M\). The only new terms are three positive blocks in the method `band` of [replay.py](replay.py).

For a rational cutoff a put, for distinct i,j,k,
\[
 F_{ijk}=u_j u_k(x_{jk}^2-1)+\frac27u_i u_j(x_{ij}^2-1)
              +\frac{81}{56}(5/6-a).
\]
At fixed i, summing over the other two slots gives \(81(\nu-a)\). Indeed the first term omits all pairs involving i. Diagonal terms vanish and summing the second term over seven k restores both orders of the missing pairs. The constant term occurs 56 times. With sign \(\sigma\in\{1,-1\}\) and integer scale L the extra contribution is
\[
 \sum_{i,j,k\ {\rm distinct}} s_i\sigma F_{ijk}\phi(u_i)
      =729M\sigma(\nu-a)\bar\phi,\qquad
 \bar\phi=\frac{\sum s_i\phi(u_i)}{9M},
\]
where
\[
 L\phi(u)=g+2xu+yu^2+j u+k u(3-u).
\]
Here x is a block entry. The checker verifies positive definiteness of \(\left(\begin{smallmatrix}g&x\\x&y\end{smallmatrix}\right)\) and positivity of j and k. Thus this test has the required nonnegative sign if \(\sigma(\nu-a)\ge0\).

For [the outer data](far-v.gz), \(a=31/500,\ \sigma=1\). After both residual charges [the checker gives](far-exact.log) the positive margin
\[
 N=598763914594677980061/5247819465793470464000.
\]
This excludes a strict obstruction for \(\nu\ge a\). To extend the range it suffices to subtract an upper bound for \(729(a-\nu)\bar\phi\) when \(\nu<a\).

Let \(m_r=\sum s_i u_i^r/(9M)\), so \(m_1=1\). By the trace ratio,
\(\sum (3-u_i)s_i\le18 R M\), hence \(m_0\le(3+6R)/9\).
Also \(m_2\ge7/10\). To see this set \(z_i=s_i/\min s_i\in[1,R]\). Then \(z_i+R/z_i\le R+1\), and AM-GM gives
\[
 (\sum s_i)(\sum 1/s_i)\le81(R+1)^2/(4R).
\]
For \(b=7/10\), weighted Cauchy gives
\[
 \sum s_i(u_i-b/2)^2\ \ge\ \frac{81(1-b/2)^2}{\sum 1/s_i}
 > (b/2)^2\sum s_i,
\]
where the last inequality uses \((1-b/2)^2>(b/2)^2(R+1)^2/(4R)\). Expansion gives the claim.

The stored \(y-k<0\), so
\[
 \bar\phi\le\frac{g(3+6R)/9+2x+j+3k+b(y-k)}L
     =\frac{804538161537703}{4151755906482176}.
\]
[The extension check](extend.log) verifies that after subtracting \(729(31/500-153/2500)\) times this bound the margin is still
\(28433508261847278033/26239097328967352320000>0\). This proves the theorem.

## Exact replay

Use standard-library Python from this directory. The second command rechecks the entire outer proof and independently rejects one bad pivot per new block.

~~~sh
python3 -IS replay.py far-v.gz 191/250 31/500 1
python3 -IS extend.py
~~~

**Negative control.** The [inner fit](near.log) at the same cutoff returned a small positive floating estimate. The [exported coefficients](near-v.gz) give [negative exact net](near-exact.log). This command is expected to fail at the final positive-margin assertion.

~~~sh
python3 -IS replay.py near-v.gz 191/250 31/500 -1
~~~

## Floating-point attempts

The [outer fit](far.log) was the only accepted result of this group. The inner searches at [.052](small.log) and [.040](near40.log) gave nonpositive retained estimates. The higher signed overlap degree [search](../qutrit-fourth-overlap/x4.log) and the [quintic weight search](../qutrit-quintic-coupling/j5.log) each included a fourth-power centering identity violated by the [previous exact dual examples](../qutrit-dual-certificate/Result.md). Both stopped with nonpositive retained estimates. Excluding those particular dual examples does not suffice in these searches. No upper bound on the stronger programs follows from these runs.

For optional discovery on macOS, with NumPy and SciPy installed, run

~~~sh
export PYTHONPATH=../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
NU=.062 DIR=1 SAVE=outer IT=57 TOL=2e-7 python band.py .764
sh repack.sh outer .062 1
NU=.062 DIR=-1 SAVE=inner IT=52 TOL=2e-7 python band.py .764
NU=.052 DIR=-1 SAVE=smaller IT=53 TOL=2e-7 python band.py .764
NU=.040 DIR=-1 SAVE=inner40 IT=55 TOL=2e-7 python band.py .764
DEG=3 SAVE=overlap IT=58 TOL=2e-7 python ../qutrit-fourth-overlap/higher.py .764
QLEVEL=0 SAVE=quintic IT=64 TOL=2e-7 python ../qutrit-quintic-coupling/join.py .764
~~~

The discovery scripts and their floating-point dependencies play no role in the exact proof.
