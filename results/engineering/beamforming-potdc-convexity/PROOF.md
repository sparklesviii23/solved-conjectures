# Proofs

## 0. Setting

Source: A. Khabbazibasmenj and S. A. Vorobyov, arXiv:1212.3624v1. Equation numbers below refer to that preprint.

Let $`A=\hat R+\gamma I\succ0`$, $`G=Q^HQ\succeq0`$ and $`0<\eta<\sqrt{\lambda_{\max}(G)}`$. Write $`s=\sqrt\alpha`$ and $`C(\alpha)=(\sqrt\alpha-1)^2/\eta^2`$. The function in (24) is

```math
k(\alpha)=\min\{\operatorname{tr}(AW):\ \operatorname{tr}(GW)=\alpha,\ \operatorname{tr}W\le C(\alpha),\ W\succeq0\},\qquad \theta_1\le\alpha\le\theta_2,
```

with $`\theta_1=(1-\eta/\sqrt{\lambda_{\max}(G)})^{-2}`$ and $`\theta_2=\lambda_{\max}(A^{-1}G)\,w_0^HAw_0`$. Here $`w_0`$ is any point with $`\|Qw_0\|-\eta\|w_0\|\ge1`$.

**Conjecture 1 of the source.** The function $`k`$ is convex on $`[\theta_1,\theta_2]`$.

The minimum of $`k`$ is the optimal value of the beamforming problem. The worst-case SINR is its reciprocal.

**Algorithm 1 of the source.** From the current point $`\alpha_c=r^2`$, replace $`\sqrt\alpha`$ by its tangent at $`\alpha_c`$. The trace bound becomes $`\operatorname{tr}W\le C_r(\alpha):=[\alpha(1-1/r)+1-r]/\eta^2`$. Minimise over $`(W,\alpha)`$ with $`\theta_1\le\alpha\le\theta_2`$, and repeat. The source permits any start in $`[\theta_1,\theta_2]`$. Its simulations start at $`(\theta_1+\theta_2)/2`$ unless stated otherwise. This point is called the *default start* here. It depends on the choice of $`w_0`$. Because $`\sqrt\alpha`$ is concave, $`C_r\le C`$, with equality at $`\alpha_c`$.

## 1. Tools

**Lemma 1 (lower bounds).** For $`\mu\ge0`$ let $`\nu(\mu)=1/\lambda_{\max}((A+\mu I)^{-1}G)`$ and $`f_\mu(\alpha)=\nu(\mu)\alpha-\mu C(\alpha)`$. Then $`k\ge f_\mu`$. For $`\alpha>\theta_1`$, $`k(\alpha)=\max_{\mu\ge0}f_\mu(\alpha)`$. Every $`f_\mu`$ is concave in $`\alpha`$, and strictly concave if $`\mu>0`$.

*Proof.* By definition $`A+\mu I-\nu(\mu)G\succeq0`$. For feasible $`W`$, $`\operatorname{tr}(AW)\ge\nu(\mu)\operatorname{tr}(GW)-\mu\operatorname{tr}W\ge f_\mu(\alpha)`$. If $`\alpha>\theta_1`$, then $`\alpha/\lambda_{\max}(G)<C(\alpha)`$, so a strictly feasible $`W\succ0`$ exists, and strong duality with attainment holds. Last, $`f_\mu(\alpha)=(\nu-\mu/\eta^2)\alpha+2\mu\sqrt\alpha/\eta^2-\mu/\eta^2`$. ∎

**Lemma 2 (diagonal case).** Let $`A=\operatorname{diag}(a_i)`$ and $`G=\operatorname{diag}(g_i)`$. Then $`k(\alpha)=\alpha\,M(C(\alpha)/\alpha)`$, where $`M(c)=\min\{\sum v_ia_i/g_i:\sum v_i/g_i\le c,\ \sum v_i=1,\ v\ge0\}`$.

*Proof.* The diagonal part of a feasible $`W`$ is feasible with the same cost. Put $`w_i=\alpha v_i/g_i`$. (Indices with $`g_i=0`$ only add cost and trace.) ∎

$`M`$ is convex, nonincreasing and piecewise linear. Its corners are points $`(1/g_i,a_i/g_i)`$. The ratio $`C/\alpha=(1-1/s)^2/\eta^2`$ increases with $`s`$. Hence:

