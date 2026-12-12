# Universal qutrit projective simulation at 381/500

**Exact computer-assisted theorem.** For every finite qutrit POVM $(E_i)$, a convex combination of labelled orthonormal-basis measurements has effects

$$
 \boxed{ \frac{381}{500}E_i+\frac{119}{1500}\operatorname{tr}(E_i)I } .
$$

This proves $v_3\ge 381/500=0.762$ without restrictions on ranks, directions, traces or the number of outcomes. It improves [761/1000](../qutrit-aggregate-bases/Result.md). The conjectured value $(1+4\cos(\pi/9))/6$ remains open.

## Verification

The standalone checker [replay.py](replay.py) and the explicit integer data [v762.gz](v762.gz) suffice. Only the Python 3.10+ standard library is needed. From this directory use

~~~sh
shasum -a 256 -c SHA256SUMS
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v762.gz" 381/500
python3 -IS "$D/audit.py" "$D/v762.gz" 381/500
python3 -IS "$D/angles.py" "$D/v762.gz"
python3 -IS "$D/contraction.py" "$D/v762.gz"
~~~

The [exact log](exact.log) gives

$$
\begin{aligned}
84\delta &=9487598390655/8796093022208,\\
D_3 &=126520994947232623743/9246857605224071168000,\\
D_4 &=1684192614954446457/355221420608847872000,\\
84\delta-D_3-D_4
&=\frac{313709991162471698301543}{295899443367170277376000}>0.
\end{aligned}
$$

The last number is a margin in certificate units. The [audit](audit.log) checks 5,195 positive blocks, malformed inputs and separate omission of the angular blocks and the pair kernels. Each omission reverses the sign for this file. Two additional consistency checks evaluate the [432 angular expansions](angles.log) modulo 65537 on three examples, and [582 signed transfers](contract.log) on two rational frames. These spot checks supplement the proof below.

## 1. Reduction and previous tests

Apply the reductions and estimates of the [three-quarters proof](../qutrit-three-quarters/Result.md) with the joint balance rule of the [761/1000 proof](../qutrit-aggregate-bases/Result.md). Use $V=381/500$, $\alpha=(1-V)/3$, $R=1/\alpha-2$. In particular, failure supplies nine slots with unit rays $v_i$, $P_i=v_i v_i^*$, $0\le u_i\le3$, $\sum_i u_i=9$, $\sum_i u_i P_i=3I$. The positive semidefinite costs $A_i$ satisfy $A_iP_i=0$. Their traces $s_i$ satisfy $s_i\le R s_j$ for all pairs and $M=\sum_i u_i s_i/9>0$. Every labelled orthonormal basis would have strictly positive total loss at $\alpha$.

The signed target, summed over all distinct ordered triples, equals $84\delta M$. There are no changes to the target, ternary or binary effects, corrections, four-label identities, or signed transfers. The following extra test enters the three-label cost array only. Its sum is nonnegative. This sign is required after aggregation over labels, so the summation convention matters.

## 2. Positive kernels on the complementary plane

Fix a pivot label $0$, put $Q=I-P_0$, and let $j,k$ independently run over the eight remaining labels, including $j=k$. Write

$$
\begin{aligned}
G_{jk}&=v_j^*v_k, & w_j&=Qv_j, & x_j&=|G_{0j}|^2,\\
g&=w_j^*w_k=G_{jk}-G_{j0}G_{0k}, & b&=G_{0j}G_{k0},\\
H&=|g|^2, & N&=(1-x_j)(1-x_k), & D&=N-H.
\end{aligned}
$$

For any integer $r$ define $[z]_r=z^r$ for $r\ge0$ and $[z]_r=\bar z^{-r}$ for $r<0$, with $[0]_0=1$. For $m,n\in\{0,1,2\}$ let $a=m-n$ and define

$$
 K_{mn}(j,k)=[g]_a
 \begin{cases}
 1 & \min(m,n)=0,\\
 H-(1+|a|)D & \min(m,n)=1,\\
 H^2-4HD+D^2 & \min(m,n)=2.
 \end{cases}
$$

All these are complex Hermitian positive semidefinite kernels. Here are the details, using the plane construction of the [simultaneous column proof](../qutrit-uniform-columns/Result.md).

