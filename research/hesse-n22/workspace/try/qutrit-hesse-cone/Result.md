# Larger exact neighborhoods at the Hesse visibility

Put $t=(1+4\cos(\pi/9))/6$ and $\alpha=(1-t)/3$. Let $P_i$ be the nine standard Hesse projectors. All three conclusions allow a common unitary or antiunitary transformation and a relabeling.

**Theorem 1, input measurements.** Every nine-outcome qutrit POVM $E$ with
$$
 \left(\sum_i\|E_i-P_i/3\|_F^2\right)^{1/2}\le 1/51
$$
is projective-simulable at $t$. All ranks are allowed.

**Theorem 2, contact rays.** Let $X_i$ be nine rank-one projections, and $A_i\succeq0$ with $A_iX_i=0$. If
$$
 E_*=\sum_i(1-\operatorname{tr}P_iX_i)\le 1/25,
$$
some Hesse polar basis on three distinct labels $J$ satisfies
$\sum_{i\in J}\operatorname{tr}[A_i(R_{Ji}-\alpha I)]\le0$. In particular it suffices that $\max_i\|X_i-P_i\|_{\rm op}\le1/15$. No assumptions on the weights or traces are needed.

**Theorem 3, phased family.** The contact conclusion holds with a labelled orthonormal basis if each $X_i$ is within projector operator distance $7/400$ of the corresponding member of a single phased qutrit SIC. This includes every qutrit SIC up to the stated transformations by [Hughston and Salamon, Theorem 5.5](https://arxiv.org/abs/1410.5862). The explicit phased-family claim below is proved without classification. These distances refer to aligned rays. An overlap defect or a design defect is a different hypothesis.

The first two radii improve the [previous 1/270 and 1/50 results](../qutrit-hesse-local/Result.md). The unrestricted Hesse theorem remains open.

## Replay

Python 3.10 or later, standard library only. Keep the sibling file [verify.py](../qutrit-hesse-local/verify.py). Use assertions.

~~~sh
shasum -a 256 -c SHA256SUMS
D=$PWD
cd "$(mktemp -d)"
python3 -IS "$D/check.py"
python3 -IS "$D/phase.py"
python3 -IS "$D/reject.py"
~~~

The [main verification](check.log) uses [two integer matrices](witness.gz) and [one more matrix](primal.gz). The [phase check](phase.log) uses rational bounds. The [negative controls](reject.log) alter each part of the proof.

## 1. From positive losses to bounds on a tuple

Use the [72 polar bases and notation](../qutrit-hesse-local/Result.md#1-the-72-measurements). For each independent triple $J$, the projection of its assigned polar column at $i$ is $R_{Ji}$, with zero used outside $J$. Let $H_{Ji}=1_{i\in J}$, $Q_i=I-P_i$, and
$$
 L_{Ji}=R_{Ji}-H_{Ji}(tP_i+\alpha I),\qquad
 B_{Ji}=L_{Ji}+3Q_i L_{Ji}Q_i.
$$
View $B$ as the 72-row analysis operator on the real Hilbert space of Hermitian tuples. Its rows sum to zero. They belong to the 55-dimensional space $\mathcal W$ specified by $\operatorname{tr}Z_i=0$, $P_iZ_iP_i=0$ and $\sum_i[P_i,Z_i]=0$. The off-diagonal projection $O$ sends a slot $Z_i$ to $P_i Z_i Q_i+Q_i Z_i P_i$. On $\mathcal W$ this and its orthogonal complement $U=I-O$ preserve the space. The latter is the traceless plane part. Define
$$
 K=BB^\top,\qquad J_o=B O B^\top,\qquad W=[I_{72},-H].
$$
The [exact computation](check.py) rechecks that $B$ has least singular value at least $9/10$ on $\mathcal W$, using the dimension argument of the earlier proof.

Let $G,Y,T$ be the three supplied matrices divided by $10^{11}$. The following bounds use operator norms unless the Frobenius norm is displayed. The order $\le_{\rm ent}$ is entrywise. Put $e=(0_{72},1_9)$, and use $\mathbf1$ for an all-ones vector of the indicated size. Write $\operatorname{sym}(V)=(V+V^\top)/2$.

$$
\begin{aligned}
 \|K G K-K\|&\le10^{-6},&
 \|Y B\|_F&\le10^{-4},\\
 W^\top G^\top J_o G W
 &\le_{\rm ent}\tfrac{145}{2}ee^\top+
 \operatorname{sym}(YW)+10^{-5}\mathbf1\mathbf1^\top .
\end{aligned} \tag{1}
$$

With $G_c=G(I-\mathbf1\mathbf1^\top/72)$,
$$
\begin{aligned}
 \|T B\|_F&\le10^{-5},&
 \|T\mathbf1\|_\infty&\le10^{-8},\\
 G_c^\top(8K-7J_o)G_c
 &\le_{\rm ent} .79483\,\mathbf1\mathbf1^\top+\operatorname{sym}(T).
\end{aligned} \tag{2}
$$

The first inequality of (1) implies
$$
 \|(B^\top G B-I)|_{\mathcal W}\|\le10^{-6}/.81 ,
$$
by multiplying $B(B^\top G B-I)B^\top$ on either side by the appropriate inverse on the range.

**Contact bound.** Suppose $x\ge0$, $e^\top x=1$, $Wx=BZ$ with $Z\in\mathcal W$. Then $\sum_{j\le72}x_j=24$, since each column of $H$ has sum 24. Hence $\|x\|_1=25$, $\|B Z\|\le24+\sqrt{24}<29$, and $\|Z\|<33$. Set $Z'=B^\top G W x$. By (1),
$$
 \|O Z'\|^2
 \le 145/2+25^2\,10^{-5}+25\cdot33\,10^{-4} < 8.53^2 .
$$
Here $x^\top YW x=x^\top YB Z$. Also $\|Z'-Z\|<1/20000$. It follows that
$$
 \|O Z\|^2<73. \tag{3}
$$

**Input bound.** Suppose $z\in\mathcal W$, $Bz\ge-\mathbf1$. Write $x=(Bz+\mathbf1)/72$, a probability vector, and put $Z=z/72$. Then $B Z=x-\mathbf1/72$, $\|Z\|\le10/9$ and $Z'=B^\top G_c x$ differs from $Z$ by less than $2\cdot10^{-6}$. In the norm $N(Z)^2=\|OZ\|^2+8\|UZ\|^2$ the error is less than $6\cdot10^{-6}$. From (2),
$$
 N(Z')^2\le .79483+x^\top T x
 \le .79483+(10/9)10^{-5}+10^{-8}/72 < .89155^2 .
$$
Thus
$$
 N(z)^2<72^2(159/200). \tag{4}
$$

## 2. Arbitrary input ranks

Rotate to minimize the input distance $\epsilon$. Use $\ell_i=\operatorname{tr}Q_i E_i$, $d_i=\ell_i/2$, and $d=\sum d_i$. Put $O_i'=P_iE_i Q_i+Q_iE_iP_i$, $U_i'=Q_i E_i Q_i-d_i Q_i$. Then $O'+4U'\in\mathcal W$ by stationarity under common rotations. The two eigenvalues on the plane are nonnegative and sum to $2d_i$, so $\|U_i'\|_F^2\le2d_i^2$. The sum of $\operatorname{tr}(P_i E_i)-1/3$ is $-2d$. Orthogonal decomposition and Cauchy–Schwarz give
$$
 \epsilon^2\ge\|O'\|^2+2\|U'\|^2+4d^2/9 .
$$
For each $z\in\mathcal W$ with $Bz\ge-\mathbf1$, (4) gives
$$
 |\langle z,t(O'+4U')\rangle|+d
 \le\sqrt{(72t)^2(159/200)+9/4}\,\epsilon \le 51\epsilon\le1 .
$$
The rows of $B$ span $\mathcal W$ and have zero sum, so zero lies in the relative interior of their convex hull. By separation the last inequality implies $t(O'+4U')$ is in $(1-d)\operatorname{conv}\{B_J\}$. In fact $d\le3\epsilon/2<1$, and any separating functional could be rescaled to have minimum $-1$ on that hull before scaling by $1-d$.

Use the resulting nonnegative basis coefficients of sum $1-d$ and use the constant assignment to label $i$ with weight $d_i$. The slot map $F_i\mapsto F_i-\operatorname{tr}(F_i)(tP_i+\alpha I)$ sends this mixture to
$t[O_i'+U_i'+d_i(I-3P_i)]=t[E_i-\operatorname{tr}(E_i)P_i]$. This is precisely the image of the noisy target. Both tuples sum to $I$, and the nine $tP_i+\alpha I$ are linearly independent. Indeed the Hesse projections have invertible trace Gram and depolarization at $t>0$ is invertible. This proves equality and Theorem 1.

## 3. Arbitrary contact costs

Rotate the new rays and costs together to minimize $E_*$. Put $e_i=1-\operatorname{tr}P_i X_i$, $a_i=\operatorname{tr}P_i A_i$, $a=\sum_i a_i$. Let $Z_0$ be the orthogonal projection onto $\mathcal W$ of the tuple with off-diagonal part $O A$ and one quarter the traceless plane part of $A$. The vector of the 72 losses is
$$
 b=B Z_0+tH(a_i)_i .
$$
Strict positivity would imply $\sum b_J=24ta>0$. Apply (3) to $x=(b/(ta),(a_i/a)_i)$ and $Z=Z_0/(ta)$ to obtain $\|O Z_0\|^2<73 t^2a^2$.

By stationarity $F=O X$ belongs to $\mathcal W$. As $A_i X_i=0$, taking the trace against $P_i X_i+X_iP_i-2P_i X_i P_i$ gives
$$
 2(1-E_*)a\le2\sum_i(1-e_i)a_i=-\langle F,O Z_0\rangle
 \le \sqrt{2 E_*}\|O Z_0\|.
$$
Thus $2(1-E_*)^2<73t^2 E_*$. At the endpoint $E_*=1/25$ the left side divided by $E_*$ equals $1152/25=46.08$, whereas $73t^2<73(397/500)^2<46.08$. The inequality is impossible throughout the interval, proving Theorem 2.

## 4. A tube around the phased family

Take the three cyclic shifts of $(0,1,e^{i\theta}\omega^z)/\sqrt2$ for $z=0,1,2$ and $\omega=e^{2\pi i/3}$. Write $\lambda=\pi/9$, $c=\cos\lambda$. A diagonal unitary can change the three relative phases by arbitrary increments of sum zero. Relabeling one row changes its phase by $2\pi/3$. Hence a common shift of $2\lambda$ is immaterial. Conjugation reduces the parameter to $0\le\theta\le\lambda$. The Hesse endpoint is $\theta=\lambda$, since $\pi-\lambda=4(2\lambda)$. For $\beta=\lambda-\theta$ the matched projector distance from that endpoint is $\sin(\beta/2)$.

If $\beta\le49/500$, the triangle inequality gives distance at most
$7/400+49/1000=133/2000<1/15$ from Hesse. This case follows from Theorem 2.

For larger $\beta$ we give the required lower bound on the visibility of the phased family. This uses the direct construction of the [clock calculation](../qutrit-clock-84-test/theory/Clock-theory.md). Here are details of the part needed for existence.

In the frame with phase $\theta$, twirl a labelled basis over the cyclic coordinate permutations and diagonal powers of $\omega$, permuting the assigned labels too. These transformations act transitively. Each label occurs with probability $1/3$ when the three labels are distinct. At a given label the conditional trace-one matrix has zero coherences involving the missing coordinate by the diagonal phase stabilizer there. Include the symmetry swapping the two supported coordinates together with complex conjugation. This exchanges the two supported diagonals and leaves the aligned coherence unchanged. Write $q$ for the missing diagonal and $h$ for the supported coherence multiplied by the relative phase of the labelled ray. These numbers specify the conditional matrix. At visibility $v$ the desired point is $((1-v)/3,v/2)$.

First average the 54 two-row polar triples, meaning the three rays have two distinct missing coordinates. Their averaged point is independent of $\theta$, since a diagonal unitary can implement the two required phase increments. For triples with three distinct missing coordinates the columns, after phase gauges and ordering, are $(I+e^{i\gamma}S)/\sqrt2$, where $S$ cycles the three coordinates. The angle $\gamma$ is a cube-root angle of the product of the three relative phases. Two sets of nine triples have $\gamma=\theta$ and $\gamma=\theta-2\lambda$ respectively. For both, $|\gamma|<\pi/3$. Diagonalizing $S$ shows that the polar unitary up to a common phase is $(2I+2S-S^2)/3$. Indeed the three phases of the polar eigenvalues are $(\gamma+2\pi k/3)/2$ for $k=-1,0,1$. Their aligned points are $(1/9,4e^{i\gamma}/9)$. The chord between these two points meets the real coherence axis at
$$
 (q_3,r)=(1/9,4c/(9\cos\beta)).
$$

At Hesse the 54 two-row and 18 indicated three-row triples are precisely the 72 independent ones. Their uniform average has conditional matrix $tP_i+\alpha I$ by the exact row sum. Subtracting the contribution of the 18 three-row triples shows that the two-row point is
$$
 q_2=(9-8c)/27,\qquad h_2=(3+8c)/27.
$$
Interpolating between $(q_2,h_2)$ and $(q_3,r)$ gives the target point at visibility
$$
 v=\frac{h_2+a(1/3-q_2)}{1/2+a/3},\qquad a=(r-h_2)/(1/9-q_2).
$$
Indeed $h_2$ lies below the target line $h=(1-3q)/2$ and $r$ lies above it, as follows from $c>3/4$. The formula increases in $a$ because $(1/3-q_2)/2>h_2/3$. Thus it increases in $\beta$.

With $b=49/500$ use $\cos b\le1-b^2/2+b^4/24$ and enclose $c$ using $8c^3-6c=1$ on $(.9,1)$. The [rational check](phase.py) verifies
$$
 v(1-3(7/400)^2)>t\qquad(\beta\ge b).
$$
Let $P'_i$ denote these phased projectors. If the actual contact satisfies $\|X_i-P'_i\|_{\rm op}\le r_0=7/400$, then $\operatorname{tr}(A_i P'_i)\le r_0^2\operatorname{tr}A_i$, since $A_i X_i=0$. The expected loss of the mixture at the Hesse target is at most
$$
 \tfrac13\sum_i \operatorname{tr}(A_i)\left[v r_0^2+(t-v)/3\right]\le0 .
$$
Some basis therefore suffices. For the classification statement, arbitrary offsets on the three circles of a midpoint SIC can be equalized by a diagonal unitary. This proves Theorem 3.

## 5. Arithmetic and discovery

The [checker](check.py) uses the algebraic Hesse polar calculation in the ring generated by $3+6t$ and $\omega$. It encloses every entry of $K,J_o$ by a multiple of $10^{-18}$ with error at most $10^{-18}$. For $J_o$ it uses $(P_iB_{Ji}+B_{Ji}P_i)$ as the off-diagonal part because the $P_i$ block vanishes. The reference code stores $2P_i$, so the result is divided by two. Inertia of the rounded $K$ shifted by $0.82I$ gives 55 positive and 17 negative eigenvalues. The operator error of the rounding is at most $72\cdot10^{-18}$.

For (1) the entry error in $KGK-K$ is bounded by $(5\cdot72^2+1)10^{-18}$ since the rounded $K$ has entries bounded by two and $G$ by one. Multiply the entry bound by 72 for the operator bound. For a trace $\operatorname{tr}YKY^\top$ the error is at most $10^{-18}\sum_i\|Y_{i,:}\|_1^2$. The same applies to $T$. For entry $(i,j)$ of $A^\top J_o A$ the error is at most $10^{-18}$ times the product of the two column one-norms. For $8K-7J_o$ use 15 times this bound. These checks are on all entries. No symmetry reduction is needed for acceptance.

**Floating-point discovery.** [linear.py](linear.py) uses a linear relaxation on nonnegative pair products. [orbit.py](orbit.py) reduces the contact fit to affine label orbits and [primal.py](primal.py) computes the second fit. The logs are [full linear program](linear.log), [orbit reduction](orbit.log) and [input fit](primal.log). For optional regeneration with NumPy and SciPy in a scratch directory run

~~~sh
python3 linear.py
python3 orbit.py
python3 write.py
python3 primal.py
~~~

The matrices from these fits are proposals. Their exact rounded values are checked separately in (1) and (2).
