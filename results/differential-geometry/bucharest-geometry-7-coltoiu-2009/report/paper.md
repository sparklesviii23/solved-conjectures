# A bounded vertical-radius criterion at a simple elliptic point

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-7-coltoiu-2009/report) · Partial result

## Abstract

In a punctured neighborhood of a simple elliptic singularity, lift an increasing union of Stein open sets to a domain in the Siegel upper half-space. A uniform bound on the radii of vertical disks in the lift implies Steinness of the union under the stated embedding hypotheses. The proof constructs a metric from directional radii. The bound is an additional geometric condition, and the general union problem for Stein surfaces remains open.

## Introduction

### The problem

An increasing union of Stein open sets is difficult to control near a singular point. In a model with a simple elliptic singularity, bounding the radius in the fiber direction provides a way to test the union. The argument isolates a special case and leaves the general surface problem open.

### Method

The vertical radius is the largest radius of a disk through the point in the distinguished fiber direction. A uniform upper bound on this radius prevents a loss of control in the metric constructed from directional disks. Bounds in the remaining directions follow from the local model.

## Statement of the problem

**Question.** [Colţoiu, Conjecture 2](https://arxiv.org/abs/0905.2343) asks if every increasing union of Stein open subsets of a Stein complex surface is Stein. The prior sufficient covering test can fail when a component has finite-index image in the link group. The result below has no hypothesis on that image. It uses a specific local geometry, so it leaves the general question open.

## 1. Statement

Consider the punctured neighborhood modeled by
\[
 P=\{(z,w)\in\mathbf C^2:t=\operatorname{Im}w-|z|^2>0\},
 \qquad U^*=P/\Gamma .
\]
Here $\Gamma$ consists of affine Heisenberg translations
\[
    (z,w)\longmapsto(z+b,\ w+2i\bar b z+c+i|b|^2),
\]
with a lattice of $b$'s and a nonzero central real period. This is the punctured negative disk-bundle model over an elliptic curve. Assume that it sits as a punctured neighborhood of the contracted point in a Stein surface with a bounded holomorphic embedding of the neighborhood into a Euclidean space, as in a small cone neighborhood. In particular there is a bounded holomorphic immersion $\iota$ of $U^*$ into a Euclidean space.

Let $D\subset U^*$ be an increasing union of Stein open sets. Pull it back to $\widetilde D\subset P$. Suppose that there is $R<\infty$ with
\[
   \sup\{r:(z,w+\zeta)\in\widetilde D\text{ for all }|\zeta|<r\}\le R
           \qquad\text{at every }(z,w)\in\widetilde D . \tag{1}
\]
Then **$D$ is Stein**. For instance (1) holds if $D$ contains no whole fiber circle at any height, or more generally if intervals of heights carrying whole circles at each base point have uniformly bounded length. Indeed a disk of radius exceeding the central period contains full real periods on the imaginary levels within half its radius. There is no assumption of invariance of $D$ under any circle.

In the local application $D$ can be the intersection of the union with this neighborhood, provided the contracted point is on the boundary. The intersections of the original Stein stages with the Stein neighborhood are Stein by the closed-diagonal argument. The usual isolated-singularity Levi theorem of Andreotti–Narasimhan then reduces the corresponding global case to this local assertion at each singular boundary point.

## 2. A metric from affine directional radii

Write $D$ as the increasing union of smoothly bounded strictly pseudoconvex Stein domains $D_j\Subset D$. Disconnected stages cause no change. To arrange this take successively regular strongly plurisubharmonic sublevels inside the original Stein stages containing the previous closure and an increasing compact exhaustion. Lift to $P$. The lifts are Stein, being unramified covers of Stein manifolds. On the lift of $D_j$ set
\[
 A(p,v)=\left(\sup\{r:p+\zeta v\text{ lies in the lift for }|\zeta|<r\}\right)^{-1}.
\]
It is positive off zero, since $P$ contains no affine complex line, continuous and absolutely homogeneous in $v$. Continuity follows from compact containment of smaller disks and from existence of points strictly outside the closure arbitrarily close to first contact along the line. For the latter use a strictly plurisubharmonic local defining function restricted to the line, which cannot have a local maximum at contact. It transforms equivariantly under the affine deck actions.

The function $\log A$ is plurisubharmonic off zero, the directional Oka lemma. Here is the disk argument. Along any small analytic disk $(p(s),v(s))$, choose smooth real boundary data just below $-\log A$ and a nowhere-zero holomorphic function $f$ on the disk whose logarithmic modulus is the harmonic extension. The maps $p(s)+\lambda f(s)v(s)$ have boundaries in a fixed compact subset of the lifted Stein domain for $|\lambda|\le1$. They start inside when $\lambda=0$ and remain inside by the maximum principle and holomorphic convexity, using open-and-closed continuation in $\lambda$. At the center this gives the submean inequality for $\log A$ by passing to the boundary-data limit.

In the affine direction chart $(1,q)$ put
\[
              V(p,q)=\sup_{|\xi|\le1}\log A(p,(1,q+\xi)).
\]
This is a continuous plurisubharmonic weight. It is the logarithm of a homogeneous function, obtained in homogeneous coordinates by adding $\xi v_z$ to $v_w$. The modification commutes with the deck shears and leaves the vertical value $a_0=A(p,(0,1))$ unchanged. It extends as a weight on $\mathcal O(1)$ on the projectivized tangent bundle. One may replace $V$ by a smooth plurisubharmonic weight $V'$ differing by at most a fixed constant independent of $j$. For clarity, write $A_0$ for the modified homogeneous function. First take
\[
 \tfrac12\log(A_0^2+|d\iota(v)|^2)+|\iota|^2 .
\]
It is strictly plurisubharmonic in local projective charts. The immersion term supplies positive curvature in the projective fiber by Fubini–Study, and the final term is strict in the base directions. Their logarithmic sum uses the convex increasing log-sum-exp operation. Cauchy's estimate on the defining disks gives $|d\iota(v)|\le C A(p,v)$ with a constant fixed by the bounded immersion. This strictly positive continuous weight differs from $V$ by a bounded amount. Apply Richberg smoothing within error one, in its line-bundle form. Equivalently the usual regularized-maximum gluing of smooth local strict approximations applies unchanged because the weight transitions are pluriharmonic and the regularized maximum commutes with adding the same function to all arguments.

On dual tangent vectors $\ell$ take the Hermitian norm
\[
           \|\ell\|_*^2=\int_{\mathbf C}|\ell(1,q)|^2
                         e^{-6V'(p,q)}\,d\operatorname{area}(q). \tag{2}
\]
Deck changes translate $q$ by $2i\bar b$ and have determinant one. This is the fiber $L^2$ metric on sections of $K_{\mathbf P^1}\otimes\mathcal O(3)$ with the positive metric of weight $6V'$ on the latter line. By [Berndtsson's direct image curvature theorem](https://arxiv.org/abs/math/0511225), applied locally over each base chart, the dual metric $h$ on the tangent bundle is Griffiths seminegative. The determinant-one frames ensure the identifications agree. Write
\[
                   h=a|dw-\sigma dz|^2+b_0|dz|^2,\qquad d=a b_0 .
\]
Thus $a,b_0,d$ and $\tau=\sigma-2i\bar z$ are invariant under the deck group.

## 3. Uniform control of the vertical direction

The following estimate is needed because an arbitrary homogeneous plurisubharmonic radius need not be a norm. The argument shows
\[
                        a\ \ge\ c\, a_0^6 \tag{3}
\]
with an absolute constant up to the fixed smoothing error.

Fix $p$. The subharmonic function $\log A(p,(1,q))$ has growth $\log |q|+\log a_0+o(1)$ at infinity. Its Riesz measure $\mu$ has mass one in the logarithmic-potential normalization. By the circular mean formula,
\[
 V(p,q)-\log a_0\ \ge\
       W(q):=\int\log\max(1,|q-u|)\,d\mu(u).
\]
For justification, take the difference between circular means at radius one and a large radius, use Jensen's formula on concentric circles at $q$, and let the large radius tend to infinity. The growth determines the mass and the constant. In particular $W\ge0$. If $V(p,q)-\log a_0\le L$, Jensen's inequality gives $e^{-L}\le\int |q-u|^{-1}d\mu(u)$. Integrating over that sublevel, and bounding the integral of $|q-u|^{-1}$ over a set of area $S$ by $2\sqrt{\pi S}$, shows its area is at most $4\pi e^{2L}$.

Let $q_*$ minimize $V(p,q)-\log a_0$, with minimum $m\ge0$. By the triangle inequality and integration against $\mu$,
\[
 |q-q_*|\ \le\ 2\exp(W(q)+W(q_*))
         \ \le\ 2\exp(V(p,q)-\log a_0+m).
\]
On the shells $m+j\le V-\log a_0<m+j+1$, $j\ge0$, these bounds yield
\[
       \int |q-q_*|^2 e^{-6 V'}\,d\operatorname{area}
                       \ \le\ C a_0^{-6}\sum_{j\ge0}e^{-2j}.
\]
Evaluating the linear functional with affine expression $q-q_*$ on the vertical unit vector proves (3). By (1), $a$ is therefore bounded below by a constant $a_*>0$ independent of $D_j$.

On every fixed compact subset of $D$ the quantities $a,d,|\tau|$ are bounded above independently of all sufficiently large $j$. Indeed $A$ is uniformly bounded above on unit directions in finitely many local charts by compact containment, and bounded below there by the directional radius of $P$. Formula (2) then compares the metric on both sides with fixed Euclidean norms.

## 4. A horizontal Levi estimate

Let a subscript $s$ denote differentiation along any holomorphic disk with local parameter $s$, and put $L f=f_{s\bar s}$. The sign of the curvature says that the matrix
\[
           P=h_{s\bar s}-h_{\bar s}h^{-1}h_s
\]
is positive semidefinite, using column vectors and norms $v^*h v$. Compute at a point in a constant shear frame making $\sigma=0$ there. Direct differentiation gives
\[
 \operatorname{tr}(h^{-1}P)=L\log d,\qquad
 P_{22}/a=L\log a-(a/b_0)|\sigma_{\bar s}|^2,
\]
\[
 P_{21}/a=-L\sigma-(\log(a/b_0))_s\sigma_{\bar s}.
\]
It follows from positivity and the trace bound on the off-diagonal entry that, writing $A_1=\log a$, $D_1=\log d$,
\[
 |\sigma_{\bar s}|^2\le (d/a^2)L A_1,\qquad
 |L\sigma|\le
    (\sqrt d/a)\left(LD_1+|2(A_1)_s-(D_1)_s|\sqrt{LA_1}\right).
\]
In particular $A_1,D_1$ are plurisubharmonic. With
\[
               P_0=a d+a\sqrt d+a^2\sqrt d
\]
one has $|\sigma_{\bar s}|^2+|L\sigma|\le C LP_0$, where $C$ depends only on $a_*$. To verify the estimate, the $ad$ term supplies $ad\, LA_1$. The last two terms supply at least a constant times $\sqrt d(LA_1+LD_1+|(A_1)_s|^2+|(D_1)_s|^2)$, since their logarithmic gradients are the independent combinations $(A_1)_s+(D_1)_s/2$ and $2(A_1)_s+(D_1)_s/2$. Apply the elementary inequality $2xy\le x^2+y^2$.

Now put $J=(1+|\tau|^2)^{1/2}$. The real Hessian of $\sqrt{1+|u|^2}$ has minimum eigenvalue $(1+|u|^2)^{-3/2}$ and gradient of length at most one. Therefore
\[
 LJ\ge (|\tau_s|^2+|\tau_{\bar s}|^2)/(2J^3)-|L\sigma|
       \ \ge\ |z_s|^2/J^3-C' LP_0 ,
\]
using $\tau_{\bar s}=\sigma_{\bar s}-2i\overline{z_s}$. For a fixed sufficiently large $C'$ the invariant function
\[
                 \Phi_j=t-\log t+C''\exp(J+C'P_0)
\]
is plurisubharmonic. Indeed $Lt=-|z_s|^2$, $-\log t$ is plurisubharmonic, and $e^J/J^3$ is bounded below by a positive constant on $[1,\infty)$. Both constants can be chosen independently of $j$.

## 5. Compactness of all the hulls and passage to the union

For a compact $K\subset D$ put $H_j=\widehat K_{\mathcal O(D_j)}$ for stages containing $K$. The maximum principle for plurisubharmonic functions on Stein hulls bounds $\Phi_j$ uniformly on $H_j$ by §3. Hence $t$ stays in a compact subinterval of $(0,\infty)$ and $a,d,|\tau|$ are bounded above there. The quotient of such a height strip is compact, by reducing $z$ modulo the lattice and the real part of $w$ modulo the central period. The argument checks that the hulls stay uniformly away from the boundary of $D$ within it.

Use finitely many local lift charts in this strip. There $h$ is bounded above because $a\ge a_*$, $b_0=d/a$ and $\sigma$ is bounded. The squared dual norm of the constant affine functional $1$ is therefore bounded below. But the shell area bound of §3 gives
\[
      c\ \le\ \int e^{-6V'}\,d\operatorname{area}\ \le\ C a_0^{-6}e^{-4m}.
\]
Thus $a_0$ and $m$ are bounded above since $a_0\ge1/R$. Moreover
\[
  1/a+|\sigma-q_*|^2/b_0
    =\int |q-q_*|^2 e^{-6V'}\,d\operatorname{area}
    \le C a_0^{-6}
\]
shows that $q_*$ is bounded. The maximum of $\log A(p,(1,q))$ on disks centered at $q_*$ is convex in the logarithm of their radius, with limiting slope one at infinity. Its value for radius one is $V(p,q_*)$. Therefore for all $q$
\[
       A(p,(1,q))\le a_0e^m\max(1,|q-q_*|).
\]
Homogeneity gives a uniform bound on every Euclidean unit direction at every hull point. By definition of $A$ this supplies a uniform Euclidean ball within the lifted $D_j$ at each such point. This proves $\bigcup_j H_j\Subset D$.

For clarity, this hull bound suffices even without Runge inclusions of the original stages. Given any compact $K_1$ choose a compact exhaustion $K_\nu$ of $D$ with $\bigcup_j\widehat {K_\nu}_{D_j}\subset\operatorname{int}K_{\nu+1}$, considering only sufficiently large stages for each compact. For $x\notin K_2$ start with $L_1=K_1\cup\{x\}$ and choose $L_2$ containing all its stage hulls in its interior, then continue with such an exhaustion $L_\nu$. In a stage containing $L_2$, choose a holomorphic separator for $x$ from $K_1$, possible since the stage hull of $K_1$ misses $x$. To approximate on $L_1$ choose a later stage containing $L_3$. The hull of $L_1$ in this later stage lies in $L_2$, on a neighborhood of which the initial function is defined. Oka–Weil therefore gives the approximation. Continue on $L_2,L_3,\ldots$ with summably small errors preserving the separation. This gives a global separator for every $x$ outside the original $K_2$. Thus the union is holomorphically convex, and the ambient Stein functions already separate points and give local coordinates. This proves Steinness.

## 6. Scope and unresolved step

A bound on radial distance in the ordinary fiber coordinate of a negative line bundle is automatic near its zero section. Condition (1) is stronger, since it is in the additive logarithmic coordinate $w$. It excludes arbitrarily broad complete annuli, while allowing complicated domains with vertical gaps and without any symmetry. The previous finite-orbit covering proof has no such radius test. Neither result treats arbitrary two-sided accumulation at a general negative exceptional configuration.

The failed direct estimate is to use just $-\log$ of the vertical radius. It may stay bounded as $t\to\infty$ and offers no horizontal Levi lower bound. The shear term in §4 addresses this for bounded radii. Without (1) the quantity $a_*$ may tend to zero, invalidating the uniform constants in that estimate. A remaining problem is to control the components of the full-circle locus separately by a plurisubharmonic function on the Riemann surface of their interval components, with quantitative bounds on the gluing collars.

The proof is analytic. Replay the independent matrix calculation in §4 with `python3 -I check.py`. The earlier resolution reduction is in [the earlier note](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-geometry-7-coltoiu-2009/problem_S.md).

## References and supporting material

Mihnea Colţoiu, *The Levi problem on Stein spaces with singularities. A survey* (2009), [arXiv:0905.2343](https://arxiv.org/abs/0905.2343).

[Problem statement](../problem.md) · [Earlier material](../README.md)

[check.log](check.log) · [check.py](check.py)