* For minimum zero use tensor powers of $w_j$ or their conjugates. For $(1,1)$, $H-D=2H-N$ is the Gram kernel of $Z_j=\sqrt{2}(w_jw_j^*-\|w_j\|^2 I_2/2)$.
* For $(2,1)$ use $F_j=w_j\otimes w_j\otimes\bar w_j$. On $\operatorname{Sym}^2\mathbb C^2\otimes\overline{\mathbb C^2}$ let $(CF)_i=\sum_hF_{ih\bar h}$. The adjoint sends $r$ to the array $(r_i\delta_{h\ell}+r_h\delta_{i\ell})/2$, so $CC^*=3I/2$. The orthogonal projection $L=I-2C^*C/3$ gives
  $3\langle LF_j,LF_k\rangle=3gH-2gN=g(H-2D)$. Conjugate for $(1,2)$.
* For $(2,2)$ the $Z_j$ are vectors in the real three-dimensional space of traceless Hermitian matrices on the plane. The traceless symmetric squares of $Z_j$ have Gram kernel $(2H-N)^2-N^2/3$. Multiplication by $3/2$ gives $H^2-4HD+D^2$.

The scalar kernel $b$ is a rank-at-most-one positive semidefinite matrix. All $[b]_r$ are positive semidefinite by conjugation and entrywise products. The same holds for $K_{mn}[b]_r$.

## 3. Three types of nonnegative sums

For each of 72 blocks choose a weight exponent $i\in\{0,1,2\}$ and a real positive semidefinite matrix $C$ on rows $(e,p)$, $e\in\{0,1\}$, $0\le p\le2$. Put

$$
 \phi_{ep}(j)=u_j^e(2x_j-1)^p,\qquad
 F_{jk}=u_0^i\phi(j)^\top C\phi(k).
$$

Thus $F$ is positive semidefinite. For the scalar mode **s**, the test adds
$\sum_{j,k} F_{jk} K_{mn}(j,k)[b]_a I$ at the pivot. This matrix is positive semidefinite by evaluating the entrywise product kernel at the all-ones vector.

For **v** write $Z_{jk}=F_{jk}K_{mn}(j,k)[b]_{a-1}$ and $Y=\sum_{j,k}Z_{jk}v_jv_k^*$. Then $Z\succeq0$, hence $Y\succeq0$. The test adds $Y$. For **c** the test adds $\operatorname{tr}(QY)I-Y$. Its compression to the plane is $\operatorname{tr}(QYQ)I_2-QYQ$, which has the two nonnegative eigenvalues of $QYQ$ on that plane in reverse order. In each case the trace pairing with $A_0=QA_0Q\succeq0$ is nonnegative. The argument works when weights vanish or rays coincide.

## 4. Counting and closure

The routine **spherical** expands the Hermitian parts of these expressions as words in the $G_{ij}$. For **c** the trace factor is $v_k^* Qv_j=\bar g$. The routine emits each word and its adjoint, and **harmonic** divides by two. Exact symmetric elimination checks each $C$ and the expansion uses both orders of every off-diagonal entry.

In an ordered triple $(0,1,2)$ use $j=1,k=2$ for the distinct terms. Also use $j=k=1$ with factor $1/7$ and exponent $e+f$ on label $1$ for each pair of rows $(e,p),(f,q)$. Each fixed $(0,1)$ has precisely seven completions. Thus the distinct-triple sum restores every diagonal once. Sorting weight exponents and summing over the compatible orders is the same linear regrouping as in the earlier cost arrays.

Adding this nonnegative test to the old ones, the same residual bounds give $84\delta M\le (D_3+D_4)M$. The positive exact margin contradicts $M>0$. This proves the theorem.

## Floating-point discovery

[spherical.py](spherical.py) adds the 72 blocks to the pooled search. The [0.765 trial](h765.log) produced no usable certificate. The [0.762 trial](h762.log) retained iteration 51. [Packing](pack.py) and [export](export.py) give the explicit data, with counts in the [packing log](pack.log). The solver tolerances play no role in the exact proof. Use a scratch copy of the experiment and its siblings with the numerical packages from the [19/25 search](../qutrit-beyond755/Result.md). The compilation lines below are for macOS.

~~~sh
export PYTHONPATH=../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
SAVE=h765 IT=60 TOL=2e-7 python spherical.py .765
SAVE=h762 IT=68 TOL=2e-7 python spherical.py .762
python pack.py h762.npz k762.gz 4 0 .762 .4 12 10 6
python3 -IS export.py k762.gz v762.gz
~~~
