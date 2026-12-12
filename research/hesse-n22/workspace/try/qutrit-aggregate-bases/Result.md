# Universal qutrit projective simulation at 761/1000

**Exact computer-assisted theorem.** Every finite measurement $(E_i)$ on $\mathbb C^3$ admits a convex combination of labelled orthonormal-basis measurements giving

$$
\boxed{\,\frac{761}{1000} E_i+\frac{239}{3000}\operatorname{tr}(E_i)I\,}.
$$

Thus $v_3\ge 761/1000$, improving the [19/25 result](../qutrit-beyond755/Result.md). The ranks, number of labels, probabilities and directions are unrestricted. Optimality of Hesse is open.

## Exact replay

Only [replay.py](replay.py) and [v761.gz](v761.gz) are required. The extra checks in [audit.py](audit.py) and [contraction.py](contraction.py) import this local replay module. Use Python 3.10 or later with the standard library only. Starting in this directory run

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v761.gz" 761/1000
python3 -IS "$D/audit.py" "$D/v761.gz" 761/1000
python3 -IS "$D/contraction.py" "$D/v761.gz"
~~~

The [exact replay](exact.log) gives

$$
\begin{aligned}
84\delta &= 7027759251933/8796093022208,\\
D_3 &= 264920910640603425099/74226816130320695296000,\\
D_4 &= 4515912851271335703/1419759782528548864000,\\
84\delta-D_3-D_4
 &=\frac{1881712482466454529637713}{2375258116170262249472000}>0.
\end{aligned}
$$

This difference is in certificate units. The [audit](audit.log) checks the block counts, malformed inputs and the loss of the margin when the conditional squares are omitted. The [contraction test](contract.log) compares the new transfer terms with direct evaluation on two rational frames. The proof for all inputs is below.

## 1. Unchanged ingredients

Use the [three-quarters proof](../qutrit-three-quarters/Result.md), Sections 1–6, with $V=761/1000$, $\alpha=(1-V)/3$, $R=1/\alpha-2$. In particular, a failure would give nine slots with $0\le u_i\le3$, $\sum u_i=9$, $\sum u_i P_i=3I$, and positive semidefinite costs $A_i P_i=0$. Write $s_i=\operatorname{tr} A_i$, $M=\sum u_i s_i/9>0$. Every labelled basis would have strictly positive loss and $s_i\le R s_j$ for all pairs. The signed target sums to $84\delta M$.

The tests, matrix squares, minor expansions, conditional sums and channel-zero cost transfers are unchanged. The two parts of the conditional sums have nonnegative combined contribution. Three positive semidefinite effects of equal trace summing to that trace times the identity have nonnegative total loss by Section 3 of the cited proof. This last test is called T.

The new step is to **combine all T effects for a fixed triple of assigned labels**. The fourth label in a quartet is excluded from assignment. The T effects need to balance only after summing over that spare label and adding the ordinary triple effects. This allows two additional channels of signed transfers.

## 2. Balance defects and projections

For three Hermitian matrices $T_i$ define

$$
 U=\sum_i T_i,\qquad
 B=U-\tfrac13\operatorname{tr}(U)I,\qquad
 b_i=3\operatorname{tr}T_i-\operatorname{tr}U,\qquad
 K_i(T)=-B/3-b_i I/9 .
$$

Here $K_i$ is the actual correction, including the division by nine in Section 7 of the earlier proof. The tuple $T+K(T)$ has equal traces and sums to that common trace times $I$. Adding a common scalar multiple of $I$ to all three entries preserves both identities. Put $\pi H=H-I\operatorname{tr}(H)/3$ and $\rho_i(r)=r_i-\sum_j r_j/3$. Thus $\pi B=B$ and $\rho_i(b)=b_i$.

On each unordered quartet with one fixed excluded slot, first sum the T effects over the six orders of the three assigned slots. The ordinary quartet arrays in Section 8 of the earlier proof record $B$ and $b_i$ in channels 1 and 2. A transfer $[k,a,b,x,3,r]$ for $k=1,2$ adds the real or Hermitian part of its monomial with coefficient $r$ in that channel. For $k=1$ the exclusions are fixed and the sum uses all six orders. For $k=2$ the monomial is scalar and slot zero is the mark. For a given mark there are two orders. The file scale divides all coefficients.

Call the transfer totals $J$ and $j_i$. If $e_1,e_2$ are the sums of absolute residual coefficients in these two arrays, the original permutation argument gives