* A corner $`i`$ with $`\sqrt{g_i}>\eta`$ is reached at $`s_i=\sqrt{g_i}/(\sqrt{g_i}-\eta)`$, with value $`k=a_i/(\sqrt{g_i}-\eta)^2`$. A corner with $`\sqrt{g_i}\le\eta`$ is not reached, because $`C/\alpha<1/\eta^2`$.
* On the edge between corners $`i,j`$ with $`g_i>g_j`$,

```math
k=\nu s^2-\frac{\mu}{\eta^2}(s-1)^2,\quad \mu=\frac{a_ig_j-a_jg_i}{g_i-g_j}>0,\quad \nu=\frac{a_i-a_j}{g_i-g_j}. \qquad(1)
```

* After the last corner, if it is reached, $`k=\alpha/\lambda_{\max}(A^{-1}G)`$.

**Lemma 3 (one step of Algorithm 1).** Let $`A,G`$ be diagonal. Let $`\alpha_c=r^2`$ be on an edge that starts at corner $`i`$, $`r>s_i`$, with $`k`$ increasing on $`[s_i^2,\alpha_c]`$ and with a positive left derivative $`k'(\alpha_c)>0`$. Assume that corner $`i`$ is the first corner ($`s_i^2=\theta_1`$), or that $`k`$ decreases on an interval that ends at $`s_i^2`$. Then the next iterate is

```math
\alpha^+=\frac{r-1}{1-1/r-\eta^2/g_i},\qquad s_i^2<\alpha^+<\alpha_c,
```

and the iterates converge to the false or true local minimum $`s_i^2`$.

*Proof.* The function minimised in the step is $`l(\alpha)=\alpha M(C_r(\alpha)/\alpha)`$. It is convex, because $`\alpha M(x/\alpha)`$ is jointly convex and $`C_r`$ is affine. The ratio $`C_r/\alpha`$ increases with $`\alpha`$, and it equals $`1/g_i`$ at $`\alpha^+`$. For $`r>s_i`$, $`C_r(s_i^2)<C(s_i^2)=s_i^2/g_i`$, so $`\alpha^+>s_i^2`$. On $`[\alpha^+,\alpha_c]`$, $`l=\nu\alpha-\mu C_r`$ is affine. Its slope $`\nu-(\mu/\eta^2)(1-1/r)`$ equals $`k'(\alpha_c)>0`$. To the left of $`\alpha^+`$ there are two cases. If $`i`$ is the first corner, there is no feasible point. Otherwise the slope on the previous edge is $`\nu'-(\mu'/\eta^2)(1-1/r)\le\nu'-(\mu'/\eta^2)(1-1/s_i)`$. The right side is the left derivative of $`k`$ at $`s_i^2`$. By (1), $`dk/ds`$ is linear on an edge and equals $`2\mu'/\eta^2>0`$ at $`s=0`$, so a decrease before the corner makes this left derivative negative. By convexity, $`\alpha^+`$ is the unique minimiser. The assumptions hold again at $`\alpha^+`$, because on the edge $`dk/ds`$ is linear in $`s`$, positive at $`s=0`$ and positive at $`s=r`$, so it is positive between. The sequence decreases and is bounded below by $`s_i^2`$. A limit $`r^2`$ satisfies $`r^2(1-\eta^2/g_i)-2r+1=0`$. Its roots are $`s_i`$ and $`1/(1+\eta/\sqrt{g_i})<1`$. ∎

## 2. The conjecture is false

**Theorem 1.** Let $`A=\operatorname{diag}(1/2,5)`$, $`Q=\operatorname{diag}(1,2)`$, $`\eta=1/2`$. Then $`\theta_1=16/9`$, $`\theta_2\ge4`$ for every $`w_0`$, and

```math
k(\alpha)=-\tfrac52\alpha+8\sqrt\alpha-4\ \ (16/9\le\alpha\le4),\qquad k(\alpha)=\alpha/2\ \ (\alpha\ge4).
```

So $`k(16/9)=20/9<k(64/25)=12/5>k(4)=2`$. The function is not convex and not quasi-convex. The set of $`(A,Q,\eta)`$ for which $`k`$ is not quasi-convex contains a nonempty open set of (in general non-commuting) matrices.

