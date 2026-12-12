# Four arbitrary qutrit outcomes at 163/200

**Exact computer-assisted theorem.** Every finite measurement on $\mathbb C^3$ with at most four outcomes is projective-simulable at $W=163/200=0.815$. The effects of the mixture are
\[
          W E_i+\frac{37}{600}\operatorname{tr}(E_i)I .
\]
All ranks are allowed. A label can occur repeatedly in a basis. Section 1 gives an elementary proof for the case of four rank-one **contacts**. Section 2 uses one integer certificate for the remaining rank pattern. Section 3 applies the result to larger systems at the Hesse target.

Use the [separation argument](../qutrit-three-quarters/Result.md) with $\alpha=37/600$. If the theorem fails, choose an extreme maximizing input with at most four nonzero effects. Its positive costs $A_i\succeq0$ satisfy $A_i E_i=0$. Every labelled orthonormal basis would have strictly positive loss
\[
          \sum_b(\operatorname{tr} A_{i_b}R_b-\alpha s_{i_b}),\qquad
                  s_i=\operatorname{tr}A_i .
\]
A zero cost wins by constant assignment. Rank three is thus impossible. Two effects of rank at least two have a common range vector, so transferring a small multiple of its projector between them with either sign contradicts extremality. Splitting the effects spectrally reduces all patterns to at most four rank-one contacts except for $(2,1,1,1)$.

## 1. Four rank-one contacts

Write $\sum_{i=1}^4 f_i f_i^*=I$ with $A_i f_i=0$. With fewer positive slots the frame consists of an orthonormal basis, so assume all four columns nonzero. Its Gram matrix is a rank-three projection. Rephase the columns so the kernel has unit vector $(\sqrt{b_i})$ with nonnegative entries. Then
\[
 f_i^* f_j=\delta_{ij}-\sqrt{b_i b_j},\qquad
 0\le b_i<1,\qquad \sum b_i=1 .
\]
For each omitted label $i$, the three columns
\[
         y_{ij}=f_j-\frac{\sqrt{b_j}}{1+\sqrt{b_i}}f_i,\qquad j\ne i ,
\]
are an orthonormal basis by substitution. Give column $j$ its own label. The cost is
$b_j f_i^*A_j f_i/(1+\sqrt{b_i})^2$.

Let $m=363/1000$. If some $b_i\ge m$, choose that deletion. For $Q_j=I-f_j f_j^*/(1-b_j)$ we have
\[
 y_{ij}^*A_j y_{ij}
 \le s_j\,\frac{b_j(1-b_i-b_j)}{(1-b_j)(1+\sqrt{b_i})^2}
 \le s_j\left(\frac{1-\sqrt{b_i}}{1+\sqrt{b_i}}\right)^2
 \le \alpha s_j .
\]
The first inequality uses $A_j\preceq s_j Q_j$. The second is equivalent to $(1-b_j-\sqrt{b_i})^2\ge0$. The endpoint comparison follows by squaring positive numbers in $(1-\alpha)(1+m)<2\sqrt m(1+\alpha)$.

Otherwise mix the four deletions in proportion to $(1+\sqrt{b_i})^2$. Before normalization the expected cost at label $j$ is exactly $b_j s_j$ since $A_j f_j=0$. Its total unnormalized occurrence weight is
\[
        4-b_j+2\sum_{i\ne j}\sqrt{b_i}
        \ \ge\ 4-m+2(\sqrt m+\sqrt{1-2m}).
\]
Indeed the other three entries are at most $m$ and have sum at least $1-m$. Reduce them to sum $1-m$, then minimize the concave sum of square roots at a vertex of the truncated simplex. Its three entries are $m,1-2m,0$ up to order. The displayed lower bound times $\alpha$ exceeds $m$, using $\sqrt m>0.60249$ and $\sqrt{1-2m}>0.52345$. This proves the claimed loss bound in expectation and hence on some labelled basis. [constants.py](constants.py) verifies the comparisons by fractions.

## 2. One rank-two effect and three rank-one effects

The surviving pattern has one cost supported on a line. Normalize it to a rank-one projector $Z$ and write $B$ for its effect, $u_iP_i$ for the other three. Then
\[
           B=I-\sum_{i=1}^3 u_iP_i,\quad 0\preceq B\preceq I-Z,
                    \quad A_i P_i=0.
\]
Use the [pure-cost reduction and certificate proof](../qutrit-pure-cost-exclusion/Result.md) with the following changes. The binary assignments give the trace ratio $R=1/\alpha-2$ and
\[
 x_i=\operatorname{tr}(ZP_i)<1-\alpha(3-4\alpha)
            -2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}<\xi=672017/10^6 .
