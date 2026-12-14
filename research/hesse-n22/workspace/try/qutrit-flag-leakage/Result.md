# Qutrit simulation near a flag, including split flags

**Exact analytic bounds.** Fix a rank-one projector $F$ and write $H=I-F$. For a qutrit POVM $E_i$ with nonzero traces $t_i$, let
$$
 x_i=\operatorname{tr}(F E_i)/t_i,\qquad
 e(F)=\tfrac13\sum_i t_i x_i(1-x_i).
$$
Zero effects can be discarded. Use $V=.79845220447136$, rounded down from the [exact reducible theorem](../qutrit-flagged-jung/Result.md), and $v=.79313>v_H$.

* **Direct simulation.** Every such measurement, with arbitrary ranks and label count, has
  $$
  v^*(E)\ge\frac{V}{1+6V\sqrt{e(F)}}.
  $$
  In particular $e(F)\le .00000196$ suffices for $v$.
* **Contact exclusion.** For resolving rays $E_i=3p_iP_i$ with complementary costs, $e(F)\le .00013169$ suffices for the contact test at $v$. This is a wider region with a different conclusion. It can rule out a potential separator whose optimizing rays are the given frame.
* **Spectral form.** For resolving rays the contact test succeeds if the largest eigenvalue of their traceless-projector covariance is at least $.333137$. This includes cases where a near-flag cluster is split over many labels and no physical weight is close to one.

## 1. Binary repair of the off-diagonal blocks

It suffices to prove the first claim for rank-one effects $t_iP_i$. Refining higher-rank effects cannot increase $e(F)$ by concavity of $x(1-x)$. Merging after noise and simulation then recovers the original labels.

Write $\pi(P)=FPF+HPH$ for block pinching. We prove simulation at any $0<u<V$ such that
$$
 \gamma=\frac{1-u/V}{3u},\qquad e(F)\le\gamma^2/4.
$$
Write $b=(1-V)/(3V)$ and $h_i=x_i(1-x_i)$. For one unit ray, suppress its index and choose
$$
 c=\min(\gamma,\sqrt h),\qquad
 \delta=\min\{1,\max(0,(h/\gamma-\gamma)/(1+2b))\}.
$$
Define the binary contribution
$$
 B_i=u t_i\left(P_i-\pi(P_i)+\delta_i(\pi(P_i)+b I)+c_i I\right).
$$

For positivity, after dividing by $ut_i$ the two-dimensional block on the flag and the plane component has diagonal entries $c+\delta(x+b)$ and $c+\delta(1-x+b)$, and off-diagonal modulus $\sqrt h$. The third diagonal entry is $c+\delta b$. If $h\le\gamma^2$ the determinant is zero. Otherwise the diagonal product is at least $c^2+c\delta(1+2b)=h$ when $\delta<1$. At $\delta=1$ the full matrix is simply $P+(c+b)I$.

The operator norm divided by $u t_i$ is at most the two-dimensional block trace. For $h\le\gamma^2$ this trace is $2\sqrt h\le\gamma/2+2h/\gamma$. For larger $h$ it is at most $\gamma+h/\gamma\le\gamma/2+2h/\gamma$. Thus
$$
 \sum_i\|B_i\|_{\rm op}\le3u(\gamma/2+2e(F)/\gamma)\le 1-u/V .
$$

Spend probability $u/V$ on a reducible measurement with effects $(1-\delta_i)t_i\pi(P_i)$ and one extra outcome completing the identity, simulated at $V$. These effects are subnormalized because the full pinched frame sums to identity. In the remaining probability produce each $B_i$ by measuring $B_i/\|B_i\|$ against its complement, with branch probability $\|B_i\|$. Such a binary measurement is simulated by spectral measurement and classical postprocessing. Send all complements and unspent probability to the same extra outcome.

For ordinary label $i$, the total effect already delivered is
$$
 u t_i(P_i+(b+c_i)I)=D_u(E_i)-u t_i(\gamma-c_i)I .
$$
All deficits are nonnegative scalar matrices. The extra outcome is their sum, so it can be redistributed in those proportions. This proves the claimed visibility, using the reducible theorem directly when $e(F)=0$.

## 2. A price bound and the contact test

Let $\alpha=(1-v)/3$, $A_i\succeq0$, $A_iP_i=0$, $s_i=\operatorname{tr}A_i$, $M=\sum p_i s_i$. Assume every labelled basis has strictly positive total loss for $A_i-\alpha s_i I$. Then all $s_i$ are positive. We first prove
$$
 s_i<8.436 M. \tag{1}
$$

We use qubit simulation at $w=.81649<\sqrt{2/3}$. For completeness, if every projective qubit test of Hermitian costs $t_i I+b_i\cdot\sigma$ has strictly positive loss then $t_i>0$ and $|b_i-b_j|<t_i+t_j$. Minimize $\max_i|b_i-y|/t_i$ over centers. At its optimum with radius $r>0$ the center is a convex combination of at most four active points, by first-order optimality and the three-dimensional convex hull theorem. With these coefficients $p_i$,
$$
 r^2\sum p_i t_i^2
 =\tfrac12\sum_{ij}p_ip_j|b_i-b_j|^2
 <\sum p_i t_i^2+(\sum p_i t_i)^2-2\sum p_i^2t_i^2
 \le\tfrac32\sum p_i t_i^2 .
