# Two consequences for complex qutrit systems

Write $W=4/5$, $V=79313/100000>v_H$, $B=763/1000$, $\alpha_v=(1-v)/3$ and $D_v(E)=vE+\alpha_v\operatorname{tr}(E)I$. Use an arbitrary common orthonormal coordinate system for all conjugates and real parts. The existence of one such system satisfying the stated bounds suffices. See [complex.py](complex.py) and [the exact log](complex.log) for the numerical constant checks.

## A weighted condition on a dual witness

Let $\sum_j a_jP_j=I$ be a resolution by rank-one projectors with $a_j>0$, with positive semidefinite costs $A_j$ satisfying $A_jP_j=0$. Set $s_j=\operatorname{tr}A_j$ and suppose $\sum_j a_js_j>0$. There is an orthonormal basis with labels and nonpositive loss at visibility $V$ if

$$
 \frac{\sum_j a_js_j\|P_j-\overline P_j\|_{\rm op}^2}{\sum_j a_js_j}
 \le \frac{2(W-V)}{3W}=\frac{229}{40000}.
$$

In fact $F_j=a_j(P_j+\overline P_j)/2$ is a real POVM, so the [real theorem](Result.md) simulates $D_W(F_j)$. Pair its simulation with the original costs $A_j-\alpha_Vs_j I$. The expected loss is

$$
 \frac W2\sum_j a_j\operatorname{tr}(A_j\overline P_j)
       +(\alpha_W-\alpha_V)\sum_j a_js_j .
$$

Since $A_j\preceq s_j(I-P_j)$, the trace is at most $s_j(1-\operatorname{tr}P_j\overline P_j)=s_j\|P_j-\overline P_j\|_{\rm op}^2$. The expectation is therefore nonpositive. This excludes a strict separating witness at $V$ and at $v_H$ for this resolution and these costs.

A sufficient cost-independent condition is that each $P_j$ lies within $3/80$ in operator norm of a real rank-one projector in the same coordinates. The real approximants need not resolve the identity. The triangle inequality gives $\|P_j-\overline P_j\|_{\rm op}\le 3/40$ and $9/1600<229/40000$.

## A sufficient condition on the input POVM

Here the test applies directly to the given effects. For each nonzero effect put $t_i=\operatorname{tr} E_i$ and $E_i/t_i=R_i+\mathrm i S_i$, with $R_i$ real symmetric and $S_i$ real skew-symmetric. In an individual real orthonormal eigenbasis of $R_i$, write $r_j$ for its eigenvalues and $S_{jk}$ for the entries of $S_i$. Suppose that for each effect

$$
 \sum_{j<k,\ r_j+r_k>0} \frac{|S_{jk}|^2}{r_j+r_k}
 \le \left(\frac{11}{1000}\right)^2 .
$$

Then the POVM is projective-simulable at $V$. Rows with $r_j=0$ vanish in $S_i$ by positivity. For a rank-one normalized effect $P$, $R$ has rank at most two, and the condition reduces to $\|P-\overline P\|_{\rm op}\le 22/1000$. This follows from $r_1+r_2=1$ on a plane containing the support and the norm of the single skew pair.

To prove the assertion let $p=9/10$, $d=V-pW=7313/100000$ and $g=(pW+(1-p)B-V)/3=317/300000$. Then $dg>V^2(11/1000)^2$. Define

$$
 G_i=\frac{t_i}{(1-p)B}\left(dR_i+V\mathrm i S_i+gI\right)
$$

and set $G_i=0$ on zero effects. Conjugate the numerator matrix by $(dR_i+gI)^{-1/2}$. The result is the identity plus a Hermitian imaginary skew-symmetric matrix. Its skew term has squared operator norm

$$
 V^2\sum_{j<k}\frac{|S_{jk}|^2}{(dr_j+g)(dr_k+g)}
 \le \frac{V^2}{dg}\sum_{j<k,\ r_j+r_k>0}
             \frac{|S_{jk}|^2}{r_j+r_k}<1 .
$$

The norm identity holds because a real skew-symmetric matrix of order three has two equal nonzero singular values when its rank is two. Thus $G_i\succeq 0$. The traces are $t_i$ and the sum is $I$, since $d+3g=(1-p)B$, $\sum_i t_iR_i=I$ and $\sum_i t_iS_i=0$. Direct substitution gives

$$
 D_V(E_i)=pD_W(t_iR_i)+(1-p)D_B(G_i).
$$

Apply the real theorem to the first POVM and the [unrestricted 763/1000 theorem](../qutrit-residual-compression/Result.md) to the second. This proves the claim at arbitrary outcome count and effect ranks. The [baseline replay](base763.log) is included.
