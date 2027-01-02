# Low activity forces a frequency into a short interval

This is the arithmetic step in the [signed expansion proof](signed.md). Write $N=2^m$, $K\in[N,2N)$ integral, $L\ge4$ a fixed integer and $t=Lm$. For a real $\theta$ put
$$
 A_j=\theta/2^j\bmod1,\qquad
 B_j=(K+j)\theta/2^j\bmod1 .
$$
A step is active if $\|B_j\|\ge1/100$, with distance to the nearest integer. Use consecutive blocks of $m$ steps starting at step 1. Take $\gamma=1/100$, $v=\lfloor\gamma m\rfloor$. Define the major arcs by
$$
 \operatorname{dist}(\theta,2^{t-v}\mathbb Z)\le 2^v/N. \tag{1}
$$

**Lemma.** For each fixed $L$, except for $o(N)$ choices of $K$, the regularity condition (4) of [the entropy inequalities](signed_pressure.md) holds on every block. Also there are constants $\alpha,\eta>0$ **independent of $L$** such that, except for $o(N)$ choices of $K$, all $\theta$ satisfying both conditions below belong to (1).

* The first $m$ fractional bits of $\theta$ have at most $\alpha m$ digit changes.
* Each block has at most $\eta m$ active steps.

The statement concerns fractional parts with the terminating expansion at dyadic values.

## 1. Counting lists

For regularity use the sets $E_r$ in [the local cost lemma](local_cost.md). For $r_0\le r\le\log m$ a block has at most $(m/2^r+1)2^{3r/4}\le2m\,2^{-r/4}$ bad steps. For $\log m<r\le m/2$ the expected count for uniform $K$ is at most $m\,2^{-r/4}$. Markov's inequality and summation over the $L$ blocks give exceptional proportion $O(Lm^{-1/8})$ for condition (4).

We also use the following list observation. For each $\beta>0$ there is $\omega>0$ such that, for large $s$, if at most $\omega s$ of the $s$ steps ending at $h$ are active, then $(A_h,B_h)$ lies in a union of at most $2^{\beta s}$ squares of side $2^{-s}$ from the dyadic grid, independent of $K,h$. Indeed Section 1 of the local cost lemma uses just the number of active steps in constructing its list. In centered representatives both coordinates are small except at at most twice that number of steps plus two endpoints. The nonzero integer vectors in the backward map $T(A,B)=(2A,2B-2A)$ are therefore sparse. Counting their locations and values gives arbitrarily small exponential rate as $\omega$ decreases, and the final factor for the inverse of $T^s$ is polynomial in $s$. In particular, if a block of length $m$ has sufficiently few active steps then $a_i=\lfloor N A_{im}\rfloor$ at its end has at most $2^{\beta m}$ possible values. This last assertion needs no restriction on $K$.

## 2. Short rational approximants

Choose $\zeta=\gamma/10$ and $\tau=\zeta/4$. For each $3m\le h\le t$, the final $3m$ steps through $h$ meet at most four blocks. By taking $\eta$ small we obtain a list of pairs $(x,y)$ of grid points of size at most $2^{\tau m/4}$ with
$$
 \|A_h-x\|\le 2^{-3m},\qquad \|B_h-y\|\le 2^{-3m}.
$$
At $h=3m$ the next $m$ bits after the first $3m$ of $A_h$ are the fractional bits specified in the first condition of the lemma. By taking $\alpha$ small we can use at most $2^{\tau m/4}$ additional choices and obtain $\|A_h-x\|\le2^{-4m}$ there. Write $a=4$ at this first end and $a=3$ otherwise.

For each listed pair consider the possible integers $K$ obeying
$$
 \|(K+h)x-y\|\le 4\cdot 2^{-(a-1)m}=w. \tag{2}
$$
This includes all actual occurrences for sufficiently large $m$ since $K+t\le3N$. Discard all $K$ in lists with fewer than $N2^{-\tau m}$ such integers. This loses $O(LmN2^{-\tau m/2})=o(N)$ choices in total.

In every remaining case there are two solutions of (2) at a positive distance $q\le 2^{\tau m+1}$, by ordering them. Thus $\|qx\|\le2w$, and $x$ is within $2w/q$ of some rational $z$ with denominator dividing $q$. Among the solutions there is a class modulo $q$ spanning a distance at least $N2^{-2\tau m-2}$. For the two extremal solutions of this class, with difference $D$, we have $\|D(x-z)\|\le2w$. As $N\cdot2w/q=o(1)$ there is no wrap, and $|x-z|\le 2w/D$ using the nearest lift. Consequently for each $h$ there is a rational $z_h$ modulo 1 with
$$
 \operatorname{den}(z_h)\le 2^{\zeta m},\qquad
 \|A_h-z_h\|\le 2^{-(a-\zeta)m}. \tag{3}
