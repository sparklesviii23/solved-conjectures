# Two exact exclusions at 79313/100000

Set $v=79313/100000$ and $\alpha=(1-v)/3$. Let $\sum_i a_iP_i=I_3$ be a resolution by rank-one projectors. For positive semidefinite costs $A_i$ satisfying $A_iP_i=0$ write $s_i=\operatorname{tr}A_i$. Assume strict loss on every assigned orthonormal basis, meaning that the sum of $\operatorname{tr}A_i U-\alpha s_i$ over its three labeled column projectors is positive. Repetitions are permitted.

## 1. Deleting a light contact

**Claim.** If the resolution has six contacts, each weight exceeds $1/480$.

Suppose $P$ has weight $0<u\le1/480$ and set $S=I-uP$. The other five effects, conjugated by $S^{-1/2}$, resolve the identity. Normalize their rays and absorb the norm changes in the weights. The corresponding costs $A_i'=S^{1/2}A_iS^{1/2}$ are complementary to these rays. The [five-contact theorem](../qutrit-support-descent/Result.md) at $397/500$ supplies a basis with labels among these five and
$$
 \sum_b \langle e_b,A_{i_b}' e_b\rangle\le
 \beta\sum_b\operatorname{tr}A_{i_b}',\qquad \beta=(1-397/500)/3.
$$
If $u=0$ the same conclusion applies immediately to the other five without rescaling.

Write $H=\sum_b s_{i_b}>0$, $y_b=\langle e_b,P e_b\rangle$, $t_b=\operatorname{tr}(A_{i_b}P)$ and
$$
 T^2=\frac{\sum_b\langle e_b,A_{i_b} e_b\rangle}{H},\quad
 R^2=\frac{\sum_b y_b t_b}{H},\quad Z=\frac{\sum_b t_b}{H}.
$$
Use nonnegative roots. We have $R^2\le Z\le1$. The triangle inequality on the direct sum of the three column spaces, with $S^{1/2}=I-(1-\sqrt{1-u})P$, gives
$$
 T\le\sqrt{\beta(1-uZ)}+(1-\sqrt{1-u})R.
$$

There is a useful improvement over the bound $R\le1$. Let $w=\langle e,Ae\rangle$ for an individual labeled column of trace $s$. In a basis with first vector $e$, the unit vector of $P$ has component of modulus $\sqrt y$ along $e$. Its remaining component has length $\sqrt{1-y}$ and the trace of the compressed cost is $s-w$. Thus
$$
 \sqrt{yt}\le y\sqrt w+\sqrt{y(1-y)}\sqrt{s-w}
 \le(\sqrt w+\sqrt s)/2.
$$
The second step is Cauchy–Schwarz with the unit vector $(2y-1,2\sqrt{y(1-y)})$. Summing squares and taking the Euclidean norm gives $R\le(1+T)/2$.

Put $g(u,r)=\sqrt{\beta(1-ur^2)}+(1-\sqrt{1-u})r$. For $0\le r\le1$ it is nondecreasing in both arguments on the required range. For the $r$ derivative use $1-\sqrt{1-u}\ge u/2$ and $4\beta<1-u$. For the $u$ derivative use $1-ur^2\ge\beta r^2(1-u)$. The $r$ derivative is at most $1-\sqrt{1-u}<1$. It follows that
$$
 T\le g(1/480,(1+T)/2).
$$
The right side minus $T$ decreases strictly with $T$ and is negative at $T=\sqrt\alpha$ by [cuts.py](cuts.py). Strict loss requires $T>\sqrt\alpha$, a contradiction.

## 2. A nearly invariant line

**Claim.** At any support size, every rank-one projector $F$ satisfies
$$
 \mathcal E(F)=\sum_i a_i x_i(1-x_i)>1/3800,\qquad x_i=\operatorname{tr}FP_i .
$$

Dephase the input effects along the decomposition into $F$ and $I-F$. The resulting POVM commutes with $F$. It has a simulator at $V=0.79845220447136$ by the [sharp flagged theorem](../qutrit-flagged-jung/Result.md) and mixing with visibility zero. Complementarity gives
$$
 \operatorname{tr} A_i[FP_iF+(I-F)P_i(I-F)]=2x_i\operatorname{tr}(A_i F)\le2x_i(1-x_i)s_i .
$$
Let $s_{\max}=\max_i s_i$ and $R=1/\alpha-2$. The constant-label and binary tests give $s_i>0$ and $s_{\max}\le R s_i$. In the latter test assign the ray of a maximum-trace label to itself and both remaining columns to $i$. Thus $\sum_i a_i s_i\ge3s_{\max}/R$. The expected basis loss of the simulator at parameter $\alpha$ is at most
$$
 s_{\max}\left[2V\mathcal E(F)-(V-v)/R\right].
$$
This is negative at $\mathcal E(F)\le 1/3800$.

## 3. Six numerical exceptions, checked on exact frames

The conditional search left six possible exceptions in two holdout runs. [cases.json](cases.json) defines precise nearby frames. Its entries give a name, tested anchor, selected flag direction and six complex columns with both coordinates scaled by $10^{10}$. Treat these integers as the definition of the examples, independent of the search.

For columns $w_i$ after division by $10^{10}$, form $S=\sum w_iw_i^*$ and use $S^{-1/2}w_i$ as the exact resolving vectors. In [cuts.py](cuts.py), $\delta$ is an upper bound on $\|S-I\|$ from absolute row sums. Each weight is at most $\|w_i\|^2/(1-\delta)$. The selected line is the span of the indicated unwhitened column. Since $\delta<10^{-6}$ we have $\|S^{-1/2}-I\|\le\delta$ by the scalar eigenvalue bound. For either orthogonal projection $F$ or $I-F$, whitening changes a squared projected length by at most $3\delta\|w_i\|^2$. The energy is bounded by the sum of the smaller of the two squared projected lengths for each whitened column. The rational checks in [cuts.log](cuts.log) show that every one of these six frames is excluded by at least one of the two claims. This proves the original contact inequality for these frames. It does not certify the stronger conditional rule at the particular tested anchor.

~~~sh
python3 -IS cuts.py
~~~
