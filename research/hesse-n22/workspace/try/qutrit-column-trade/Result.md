# Simultaneous amplitude bounds by collision probability

**Exact computer-assisted theorem.** Suppose $\sum_i p_i P_i=I/3$ for a finite collection of rank-one qutrit projectors, $p_i>0$, $\sum p_i=1$. Put $h=\sum p_i^2$. If $h$ is at least the threshold in any row below, three **distinct** labels and an orthonormal basis $R_1,R_2,R_3$ exist such that
$$
 \operatorname{tr}(P_{i_b}R_b)>(1+2v)/3\qquad (b=1,2,3).
$$

| Lower bound on $h$ | $v$ for isotropic costs | Squared overlap bound | Allowed largest cost eigenvalue divided by trace at $V=79313/100000$ | Exact data |
| --- | --- | --- | --- | --- |
| $1/5$ | $21/25$ | $67/75$ | $20687/32000$ | [5](c.84.json) |
| $1/6$ | $411/500$ | $661/750$ | $20687/35600$ | [6](c.822.json) |
| $1/7$ | $81/100$ | $131/150$ | $20687/38000$ | [7](c.81.json) |
| $1/8$ | $4/5$ | $13/15$ | $20687/40000$ | [8](c.8.json) |
| $7/60$ | $199/250$ | $108/125$ | $20687/40800$ | [9a](c.796.json) |
| $9/80$ | $79313/100000$ | $129313/150000$ | $1/2$ | [9b](t.79313.json) |

Cauchy–Schwarz gives $h\ge 1/n$ on $n$ labels. The six-contact case in particular applies at arbitrary weights. The last column before the data bounds the cost fraction for **every** used contact. Prices are arbitrary. This is a restricted result for the [N22 contact problem](../qutrit-three-quarters/Result.md), leaving the general Hesse theorem open. See below for dropping labels whose costs violate the bound. The [sharp Hesse theorem for isotropic costs](../qutrit-uniform-columns/Result.md) covers the full range $h\ge1/9$ at $v_H=(1+4\cos(\pi/9))/6$.

## Exact verification

The theorem uses only [check.py](check.py) and the displayed JSON records. The verifier adapts the [earlier simplex and tensor bounds](../qutrit-uniform-columns/verify.py). It has no special treatment of the Hesse point and no local box exemptions. Every leaf requires a direct upper bound, a determinant bound, or a proof that its box is empty. The [additional audit](audit.py) constructs the simplex control net by polarization and checks every finite simplex bound used during verification. The [constant checker](cuts.py) verifies the table parameters and the examples below. Use Python 3.10+ and its standard library with assertions active.

~~~sh
set -e
for f in c.84 c.822 c.81 c.8 c.796 t.79313; do
  python3 -IS check.py "$f.json"
  python3 -IS audit.py "$f.json"
done
python3 -IS cuts.py
~~~

[Verification log](exact.log) · [Deletion and eigenvalues](cuts.log) · Independent audits for [5](auditc.84.log), [6](auditc.822.log), [7](auditc.81.log), [8](auditc.8.log), [9a](auditc.796.log) and [9b](auditt.79313.log). The [numerical discovery](Search.md) is separate and includes failed checks.

## 1. Polynomial for each row

Use the [simultaneous column proof, Sections 1 and 2](../qutrit-uniform-columns/Result.md). Here are the details that determine the new tests. Take three independent labels, denote the squared overlaps opposite the three positions by $x,y,z$, and let $D$ be the determinant of their unit Gram matrix. Set $S=x+y+z$, $R=(D+S-1)/2$ and let $J_x,J_y,J_z$ be the indicators of **label** equality on the corresponding edges. Write $\chi=(J_x+J_y+J_z)/3$ and $\langle\cdot\rangle$ for a cyclic average. Equality of vectors does not require equality of labels.

For a proposed threshold $h_0$, take the eleven functions in this order.

1. $S/3-1/3$.
2. For $j=0,1,2,3$, take $\langle(x-1/4)^j(D-(1-x)/3)\rangle$. For each positive $j$ append $\langle(x-1/4)^j(y+z-2/3)\rangle$ immediately after it.
3. Append $\chi(S/3-5/9)$, $\langle x^2\rangle-1/6$, and $\chi-h_0$.

The first nine expectations vanish by the resolution. In particular at fixed pair the other ray has mean $I/3$, giving conditional means $(1-x)/3$ for $D$ and $2/3$ for $y+z$. At a prescribed collision the expected $S/3$ is $5/9$. The tenth expectation is nonnegative by applying the Hilbert–Schmidt inequality to the trace-one matrix $\sum p_i P_i\otimes P_i$ on the six-dimensional symmetric square. The last has mean $h-h_0\ge0$.

Put $t=R-yz$ and $u=(1-y)(1-z)-D$. Use the six kernels
$$
 K=(1,\ t,\ u-D,\ 2t^2-yzu,\ t(u-2D),\ u^2-4uD+D^2).
