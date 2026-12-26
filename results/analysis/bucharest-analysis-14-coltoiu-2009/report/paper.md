# Increasing Stein unions for flat tube bundles

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-14-coltoiu-2009/report) · Partial result

## Abstract

Consider flat tube bundles over an open Riemann surface and the associated graph neighborhoods. In the family specified below, a harmonic criterion characterizes the relevant Stein condition and is preserved under increasing unions of Stein open sets. The proof uses torus sublevels and positive supporting functionals. The criterion requires the bundle structure and leaves the general union problem for singular Stein spaces open.

## Introduction

### The problem

An increasing union of Stein domains need not come with a single defining function that works on every stage. For flat tube bundles over open Riemann surfaces, the bundle structure gives enough control to prove the union is Stein. The general question for singular ambient spaces remains open.

### Method

Compact real tori in the fibers reduce the analytic conditions to inequalities for functions on the base. Passing from positive superharmonic functions to harmonic functions gives a criterion that can be compared along an increasing sequence.

## Statement of the problem

**Question.** [Colţoiu, Question 2](https://arxiv.org/abs/0905.2343) asks whether every increasing union of Stein open subsets of a fixed Stein space is Stein. The general ambient space may be singular, with no bound on dimension.

**Result.** The implication holds for all the flat bundles below over **any open Riemann surface**. It therefore also holds for their graph neighborhoods of the kind used to produce local Steinness counterexamples. The proof gives a necessary and sufficient harmonic criterion in this family. It does not settle arbitrary open subsets of singular Stein spaces.

## 1. Statement

Let $B$ be a connected noncompact Riemann surface. Fix a full lattice $\Lambda\subset\mathbf R^m$ and positive characters $\chi_i:\pi_1(B)\to\mathbf R_{>0}$ such that $\operatorname{diag}(\chi_i(\gamma))$ preserves $\Lambda$. Let
\[
  D=(\mathbf R^m+i\mathbf R_{>0}^m)/\Lambda,\qquad
  X=(\widetilde B\times D)/\pi_1(B),
\]
with this diagonal monodromy, optionally composed with constant real translations satisfying the cocycle law. Write $w_i=x_i+i y_i$ upstairs. Then the following are equivalent.

1. $X$ is Stein.
2. Every compact subset of $X$ lies in some Stein open subset of $X$.
3. For each $i$ there is a positive harmonic function $h_i$ on $\widetilde B$ satisfying $h_i(\gamma z)=\chi_i(\gamma)h_i(z)$.

An increasing union of Stein open sets always has property 2, by a finite subcover and nesting. The implication 1 to 2 is immediate.

## 2. Torus sublevels and positive superharmonic functions

Fix a relatively compact connected smooth domain $B_0\Subset B$ and work over a slightly larger relatively compact neighborhood. Each weight admits a smooth positive equivariant function $e_i$, by local positive sections and a partition of unity. The full compact real tori at heights $y_i=e_i(z)$ over the closure of this neighborhood form a compact subset of $X$. Choose by 2 a Stein open $U$ containing them, a smooth strictly plurisubharmonic exhaustion $\rho$ of $U$, and a level $c$ strictly above all its values on those tori.

In a local flat chart write
\[
 u(z,y)=\max_{x\in\mathbf R^m/\Lambda}\rho(z,x+i y)
\]
where the whole torus at $(z,y)$ lies in $U$. This domain is open, and the maximum is continuous. The function lifted independently of $x$ is plurisubharmonic, as the locally bounded maximum over real translations. It is locally convex in $y$, by restriction to complex lines in real directions. Its closed sublevels over compact chart subsets stay compactly in its domain, since the corresponding whole tori lie in the compact $\{\rho\le c\}\subset U$.

In each fiber take the component $K_z$ of $u\le c$ containing $e(z)$. It is a compact convex set by the [Tietze–Nakajima theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B930E94943C7C26370B602AFE3C2A2C5/S0008414X00005824a.pdf/revisiting-tietzeanakajima-local-and-global-convexity-for-maps.pdf), since its sublevel is locally convex. On $K_z$ the function is convex by local convexity on every segment. Thus the points of $K_z$ where $u<c$ form a convex open set dense in $K_z$, by taking segments toward $e(z)$.

Set $H_i(z)=\max_{y\in K_z}y_i$. These are positive continuous local functions transforming by $\chi_i$. For upper semicontinuity pass to a subsequence of maximizers and use compactness. Segments from $e(z)$ to those maximizers converge to a segment in the limiting sublevel, so the limiting point is still in the preferred component. For lower semicontinuity use a point near the maximum with $u<c$ and persistence of its segment from the reference point. In particular points of this preferred strict sublevel persist locally.

The claim is that $H_i$ is superharmonic. Take a small closed coordinate disk of center $z_0$ over which a fixed vector $y_*$ lies in all preferred strict sublevels. For $\varepsilon>0$ choose smooth boundary data $y(\zeta)$ in those sublevels with $y_i(\zeta)>H_i(\zeta)-\varepsilon$ by local persistence, convexity and a partition of unity. Interpolate linearly on the boundary from $y_*$ to these data. Harmonic extension and harmonic conjugation produce a continuous family of holomorphic disks over the given disk, with these imaginary parts and arbitrary fixed center real part modulo $\Lambda$. Their boundaries remain compactly in $U$ and the constant-height initial disks lie in $U$. For each center real part all disks lie in $U$. Indeed the parameters of containment are open and closed, since disks already inside are confined to the holomorphic hull in $U$ of the compact boundary set, by the maximum principle. This hull is compact because $U$ is Stein. The maximum principle for $\rho$ now puts their center tori strictly below $c$. The interpolated centers remain in the preferred component by continuity. The final center height is the boundary mean, whence
\[
 H_i(z_0)\ \ge\ \operatorname{mean}_{\partial\Delta}H_i-\varepsilon.
\]
Let $\varepsilon$ tend to zero. This argument uses a continuous family of disks with all real translates and requires no prior fiber symmetry of $U$.

## 3. Passing to harmonic functions on the full base

On $B_0$ solve the Dirichlet problem for a harmonic section of the real flat line of weight $\chi_i$, with smooth positive boundary data. Here is why the nontrivial monodromy is harmless. In the positive smooth trivialization $e_i$ the operator on scalar functions is $e_i^{-1}\Delta(e_i\,\cdot)$, well-defined because transition factors are constants. It has the principal part of the ordinary Laplacian. The Dirichlet operator is Fredholm of index zero by compact perturbation of the Laplace Dirichlet operator on Hölder spaces. Its kernel is zero. Indeed if a solution $v$ in flat coordinates with boundary zero were positive somewhere, take the positive maximum $a$ of $v/H_i$ in the interior. Then $aH_i-v$ is locally nonnegative superharmonic and vanishes at an interior point. The strong minimum principle forces it to vanish throughout the connected domain, contradicting the boundary values. Apply also to $-v$. The same comparison gives nonnegativity with positive boundary data, then strict positivity.

Exhaust $B$ by such domains containing a fixed base point. Normalize the resulting positive harmonic sections to value one in a fixed local frame there. Harnack chains and interior harmonic estimates on finite chart chains give a subsequence converging locally smoothly to a positive harmonic section. This proves 3, including at a possible limiting spectral threshold.

## 4. Explicit plurisubharmonic exhaustion

For a fixed $i$ abbreviate $h=h_i$, $y=y_i$. On $B$ there is a smooth real scalar function $\phi$ such that in local flat coordinates
\[
  \partial\bar\partial(h\phi)=h\,\partial\log h\wedge\bar\partial\log h.
\]
Indeed the right side is a smooth form with the same flat real weight. Local real potentials exist by the ordinary Poisson equation in one variable (equivalently multiply both sides by $i$). Their differences are sections of the sheaf of real harmonic functions with that weight. This sheaf has vanishing $H^1$ by the exact sequence from the imaginary real local system into the holomorphic flat line sheaf and then, by taking real parts, onto the harmonic sheaf. The holomorphic sheaf has zero $H^1$ by the Stein property of open Riemann surfaces, and the local system has zero $H^2$ since an open Riemann surface has the homotopy type of a graph. Thus the local potentials glue after harmonic corrections. Dividing by $h$ yields the asserted scalar function.

Set $t=y/h$, $s=t+\phi$. These functions are single valued on $X$. Since $h,y$ are pluriharmonic, on any complex tangent vector the Levi form satisfies
\[
 \mathcal L t=-2\operatorname{Re}(\partial t\,\overline{\partial\log h}),\qquad
 \mathcal L\phi+2\operatorname{Re}(\partial\phi\,\overline{\partial\log h})=|\partial\log h|^2 .
\]
Consequently
\[
              \mathcal L(e^s)=e^s|\partial s-\partial\log h|^2\ \ge\ 0 .
\]
Denote these functions by $e^{s_i}$. The determinant of diagonal monodromy is one by preservation of the lattice and positivity, so $-\sum_i\log y_i$ is single valued. For any strictly subharmonic exhaustion $\psi\ge0$ on $B$ the function
\[
             \psi+\sum_i(e^{s_i}-\log y_i)
\]
is strictly plurisubharmonic, since the base term is strict horizontally and the logarithmic terms are strict vertically. To guarantee properness globally, increase the base term if necessary. A convenient uniform estimate is
\[
 e^{t+\phi_i}-\log t\ \ge\ t+\phi_i+1-\log t\ \ge\ \phi_i+2 .
\]
Thus choose a smooth increasing convex reparametrization of $\psi$ with positive derivative that dominates $\psi+\sum_i(\log h_i-\phi_i)$ on the base, possible by bounding the invariant sum on compact sublevels. Then the resulting function exhausts the base. On compact base sets, in finitely many local frames each $e^{s_i}-\log y_i$ tends uniformly to infinity when $y_i$ tends to zero or infinity. The real translation tori are compact. This proves properness and hence Steinness by the smooth Levi theorem.

## 5. Relation to the question and checks

For $m=2$, monodromy through an integral hyperbolic matrix with positive eigenvalues $\lambda,\lambda^{-1}$ gives the Cœuré–Loeb geometry of [Kusakabe–Ohsawa, Sections 5–6](https://arxiv.org/abs/2611.10807). These bundles include arbitrary holomorphic pullbacks by $g:B\to\mathbf C^*$ of the bundle $E$ there, with logarithmic covering coordinate $s$ and projection $p=e^{2\pi i s}$. The ambient Stein-space requirement can be met directly. Their Theorem 6.3 gives $E$ open in a singular Stein threefold $Z$. In $B\times E$ the fiber product $X=\{(b,e):g(b)=p(e)\}$ thickens to an open $X\times V$, $V$ a small disk about zero, by translating $s$ by the disk parameter. The image is the condition $p(e)/g(b)\in\exp(2\pi i V)$ and the inverse uses the unique small logarithm. Thus this is open in $B\times Z$. If the thickening is an increasing union of Stein opens, intersection with its closed zero slice gives the same for $X$, hence both are Stein by the theorem. This rules out the full pullback family as a source of counterexamples to Question 2.

As a sign and endpoint check let the universal base be $|\operatorname{Im}s|<b$, with $s\mapsto s+1$ and $\mu=\log\lambda>0$. Positive harmonic functions $e^{\pm\mu\operatorname{Re}s}\cos(\mu\operatorname{Im}s)$ work for $2b\mu\le\pi$, including equality. Conversely a positive harmonic function of weight $\lambda$ averaged after multiplication by $e^{-\mu\operatorname{Re}s}$ over a real period gives a positive solution of $v''+\mu^2v=0$, requiring the same bound. This recovers the critical modulus in [Zaffran](https://arxiv.org/abs/0810.1817). For the entire logarithmic plane no positive harmonic function can have that nontrivial weight. The failure of the original Cœuré–Loeb example to be an increasing Stein union follows again.

**Proof gap for the unrestricted question.** A compact family of full torus orbits over a base neighborhood is the input giving the chosen convex component and its positive supports. A general open set can cut each such orbit and need not be a flat bundle. A local Steinness counterexample alone does not overcome that issue. A remaining problem is a tube domain with nonconstant convex fibers, for which the finite upper supports may fail to supply the two-sided vertical exhaustion constructed here.

The proof above is analytic. Replay the independent scalar and Levi-form arithmetic checks with `python3 -I check.py`. The archived compact-obstruction argument in [the earlier note](background-515-research.md) gives a separate check in the original example.

## References and supporting material

Mihnea Colţoiu, *The Levi problem on Stein spaces with singularities. A survey* (2009), [arXiv:0905.2343](https://arxiv.org/abs/0905.2343).

[Problem statement](../problem.md) · [Earlier material](../answer.md)

[check.log](check.log) · [check.py](check.py)
