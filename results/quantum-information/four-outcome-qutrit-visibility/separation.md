# Separation and the shifted loss test

Write $D_V(X)=VX+\alpha\operatorname{tr}(X)I$ with $V>0$ and $\alpha=(1-V)/3$. If a noisy measurement lies outside the compact convex hull of labelled bases, a separating functional with Hermitian coefficients $C_i$ has a strictly smaller value there than on any labelled basis.

Minimize the same functional over the noisy images of all POVMs with the given labels. Take an extreme minimizer $X$. Self-adjointness of $D_V$ for the trace pairing changes the objective to $\sum_i\operatorname{tr}(D_V(C_i)X_i)$. The semidefinite dual maximizes $\operatorname{tr}Y$ subject to $Y\preceq D_V(C_i)$ for all $i$. Equal effects give strict primal feasibility. Thus at a dual optimum
$$
A_i=D_V(C_i)-Y\succeq0,\qquad A_iX_i=0
$$
by complementary slackness. The matrix identity
$$
A_i-\alpha\operatorname{tr}(A_i)I
=V C_i-Y+\alpha\operatorname{tr}(Y)I
$$
shows that on any tuple summing to identity the shifted objective equals $V$ times the separating objective minus $V\operatorname{tr}Y$. In particular the shifted objective vanishes at $D_V(X)$ and is strictly positive on every labelled basis. A basis of projectors $R_b$ carrying labels $j_b$ incurs shifted loss
$$
\sum_b\left(\operatorname{tr}(A_{j_b}R_b)-\alpha\operatorname{tr}A_{j_b}\right).
$$
A constant label shows that each $A_i$ must have positive trace. Hence finding a basis of nonpositive shifted loss for every possible optimizing contact system proves the universal lower bound.
