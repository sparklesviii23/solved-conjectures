# A three-group composition theorem for binary correlation

This extends the parity identity of [short.md](short.md) from groups of leg pairs to groups with arbitrary internal structure. Only the three local $8/7$ bounds are assumed. The proof uses McBee’s weighted binary exchange inequality as in [split.md](split.md).

## Statement

Let the ambient binary space be the direct sum of a line $\langle z\rangle$ and three spaces $V_A,V_B,V_C$. In each group $j$ take arbitrary ordinary columns in $\langle z\rangle\oplus V_j$ spanning $V_j$ in projection. Give them positive weights. Choose $u_j\in\langle z\rangle\oplus V_j$ with nonzero projection. Take global marks
$$e=u_A+u_C,\qquad f=u_B+u_C.$$
For each group take the local tables $J_0,J_z,J_u,J_{z+u},J_2$ of [split.md](split.md) with $u=u_j$. 

**Theorem.** Suppose each of the three local pairs in every group satisfies the weighted $8/7$ inequality. Then so does the global pair. In particular all groups may have arbitrary internal weights if each group with its local marks has rank or corank at most five.

## Proof

Use the variables of the two-group argument. In each group put
$$
P_j=J_u+J_{z+u},\quad X_j=J_0/P_j,\quad Y_j=J_2/P_j,\quad
t_j^2=X_jY_j,\quad a_j=J_z/P_j,
$$
$$
p_j^*=(J_u-J_{z+u})/P_j,\quad H_j=(1-(p_j^*)^2)/4,\quad
L_j=(1-|p_j^*|)/2,\quad F_j=t_j^2-a_j,\quad \delta_j=F_j-H_j .
$$
Write $W=\sum Y_j$, $x_j=X_jW$, $d_j=x_j-F_j\ge a_j$. As in the short-circuit proof put $(a,b,c)=(p_A^*,p_B^*,p_C^*)$, $O_A=(1-bc)/2$, $O_B=(1-ac)/2$, $O_C=(1-ab)/2$, $r_A=(b-c)/2$, $r_B=(a-c)/2$, $r_C=(a-b)/2$ and $k_0=(1+ab-ac-bc)/4$.

**The local inequalities.** We will vary real parameters while requiring only
$$
7t_j^2\le8a_j+8L_j,\qquad
7t_j^2\le8(a_j^2+a_j+H_j),\qquad
t_j^3\le t_j(a_j+H_j)+2a_j H_j. \tag{1}
$$
Initially these hold by the local upper bounds and McBee's inequality (4) with one common class. The last inequality also holds when $t_j=0$. No matroid realizing any changed parameters is needed. For $\{i,j,k\}=\{A,B,C\}$ set $D_i=F_j+F_k-O_i$. The two-group scalar inequality (5) of [split.md](split.md) applies as long as (1) holds and $a_j\ge0$, since it uses just these numerical conditions. Thus throughout the changes below,
$$8 D_i\le(t_j+t_k)^2\le x_j+x_k.$$

Dividing by $P_AP_BP_C$ gives exactly the normalized table from Section 2 of the short-circuit proof. Indeed, eliminating the private coordinates outside $\langle z,u_j\rangle$ leaves the following five states in each group. The zero space has weight $X_j$, the pivot line has weight $a_j$, the other two lines have total weight one and signed bias $p_j^*$, and the plane has weight $Y_j$. Choose one state per group and retain direct sums that the specified marks complete. For neither mark, use a plane and two nonpivot lines. For $e$ alone one can use three nonpivot lines with the required parity, or leave axis $j=A,C$ uncovered, contributing $a_j+X_j(W-Y_j)=d_j$. The same count gives the $f$ cell. For both, leaving one axis uncovered gives $X_j O_j$. Leaving two axes $j,k$ uncovered gives $a_jX_k+a_k X_j+X_j X_k(W-Y_j-Y_k)$. In particular
$$
\begin{aligned}
P&=d_A+d_C+O_B,\qquad Q=d_B+d_C+O_A,\\
IS&=\sum_{j<k}(x_jx_k-x_k F_j-x_jF_k)+\sum_j x_j O_j,\\
PQ-IS&=(d_C+k_0)^2+\sum_{j<k}\delta_j\delta_k-\sum_j\delta_j r_j^2.
\end{aligned} \tag{2}
$$

**Adjusting the biases.** If $t_j^2<H_j$, vary the signed bias $p_j^*$ in the closed interval
$$[-\sqrt{1-4t_j^2},\sqrt{1-4t_j^2}].$$
Throughout this interval $L_j\ge H_j\ge t_j^2$, so all three inequalities in (1) remain valid. Keep $F_j,t_j,X_j,Y_j$ fixed. The desired slack $8PQ-7IS$ is affine in $a$ and in $b$ separately, so when adjusting either choose an endpoint that does not increase it. In $c$ the slack has quadratic coefficient $2ab$. If $ab\le0$ choose an endpoint by concavity. If $ab>0$ we may simultaneously reverse the signs of $a,b,c$ to assume $a,b>0$. The derivative in $c$ is
$$
-4(aQ+bP)+\tfrac72(x_A b+x_B a)\le-\tfrac72(a+b)x_C\le0
$$
because $Q=x_B+x_C-D_A\ge7(x_B+x_C)/8$ and $P\ge7(x_A+x_C)/8$. Thus we can take the upper endpoint. We may now suppose $t_j^2\ge H_j$ for every group.