*Proof.* In (1), with $`g=(1,4)`$, $`\mu=1`$ and $`\nu=3/2`$. The minimum of $`k`$ is 2, so $`\theta_2\ge\lambda_{\max}(A^{-1}G)\cdot2=4`$. For the open set, use three points $`\theta_1<\alpha_1<64/25<4`$ with $`\alpha_1`$ close to $`\theta_1`$ and the strict inequalities $`k(\alpha_1)<k(64/25)>k(4)`$. At a fixed $`\alpha>\theta_1`$, strict feasibility holds and the minimisers stay bounded, so $`k(\alpha)`$ depends continuously on $`(A,Q,\eta)`$. The endpoint $`\theta_2`$ can fall slightly below 4, and then a point slightly to the left of 4 replaces it. ∎

`verify.py`, check 2, gives an exact rational certificate for one non-commuting matrix.

**Theorem 2 (commuting matrices).** Let $`AG=GA`$. Then $`k`$ is convex on $`[\theta_1,\theta_2]`$ if and only if some eigenvector of $`G`$ for $`\lambda_{\max}(G)`$ is also an eigenvector of $`A^{-1}G`$ for $`\lambda_{\max}(A^{-1}G)`$. In that case $`k`$ is linear.

*Proof.* Diagonalise both. Let $`m_0=M(1/\lambda_{\max}(G))`$ be the value at the first corner and $`m_\infty=1/\lambda_{\max}(A^{-1}G)`$ the smallest value of $`M`$. The condition is $`m_0=m_\infty`$. If it holds, $`M`$ is constant and $`k`$ is linear. If not, the first edge has $`\mu>0`$, and by (1) $`k`$ is strictly concave on an interval that starts at $`\theta_1`$. It remains to see that $`\theta_2>\theta_1`$. Let $`\alpha^*`$ minimise $`k`$. Then $`\theta_2\ge k(\alpha^*)/m_\infty\ge\alpha^*\ge\theta_1`$. Equality throughout gives $`k(\theta_1)=m_\infty\theta_1`$, that is $`m_0=m_\infty`$. ∎

## 3. The loss has no bound

**Theorem 3.** Let $`\eta=1`$, $`Q=\operatorname{diag}(2,5)`$, $`A=\operatorname{diag}(1,t)`$ with $`t\ge16`$. The optimal value is 1. For every start with $`5/4\le\sqrt\alpha\le4/3`$, Algorithm 1 converges to $`\theta_1=25/16`$, where the value is $`t/16`$.

*Proof.* The corners are $`s=5/4`$ (value $`t/16`$) and $`s=2`$ (value 1). On the edge, $`\mu=(4t-25)/21`$ and $`\nu=(t-1)/21`$. By (1), $`k`$ increases for $`s<\mu/(\mu-\nu)=(4t-25)/(3t-24)`$, and this number exceeds $`4/3`$. For $`\sqrt\alpha>5/4`$ use Lemma 3 with the first corner. The start $`\sqrt\alpha=5/4`$ is $`\theta_1`$ itself. There the slope of the convex function $`l`$ to the right is $`\nu-\mu/5=(t+20)/105>0`$, so the algorithm stays at $`\theta_1`$. The start is admissible, because $`\theta_2\ge4`$. ∎

**Theorem 4 (default start).** Let $`V\ge2`$, $`S=4V`$, $`\eta=1`$ and

```math
Q=\operatorname{diag}\Big(2,\frac{S}{S-1},\frac{2S}{2S-1}\Big),\qquad A=\operatorname{diag}\Big(1,\frac{V}{(S-1)^2},\frac{2}{(2S-1)^2}\Big).
```

Let $`w_0`$ be the feasible principal eigenvector of $`Q^HQ`$ with the smallest length. (It is also an optimal point, so it gives the smallest possible $`\theta_2`$.) The optimal value is 1. Algorithm 1 from its default start $`(\theta_1+\theta_2)/2`$ converges to $`\alpha=S^2`$, where the value is $`V`$.

*Proof.* The three candidate corners are at $`s=2,S,2S`$ with values $`1,V,2`$. The values of $`a_i/g_i`$ are $`1/4`$, $`V/S^2=1/(16V)`$ and $`1/(2S^2)=1/(32V^2)`$, which decrease. Let $`(\mu_1,\nu_1)`$ and $`(\mu_2,\nu_2)`$ belong to the first and second edge.

*Convex chain.* $`-\mu`$ is the slope of $`M`$. We have