\]
Thus $1=\sum u_i x_i$ and $37/25\le s=\sum u_i\le3$.

Use the uniform average over the six ordered distinct pairs of the three ordinary slots. At fixed first slot $X=P_i$ with weight $u$, the second slot $Y=P_j$ with weight $v$ gives the identities
\[
 {\bf E}[I-uX-2vY\mid i]=B,\qquad {\bf E}[u+2v\mid i]=s.
\]
These replace both occurrences of the conditional count in the earlier proof, including the scalar and operator contractions against $Z$ and the remaining weight constraints. In the bound $u+v\ge l-1$ with $l=37/25$, the remaining **one** weight is at most one. All other Gram factors, the vector and normal expansions, the two ordered orientations, and the zero and positivity arguments are as in the cited proof. In particular there are still three cost matrices in a local test, for $X,Y,Z$. The ternary positive matrices require no change to the equal-trace and completeness correction.

[replay.py](replay.py) checks 4,578 positive definite Gram matrices by integer elimination, 299 nonnegative multipliers, both endpoint comparisons and all residual charges over the single closed interval. In the notation of the earlier proof,
\[
  2\delta-R(\sigma_0+\sigma_1)-\sigma_2-2e(2R+1)
              \ \ge\ \frac{42981724874}{10^{12}}>0 .
\]
Thus strict loss is impossible. The margin is in certificate units. See the [exact log](wide-exact.log) and [Gaussian rational and mutation checks](audit.log).

## 3. A condition on arbitrary contact sets

Suppose a collection of unit rays with costs $A_i\succeq0$, $A_iP_i=0$ contains at most four selected labels with nonnegative coefficients $d_i$ such that $S=\sum d_iP_i$ is positive definite with condition number $M$. The whole collection need not resolve the identity. At visibility $V<W$, a labelled basis of nonpositive loss exists if
\[
             \left(\frac{\sqrt M-1}{\sqrt M+1}\right)^2
                            \le\frac{W-V}{3W}.                    \tag{1}
\]
Indeed take $T=S^{-1/2}$ and apply the four-outcome theorem to $F_i=d_i TP_iT$. For any unit vector $z$, with extremal eigenvalues $a,b$ of $T$, one has
\[
 \frac{\langle z,Tz\rangle^2}{\langle z,T^2z\rangle}
 \ge \frac{4ab}{(a+b)^2}.
\]
This follows from $T^2\preceq(a+b)T-abI$ and $((a+b)\langle z,Tz\rangle-2ab)^2\ge0$. Since $b/a=\sqrt M$, the expectation of the loss under the simulation of $F$ at $W$ is at most
\[
  \sum_i s_i\operatorname{tr}F_i
       \left[W\left(\frac{\sqrt M-1}{\sqrt M+1}\right)^2-\frac{W-V}{3}\right].
\]
This proves (1).

In particular for a resolution $\sum a_iP_i=I$, if deleting some terms leaves at most four and the deleted sum has operator norm at most $0.315$, take $V=79313/100000>v_H$ and $M\le200/137$. For $V=397/500$ one can delete up to $0.31$ in operator norm, and for $V=199/250$ up to $0.297$. The proof also applies to spectral splittings of the selected effects sharing a cost, provided the merged POVM has at most four outcomes. These results restrict separating contacts and leave the unrestricted Hesse theorem open.

## Verification

Run the following with Python 3.10+ and the standard library. The rational constant checks include all three deletion cutoffs.

~~~sh
python3 -IS constants.py
python3 -IS replay.py
python3 -IS audit.py
~~~

**Floating discovery.** The [numerical fit](wide.log) uses the [earlier numerical setup](../qutrit-pure-gram/Result.md#search-replay) through the inclusion of qutrit-six-orbit. The search files in this folder incorporate the new conditional count. In a separate copy run

~~~sh
XI=.672017 VIS=.815 MD=min2 LO=1.48 S=3 IT=65 SAVE=wide python capac.py 8
XI=.672017 python pack.py
~~~

The candidate file [band22.json.gz](band22.json.gz) is sufficient with the checker. The integer proof is independent of the numerical optimizer.

A [second numerical trial](high.log) at $0.833334$ on the whole interval $[1.425,3]$ missed. This does not give an upper bound. Its command is `XI=.701706 VIS=.833334 MD=min2 LO=1.425 S=3 IT=65 SAVE=high python capac.py 8`.