$$
Fractions of denominators at most $2^{\zeta m}$ are separated by at least $2^{-2\zeta m}$. Since $2A_h=A_{h-1}$ modulo one, (3) gives
$$
 z_{h-1}=2z_h\bmod1\qquad(3m<h\le t). \tag{4}
$$

## 3. Excluding odd denominators

Suppose for some $h$ the reduced denominator in (3) has odd part $q'>1$. For every integer $j\in[h-m,h-m/2]$ let $u_j=2^{h-j}z_h\bmod1$. Its reduced denominator is exactly $q'$, since the power of two in the original denominator divides $2^{h-j}$. We have
$$
 \|A_j-u_j\|\le 2^{-(2-\zeta)m},\qquad
 \|B_j-(K+j)u_j\|\le 3\cdot2^{-(1-\zeta)m}. \tag{5}
$$
Write $2^{p-1}\le q'<2^p$. First treat $p$ at least a large fixed $p_0$. We have $p\le \zeta m+1$. Choose a small absolute $\omega_0$ so that with at most $\omega_0(3p)$ active steps in the last $3p$ steps through $j$, the grid pair at precision $3p$ lies on a list of at most $2^{p/4}$ pairs by Section 1. Increase $p_0$ to ensure the estimate holds.

By (5) such a pair determines at most one possible fraction $u_j$ of reduced denominator below $2^p$, even allowing the indicated errors, by the separation $2^{-2p}$. The second cell determines at most one possible multiple of $1/q'$ modulo one. Since the numerator of $u_j$ is a unit modulo $q'$, there is at most one possible class of $K+j$ modulo that $q'$. Thus for each $p$ there is a list of at most $2^{p/4}$ classes, possibly with different moduli in $[2^{p-1},2^p)$, covering all such steps.

We may ensure that at most $m/100$ steps of any one block lie on this list, simultaneously for $p_0\le p\le\zeta m+1$. For $p\le\log m$ the count is at most $3m2^{-3p/4}$ by ordinary period counting. For $p>\log m$ the expected count over $K$ is at most $3m2^{-3p/4}$, by the length $N$ of the sample interval. The union of the Markov exceptions over $p$ and the $L$ blocks has proportion $o(1)$.

On the other hand, all but at most $3\eta m/\omega_0$ of the $j$ in our interval have the required low activity in their preceding $3p$ steps. Indeed the enlarged interval meets at most three blocks, and an active step is counted at most $3p$ times. For sufficiently small $\eta$, at least $m/3$ steps must belong to the list. This contradicts the preceding bound.

If $p<p_0$, every $p_0+2$ consecutive $u_j$ in the interval contain one of distance at least $1/10$ from an integer. In the direction of decreasing $j$ one doubles the distance until reaching $1/10$, starting at distance at least $2^{-p_0}$. By (5) and $A_j=2B_{j+1}-B_j\bmod1$, one of the corresponding steps $j,j+1$ must then be active. This again contradicts the activity hypothesis for sufficiently small $\eta$ depending only on $p_0$. All choices of constants can be made before $L$ is specified.

## 4. Joining the approximants

All $z_h$ are dyadic of denominator at most $2^{\zeta m}$. Since $t-3m\ge m$, (4) gives $z_{3m}=0$. Put $\Delta_h$ equal to the centered lift of $A_h-z_h$. The errors in (3) are small enough that $\Delta_{h-1}=2\Delta_h$ as real numbers. Thus
$$
 \operatorname{dist}(\theta,2^{t-v}\mathbb Z)
 \le 2^t|\Delta_t|
 =2^{3m}|\Delta_{3m}|\le 2^{-(1-\zeta)m}\le 2^v/N .
$$
We used $2^t z_t\in 2^{t-v}\mathbb Z$ for large $m$. This proves (1).

Together with [the prefix estimate](signed_prefix.md), the lemma shows that outside (1) at least one of the following holds, with constants independent of $L$. The cost $-\log|\widehat\Gamma(\theta)|$ is at least $g_\alpha m$, or some block contains at least $\eta m$ active steps.
