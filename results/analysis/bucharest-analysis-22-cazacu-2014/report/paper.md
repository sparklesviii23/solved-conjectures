# An explicit series and error bound for the interior multipolar Hardy gap

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-22-cazacu-2014/report) · Proposed proof

## Abstract

Let $\Omega$ be a bounded open subset of $\mathbb R^N$, $N\geq3$, with at least three distinct interior poles. The proposed expression for the multipolar Hardy gap is an absolutely convergent series with an explicit truncation error. It determines the optimal quotient without specifying an extremal function or deciding in advance whether an endpoint is attained. The proof gives the finite approximations required at each precision.

## Introduction

### The problem

Several singularities in a domain change the best constant in Hardy’s inequality. An absolutely convergent series expresses the gap using information about the domain and the positions of the singularities. The truncation estimate specifies how much error remains after finitely many terms.

### Method

The singularities of the weight prevent a uniform approximation by bounded functions at every point. The proof estimates the contribution near each pole separately. On the remaining region ordinary moment calculations control the error.

## The question and the formula

The first bullet of [Cazacu, §5, p. 24](https://arxiv.org/pdf/1402.5933) asks to determine the gap explicitly. The formula below is an absolutely convergent series, with a prescribed error after truncation. It requires no ground-state eigenfunction, unknown energy root, or decision about whether the upper endpoint is reached. The finite inputs for a smooth domain are ordinary integrals and polynomial approximations specified below. An elementary matrix-limit version also covers arbitrary bounded open sets, as in the statement of Theorem 1.1. This is a series answer, with no claim of an elementary closed form for a general domain.

Fix \(N\ge3,\ n\ge3\), an arbitrary bounded open \(\Omega\subset\mathbb R^N\), and distinct \(a_1,\ldots,a_n\in\Omega\). Write
\[
 V(x)=\sum_{i<j}\frac{|a_i-a_j|^2}{|x-a_i|^2|x-a_j|^2},\qquad
 \mu_*=\inf_{0\ne u\in H^1_0(\Omega)}
                   \frac{\int|\nabla u|^2}{\int V u^2}.
\]
Translate and dilate domain and poles together to lie in the open unit cube. Both integrals scale by the same factor. All subsequent operations use this normalization. Put
\[
 H=(N-2)^2/4,\quad e=(n-1)/H,\quad
 P=n^2/(N-2)^2,\quad d=\min_{i<j}|a_i-a_j|.
\]
Thus the requested gap is \(\mu_*-1/P\), and the source's interval for \(M=1/\mu_*\) is \(e\le M<P\). Only the weak bounds \(e\le M\le P\) are used.

Here is a single sequence of ordinary moments \(T_m\) of the geometry. Write \(G_\Omega\) for the positive Dirichlet Green kernel of the plain Laplacian \(-\Delta\), with no potential. For \(m\ge1\) set
\[
 T_m=\int_{\Omega^{2m+2}}
       \prod_{i=0}^{2m}G_\Omega(x_i,x_{i+1})\,
       \prod_{i=1}^{2m} V(x_i)\,dx_0\cdots dx_{2m+1}.              \tag{1}
\]
A construction **without a Green kernel** by finite matrix products is given below, together with a way of certifying the error in these moments.

For any \(0<\delta\le e/2\) take the following explicit parameters:
\[
 \alpha=\delta/(2e),\quad r=d\alpha/8,\quad
 K=\frac{2n(n-1)+(\pi^2/4)e(1+\alpha)}{r^2},\quad
 s=\delta/(2K),\quad
 b=\min\{1,\ \pi^N(s/2)^{1+N/2}\},
\]
\[
 m(\delta)=\max\left\{1,\left\lceil
               \frac{P}{2\delta}\log\frac1b\right\rceil\right\},
 \qquad U(\delta)=\max\{e,\ T_{m(\delta)}^{\,1/(2m(\delta))}\}.
\]
Then the following are rigorous enclosures, including when \(\mu_*=1/e\):
\[
 \boxed{\quad\frac1{U(\delta)+\delta}-\frac1P
              \ \le\ \mu_*-\frac1P
              \ \le\ \frac1{U(\delta)}-\frac1P.\quad}              \tag{2}
\]
In particular, put \(\delta_j=e\,2^{-j-1}\), \(g_j=1/U(\delta_j)-1/P\). The requested answer is
\[
                   g_0+\sum_{j=0}^\infty (g_{j+1}-g_j).            \tag{3}
\]
The error stopping at \(g_j\) is at most \(2^{-j-1}/e\). This implies absolute convergence of the differences. No rate involving the unknown gap enters the prescription.

## Proof of the error bound

Use the real Hilbert space \(\mathcal H=H^1_0(\Omega)\) with gradient inner product. Define
\[
   \langle Au,v\rangle_{\mathcal H}=\int Vuv,\qquad
   \langle h,v\rangle_{\mathcal H}=\int v .
\]
Then \(0\le A\le P I,\ \|A\|=M,\ \|h\|\le1\), the last by extending by zero to the unit cube and using its Poincaré inequality and volume. The bound \(M\le P\) also follows directly by differentiating
\(\phi=\prod_i |x-a_i|^{-(N-2)/n}\) to obtain \(-\Delta\phi=P^{-1}V\phi\), then integrating the nonnegative square \(\phi^2|\nabla(u/\phi)|^2\). Use tests off the poles and density, since cutting off at radius \(\epsilon\) around each point costs \(O(\epsilon^{N-2})\) in squared gradient for bounded smooth tests. The other bound \(M\ge e\) follows by localization at any pole, where \(|x-a_i|^2V\to n-1\), and sharpness of the one-pole Hardy inequality. For the latter, cut off \(|x-a_i|^{-(N-2)/2}\) in shrinking annuli with bounded relative transition widths at both ends. The denominator for the one-pole problem is proportional to the logarithm of the radius ratio and the cutoff errors stay bounded.

The moment (1) is precisely
\[
                          T_m=\|A^m h\|_{\mathcal H}^2.             \tag{4}
\]
Indeed \(\langle h,A^{2m} h\rangle_{\mathcal H}=\int A^{2m}h\), with \(h=(-\Delta_D)^{-1}1\) and \(A=(-\Delta_D)^{-1}V\) in the form sense. To justify (1), first replace \(V\) by \(\min(V,L)\) and iterate the ordinary Dirichlet Green formula. The bounded positive operators \(A_L\) converge strongly to \(A\), since
\(\|(A-A_L)u\|^2\le P\int(V-\min(V,L))u^2\to0\).
Their fixed powers therefore converge strongly. Monotone convergence on the nonnegative products gives (1) and finiteness. Alternatively (4) with the matrix implementation below defines the moments without potential theory on irregular domains.

The issue in using one vector \(h\) is to ensure uniform overlap with near maximizers, even when the norm is very close to the essential threshold. This paper gives the quantitative argument.

For \(\rho_i=|x-a_i|\le r\), all the terms involving \(i\) sum to at most
\[
       (n-1)(1-r/d)^{-2}\rho_i^{-2}
             \le(n-1)(1+\alpha)\rho_i^{-2}.
\]
The last inequality follows from \(r/d=\alpha/8,\ 0<\alpha\le1/4\). Away from all radius-\(r\) balls use \(|a_i-a_j|^2\le2(\rho_i^2+\rho_j^2)\) to obtain the bound \(2n(n-1)/r^2\), which also bounds the terms not involving the nearby pole inside each such ball. Take \(\chi_i=1\) on \(\rho_i\le r\), zero on \(\rho_i\ge2r\), and
\(\chi_i=\cos(\pi(\rho_i-r)/(2r))\) on the transition annulus. Their supports are disjoint. With \(\chi_0=(1-\sum_{i\ge1}\chi_i^2)^{1/2}\), one has
\(\sum_{i\ge0}|\nabla\chi_i|^2\le\pi^2/(4r^2)\) almost everywhere. Apply the one-pole Hardy inequality to \(\chi_i u\), extended by zero, and expand the gradients using \(\sum\chi_i^2=1\). This gives
\[
        \int V u^2 \le (e+\delta/2)\|\nabla u\|_2^2+K\|u\|_2^2.    \tag{5}
\]
There is no need for the radius-\(2r\) balls to be inside the domain.

If \(M\le e+\delta\), (2) follows immediately from \(e\le U(\delta)\le M\). Otherwise choose a maximizing sequence \(u_k\ge0\), \(\|u_k\|_{\mathcal H}=1\). Replacing a real function by its absolute value preserves both integrals. For all sufficiently large \(k\), (5) gives \(\|u_k\|_2^2\ge s\). Extend by zero to \(\mathbb R^N\). With Fourier phase \(e^{-ix\cdot\xi}\), the cube of frequencies \([-R,R]^N\) carries at most \((R/\pi)^N\|u_k\|_1^2\) of the squared norm; outside it the gradient bound contributes at most \(R^{-2}\). Taking \(R=(2/s)^{1/2}\) gives
\[
       \langle h,u_k\rangle_{\mathcal H}^2=\|u_k\|_1^2
                         \ge \pi^N(s/2)^{1+N/2}\ge b.             \tag{6}
\]
Furthermore \(\|(M I-A)u_k\|^2\le M\langle(M I-A)u_k,u_k\rangle\to0\). For each fixed \(m\), factoring \(M^m I-A^m\) now shows \(A^m u_k=M^m u_k+o(1)\). Hence
\[
                 \|A^m h\|\ge\limsup_k\langle h,A^m u_k\rangle
                                    \ge M^m\sqrt b .
\]
In particular \(M b^{1/(2m)}\le T_m^{1/(2m)}\le M\). With the specified \(m\),
\[
         M\big(1-b^{1/(2m)}\big)\le P\log(1/b)/(2m)\le\delta .
\]
It follows that proved \(U(\delta)\le M\le U(\delta)+\delta\) in both cases. Inverting proves (2). The proof does not assume attainment or simplicity at the spectral threshold.

## How to evaluate the moments

The following version uses only rational boxes, piecewise polynomials and the poles. For each dyadic mesh in the unit cube take the continuous tensor-product linear nodal hats whose closed supports lie in \(\Omega\setminus\{a_1,\ldots,a_n\}\). Enumerate these over successively finer meshes. Orthogonalize their gradients in \(L^2\), skipping zero remainders, to obtain functions \(v_i\). Their span is dense in \(\mathcal H\) by the point-cutoff argument above and interpolation of smooth compactly supported functions away from the deleted points. Define
\[
     (A_q)_{ij}=\int Vv_iv_j,\qquad (h_q)_i=\int v_i,\qquad
                                      1\le i,j\le q .
\]
Each integral is over finitely many boxes, with a smooth rational weight separated from its poles, times piecewise polynomials. Use
\[
                         T_m=\lim_{q\to\infty}|A_q^m h_q|_2^2.     \tag{7}
\]
This follows from strong convergence of the orthogonal projections onto the first \(q\) functions and uniform boundedness of the compressed operators. Thus (1) can be replaced everywhere in the series by specified products and integrals with no unknown PDE solutions. This identity holds on every bounded open set.

Here are two-sided **finite error certificates** for the smooth domains in the paper. They avoid relying on an observed rate in (7). Domain input for a numerical evaluation must of course supply the geometry, for example certified inner and outer box approximations of a smooth domain with volume difference tending to zero, exhausting its compact subsets from inside, and enclosures of the pole coordinates. These are assumptions on access to the data, not restrictions on the analytic formula.

For a real \(f\in L^2(\Omega)\) let \(z\) be its plain Dirichlet Poisson solution. Any trial \(w\) from the finite hat spans and any polynomial vector field \(q\) satisfy
\[
       \|z-w\|_{\mathcal H}\le
       \underbrace{\|q-\nabla w\|_2+\|f+\operatorname{div}q\|_2}_{\mathcal R(f,w,q)}. \tag{8}
\]
Test the residual against functions of unit gradient norm, integrate by parts and use the cube Poincaré inequality. Start with \(f_0=1\), approximate \(h\) by \(w_0\); inductively take \(f_j=Vw_{j-1}\) and approximate \(Aw_{j-1}\) by \(w_j\). Every such \(f_j\) is indeed in \(L^2\), since each preceding trial vanishes near all poles. Then
\[
   \left|\sqrt{T_m}-\|w_m\|_{\mathcal H}\right|
       \le \sum_{j=0}^m P^{m-j}\mathcal R(f_j,w_j,q_j).              \tag{9}
\]
Both sides needed for enclosures in (8)–(9) are integrals of specified functions. On support boxes the weights are separated from poles. Outside them only polynomial integrals over \(\Omega\) are needed, which are enclosed by the box approximations. The inequality yields certified enclosures of \(U(\delta)\) by taking nonnegative endpoints and \(m\)-th roots.

For clarity, arbitrarily small right sides in (8) exist and can be found by enumeration with strict tolerances. Gradient approximation of \(z\) follows from the hat density. Also \(\nabla z\) belongs to \(H(\operatorname{div},\Omega)\) since \(\Delta z=-f\). Polynomial vector fields are dense there for a smooth bounded domain. Here is a dual proof of the latter statement. If a continuous linear functional annihilates all polynomials, write it as
\(\int_\Omega a\cdot q+b\,\operatorname{div}q\), with \(a,b\) square integrable, by extension from the graph of divergence. It also annihilates restrictions of all ambient smooth compactly supported fields by simultaneous polynomial approximation of functions and first derivatives on the cube, for instance by tensor Bernstein polynomials. Thus the zero extensions satisfy \(\nabla\widetilde b=\widetilde a\) in distributions, so \(\widetilde b\in H^1(\mathbb R^N)\), and \(b\in H^1_0(\Omega)\) by the zero trace characterization for smooth domains. Approximating \(b\) by compactly supported tests now makes the functional vanish on all of \(H(\operatorname{div},\Omega)\). This proves density. Consequently (8) can be made arbitrarily small by rational choices of hat coefficients and polynomial fields. A dovetailed enumeration of candidates with increasingly accurate integral enclosures finds each required tolerance in finite time. This is an existence and certification method, potentially very expensive.

## Verification and limitations

A direct replay for any desired precision is to set \(\delta\) first, use (9) until the interval for \(U\) has width at most \(\delta\), and substitute the upper and lower endpoints respectively into the lower and upper sides of (2). The total gap interval then has width at most \(2\delta/e^2\). The delicate cases are the endpoint and a value just below it. The split at \(M=e+\delta\) in (5)–(6) explicitly handles both. Uncertified monotone trial quotients alone would not give this stopping rule. The method is intended as a general determination of the gap, without claiming an efficient finite-element implementation or a finite symbolic test of equality to the endpoint. For arbitrary open sets with no computable boundary description, (3) and (7) remain analytic identities; the finite numerical protocol uses the stated access to smooth geometry. The case \(n=2\) has zero gap by Theorem 1.1. The other bullets on boundary poles and other potentials ask different questions.

## References and supporting material

Cristian Cazacu, *New estimates for the Hardy constants of multipolar Schrödinger operators* (2014), [arXiv:1402.5933](https://arxiv.org/abs/1402.5933).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
