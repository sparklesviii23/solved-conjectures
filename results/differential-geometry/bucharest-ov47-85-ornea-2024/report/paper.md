# Positive holomorphic sectional curvature in an LCK conformal class with potential

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-85-ornea-2024/report) · Proposed proof

## Abstract

On a scalar Hopf manifold of complex dimension at least two, a conformal deformation of the standard metric gives strictly positive Riemannian sectional curvature on complex lines. The principal estimate treats the complex planes near the radial plane, where the undeformed curvature degenerates. Compactness gives a uniform estimate on the complementary set of planes. This proves an existence statement within the class of locally conformally Kähler metrics with potential.

## Introduction

### The problem

Changing a metric by a positive scale factor can alter its curvature without changing its conformal class. A construction on scalar Hopf manifolds gives strictly positive curvature on every complex line. The calculation uses the Riemannian convention specified in the question.

### Method

A small perturbation preserves a strictly positive lower bound away from the zero-curvature planes. Near such a plane the first nonzero change in the curvature and the change in the plane must be estimated together. This gives a uniform choice of conformal factor.

## Statement of the problem

[Question 47.85, Ornea–Verbitsky v6, pp. 692–694](https://arxiv.org/pdf/2208.07188v6) asks whether one can get a strict sign everywhere by some choice of conformal gauge on a compact LCK manifold with potential. The existence question has answer **yes for the positive sign**, using the Riemannian sectional curvature of $J$-planes as specified by the chapter. The construction below works on scalar Hopf manifolds in every complex dimension $n\ge2$. The conformal class differs from that of the standard Vaisman metric. This does not claim that every LCK conformal class with potential permits such a gauge. The negative sign and the author's further expectation for the Gauduchon representative are separate issues.

## The metric

On $\mathbb C^n\setminus0$ put $r=|z|$, $s=\log r$, $y=z/r$. Fix a small $\delta>0$ and use the linear functional
\[
 a(s)z=\cos(\delta s)z_1+\sin(\delta s)z_2.
\]
Let
\[
 \Phi_\epsilon=r^2\big(1+2\epsilon\,\mathrm{Re}(a(s)y)\big),
 \qquad h_\epsilon=2\,\mathrm{Re}\sum \Phi_{\epsilon,i\bar j}\,dz_i\otimes d\bar z_j .
\]
Let $V=\sum z_j\partial_{z_j}$, $F_\epsilon=(\partial\bar\partial\Phi_\epsilon)(V,\bar V)$, where the parenthesis denotes evaluation of the Hermitian complex Hessian. Set
\[
 b=1-|a(s)y|^2,\qquad
 b_0=1-\tfrac12(|y_1|^2+|y_2|^2),\qquad
 \psi=-\frac{b-b_0}{32\delta^2},
 \qquad
 g_\epsilon=e^{\epsilon^2\psi}\,\frac{h_\epsilon}{F_\epsilon}.
\]
All statements below hold for sufficiently small fixed $\delta>0$ and then sufficiently small nonzero real $\epsilon$. In particular the order of the choices matters.

Take the cyclic quotient by $z\mapsto e^{-2\pi/\delta}z$. The potential and the metric $h_\epsilon$ scale by $e^{-4\pi/\delta}$ under pullback, as does $F_\epsilon$. Thus $g_\epsilon$ descends. For fixed $\delta$ positivity of the potential and its complex Hessian follows from openness on a compact fundamental annulus at $\epsilon=0$. The potential is proper as a map to $(0,\infty)$ by comparison with $r^2$. The Kähler metric upstairs is a positive multiple of the complex Hessian in the usual normalization, with this positive automorphic potential. The descended Lee form is $-d\log F_\epsilon+\epsilon^2 d\psi$, of nonzero period $4\pi/\delta$ on the contraction loop. These give a strict LCK conformal class with proper potential on a compact manifold.

## Uniform estimate near the radial plane

Write $g^*_\epsilon=h_\epsilon/F_\epsilon$. A radial complex line minus zero has the flat induced metric $2|dw|^2$ in $z=e^w z_0$. For $\epsilon=0$ these lines are totally geodesic in the cylinder $2(ds^2+g_{S^{2n-1}})$. By the Gauss equation, for the radial plane the ambient holomorphic sectional curvature of $g^*_\epsilon$ is $O(\epsilon^2)$ with **zero linear term**, regardless of derivatives of $a(s)$. Indeed both second fundamental form terms in that equation are quadratic.

At any point rescale by its radius and use a unitary frame sending its direction to $e_1$. Local holomorphic coordinates are $z=e^w(1,u)$ in this frame, centered at $(0,0)$. For planes close to radial take the complex line of $\partial_w+\sum Z_i\partial_{u_i}$. Write $H^*_\epsilon(Z)$ for its real sectional curvature. If the functional $a$ is frozen at the point, write it in this frame as $a_0+\sum B_i u_i$ on $(1,u)$. Thus $|B|^2=b$. The quadratic Taylor polynomial at $(\epsilon,Z)=(0,0)$ is
\[
 H^*_\epsilon(Z)=\tfrac12 |Z|^2+\frac{\epsilon^2}{32}|B|^2
       +O((|\epsilon|+|Z|)^3).                                      \tag{1}
\]
In particular the mixed $\epsilon Z$ term vanishes. An exact derivation and a real tensor check follow below.

For the actual varying functional, the same formula holds with an additional error bounded in absolute value by
\[
 C\delta\,(\epsilon^2+|Z|^2).
\]
To see uniformity, the rescaled functional is $a(s_{\rm point}+\mathrm{Re}\,w+\tfrac12\log(1+|u|^2))$ in a rotated frame. Its jets through order four differ from the frozen ones by $O(\delta)$, uniformly in the initial phase and rotation. The quadratic coefficients are smooth functions of these jets near the positive background metric. The linear radial term stays exactly zero by the Gauss argument. The constant and pure $Z$ terms at $\epsilon=0$ are unchanged. Uniform remainder constants for $g^*_\epsilon$ follow by compactness of the phase circle and unitary group.

The conformal correction contributes at total degree two only the change in radial sectional curvature at the background. For $g'=e^{2f}g$ the linear change on a zero curvature plane is minus the trace over the plane of $\nabla^2 f$. The radial plane is totally geodesic with metric $2|dw|^2$, hence with $f=\epsilon^2\psi/2$ this change is
\[
 -\frac{\epsilon^2}4\,\partial_s^2\psi
 =\frac{\epsilon^2}{32}(b_0-b)
\]
because $b-b_0$ is a linear combination of $\cos(2\delta s)$ and $\sin(2\delta s)$ with coefficients constant on that radial line. The gradient-squared terms do not enter at order two. Consequently the final curvature satisfies
\[
 H_{g_\epsilon}(Z)\ \ge\
 \tfrac12|Z|^2+\frac{\epsilon^2}{64}
 - C\delta(\epsilon^2+|Z|^2)-C_\delta(|\epsilon|+|Z|)^3,                 \tag{2}
\]
as $b_0\ge1/2$. Fix $\delta$ with $C\delta<1/128$. Then shrink the radius of the $Z$ chart and the allowed $|\epsilon|$ until the cubic error is smaller than the remaining quadratic margin. This proves strict positivity near every radial plane. On the compact complement of that neighborhood the background has strict positivity. In fact for the product cylinder its sectional curvature on a complex plane is one half the squared horizontal fraction of a unit vector in the plane. By continuity positivity persists there for sufficiently small $|\epsilon|$. This proves the claimed existence.

## Derivation of (1)

Here are real-coordinate details, with an independent finite arithmetic replay. By unitary symmetry it suffices to do the two-dimensional case with arbitrary complex $a_0,B,Z$. Indeed the pure $\epsilon^2$ coefficient is obtained by rotating $B$ to a single coordinate. This two-dimensional slice is totally geodesic as the fixed set of the remaining unitary rotations. The mixed term is a real linear functional of $Z$ invariant under the stabilizer of $B$ and therefore supported in the same coordinate, or zero when $B=0$. The pure $Z$ term comes from the cylinder.

Use $w=\sigma+i\tau$, $u=x+iy'$ and $\rho^2=x^2+(y')^2$. In the frozen calculation the potential is
\[
 e^{2\sigma}\big(1+\rho^2+2\epsilon\sqrt{1+\rho^2}
                   \,\mathrm{Re}(e^{i\tau}(a_0+B u))\big).
\]
Let $D^2$ denote the real Hessian and $J$ the constant complex structure in these coordinates. To see the coefficient directly, use the following formulas on the origin jets:
\[
 h=(D^2\Phi+J^tD^2\Phi J)/2,\quad G=2h/h_{00},\quad
 C_{ijk}=(G_{ik,j}+G_{jk,i}-G_{ij,k})/2.
\]
For constant real vectors $P,Q=JP$ write $C_{PQ}$ for the covector obtained by contracting the first two indices. Then
\[
 R_{PQPQ}= G_{PQ,PQ}-(G_{PP,QQ}+G_{QQ,PP})/2+
  C_{PQ}^tG^{-1} C_{PQ}-C_{PP}^tG^{-1} C_{QQ}.
\]
The following substitution table gives the coefficient of $\epsilon^2$ in $R_{PQPQ}/G_{PP}^2$ for $P=(1,0,\epsilon X,\epsilon Y)$. Terms of order zero and one vanish. These values determine the entire polynomial since it has degree at most two in the four real components of $(a_0,B)$ and degree at most two in $(X,Y)$.
\[
\begin{array}{c|ccc}
 & (0,0)&(\pm1,0),(0,\pm1)&(1,1)\\ \hline
 \text{coefficient} & |B|^2/32 & |B|^2/32+1/2 & |B|^2/32+1
\end{array}
\]
For clarity, the substitution can be verified without differentiating any non-polynomials. Truncate $\sqrt{1+\rho^2}$ at $1+\rho^2/2-\rho^4/8$, and the exponentials through degree four. Invert $G=2I+\epsilon G_1+\epsilon^2G_2$ at the origin with inverse $I/2-\epsilon G_1/4+\epsilon^2(G_1^2/8-G_2/4)$. Test $(\mathrm{Re}\,a_0,\mathrm{Im}\,a_0,\mathrm{Re}\,B,\mathrm{Im}\,B)$ at $0,\pm e_i,e_i+e_j$ for $i<j$. These 15 values determine any quadratic polynomial in four variables by extracting its constant, linear, square and mixed coefficients successively. The six column tests likewise determine a quadratic polynomial in two variables. Taking $Z=\epsilon(X+iY)$ recovers every quadratic coefficient in (1). The degree bounds follow since each occurrence of a potential perturbation or a plane perturbation carries one factor of $\epsilon$.

**Verification.** From the directory containing the source files

~~~sh
python3 verify.py
~~~

[verify.py](verify.py) computes the 90 substitutions by exact fractions in $\mathbb Q[\epsilon]/(\epsilon^3)$ with the real Levi-Civita tensor. [verify.log](verify.log) records the successful run. This is coefficient interpolation, not a test of selected points as a substitute for the global estimate.

**Limitations.** In a Vaisman conformal class one cannot obtain either sign: at a minimum and a maximum of a conformal exponent the flat totally geodesic radial plane has opposite weak signs by the conformal change formula. A single fixed angular perturbation also leaves the positive quadratic coefficient zero on an axis. The slow rotation and the conformal correction remove that defect. The proof does not identify this gauge as Gauduchon or prove a negative-sign example. A further test is the conformal scalar equation for the Gauduchon representative of these metrics.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[verify.log](verify.log) · [verify.py](verify.py)
