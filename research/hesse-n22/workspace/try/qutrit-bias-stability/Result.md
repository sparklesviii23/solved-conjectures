# A quantitative bias criterion at the exact qutrit Hesse visibility

**Exact computer-assisted theorem.** Suppose $\sum_i p_iP_i=I/3$ for at most nine positive probabilities and unit qutrit rays $P_i=v_iv_i^*$. Put
\[
 t_H=(1+4\cos(\pi/9))/6,\qquad
 \alpha=(1-t_H)/3,\qquad q=\sqrt{1-2\alpha},\qquad T=9q^2 .
\]
Let $A_i\succeq 0$ with $A_iP_i=0$. Define
\[
 s_i=\operatorname{tr}A_i,\qquad \beta_i=\frac{2\lambda_{\max}(A_i)}{s_i}-1,
 \qquad b_i=2(1-(1+\beta_i)^{-1/2})\le\beta_i .
\]
Take $\beta_i=0$ if $s_i=0$. Prices $s_i$ need no restriction. Write
\[
 x_{ij}=\operatorname{tr}(P_iP_j),\quad h=\sum p_i^2,\quad
 \nu=\sum_{i,j}p_ip_jx_{ij}^2-\tfrac16,\quad
 G=\tfrac{251}{1000}\nu+\tfrac{25951}{40000}(h-\tfrac19).
\]
In the sum $\rho_i=\sum_{j,k}p_jp_k$, use only ordered pairs such that $i,j,k$ are distinct and all three pairwise squared overlaps are below $12/25$.

If every labelled orthonormal basis has strictly positive total loss
$\sum_{m=1}^3(\langle e_m,A_{i_m} e_m\rangle-\alpha s_{i_m})$, then
\[
 \boxed{\quad 0<G<\frac{423}{50}\sum_i p_i b_i\rho_i .\quad} \tag{1}
\]
In particular the Hesse visibility holds for all such cost systems with
$\sum p_i\beta_i\le 10^{-15}$. This small uniform bound uses the earlier
[alignment theorem](../qutrit-sic-alignment/Result.md). The defect-dependent bound (1) can be much larger. It weighs bias only at labels in triples that could contribute a gain. This is a restriction on possible separators. The unrestricted Hesse theorem remains open.

## 1. Gain in the simultaneous amplitude test

Use the [simultaneous column proof](../qutrit-uniform-columns/Result.md) with its definitions of the symmetric polynomial $W$, the indicator $J_x$ of repeated labels on the edge of squared overlap $x$, and cyclic averaging $\langle\cdot\rangle$. Modify that polynomial to
\[
 W^+=W+\frac14\left\langle(1-J_x)(x-1/4)^2\right\rangle .
\]
The term is zero at all Hesse equality types and its required first derivatives vanish. Its expectation under three independent draws from $p$ is
$\tfrac14(\nu-\tfrac9{16}(h-\tfrac19))$, by expanding the square and using $\mathbb E x=1/3$. Thus $\mathbb E W^+\ge G$ by the harmonic squares and centred terms in the cited proof. In particular $\nu\ge\tfrac9{16}(h-\tfrac19)\ge0$.

The same rational local and global tests with the modified polynomial [pass](gain.log). On every triple that admits no assignment with all three amplitudes strictly above $q$, one has $W^+\le0$. Repeated labels also give $W^+\le0$. In [gain.py](gain.py) the two endpoint polynomials for distinct labels add one twelfth of the sum of three squared deviations. The double-label polynomials add one sixth of the squared deviation at the variable edge. The triple collision stays at zero. The actual polynomial is the affine interpolation specified in the cited proof. [audit.py](audit.py) checks the finite weight bounds by a separate calculation on 129,336 triangles.

Whenever $W^+>0$, the three rays are independent, since otherwise the sum of matched squared amplitudes is at most two by projection onto their span. Also every squared overlap is below $4q^2(1-q^2)<12/25$. Indeed a pair of unit columns of overlap modulus $\sqrt x$ has maximal sum of two assigned amplitudes $\sqrt{2+2\sqrt{1-x}}$ by the polar formula.

## 2. Clipping a weighted polar factor

Consider a distinct triple with $W^+>0$. Write $V=[v_1,v_2,v_3]$, renumbering within this triple. Let
\[
 q_i=\sqrt{1-2\alpha/(1+\beta_i)}.
\]
If all three amplitudes can reach $q_i$ simultaneously then every individual loss is nonpositive, since $A_i\preceq s_i(1+\beta_i)(I-P_i)/2$. Suppose no such assignment exists. Then
\[
 \delta=\min_{a_i\ge0,\ \sum a_i=1}
       \left(\|V\operatorname{diag}(a)\|_*-\sum a_iq_i\right)<0 ,
\]
where the norm is the sum of the singular values. To see the strict sign, minimize first with $a_i\ge\varepsilon$ for $0<\varepsilon<1/3$. By independence the unitary polar factor $U$ is unique and the derivatives are $(U^*V)_{ii}-q_i$. They are real, equal to a common $\mu$ on free indices, and at least $\mu$ on indices at their lower bounds. Their $a$-weighted mean equals the objective and is at most $\mu+6\varepsilon$, as each derivative lies in $[-1,1]$. If $\delta\ge0$, a limit of such polar bases as $\varepsilon\to0$ meets every threshold.