```math
\mu_1=\frac{1/4-1/(16V)}{(1-1/S)^2-1/4}\ge\frac13\Big(1-\frac1{4V}\Big)\ge\frac7{24},\qquad
\mu_2=\frac{(V-1/2)/S^2}{(1-\frac1{2S})^2-(1-\frac1S)^2}=\frac{V-1/2}{4V-3/4}<\frac14 .
```

So all three points are corners, and the minimum of $`k`$ is the smallest corner value, 1.

*Left of $`S`$.* By (1), $`k`$ decreases just before $`s=S`$ if $`\nu_1S<\mu_1(S-1)`$. Since $`\nu_1=V/S^2+\mu_1(1-1/S)^2`$, this is $`\mu_1(S-1)>V`$. The bound on $`\mu_1`$ gives $`\mu_1(S-1)\ge(4V-1)^2/(12V)`$, and $`(4V-1)^2-12V^2=4V^2-8V+1>0`$ for $`V\ge2`$.

*Right of $`S`$.* Here $`\nu_2=\frac1{2S^2}+\mu_2(1-\frac1{2S})^2`$. By (1), $`k`$ increases while $`1/s>1-\nu_2/\mu_2`$. Now $`1-\nu_2/\mu_2<\frac1S-\frac1{4S^2}`$, so $`k`$ increases at least up to $`s=4S^2/(4S-1)>S+\frac14`$.

*Start.* $`\theta_1=4`$, $`\lambda_{\max}(A^{-1}G)=2S^2`$ and $`w_0^HAw_0=1`$, so $`\theta_2=2S^2`$ and the start is $`S^2+2`$. Because $`S\ge8`$, $`(S+\frac14)^2>S^2+2`$. Lemma 3 applies to corner $`S`$. ∎

A smaller example with $`V=4`$ has $`S=12`$: $`Q=\operatorname{diag}(2,\frac{12}{11},\frac{24}{23})`$, $`A=\operatorname{diag}(1,\frac4{121},\frac2{529})`$. The start is 146, the limit is $`\alpha=144`$, the value is 4 and the optimum is 1. `verify.py`, check 4, tests the same inequalities for it exactly.

The choice of $`w_0`$ matters. Let $`c\ge1`$ be the cost of $`w_0`$. Then $`\theta_2=2cS^2`$ and the default start is $`cS^2+2`$. By Lemma 3, the limit and the loss do not change while this start is left of the local maximum on the second edge (for $`V=4`$, $`S=16`$, up to about $`c=1.38`$). In numerical runs with larger $`c`$, the algorithm stopped at $`\theta_2`$ or at $`4S^2`$, with a value between 2 and $`V`$.

**Proposition 4a (two antennas are sufficient).** Let $`S\ge25`$, $`\eta=1`$, $`Q=\operatorname{diag}(2,\frac S{S-1})`$, $`A=\operatorname{diag}(1,\frac{25}{16(S-1)^2})`$, and choose $`w_0`$ as in Theorem 4. The optimal value is 1. From the default start, Algorithm 1 goes in one step to $`\theta_2=16S^2/25`$ and stays there. The value at $`\theta_2`$ is larger than $`8S/75`$.

*Proof.* The corners are $`s=2`$ (value 1) and $`s=S`$ (value $`25/16`$), so the optimal value is 1. Further $`\theta_1=4`$, $`\lambda_{\max}(A^{-1}G)=16S^2/25`$ and $`w_0^HAw_0=1`$. So $`\theta_2=16S^2/25<S^2`$, and the default start is $`8S^2/25+2`$. On the edge, (1) gives

```math
\mu=\frac{S^2-25/4}{(3S-2)(S-2)},\qquad \nu=\frac{(S-1)^2-25/16}{(3S-2)(S-2)},
```