$$
 \|B+J\|\le6e_1,\qquad |b_i+j_i|\le2e_2 .
$$

The zero identities used in the arrays are still exact. Since both projections have norm at most two in the respective operator and maximum norms, the residual corrections

$$
 C_i=-\pi(B+J)/3-\rho_i(b+j)I/9
$$

satisfy $\|C_i\|\le h=4e_1+4e_2/9$. This factor of two accommodates transfers with nonzero trace or nonzero sum over marks. It follows that

$$
 K_i(T)=C_i+\pi J/3+\rho_i(j) I/9 . \tag{1}
$$

Add $C_i+hI$ to each quartet T entry. This addition is positive semidefinite and bounded by $2hI$. It increases loss by at most $2hs_i$.

## 3. Contracting the remaining correction

The transfer monomial uses the excluded slot either zero times or exactly once on each side. In the first case sum the excluded weight with $9-\sum u_a$ over the three retained labels. In the second case contract with $3I-\sum u_aP_a$. These are exactly the two identities of Section 6 of the earlier proof. Hermitian parts and projections commute with the contraction.

For a fixed unordered assigned triple, regard the contracted, weight-multiplied $J$ and $j_i$ as polynomial coefficients in the three remaining weights. To implement the last two terms of (1), the routine **transfers** adds a signed tuple $H$ to the triple array used to **compute** the correction. Each channel-one transfer contributes the negative traceless projection of its contracted monomial to the first slot of its order. Summing those orders gives $\sum H_i=-\pi J$, with every trace zero. Thus $K_i(H)=\pi J/3$. A channel-two transfer contributes $-j_i I/9$ at mark $i$, and the formula for $K$ gives $\rho_i(j)I/9$. These two maps are linear. The factors $1/2,1/6,1/18$ in the code include the two halves of the Hermitian part.

The signed tuple $H$ is used only in the correction map. No signed effect or signed T loss is inserted. For each triple weight coefficient let $T^{(3)}$ denote the original effects. Use $K_i(T^{(3)}+H)$ and add a common identity shift large enough to dominate its norm, exactly as in the earlier Section 7. These increments are positive semidefinite at each coefficient. The evaluated effects remain positive because the raw triple and quartet T sums are positive and every weight monomial is nonnegative.

For each assigned triple, the sum of its triple and quartet corrections is the correction $K$ of its combined raw effects, plus common identity shifts. This follows by (1), contraction and linearity. Therefore the combined T effects satisfy the two balance equations. Their total loss is nonnegative. No sign is needed on the separate T losses before combining the effects.

## 4. Error bound

Use the earlier Section 7 cost bound with the corrected triple array just described. This gives charge $D_3 M$. Channel-zero transfers still cancel when the two calculations are added. The quartet cost array is unchanged, with absolute coefficient sum $e_0$. Each label belongs to three choices of assigned triple in an unordered quartet, so the $2hI$ increment bound gives charge at most $6h\sum s_i$ before weighting. The same symmetric polynomial estimate as in the earlier Section 8 gives

$$
 D_4=9\cdot8\cdot7\cdot6(9/8)^3(e_0+4e_1+4e_2/9).
$$

Combining all tests, including the two parts of the conditional sums, gives $84\delta M\le(D_3+D_4)M$. This contradicts the exact positive difference recorded above. The finite measurement reduction now proves the theorem.

## Floating-point discovery

[pool.py](pool.py) adds 582 transfers to the previous 786 cost transfers. The trials at [.765](w765.log) and [.762](w762.log) gave no usable certificate. The [.761 fit](w761.log) stopped when a late numerical factorization failed. It retained iteration 46. [Packing](pack.py) and [export](../qutrit-three-quarters/export.py) turn this iterate into explicit integer data. See the [packing log](pack.log). The solver status and tolerances play no role in the proof. Reproduction requires the research modules and numerical packages of the [19/25 search](../qutrit-beyond755/Result.md). Use a scratch copy of this directory and its siblings. The compilation and DYLIB lines are specific to macOS.

~~~sh
export PYTHONPATH=../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
SAVE=w765 IT=60 TOL=2e-7 python pool.py .765
SAVE=w762 IT=68 TOL=1e-7 python pool.py .762
SAVE=w761 IT=68 TOL=2e-7 python pool.py .761
python pack.py w761.npz k761.gz 4 0 .761 .4 12 10 6
python3 -IS ../qutrit-three-quarters/export.py k761.gz v761.gz
~~~
