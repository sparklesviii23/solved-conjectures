# A logarithmic foliation which is not taut

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-129-ornea-2024/report) · Proposed counterexample

## Abstract

On a classical Hopf surface a logarithm of the contraction defines a holomorphic foliation distinct from the canonical Vaisman foliation. The example fails both transverse Kählerness and tautness. The two obstructions are checked on the same rank-one manifold. Thus neither property follows merely from the logarithmic origin of the foliation.

## Introduction

### The problem

A logarithmic foliation on a Hopf surface provides a concrete test for two proposed geometric properties. Its behavior around the quotient obstructs both a transverse Kähler structure and tautness under the stated assumptions.

### Method

A logarithm of the deck transformation determines a flow before passage to the quotient. Different logarithms can give different tangent directions. The transverse geometry must be tested for the chosen flow itself.

## Two obstructions on the Hopf surface

**Problem.** [Question 47.129](https://arxiv.org/abs/2208.07188) asks whether a logarithmic foliation distinct from the canonical one on a rank-one Vaisman manifold must be transversally Kähler or taut. Both assertions fail on the same classical Hopf surface.

Let $M=(\mathbb C^2\setminus0)/\langle e^{-1}\operatorname{Id}\rangle$, with its standard Vaisman metric $|z|^{-2}g_{\rm Eucl}$ and logarithm $\operatorname{diag}(-1,-1+2\pi i)$. Write $R$ for the real-time flow generator and $Y=IR$ for imaginary time. The torus of simultaneous dilations modulo $e^\mathbb Z$ and separate rotations preserves both. Its open principal part has invariant coordinates $\rho=\log|z|\bmod1,\ \phi_j=\arg z_j$ and orbit parameter $x=|z_2|^2/|z|^2\in(0,1)$. Here $R=-\partial_\rho+2\pi\partial_{\phi_2}$ and $Yx=-4\pi x(1-x)$, so the foliation differs from the canonical one, which preserves $x$.

**Tautness obstruction.** If a metric made the leaves minimal, its characteristic area form $\chi$ would satisfy $\chi(R,Y)>0$ after orientation and $d\chi(R,Y,\cdot)=0$ by the mean curvature formula of Rummler. Average over the torus. These two properties persist and $\mathcal L_R\chi=0$. Hence $\alpha=\iota_R\chi$ satisfies $\alpha(Y)>0$ and $\iota_Y d\alpha=0$. Write $\alpha=a(x)d\rho+b_1(x)d\phi_1+b_2(x)d\phi_2+f(x)dx$. Testing $d\alpha(Y,\cdot)$ on the three torus fields gives $a'=b_1'=b_2'=0$ since $Yx\ne0$. At an axis the vanishing rotation forces the corresponding constant $b_j$ to be zero. Then $\alpha(R)=0$ forces $a=0$. At either axis $Y$ is tangent to the rotation torus, so $\alpha(Y)=0$ by smoothness, a contradiction.

**Transverse obstruction.** At the $z_1$-axis imaginary time $2\pi$ fixes each point and multiplies the complex transverse coordinate by $e^{-4\pi^2}$. Its linear holonomy cannot preserve a positive transverse metric. This also supplies a shorter check of the negative first part from the prior ledger. The tautness argument does not assume the foliation Riemannian.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
