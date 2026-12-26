# Sharp distinction between the diffusion decay estimates and their corrected version

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-10-ignat-2012/report) · Proposed counterexample

## Abstract

Consider a symmetric nonlocal diffusion kernel constructed from a compactly supported weight and a diffeomorphism of Euclidean space. A nonlinear example with a positive spectral gap contradicts the decay exponents in the printed estimates. The analysis separates positivity of the gap from the time exponent furnished by the energy inequality. It gives tests for the gap and derives corrected bounds under the stated assumptions on the initial data.

## Introduction

### The problem

A nonlocal diffusion process moves mass between separated regions. The printed decay estimates can fail even when a spectral gap is present. A nonlinear change of coordinates exposes the failure, and the corrected estimates identify which rates the energy argument supports.

### Method

The spectral gap bounds the energy from below. The time exponent also depends on the power of the norm in the resulting differential inequality. Keeping these steps separate permits a direct check of the printed decay rate.

## Question and conventions

[Ignat, Pinasco, Rossi and San Antolín, arXiv:1207.2565](https://arxiv.org/abs/1207.2565), pp. 2–3, (1.2)–(1.3) and Theorems 1.1–1.2, ask for extension to general diffeomorphisms. Let \(a\) be *any* \(C^1\) diffeomorphism of \(\mathbb R^d\), \(0\le\psi\in L^\infty\) supported in the unit ball with \(m=\int\psi>0\). Set
\[
 K(x,y)=\psi(y-a(x))+\psi(x-a(y)),\quad
 F_p(v)=\iint K|\Delta v|^p,\quad \Delta v=v(x)-v(y),
 \quad\lambda_p=\inf_{0\ne v\in L^p}F_p(v)/\|v\|_p^p.
\]
Write \(L_p v(x)=\int K(x,y)j_p(\Delta v)dy\) with \(j_p(s)=|s|^{p-2}s\) and \(j_p(0)=0\), \(p>1\). The evolution is \(u_t=-L_pu\), \(u_0\in L^1\cap L^\infty\). The answer to extending Theorem 1.2 as printed is **no**, even for positive \(\lambda_p\). The following arguments also give the general corrected positive-gap result without a bounded-Jacobian assumption, a necessity result, and an exact dual characterization of the first eigenvalue. The zero-kernel degeneracy yields a stationary evolution and zero eigenvalue.

## A counterexample with a positive gap

Take \(d=1\), \(a(x)=2x+\tfrac14\sin x\), \(\psi=1_{[-1,1]}\), \(u_0=1_{[0,1]}\). Then \(a'\ge7/4\), \(D=\sup_x\int K(x,y)dy\le2(1+4/7)\). For fixed \(z\) the \(L^p\) norm of \(v(a(\cdot)+z)\) is at most \((4/7)^{1/p}\|v\|_p\). Subtract \(v\), use the reverse triangle inequality and integrate with \(2\psi(z)dz\). Thus \(\lambda_p\ge4(1-(4/7)^{1/p})^p>0\) for every finite \(p\ge1\).

For \(p\ge2\) bounded degree gives a locally Lipschitz vector field in \(L^1\cap L^\infty\) by symmetry and the scalar Lipschitz bound on bounded intervals. Comparison in \(L^\infty\) follows since adding \(cI\) to \(-L_p\) makes it order preserving on each bounded ball for sufficiently large \(c\) (use the corresponding integral equation with factor \(e^{-ct}\)). Constants 0 and 1 therefore bound the solution. Absolute integrability by bounded degree, and antisymmetry, give \(\int u(t)=1\) throughout its existence, hence global continuation. This contradicts the asserted exponential decay at \(p=2,r=1\). Also \(u_t\ge-Du^{p-1}\), hence on \([0,1]\) for \(p>2\)
\[
 \|u(t)\|_r\ge[1+D(p-2)t]^{-1/(p-2)}.
\]
Every \(r>2\) contradicts the printed \(Ct^{-(r-1)/(p-2)}\). These obstructions occur even for \(a(x)=2x\). The discrepancy is on pp. 21–22 where a power of the norm becomes the norm with no change in exponent.

## Exact gap tests for all diffeomorphisms

The degree is locally bounded, and points of a compact set interact only with a bounded set by properness of \(a\) and \(a^{-1}\). Put \(d\nu=\psi(y-a(x))dxdy\), so \(F_p=2\int|\Delta v|^p d\nu\). For any finite-energy \(L^p\) function,
\[
 \int |v(y)|^p d\nu \le 2^{p-1}\big(m\|v\|_p^p+F_p(v)/2\big).
\]
In particular bounded compactly supported truncations approximate it in the norm \(\|v\|_p+F_p(v)^{1/p}\) by dominated convergence. Let
\[
 h=\inf_{0<|E|<\infty}F_1(1_E)/|E|.
\]
Layer cake on \(|v|\) and testing indicators show \(\lambda_1=h\). For \(1<p<\infty\), \(\lambda_p\le h\), and \(\lambda_p>0\) iff \(h>0\). Indeed, when \(\|v\|_p=1,F_p(v)\le1\), the mean value theorem and Hölder give
\[
 h\le F_1(|v|^p)\le 2p(F_p(v)/2)^{1/p}
 \big[m+2^{p-1}(m+1/2)\big]^{1-1/p}.
\]

A complementary exact formula, in terms of **lower** certificates rather than minimizing test functions, is
\[
 \boxed{\quad\lambda_p=2\sup_{\phi>0,\ \phi\in L^p_{\rm loc}}
 \operatorname*{ess\,inf}_x\frac{L_p\phi(x)}{\phi(x)^{p-1}}\quad} \qquad(1<p<\infty).
\]
Positivity is a.e. To verify the upper bound on the right, suppose the quotient is bounded below by \(c>0\). Test against \(w=v^p/(\phi+\epsilon)^{p-1}\) for bounded compactly supported \(v\ge0\). The discrete Picone inequality
\[
 j_p(A-B)(s^p/A^{p-1}-t^p/B^{p-1})\le |s-t|^p
\]
for \(A,B>0,\ s,t\ge0\) follows for \(A>B\) by convexity of \(|\cdot|^p\) applied to \(s/A=(1-B/A)(s-t)/(A-B)+(B/A)t/B\), and by symmetry otherwise. Use \(A=\phi(x)+\epsilon,B=\phi(y)+\epsilon\) and integrate. All terms are integrable by local interaction. This gives \(c\int w\phi^{p-1}\le F_p(v)/2\). Send \(\epsilon\downarrow0\) and use truncation and \(F_p(|v|)\le F_p(v)\).

For the converse, a constant \(\phi\) suffices if \(\lambda_p=0\). Otherwise fix \(0<c<\lambda_p/2\), \(f>0\) in \(L^{p'}\), and start \(v_0=0\). Define \(v_{k+1}\) as the minimizer on \(L^p\) of
\[
 F_p(v)/(2p)-\int (c\, j_p(v_k)+f)v .
\]
Coercivity follows from the gap. Convexity and Fatou give weak lower semicontinuity by strong lower semicontinuity, hence existence by reflexivity. Strict convexity on finite-energy functions follows from strict convexity in differences and the gap. Its Euler equation \(L_p v_{k+1}=c\,j_p(v_k)+f\) holds weakly against every finite-energy \(L^p\) function by Hölder, and a.e. by compactly supported tests. This inverse preserves order. For ordered right sides, testing the difference with the positive part of the difference of the corresponding solutions gives a nonnegative integrand with nonpositive integral. Strict increase of \(j_p\) forces the positive part to have zero energy, hence to vanish. Consequently \(0\le v_k\le v_{k+1}\). Testing by \(v_{k+1}\) gives
\[
 (\lambda_p/2-c)\|v_{k+1}\|_p^{p-1}\le\|f\|_{p'}.
\]
The monotone limit \(\phi\in L^p\) satisfies \(L_p\phi=c\phi^{p-1}+f\) a.e. by local dominated convergence, and is positive since \(L_p\phi\le0\) wherever \(\phi=0\). Send \(c\uparrow\lambda_p/2\).

## Corrected extension

For any such \(a\) with \(h>0\), the unique \(L^2\) gradient-flow solution satisfies, for \(1<r<\infty\),
\[
 \|u(t)\|_r\le
 \begin{cases}
 C t^{-(r-1)/(r(p-2))},& p>2,\\
 C e^{-\gamma t},&1<p\le2.
 \end{cases}
\]
Here \(C,\gamma>0\) may depend on the kernel, exponents and the two initial norms. At \(r=1\) there is contraction.

Details justifying the solution and tests even for unbounded degree follow. \(F_p/(2p)\) is proper, convex and lower semicontinuous on \(L^2\) by Fatou, with dense domain containing bounded compactly supported functions. Apply the Hilbert-space convex gradient flow theorem ([Ambrosio–Gigli, *A user's guide to optimal transport*, Thm. 3.1, pp. 50–51](https://cvgmt.sns.it/media/doc/paper/195/users_guide-final.pdf)). This gives continuity up to zero, local absolute continuity at positive times and \(-u_t\) in the subdifferential a.e. Differentiating along finite-energy \(L^2\) tests identifies its pairing with \(w\) as \(\tfrac12\iint K j_p(\Delta u)\Delta w\). In particular the equation holds locally a.e. by compact tests. Testing by \((u-M)_+\) and the negative-side analogue where \(M=\|u_0\|_\infty\) gives \(|u|\le M\) by the squared-distance chain rule. Testing by \(\max(-1,\min(1,u/\epsilon))\) shows the integral of its primitive vanishing at zero decreases. This primitive is bounded by \(u^2/(2\epsilon)\), has Lipschitz derivative and increases to \(|u|\) as \(\epsilon\downarrow0\), proving the \(L^1\) bound. All these compositions are Lipschitz and vanish at zero.

For \(p>2,\ r\ge2\), test by \(j_r(u)\) (extend Lipschitzly off the bounded range). For \(b=(r+p-2)/p\),
\[
 j_p(s-t)(j_r(s)-j_r(t))\ge (r-1)b^{-p}
 \big||s|^b-|t|^b\big|^p
\]
by integrating the derivative of \(|x|^b\) between \(s,t\) and using Hölder. The gap applied to \(|u|^b\) yields for \(Y=\|u\|_r^r\),
\[
 Y'\le -C\int |u|^{r+p-2}
 \le -C\|u_0\|_1^{-(p-2)/(r-1)}Y^{1+(p-2)/(r-1)}
\]
by interpolation, for nonzero initial data. Integrate and take the \(r\)-th root. Interpolating the \(r=2\) estimate with contraction gives the stated exponent below 2. For \(1<p\le2\), \(F_p(u)\ge(2M)^{p-2}F_2(u)\), so \((\|u\|_2^2)'=-F_p(u)\le-(2M)^{p-2}\lambda_2\|u\|_2^2\) if \(M>0\). Interpolate with either endpoint bound.

The positive-gap hypothesis is necessary for the family above. In fact fix any \(p>2,r>1\) and suppose the corrected bound holds uniformly at fixed initial norms. If \(h=0\), choose bounded sets \(E\) of volumes \(V\) with \(\eta=F_1(1_E)/V\to0\) by truncation. It follows that \(V\ge v_*>0\) eventually since the outgoing contribution alone gives \(\eta\ge 2(m-\|\psi\|_\infty V)\). For \(g=1_E/V\), the gradient-flow variational inequality against \(g\) implies
\[
 \|u_g(t)-g\|_2^2\le t F_p(g)/p=t\eta V^{1-p}/p .
\]
Take \(t=T V^{p-2}\) with \(T\to\infty\) and \(T\eta\to0\). Then \(\int_E u_g(t)\ge1-o(1)\). Add a disjoint nonnegative spike to \(g\) of mass 1 and height \(2/v_*\) so both initial norms are fixed. The resulting solution dominates \(u_g\), by testing their difference with its positive part as above. Hölder gives its \(L^r\) norm at least \((1-o(1))V^{-(r-1)/r}\), contradicting the extra factor \(CT^{-(r-1)/(r(p-2))}\) from the asserted bound. Thus the cut condition characterizes applicability of the corrected family even when the Jacobian crosses one.

## Scope of the reduction

The earlier reverse triangle bound alone cannot decide the sign when Jacobians cross one. The dual formula is an exact characterization, not a closed determinant expression. No classification of all slower rates at zero gap is required by the literal question. A further question concerns zero-gap rates using the profile of cuts of volume at most \(V\).

Compare the second line of the norm estimate on p. 22 with the preceding power. The explicit witness and the mass and scalar inequalities above suffice for the negative verdict independently of the corrected theorem.

## References and supporting material

Liviu I. Ignat, Damián Pinasco, Julio D. Rossi, Angel San Antolin, *Decay estimates for nonlinear nonlocal diffusion problems in the whole space* (2012), [arXiv:1207.2565](https://arxiv.org/abs/1207.2565).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