$$
For each kernel the conditional average of $K_j f(y,J_y) f(z,J_z)$ is nonnegative for any real $f$, conditioning on the label common to the two edges. The explicit Gram factorizations in [Section 2](../qutrit-uniform-columns/Result.md#2-a-scalar-polynomial-with-nonnegative-expectation) apply without change. They use projected vectors in a two-dimensional plane. In particular $u-D$ is a traceless projector kernel and $2t^2-yzu$ is a real squared-tensor kernel.

A record stores $v,h_0$, eleven integers, and six lists of rows. Divide the eleven integers and each row by $10^6$. The eleven coefficients multiply the eleven functions. The last two coefficients are nonnegative. For each row add the cyclic average of $K_j f(y,J_y) f(z,J_z)$ using the dot product of the row with the following vector.

* $j=0$ uses $(J_y,y^2,y^3,1)$, truncated to row length.
* $j=1,2$ use $(y,y^2)$.
* $j=3,4,5$ use $(1,y,y^2)$.

Thus the resulting polynomial $W$ has nonnegative expectation. The verifier proves it strictly negative whenever a triple fails the three strict amplitude tests. This is a contradiction if all triples fail.

## 2. Verifying every bad triple

Put $q=\sqrt{(1+2v)/3}$ and $\alpha_v=(1-v)/3$. If the triple fails, for some $a_i\in[0,1/2]$ summing to one,
$$
 \alpha_v^2-2\alpha_v\sum_{j<k}a_ja_k+
 2a_1a_2a_3(1-q\sqrt D)+\sum_{\rm cyc}x a_2^2 a_3^2\ge0. \tag{2}
$$
This follows by minimizing the nuclear norm of the matrix of the three unit vectors rescaled by the simplex weights, as in [Section 1](../qutrit-uniform-columns/Result.md#1-when-can-a-triple-fail). The argument there is uniform in $q$ here. To recall why, at a nonsingular interior minimum the polar basis has equal diagonal amplitudes equal to the minimum. The off-diagonal squared norms of the columns of the positive polar part are proportional to $a_i^2$, hence $a_i^2\le a_j^2+a_k^2$ by Hermitian symmetry. A minimum on an edge can be taken at its midpoint. The minimum cannot exceed $q$ for a failed triple, by first minimizing with $a_i\ge\epsilon$ and taking the limit. Evaluating the singular-value equation at $q$ gives (2). For $D=0$, $a_i=1/3$ makes (2) positive since $2/27>2\alpha_v/3$.

Repeated labels are checked by a scalar evaluation and univariate Bernstein subdivision. For distinct labels the verifier works on the full overlap cube. It uses $0\le D\le1-\max(x,y,z)$ and $1-S-2\sqrt{xyz}\le D\le1-S+2\sqrt{xyz}$. Bounding $2\sqrt{xyz}$ above by a positive constant plus $xyz$ divided by that constant gives separately affine bounds in each box. The positive part of the numerator of (2) divided by $2qa_1a_2a_3$ and squared bounds $D$ whenever the denominator is positive. Its supremum over those weights is convex in $(x,y,z)$. Denominator-zero vertices with nonnegative numerator disable the bound. The code **contact_limit** forms the degree-four simplex control net using $a_i=(1-b_i)/2$, $\sum b_i=1$, and subdivides to bound that supremum at the box corners. All rounding weakens the test.

The coefficients of $W$ in the tensor Bernstein basis of degree four per overlap are quadratics in $D$. The checker proves strict negativity on the determinant interval or adds a nonnegative multiple of a valid constraint and proves strict negativity of all the resulting Bernstein coefficients. The interval multiplier test and subdivision rules are those of [the original verification](../qutrit-uniform-columns/Result.md). An undecided cell at the depth limit causes rejection. Only a completed replay proves a row.

## 3. From overlaps to costs, including deletion

For each cost $A_i\succeq0$ with $A_iP_i=0$, suppose $\|A_i\|\le b\,\operatorname{tr}A_i$. On the basis from the theorem,
$$
 \operatorname{tr}(A_i R)\le b\,\operatorname{tr}A_i(1-\operatorname{tr}P_iR).
$$
This gives the contact inequality at $V$ for $b\le(1-V)/(2(1-v))$. For isotropic costs $b=1/2$ it works directly at $v$.

Now retain any subset with $F=\sum_{\rm kept} a_iP_i\succ0$, using physical weights $a_i=3p_i$. Whiten with $T=F^{-1/2}$ and normalize the transformed vectors. Their new probabilities are $a_i\operatorname{tr}(T^2P_i)/3$. Apply the theorem using the new collision probability. If $\kappa$ is the condition number of $T$, the sine of the angle between a ray and its transform is at most $d=(\kappa-1)/(\kappa+1)$. Indeed for eigenvalue endpoints $m,M$ of $T$ one has $T^2\preceq(m+M)T-mMI$. Minimizing $x^2/((m+M)x-mM)$ over $x\in[m,M]$ gives $4mM/(m+M)^2$.

If the discarded weights sum to at most $u<1$, then $(1-u)I\preceq F\preceq I$. Hence we can use $d=(1-\sqrt{1-u})/(1+\sqrt{1-u})$. By the angle triangle inequality the original contacts suffice whenever
$$
 d<q,\qquad
 b\big(\sqrt{1-q^2}\sqrt{1-d^2}+qd\big)^2\le(1-V)/3 .
$$
For example the following combinations work, with no restriction on the discarded costs.

| At most this many kept labels | Maximum discarded weight $u$ | Largest allowed fraction $b$ among kept costs |
| --- | --- | --- |
| 5 | $17/100$ | $1/2$ |
| 5 | $11/100$ | $11/20$ |
| 6 | $1/10$ | $1/2$ |
| 6 | $1/25$ | $11/20$ |
| 7 | $3/50$ | $1/2$ |
| 7 | $1/50$ | $53/100$ |
| 8 | $1/40$ | $1/2$ |

The [constant checks](cuts.log) also include $h\ge7/60$ after whitening, $u\le1/100$ and $b\le1/2$. All these examples use the strict inequality $V>v_H$ by $t(t-6)^2>24$ at $t=3+6V>6$.
