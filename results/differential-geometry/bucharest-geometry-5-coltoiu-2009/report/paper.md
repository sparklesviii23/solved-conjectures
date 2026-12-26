# A non-Stein open subset over a smooth Stein curve

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-geometry-5-coltoiu-2009/report) · Proposed counterexample

## Abstract

The local Stein condition for the projection of an open set $W\subset M\times Y$ need not imply that $W$ is Stein. The construction takes $Y=\mathbb C^*$ and a smooth projective threefold $M$. A suspension over the punctured curve gives the local models. An embedding into the product retains the global obstruction to Steinness and gives a surjective projection.

## Introduction

### The problem

A complex space can have Stein neighborhoods above every point of a smooth Stein curve and still fail to be Stein globally. A construction using a cusp separates the local condition from the global conclusion and specifies the notion of local Steinness involved.

### Method

The local models are glued by monodromy around the puncture. Small simply connected pieces of the base do not detect this gluing. The global holomorphic functions retain the restriction imposed by the monodromy.

## Statement of the problem

**Problem.** [Colţoiu, Question B](https://arxiv.org/abs/0905.2343) asks whether $W\subset M\times Y$ open is Stein if $M$ is smooth projective, $Y$ Stein, and every $y$ has a neighborhood with Stein inverse image. Here $Y=\mathbb C^*$, $M$ is a smooth projective threefold and the map is surjective. The earlier product argument used a singular fourfold as base.

## 1. A punctured cusp and a suspension

Take the Hilbert modular surface for $\mathrm{PSL}_2(\mathcal O_K)$ with $K=\mathbb Q(\sqrt 2)$ and its normal projective Baily–Borel compactification $X$. Write $\Lambda\subset\mathbb R^2$ for the image of $\mathcal O_K$ under both embeddings and $A=\operatorname{diag}(\lambda,\lambda^{-1})$, $\lambda=(1+\sqrt2)^2$. At the infinity cusp $p$ a basis of punctured neighborhoods is
\[
 V_c^*=T_c/(\Lambda\rtimes\langle A\rangle),\qquad
 T_c=\{u\in\mathbb H^2:y_1y_2>c,\ y_j=\Im u_j\},\quad c\gg1.
\]
Here $\Lambda$ acts by real translations and $A$ preserves it. This is the standard cusp description [Hirzebruch, §1, especially (4)](https://hirzebruch.mpim-bonn.mpg.de/id/eprint/103/1/48_Hilbert%20modular%20group.pdf). Indeed the upper triangular stabilizer acts by translations and squares of units. A matrix with nonzero lower left entry $a$ sends height $h=y_1y_2$ to at most $1/(|N(a)|^2h)$, so there are no other identifications at height $>1$. The cusp topology is given by height tending to infinity. The stabilizer acts freely on $T_c$.

Set $F_c=T_c/\Lambda$. This is Stein. A real linear change sending $\Lambda$ to $\mathbb Z^2$ followed by componentwise exponentiation $e^{2\pi i u_j}$ identifies it with a logarithmically convex Reinhardt domain in $(\mathbb C^*)^2$, since $y_2>c/y_1$, $y_1>0$, is convex. Define
\[
 E_c=(\mathbb C\times F_c)/((s,u)\sim(s+1,Au)),\qquad q([s,u])=e^{2\pi i s}.
\]
It is a holomorphic bundle over $\mathbb C^*$ with Stein fiber $F_c$. Over $V_c^*$ it is instead an additive torsor defined by an integral translation cocycle, namely the exponent of $A$ on the cyclic covering $F_c\to V_c^*$.

## 2. Open embedding of the suspension in a smooth projective variety

Let $f:S\to X$ be a projective resolution that is an isomorphism over the smooth locus with reduced exceptional curve $C=f^{-1}(p)_{\rm red}$ having simple normal crossings. Choose a small Stein neighborhood $V$ of $p$ contained in the original cusp chart with no other singularities. Write $U=f^{-1}V$. First extend the integer translation class over $U$. In
\[
 H^1(U,\mathbb Z)\to H^1(U\setminus C,\mathbb Z)
 \to H^2_C(U,\mathbb Z)\to H^2(U,\mathbb Z)
\]
the last arrow is injective. Indeed duality with supports identifies its domain with $H_2(C,\mathbb Z)$, free on the irreducible components. Pairing their images with those same curves gives the negative definite exceptional intersection matrix (Mumford's negativity theorem for resolutions of normal surfaces). Thus the restricted class lifts. Map it by $\mathbb Z\hookrightarrow\mathcal O_U$ to a class $\xi\in H^1(U,\mathcal O_U)$. Restriction to $U\setminus C$ recovers precisely the additive torsor, choosing the sign of the class to agree with the displayed action.

For a very ample line bundle $H$ on $X$ trivialized on $V$ after shrinking, put $L=f^*H^k$. For large $k$ restriction is surjective:
\[
 H^1(S,L)\longrightarrow H^1(U,\mathcal O_U).
\]
To check this, $f_*\mathcal O_S=\mathcal O_X$ by normality, and $R^1 f_*\mathcal O_S$ is coherent with finite support at the singularities. By Leray, the projection formula and Serre vanishing of $H^1,H^2(X,H^k)$, the left group is the space of global sections of $(R^1 f_*\mathcal O_S)\otimes H^k$. On $V$ the same assertion follows from Cartan B. Restriction to the summand at $p$ is onto. These are analytic cohomology groups, with projective vanishing also following by GAGA.

Lift $\xi$ to a global extension $0\to L\to B\to\mathcal O_S\to0$. The inverse image of the section $1$ in $B$ is a torsor open in $M=\mathbb P_{\rm lines}(B)$, the complement of $\mathbb P_{\rm lines}(L)$, with the prescribed translation class. This $M$ is smooth projective by GAGA. Increase $c$ so $V_c^*\subset V\setminus\{p\}$. Restricting the torsor proves $E_c\hookrightarrow M$ as an **open** subset.

## 3. Non-Steinness survives restriction to high cusp height

Adapt the disks of [Kusakabe–Ohsawa, Proposition 6.4](https://arxiv.org/abs/2611.10807) (local text pp. 21–22). Put $\mu=\log\lambda$, choose $b>\sqrt c$, and for $1<R\le2$ set
\[
 s_R(\zeta)=\mu^{-1}\log\frac{R+\zeta}{R-\zeta}.
\]
Choose holomorphic $u_{1,R},u_{2,R}$ on the disk, continuous up to its boundary, with imaginary boundary data $b e^{\pm\mu\Re s_R}$ respectively, and real parts zero at the center. These exist by harmonic extension and harmonic conjugation for smooth data. By Cauchy–Schwarz for every interior harmonic measure the product of their imaginary parts is at least $b^2$, so the disks lie in $E_c$. All boundaries lie in a fixed compact subset. In fact reduce $\Re s$ to $[0,1]$ by the deck action, preserving $y_j=b e^{\pm\mu\Re s}$. The imaginary part of $s$ is bounded by $\pi/(2\mu)$ and real parts of $u$ reduce to a compact lattice parallelogram. At the centers both imaginary parts are
\[
 \frac b{2\pi}\int_0^{2\pi}\left|\frac{R+e^{it}}{R-e^{it}}\right|\,dt\to\infty
\]
by symmetry under $t\mapsto t+\pi$ and Fatou's lemma at $t=0$. Thus the continuous invariant $y_1y_2$ tends to infinity at the centers. They escape every compact subset while lying in the holomorphic hull of the fixed compact set by the maximum principle. Hence $E_c$ is not Stein.

## 4. The open subset in the product

For $\Delta=\{|v|<1/4\}$ use the open embedding
\[
 E_c\times\Delta\longrightarrow M\times\mathbb C^*,\qquad
 (e,v)\mapsto(e,q(e)e^{2\pi i v}).
\]
It is injective and locally biholomorphic. Its image $W$ contains a closed copy of $E_c$ at $v=0$, so is not Stein. Over a simply connected small disk $D\subset\mathbb C^*$ write $t=e^{2\pi i\ell(t)}$. Every point above $t$ has a unique representative with $s=\ell(t)-v$. This identifies the inverse image with $D\times\Delta\times F_c$, Stein. All hypotheses hold, including a smooth base of dimension one.

**Audit trail.** The extra steps beyond the local example in the ledger are the integral lift across the exceptional curve, globalization after twisting, and the height check on the disks. Merely embedding the suspension as a closed submanifold of some ambient space would not suffice. The example uses fiber ambient dimension three and says nothing about dimension two.

## References and supporting material

Mihnea Colţoiu, *The Levi problem on Stein spaces with singularities. A survey* (2009), [arXiv:0905.2343](https://arxiv.org/abs/0905.2343).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