$$
The last inequality uses Cauchy twice. Thus the qubit depolarized costs all strictly dominate the common traceless matrix $w y\cdot\sigma$. The zero-radius case is immediate. Separation proves the qubit assertion.

Assign $P_i$ itself to $i$ and use this qubit simulation on the complementary plane for the compressed effects $3p_j Q_iP_j Q_i$. For a fixed $j$ put $x=\operatorname{tr}P_iP_j$, $t=\operatorname{tr}P_iA_j$ and $\beta=(1-w)/2$. The loss from this term apart from $3p_j$ equals
$$
 (\beta-\alpha)(1-x)s_j+((1-\beta)x-\beta)t .
$$
This follows by expanding the compression with $P_jA_j=0$. As $0\le t\le(1-x)s_j$, the expression is at most
$$
 s_j\max\left(\beta-\alpha,\frac{(1-\beta-\alpha)^2}{4(1-\beta)}\right)=s_j f_* .
$$
Indeed maximize $(1-x)((1-\beta)x-\alpha)$ for the second branch. Strict loss gives $\alpha s_i<3 f_* M$, proving (1).

Now pinch the original frame and simulate it at $V$. The cost on $\pi(P_i)$ equals $2x_i\operatorname{tr}(A_i F)\le 2x_i(1-x_i)s_i$ by complementarity. The expected total shifted loss is at most
$$
 3\left(2V\sum_i p_i x_i(1-x_i)s_i-(V-v)M/3\right).
$$
The sharper factor $3f_*/\alpha$ from (1) makes this negative for the stated contact cutoff.

## 3. From a covariance eigenvector to a flag

On traceless Hermitians with Hilbert–Schmidt inner product let
$$
 \mathcal C(X)=\sum p_i\operatorname{tr}(P_iX)(P_i-I/3).
$$
It is positive and at most $I/3$ by the scalar variance inequality on each ray. Its squared trace moment is $\operatorname{tr}\mathcal C^2=1/18+\nu$, where $\nu=\sum p_i p_j(\operatorname{tr}P_iP_j)^2-1/6$.

Suppose $\lambda=\|\mathcal C\|\ge .333137$. If $\nu\ge .100582$ use the [two-basis theorem](../qutrit-column-mixtures/Result.md). Otherwise every other eigenvalue is less than $1/3-.12$ by the squared moment.

Diagonalize a unit eigenvector for $\lambda$. Write $x_{ia}$ for the three ray masses in this eigenbasis. The form $I/3-\mathcal C$ restricted to diagonal observables and extended by zero on the scalar direction has quadratic form
$$
 \sum_{a<b}w_{ab}(z_a-z_b)^2,\qquad w_{ab}=\sum_i p_i x_{ia}x_{ib}.
$$
This follows by expanding the variance. The eigenvalues of this three-vertex Laplacian are $0,h=1/3-\lambda,g$ with $g>.12$, as the diagonal subspace contains the first eigenvector. Order the three edge weights as $r\ge s\ge t$. Trace and the sum of principal minors give
$$
 h+g=2(r+s+t),\qquad hg=3(r(s+t)+st).
$$
Choose as flag the axis opposite the largest edge. Its leakage is $s+t$. First $r\ge(h+g)/6$ gives $s+t\le2h$. Thus $r\ge(g-3h)/2$ and
$$
 e(F)=s+t\le\frac{2h}{3-9h/g}<.00013169.
$$
The use of the other eigenvalue avoids a loss when a single nearly invariant flag dominates the traceless covariance.

## Replays and sample interpretation

The first group checks bounds and dependencies. The reducible theorem requires a C++20 compiler and its interval replay covers 25,032,204 boxes.

~~~sh
(cd ../qutrit-flagged-jung && python3 -IS constants.py && sh replay.sh)
python3 -IS ../qutrit-determinant-columns/criterion.py
python3 -IS ../qutrit-column-mixtures/verify.py
python3 -IS verify.py
python3 -IS exact.py
~~~

[Scalar checks](proof.log) · [reducible replay](flag-jung.log) · [flag constants](constant.log) · [integer examples](exact.log).

For the ten frames underlying the [44 failed rank-one averages](../qutrit-far-sweep/Result.md), [frames.json](frames.json) stores Gaussian integer data obtained by rounding the sampled rows and a flag probe at scale $10^9$. The exact statements concern these rounded and **exactly whitened** examples. With $S=\sum z_i z_i^*$ the frame columns are $S^{-1/2}z_i$ and the flag is proportional to $S^{1/2}f$. The checker uses Cauchy–Binet for all inner products after whitening, so no numerical eigensolver enters the exact result. Four examples pass the direct simulation criterion. Nine pass the contact leakage test. All ten have triples with overlap sum below .202 and therefore pass the complementary contact test.

[The floating replay](examples.log) also checks the matrices of the binary construction on the 6,300 sampled frames, with 542 within the mean leakage cutoff, 570 within the direct binary budget, and 2,681 passing at least one of the contact leakage and high-defect tests. These sample counts are numerical. To regenerate the floating scan and overwrite the rounded inputs in a disposable copy run

~~~sh
. ./env.sh
python3 examples.py
~~~