**Removing negative excess.** In the algebraic formulas, increase each $F_j<H_j$ to $H_j$, keeping $t_j,X_j,Y_j$ and the adjusted biases fixed. The resulting $a_j=t_j^2-H_j$ remains nonnegative. At this endpoint all three inequalities in (1) hold. For example $7t_j^2\le8(t_j^2-H_j)+8L_j$ since $H_j\le L_j$. All these conditions hold throughout the change, since increasing $F_j$ decreases $a_j$ and the right sides in (1) are nondecreasing in $a_j\ge0$.

The partial derivatives of $8PQ-7IS$ with respect to $F_A,F_B,F_C$, respectively, are
$$
8D_A-x_B-x_C,\qquad
8D_B-x_A-x_C,\qquad
8(D_A+D_B)-x_A-x_B-16x_C.
$$
They are all nonpositive. It suffices to prove the result after this change. This comparison uses inequalities on real variables and requires no matroid realizing the changed table.

**The remaining terms.** We now have $\delta_j\ge0$. The local $8/7$ inequalities give
$$7\delta_j\le d_j+L_j+7L_j^2,\qquad
7\delta_j\le8d_j^2+d_j+H_j.$$
The second follows by substituting $t_j^2=\delta_j+H_j+a_j$ in $7t_j^2\le8(a_j^2+a_j+H_j)$ and using $a_j\le d_j$.

For $j=A,B$ put $v_j=\min(\delta_j,L_j^2)$. Section 4 of the short-circuit proof gives
$$v_A r_A^2+v_B r_B^2\le k_0^2+v_Av_B.$$
We need a slight strengthening of its second sign inequality,
$$L_A r_A^2+L_B r_B^2+H_C r_C^2\le O_A O_B. \tag{3}$$
To prove it, consider 16 times the slack as a quadratic in $c$. The quadratic and linear coefficients are $(a+b)^2-4(L_A+L_B)$ and $-4(|a|b+|b|a)$, respectively. If $ab\le0$, the linear term vanishes and the quadratic coefficient is nonpositive since $(|a|-|b|)^2\le 2(2-|a|-|b|)$. If $ab>0$, reverse all three signs if needed so $a,b>0$. The derivative at $c=1$ is nonpositive by $(a-b)^2\le 2(2-a-b)$. Thus in either case the minimum on $[-1,1]$ is at an endpoint. There $H_C=0$, so (3) follows from the second sign inequality already proved.

Use $r_j^2\le O_j\le1$, $O_C\le O_A+O_B$ and (3). They give
$$
\begin{aligned}
7\big((\delta_A-v_A)r_A^2+(\delta_B-v_B)r_B^2+\delta_C r_C^2\big)
&\le d_A O_A+d_B O_B+O_A O_B\\
&\quad+8d_C^2+d_C(O_A+O_B)\\
&\le PQ+7d_C^2.
\end{aligned}
$$
With $v_Av_B\le\delta_A\delta_B$ and $k_0,d_C\ge0$, (2) now proves $8PQ-7IS\ge0$.

## Negative excess really occurs

Take binary rank six with local plane generated by $z=1,u=2$, using binary column notation. Give unit weights to the ordinary columns
$$20,21,36,39,41,43,44,46,54,55.$$
The five counts are $(80,72,72,40,136)$. Hence the unnormalized excess $J_0 J_2-(J_zJ_u+J_zJ_{z+u}+J_uJ_{z+u})$ is $-64$. Yet all three local upper bounds hold. This example rules out imposing nonnegative excess on arbitrary binary tables. The proof above explicitly handles it.

Run `python3 glue_check.py` for direct four-coordinate elimination tests. They cover 1,006 triples of tables, including the displayed negative-excess table, the rank-five spike, degenerate tables and weighted examples. The script imports `split_check.py`.

## Necessary condition on every other projection

Let a weighted violation have the smallest possible number of elements. As in [split.md](split.md) its ordinary columns span the ambient space and its marks $e,f$ are independent. For **every** direction $z$ outside their plane, project the ordinary columns modulo $z$ and take the direct sum of the spans of the connected components of the resulting matroid. In at least one summand the two coordinates of $e,f$ must be linearly independent. This holds in the dual too.

To see this, suppose each summand sees dimension at most one. Since the field is binary, the two projected coordinates in each summand have the form $(v,0),(0,v),(v,v)$ or $(0,0)$ with $v$ nonzero in the first three cases. Merge each nonzero pattern into one group, respectively $A,B,C$, distributing all zero patterns arbitrarily among those groups. Since $z$ is outside the plane, at least two groups occur. Choose lifts $u_j$ of their vectors so that the two sums in the theorem equal the marks, taking a missing $u_j$ as zero. These lifts exist because any two of the three patterns are independent over the binary field, so the two required $z$-bits can be set arbitrarily. Each group with two local marks is smaller than the original instance and satisfies the three local inequalities. If it does not span the local ambient space without its marks, then $J_2=0$ and all inequalities hold trivially.

With three groups the theorem applies directly. For a missing group adjoin a new private dimension with one ordinary vector $w$ in that dimension of weight $R$, and replace the missing $u_j$ by $w$ in the two sums. The new group satisfies the local inequalities since $J_2=0$. Divide each global basis count by $R$ and take $R$ to infinity. Only bases containing the new ordinary vector survive, giving exactly the original four counts after contracting $w$. Thus the bound holds in the two-group case as well. This contradicts the presumed violation. Duality preserves minimality by taking complementary bases and reciprocal weights.