and $`k`$ decreases for $`s>\mu/(\mu-\nu)=(S^2-\frac{25}4)/(2S-\frac{91}{16})`$. This number is less than $`\frac{14}{25}S`$ if $`\frac3{25}S^2-\frac{637}{200}S+\frac{25}4>0`$, which is true for $`S\ge25`$. Since $`(\frac{14}{25})^2<\frac8{25}`$, $`k'<0`$ at the default start and up to $`\theta_2`$. In the step from $`\alpha_c`$, $`C_r/\alpha\le C/\alpha<1/g_2`$ for $`\alpha<S^2`$. So $`l`$ is affine on $`[\alpha_c,\theta_2]`$ with the slope $`k'(\alpha_c)<0`$. Since $`l`$ is convex, $`\theta_2`$ is its only minimiser. For $`\alpha_c=\theta_2`$, $`C_r/\alpha`$ is strictly between $`1/g_1`$ and $`1/g_2`$ at $`\theta_2`$. So $`l`$ is affine with the slope $`k'(\theta_2)<0`$ on an interval that ends at $`\theta_2`$. By convexity $`\theta_2`$ is again the only minimiser, and the algorithm stays there. With $`s=4S/5`$ in (1),

```math
k(\theta_2)=\frac{\frac8{25}S^3+\frac{66}{25}S^2-10S+\frac{25}4}{3S^2-8S+4}>\frac{8S}{75}. \qquad\blacksquare
```

The limit here is the end of the search interval, not an interior false minimum. For $`S=100`$ the value is more than 10.6 times the optimum.

## 4. Where the practical consequence is safe

**Theorem 5 (point source).** If $`G`$ has rank one, then $`s\mapsto k(s^2)`$ is convex. Every local minimum of $`k`$ is then global.

*Proof.* Let $`G=gg^H`$ and let $`W`$ be feasible at $`\alpha=s^2`$, so $`g^HWg=s^2>0`$. Put $`w=Wg/s`$. By the Cauchy-Schwarz inequality for the form $`W`$, $`|x^HWg|^2\le(x^HWx)(g^HWg)`$ for all $`x`$, so $`ww^H\preceq W`$. Hence $`g^Hw=s`$, $`\|w\|^2\le\operatorname{tr}W`$ and $`w^HAw\le\operatorname{tr}(AW)`$. So a rank-one solution is optimal, also at $`\theta_1`$. Then $`k(s^2)=\min\{w^HAw: g^Hw=s,\ \eta\|w\|\le s-1\}`$. This is a partial minimum of a jointly convex problem in $`(w,s)`$. ∎

The function $`k`$ itself can still be non-convex in $`\alpha`$ here. The survey found this numerically.

**Theorem 6 (test for a simple largest eigenvalue).** Suppose that on an interval of $`\mu`$ the largest eigenvalue of $`(A+\mu I)^{-1}G`$ is simple, with eigenvector $`v(\mu)`$. Let $`c(\mu)=v^Hv/(v^HGv)`$ and suppose $`c'(\mu)<0`$. Then the points $`\alpha(\mu)=(1-\eta\sqrt{c(\mu)})^{-2}`$, where $`\eta\sqrt c<1`$, trace an interval on which $`k`$ is convex if and only if

```math
-\frac{\mu\,c'(\mu)}{2\,c(\mu)}\ \le\ 1-\eta\sqrt{c(\mu)} .
```

*Proof.* First-order perturbation gives $`\nu'(\mu)=c(\mu)`$. The maximiser of $`f_\mu(\alpha)`$ satisfies $`c(\mu)=C(\alpha)/\alpha=(1-1/s)^2/\eta^2`$; $`\nu`$ is concave, so this condition is sufficient. By the envelope theorem $`k'(\alpha)=\nu-(\mu/\eta^2)y`$ with $`y=1-1/s=\eta\sqrt c`$. Its derivative in $`\mu`$ is $`(y^2-y-\mu y')/\eta^2`$. Since $`\alpha`$ decreases with $`\mu`$, $`k`$ is convex if and only if $`-\mu y'\le y(1-y)`$. Use $`y'/y=c'/(2c)`$. ∎

For commuting matrices $`c`$ is piecewise constant, so Theorem 6 does not apply. If $`c`$ does not jump at any $`\mu>0`$, then $`k`$ is linear. If $`c`$ jumps at $`\mu_0>0`$, then $`k=f_{\mu_0}`$ for all $`\alpha`$ with $`C(\alpha)/\alpha`$ between the two values of $`c`$, so $`k`$ is strictly concave there. The same holds at every eigenvalue crossing where $`c`$ jumps. This agrees with Theorem 2.

**Theorem 7 (certified lower bound).** For all $`\theta_1\le a<b\le\theta_2`$ and every finite set $`N`$ of multipliers,

```math
\min_{[a,b]}k\ \ge\ \max_{\mu\in N}\min\{f_\mu(a),f_\mu(b)\}.
```

