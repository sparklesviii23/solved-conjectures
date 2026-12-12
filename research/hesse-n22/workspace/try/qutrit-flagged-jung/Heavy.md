# An exclusion for a large contact weight

Let $v=79313/100000$, $\alpha=(1-v)/3$, $C=1-2\alpha$, $\epsilon=1/1220$. The exact scalar checks are in [constants.py](constants.py).

Consider any finite resolving family of rank-one projectors $\sum_i a_iP_i=I_3$ with positive physical weights. Suppose $A_i\succeq0$, $A_iP_i=0$, $s_i=\operatorname{tr}A_i$, and for every labeled orthonormal basis the total loss $\sum_{\mathrm{columns}\ U}(\operatorname{tr}A_{i(U)}U-\alpha s_{i(U)})$ is strictly positive. Here $U$ is the rank-one projector of the column and labels may repeat.

**Claim.** Every $a_i<1-\epsilon$. This excludes a type of strict contact separator. It does not impose complementarity on the witness for a fixed arbitrary input POVM.

Assume $a_0\ge1-\epsilon$ and put $F=P_0$, $H=I-F$. For $i\ne0$ write
$$
 x_i=\operatorname{tr}FP_i,\quad t_i=\operatorname{tr}FA_i,\quad
 m_i=a_i(1-x_i),\quad S=\sum_{i\ne0}m_i s_i,\quad W=S+s_0 .
$$
Thus $\sum_{i\ne0}a_i x_i=1-a_0\le\epsilon$ and $\sum m_i=2$. All traces are positive by the constant-label test. Assigning $F$ to label zero and both other columns to $j$ gives $Cs_j>\alpha s_0$ for every $j\ne0$. It follows that $s_0/W<C$.

Fix $i\ne0$ and write $x=x_i$. For $x=1$ the cost $t_i$ is zero. Otherwise choose a unit column $Y$ perpendicular to the ranges of $P_i,F$ and let $F'$ be the normalized projection of the flag onto $P_i^\perp$. We use the same symbols for columns and their projectors. Then $\operatorname{tr}(F'A_0)\le x s_0$ and $\operatorname{tr}(F'A_i)=t_i/(1-x)$. For $P_i,Y,F'$ assigned to $i,j,0$, positivity of the loss and $A_j\preceq s_j(I-P_j)$ imply
$$
 \alpha(s_i+s_0)-x s_0<(1-y_j-\alpha)s_j,\qquad y_j=\operatorname{tr}YP_j.
$$
Now $\sum_{j\ne0}m_j y_j\ge1-\epsilon$. Multiply by $m_j/s_j$ and sum. If the left side is positive, use $\sum m_j/s_j\ge4/S$. If it is nonpositive the next inequality follows directly. In both cases
$$
 s_i<K S+(x/\alpha-1)s_0,\qquad K=(1+\epsilon-2\alpha)/(4\alpha).
$$
Assigning the same basis to $i,i,0$ gives
$$
 t_i<(1-x)[C s_i+(x-\alpha)s_0]\le
 (1-x)[C K S+(1-\alpha)(x/\alpha-1)s_0].
$$
After division by $W$ the last bound is affine in $s_0/W\in[0,C]$. At zero use $C K$. At $C$ it is $(1-x)(Dx+B)$ with $D=C(1-\alpha)/\alpha$ and $B=(1-C)C K-D\alpha$. The upper bound $(D+B)^2/(4D)$ and $C K$ are both less than $27/10$. Thus $t_i\le27W/10$ for every $i\ne0$.

Finally take the flag $F$ and the plane POVM consisting of $a_i H P_i H$ for $i\ne0$. These effects sum to $I_3$. The theorem in [Result.md](Result.md) simulates this POVM at $V$. Complementarity gives $\operatorname{tr}(A_i H P_i H)=x_i t_i$. Its expected total loss at the original costs and test parameter $\alpha$ therefore equals
$$
 V\sum_{i\ne0}a_i x_i t_i-\frac{V-v}{3}W
 \ \le\ \left(\frac{27}{10}V\epsilon-\frac{V-v}{3}\right)W<0 .
$$
This contradicts strict loss on every assigned basis.