Take any minimizer with support $J$, which has at least two elements since $q_i<1$. Use the isometric polar factor $U_J$ on this support, with columns $u_i$. Differentiation within the face gives
\[
 c_i=u_i^*v_i=q_i+\delta\quad (i\in J).
\]
The original simultaneous assignment gives $\|V\operatorname{diag}(a)\|_*\ge q$, so $c_i\ge2q-\max_j q_j>2q-1>\sqrt{2/3}$.

Put $d_i=\min(c_i,q)$ and replace the supported columns by
\[
 v'_i=d_i u_i+\sqrt{\frac{1-d_i^2}{1-c_i^2}}\,(v_i-c_i u_i),
 \qquad
 a'_i=a_i\sqrt{\frac{1-c_i^2}{1-d_i^2}} .
\]
Leave other rays unchanged. The new columns still have unit norm and lie in the same support span. The matrix $U_J^*V'_J\operatorname{diag}(a'_J)$ has exactly the old off-diagonal entries and real diagonal $d_i a'_i$. It is Hermitian and strictly diagonally dominant, because the sum of absolute off-diagonal entries in column $i$ is at most $\sqrt{2(1-d_i^2)}a'_i<d_i a'_i$. It is positive definite. The old isometry therefore remains polar. The new nuclear norm on that support is $\sum d_i a'_i\le q\sum a'_i$. No basis can strictly beat $q$ simultaneously there. This gives $W^+\le0$ at the modified triple.

Along the shorter great circle from $v_i$ to $v'_i$ the angular displacement is at most
\[
 \arcsin\sqrt{2\alpha}-\arcsin\sqrt{2\alpha/(1+\beta_i)}
 \le \frac{\sqrt{2\alpha}}{2q}b_i<\frac15 b_i
\]
when $\beta_i>0$, and is zero otherwise. The last bound uses $T>225/29$.


## 3. Angular derivative

Take the distinct-label polynomial $w=W^+$, first at either endpoint. Let $x,y,z$ denote overlaps opposite $i,j,k$, and $D$ the determinant of their unit Gram matrix. Set $s=w_y,t=w_z,u=w_D$. Vary $v_i$ at unit angular speed with derivative orthogonal to it. The derivative of $w$ is given by the derivative of the expectation of the frozen Hermitian matrix
\[
 H=sP_k+tP_j+uN,
\]
where $N$ is $1-x$ times the projector normal to the other two columns. This follows from $D=\operatorname{tr}(P_iN)$. By Cauchy-Schwarz the squared derivative is at most four times the variance of $H$ in $v_i$. Expanding gives
\[
 4\bigl[s^2y+t^2z+st(D+x+y+z-1)+u^2(1-x)D-(sy+tz+uD)^2\bigr]. \tag{2}
\]
Here the cross term uses twice the real triple product. All terms mixing $N$ with $P_j,P_k$ vanish in $H^2$.

[slope.py](slope.py) bounds (2) by 197 on $x,y,z\le1/2$ for physical triples. Order the overlaps from largest to smallest and write them as $(r,2ra,4rab)$ with $r,a,b\in[0,1/2]$. Only three orders are needed by symmetry in $y,z$. The Schur complement at the ray shared by the two largest overlaps gives $D=(1-r)(1-2ra)f$ with $0\le f\le1$. After substitution, expand in the tensor Bernstein basis, elevating the last degree to 12. The coefficient from a power $x^k$ at index $j$ in degree $n$ on $[0,L]$ is $L^k\binom{j}{k}/\binom{n}{k}$. The checker uses exact integers after clearing denominators and verifies a rational point for each conversion. The three ceilings on control coefficients are 152, 181 and 197 at both endpoints. Consequently the absolute angular derivative is strictly below $141/10$, also after interpolation.

## 4. Averaging

Move the columns along the arcs of Section 2 until the first zero of $W^+$. Throughout the positive part all overlaps are below $12/25$, so the derivative bound applies. It gives
\[
 W^+<\frac{141}{50}\sum_{i\text{ in triple}} b_i .
\]
Under strict separation the [SIC alignment result](../qutrit-sic-alignment/Result.md) implies $\nu>4\cdot10^{-14}$, hence $G>0$ and some triple has positive gain. Average the last inequality over positive triples only. Bounding their incidence by $\rho_i$ and accounting for the three possible positions gives (1). Finally $\rho_i\le1-h\le8/9$, proving the stated uniform consequence.

## Verification and negative results

Run from this directory using Python 3.10+ and the standard library only.

~~~sh
python3 -IS gain.py
python3 -IS audit.py
python3 -IS slope.py
python3 -IS failure.py
~~~

[Gain log](gain.log) · [audit](audit.log) · [derivative](slope.log) · [obstruction](failure.log).

**Exact obstruction for this polynomial family.** The coefficient $1/4$ works. Taking $3/10$ or above fails on $(x,y,z,D)=(0,0,119/250,131/250)$, realized by $e_1,\sqrt{119/250}e_1+\sqrt{131/250}e_2,e_3$. The pair bound precludes simultaneous success, yet both endpoint values exceed $21/100000$ by [failure.py](failure.py). At $13/50$ the depth-limited verification left a box unresolved at depth 20. This gives no disproof at $13/50$. To replay that inconclusive trial, replace the assignment of CREDIT in a copy of gain.py by CREDIT=F(13,50).

**Floating-point comparison only.** With NumPy and SciPy installed, run `python3 probe.py`. The [search](probe.log) for large angular derivatives gave about 12.89. The proof uses the larger rational bound above.