For every $`\varepsilon>0`$ there are a finite set $`N`$ and a finite partition for which the smallest of these bounds is at least $`\min k-\varepsilon`$.

*Proof.* A concave function on $`[a,b]`$ is smallest at an endpoint, so Lemma 1 gives the bound. For the second part, $`k`$ is continuous on $`(\theta_1,\theta_2]`$. It is also continuous at $`\theta_1`$: it is lower semicontinuous because $`A\succ0`$ bounds the minimisers, and $`(\alpha/\theta_1)W`$ is feasible at $`\alpha`$ if $`W`$ is optimal at $`\theta_1`$. For each $`\mu`$, $`f_\mu(\theta_1)`$ is the limit of $`f_\mu(\alpha)`$. The value at $`\theta_1`$ equals $`\sup_\mu f_\mu(\theta_1)`$, because a convex conic problem with bounded minimisers has no duality gap. The finite maxima of the $`f_\mu`$ form an increasing directed family of continuous functions with supremum $`k`$. By Dini's theorem, one finite set $`N`$ gives a maximum above $`k-\varepsilon/2`$ everywhere. The functions in $`N`$ are uniformly continuous, so a fine partition loses at most $`\varepsilon/2`$. ∎

This is the dual form of the lower bound in Section IV-B of the source. The source replaces the trace constraint by its convex hull on each subinterval, and states without proof that the bound becomes tighter with more subintervals. Added here are the closed form with one eigenvalue per multiplier, the convergence proof and an adaptive bisection. `global_solve.py` uses this bound. Its upper value is the cost of an explicit feasible $`w`$. Both values are computed in floating point.

## 5. Remark on the minimax problem

Y. Huang, Z. Huang, S. A. Vorobyov and Z.-Q. Luo (arXiv:2604.14713v1, Theorem III.10) state that the maximin and minimax SINR problems have the same value for convex closed uncertainty sets.

**Proposition 8.** Let $`A=\operatorname{diag}(1/2,5)`$ be known exactly, and let $`\|Q-\operatorname{diag}(1,2)\|_F\le1/2`$. The maximin SINR is $`1/2`$, and the minimax SINR exceeds $`3/5`$.

*Proof.* The inner minimum of $`\|Qw\|`$ is $`\max(\|\operatorname{diag}(1,2)w\|-\|w\|/2,0)`$. So the maximin value is $`1/\min k=1/2`$ by Theorem 1. For a fixed $`Q`$, the largest SINR over $`w`$ is at least $`2\|Qe_1\|^2`$ and at least $`\|Qe_2\|^2/5`$. If both were at most $`3/5`$, then $`|Q_{11}|\le\sqrt{0.3}`$ and $`|Q_{22}|\le\sqrt3`$. The squared error would be at least $`(1-\sqrt{0.3})^2+(2-\sqrt3)^2>0.27>1/4`$. The set of allowed $`Q`$ is compact, so the minimum is attained and exceeds $`3/5`$. ∎

That paper writes $`QQ^H`$ where this text writes $`Q^HQ`$. The map $`Q\mapsto Q^H`$ sends the ball $`\|Q-\operatorname{diag}(1,2)\|_F\le1/2`$ onto itself, so both conventions give the same two values. In the notation of that paper, $`N=M=2`$, the signal set is this ball, and the noise set is the single positive definite matrix $`\operatorname{diag}(1/2,5)`$. Both sets are convex and closed, and the ball does not contain zero. So the example appears to satisfy the hypotheses of the theorem as printed.

The minimax value is the smaller root $`t=0.62348\ldots`$ of $`(1-\sqrt{t/2})^2+(2-\sqrt{5t})^2=1/4`$. Indeed, a largest SINR of at most $`t`$ requires $`|Q_{11}|\le\sqrt{t/2}`$ and $`|Q_{22}|\le\sqrt{5t}`$, and the ball excludes this for smaller $`t`$. At the root the only allowed matrix is $`Q=\operatorname{diag}(\sqrt{t/2},\sqrt{5t})`$. There $`A^{-1/2}Q^HQA^{-1/2}=tI`$, so the largest eigenvalue is repeated. An eigenvector of a repeated eigenvalue need not give a saddle point, and this looks like the place where the argument needs an extra condition. This remark has not been discussed with the authors.
