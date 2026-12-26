# A negative answer to the modified reproducing kernel thesis

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-15-baranov-2009/report) · Proposed counterexample

## Abstract

Let $K_\Theta=H^2\ominus\Theta H^2$ be a model space. The construction gives an inner function $\Theta$ and a symbol $\varphi\in L^2$ for which the two normalized kernel tests hold but the truncated Toeplitz operator is unbounded. Atomic coordinates convert the tests into estimates on a weighted tree. A sequence of finite subtrees gives vectors on which the operator norm grows without bound.

## Introduction

### The problem

Testing an operator on a distinguished family of reproducing kernels can miss the behavior of combinations of those kernels. A weighted construction passes the proposed tests while failing the required global bound. This gives a counterexample to the modified reproducing kernel thesis.

### Method

Each normalized kernel probes a particular distribution of mass on the atoms of a Clark measure. A combination of vectors from several levels of the tree can have a much larger image. The estimates compare these two tests using the same weights.

## Statement

[Baranov, Chalendar, Fricain, Mashreghi and Timotin, Question 3, p. 14](https://arxiv.org/pdf/0909.0131) asks whether, for every inner function \(\Theta\) and every \(\varphi\in L^2(\mathbb T,dm)\), the two normalized tests on \(K_\Theta=H^2\ominus\Theta H^2\) imply boundedness of \(A_\varphi^\Theta f=P_\Theta(\varphi f)\), initially on \(K_\Theta\cap H^\infty\). Here \(dm\) is normalized Lebesgue measure. The construction supplies one inner function and one \(L^2(dm)\) symbol for which
\[
  \sup_{\lambda\in\mathbb D}
  \max\left\{\frac{\|A_\varphi^\Theta k_\lambda\|_2}{\|k_\lambda\|_2},
       \frac{\|A_\varphi^\Theta\widetilde k_\lambda\|_2}
            {\|\widetilde k_\lambda\|_2}\right\}<\infty,
  \qquad A_\varphi^\Theta\text{ is unbounded}.
\]
The supremum in this display is exactly \(\rho(A_\varphi^\Theta)=\max\{\rho_r(A_\varphi^\Theta),\rho_d(A_\varphi^\Theta)\}\) of the question. The two kernel vectors are \((1-\overline{\Theta(\lambda)}\Theta(z))/(1-\bar\lambda z)\) and \((\Theta(z)-\Theta(\lambda))/(z-\lambda)\).

The key feature is that these two test vectors have the **same coordinate magnitudes** in an atomic Clark representation. The measure will make their restrictions to each finite block have bounded ratio of \(\ell^1\) to \(\ell^2\) norms in orthonormal coordinates. This tests individual columns well, yet permits a large output on a sum of many leaf columns. The passage from finite matrices to a single symbol is included below.

## 1. Atomic coordinates and symbols

Let \(\sigma\) be a discrete probability on the circle, with isolated atoms and only one possible accumulation point, itself of mass zero. Write \(w_s=\sigma\{s\}\). Set
\[
 F(z)=\int\frac{s+z}{s-z}\,d\sigma(s),\qquad
                  \Theta(z)=\frac{F(z)-1}{F(z)+1}.
\]
This is inner, since \(\Re F>0\) in the disk and the boundary values of \(F\) off the closed support are imaginary. Also \(\Theta(0)=0\), and \(\Theta\) extends analytically through each isolated atom \(s\) with value one, by cancellation of the simple pole.

Use the unitary \(V:K_\Theta\to L^2(\sigma)\) sending \(k_\lambda\) to
\[
              \frac{1-\overline{\Theta(\lambda)}}{1-\bar\lambda s}.
\]
For a verification, \(\int(1-\bar s z)^{-1}\,d\sigma(s)=1/(1-\Theta(z))\). The partial fraction identity for
\((1-\bar\lambda s)^{-1}(1-\bar s z)^{-1}\) gives the isometry on the dense kernel span by direct inner products. Its range contains scalar multiples of \((1-r\bar s_0 s)^{-1}\) for each fixed atom \(s_0\). Multiplying by \(1-r\) and letting \(r\uparrow1\) yields its indicator by dominated convergence. Thus \(V\) is onto. In particular
\[
        f(z)=(1-\Theta(z))\int\frac{(Vf)(s)}{1-\bar s z}\,d\sigma(s).
\]
Radial limits at an atom equal \((Vf)(s)\), either by this formula and dominated convergence after multiplying numerator and denominator by \(1-r\), or by isolation. So \(V\widetilde k_\lambda(s)=(1-\Theta(\lambda))/(s-\lambda)\). In orthonormal coordinates \(f\mapsto(\sqrt{w_s}(Vf)(s))_s\), both kernels have magnitudes equal to a common factor times
\[
                             \frac{\sqrt{w_s}}{|s-\lambda|}.         \tag{1}
\]
The coordinate unit vector at \(s\) pulls back to
\(\sqrt{w_s}(1-\Theta(z))/(1-\bar s z)\), a bounded function by the analytic continuation at the atom.

For a function \(b\) on the atoms consider the matrix in orthonormal coordinates
\[
      T_b(s,t)=\sqrt{w_s w_t}\, t\,\frac{b(s)-b(t)}{s-t}
        \quad(s\ne t),\qquad T_b(s,s)=0.                            \tag{2}
\]
When \(b\) has finite support this is bounded, since each supported atom is isolated and only finitely many rows and columns are involved. Write \(A=V^{-1}T_b V\), with the weight conversion to orthonormal coordinates understood. The following calculation verifies the symbol claim directly, using inner products linear in their first argument.

If \(f,zf,g,zg\in K_\Theta\), then \(\int t(Vf)(t)d\sigma(t)=0\), since \(V(zf)=tVf\) and \(1\in K_\Theta\). The same holds for \(g\). In the difference \(\langle A zf,zg\rangle-\langle Af,g\rangle\) the factor \(t\bar s-1\) changes the kernel without weights into
\(-t\bar s(b(s)-b(t))\), also correct on the diagonal. Thus the difference vanishes by the two mean-zero identities. Set
\[
                  \varphi_b=A1+\overline{A^*1}-\langle A1,1\rangle .
                                                                    \tag{3}
\]
The form \(\int\varphi_b f\bar g\,dm\) agrees with the operator form when either argument is one, by analyticity of \(A1,A^*1\) and their constant terms. It has the same shift invariance. To see equality for bounded \(f,g\) in the model space, write \(f=f(0)+zS^* f\) and likewise for \(g\), where \(S^*\) is the Hardy backward shift. The difference of the two forms at \(f,g\) equals that at \(S^*f,S^*g\). These shifts stay in the model space and are bounded functions for each finite iterate. Their \(n\)-th iterates tend to zero in \(L^4(dm)\), by boundedness of the Riesz projection on \(L^4\) applied to \(\bar z^n f,\bar z^n g\) and polynomial approximation in \(H^4\). Hence the symbol form on the iterates tends to zero by Hölder, and the bounded operator form tends to zero by \(L^2\) convergence. This proves \(A=A_{\varphi_b}^\Theta\) on the required domain.

## 2. A finite tree and two measures on its points

Fix \(q=1/100\). Start with \([0,1]\). In each interval \(I=[a,a+q^j]\) of level \(j\), keep the two extreme subintervals of relative length \(q\). Stop at depth \(N\ge1\). Take a point \(x\) at the midpoint of each depth-\(N\) leaf with weight \(\mu_x=2^{-N}\). In every interval \(I\) of level \(j<N\) place one more point
\[
                    y_I=a+q^j/3,\qquad \nu_I=(2q^2)^j.
\]
These are called gap points. The \(\mu\)-mass of the leaves of \(I\) is \(\mu(I)=2^{-j}\), and \(\nu_I=|I|^2/\mu(I)\). Also \(\sum_I\nu_I\le(1-4q^2)^{-1}\).

Map the whole interval to a small circular arc via
\[
     \zeta(x)=e^{i(\beta+r x)},\qquad 0<r\le 1/8.
\]
All estimates below are uniform in \(N,\beta,r\). The argument uses
\(0.99\,r|x-y|\le|\zeta(x)-\zeta(y)|\le r|x-y|\).
For the moment give the leaves weights \(p\mu_x\) and the gap points weights \(a_0\nu_I\), where
\[
                          \sqrt{p/a_0}=2^{-N}q^N .                  \tag{4}
\]
Set \(b=0\) on the leaves and \(b=r/\sqrt{p a_0}\) on gap points. The diagonal block of (2) has nonzero entries only between gap points and leaves. Their moduli, in either direction, are
\[
                     \frac{r\sqrt{\mu_x\nu_I}}
                          {|\zeta(x)-\zeta(y_I)|}.                  \tag{5}
\]
A common normalization of all weights will only multiply the matrix by a fixed scalar.

### Column bounds

Every column has Euclidean norm at most a universal constant. Indeed for level-\(j\) point \(y_I\), its distance to leaves in \(I\) is at least \((1/3-q)q^j\). Leaves first branching away from \(I\) in an ancestor of level \(k<j\) have distance at least \((1-2q)q^k\) and total mass at most \(2^{-k}\). Therefore the column norm squared is at most
\[
             C \nu_I\sum_{k=0}^j 2^{-k}q^{-2k}\le C .
\]
For a leaf \(x\), at level \(j\) there is one gap point on its ancestral path. There are \(2^{j-k-1}\) others that first branch away at level \(k<j\). Thus
\[
   \sum_{I:\ {\rm level}(I)=j}\frac{\nu_I}{|x-y_I|^2}
       \le C(2q^2)^j\big(q^{-2j}+\sum_{k<j}2^{j-k}q^{-2k}\big)
       \le C2^j.
\]
Sum over \(j<N\) and multiply by \(\mu_x=2^{-N}\).

### Large operator norm

Test on the unit vector with entries \(\sqrt{\mu_x}\) on the leaves, zero elsewhere. Its output at the gap point of \(I\) is
\[
    \sqrt{\nu_I}\sum_x\mu_x
                  \frac{r\zeta(x)}{\zeta(y_I)-\zeta(x)} .
\]
The imaginary part of the fraction is \(-\tfrac r2\cot(r(y_I-x)/2)\), with sign opposite to \(y_I-x\) and magnitude between \(0.99/|y_I-x|\) and \(1/|y_I-x|\). The leaves of the left and right children have equal mass. The left contribution in magnitude exceeds the right by at least
\[
        \frac{\mu(I)}{2|I|}
                   \left(0.99\cdot3-\frac1{2/3-q}\right)
                 >0.7\,\frac{\mu(I)}{|I|}.
\]
The absolute contribution from outside \(I\) is at most
\[
              \frac{\mu(I)}{|I|}\,
                \frac1{1-2q}\sum_{h\ge1}(2q)^h
                   <0.03\,\frac{\mu(I)}{|I|}.
\]
The output modulus thus exceeds \(\tfrac12\sqrt{\mu(I)}\). Summing squares contributes at least \(1/4\) at each of \(N\) levels. The block norm is at least \(\sqrt N/2\).

## 3. Both test families have bounded outputs

For the points and weights of a single block let
\[
             d_s=\sqrt{w_s}/|s-\lambda|,\qquad \lambda\in\mathbb D.
\]
The argument proves \(\sum d_s\le C(\sum d_s^2)^{1/2}\), uniformly. This is stronger than needed, and together with the column estimates it will give both kernel tests. The proof uses the bias (4) only to control the leaves.

First consider the gap points alone and divide out \(\sqrt{a_0}/r\). Put \(D(v)=|\zeta(v)-\lambda|/r\) and \(d=\min_x D(x)\), with minimum over the leaves. Let \(x_*\) minimize it. The numbers to be summed at level \(j\) are
\[
                            \frac{(\sqrt2 q)^j}{D(y_I)} .
\]
If \(d\ge2\), all denominators lie between \(d-1\) and \(d+1\). The sum is bounded by a constant times the root term, since \(\sum_j(2\sqrt2 q)^j\) converges. Otherwise choose \(l\) to be the largest integer \(0\le l\le N-1\) with \(q^l\ge d\), taking \(l=0\) if none. Then \(d\le2q^l\), and if \(l<N-1\) one has \(d>q^{l+1}\). The level-\(l\) ancestor of \(x_*\) has \(D(y_I)\le3q^l\), so the Euclidean norm of the gap terms is at least \(2^{l/2}/3\).

For every level \(k<l\) the gap point on the path to \(x_*\) has \(D(y_I)\ge [0.99(1/3-q)-2q]q^k\). All gap points in the sibling subtree branching off at that level have \(D(y_I)\ge[0.99(1-2q)-2q]q^k\). These inequalities follow by the triangle inequality and \(d\le2q^l\). Their combined sum at this branching level, including the ancestral point, is at most
\[
          Cq^{-k}\left((\sqrt2 q)^k+
                 \sum_{j>k}2^{j-k}(\sqrt2 q)^j\right)\le C2^{k/2}.
\]
Summing over \(k<l\) costs \(C2^{l/2}\). Inside the remaining level-\(l\) subtree there are at most three points in the first two levels, whose sum is at most \(\sqrt3\) times the Euclidean norm. If deeper points exist, each at level \(j\ge l+2\) is within normalized distance \(q^j\) of some leaf, so \(D(y_I)\ge d-q^j\ge(1-q)q^{l+1}\). Their sum is bounded by
\[
              C q^{-l-1}\sum_{j\ge l+2}2^{j-l}(\sqrt2 q)^j
                        \le C2^{l/2}.
\]
This completes the gap-point estimate.

Keep the nearest leaf \(x_*\) separately, costing at most the Euclidean norm. The other leaves have \(D(x)\ge c q^N\), by their separation and nearest-point choice. If \(d<2\), their total contribution after dividing by \(\sqrt{a_0}/r\) is at most
\[
                  C\sqrt{p/a_0}\,2^{N/2}q^{-N}\le C .
\]
The root gap term is at least \(1/3\). If \(d\ge2\), replace \(q^{-N}\) in that bound by \(1/d\), and the root term is at least \(1/(d+1)\). This proves the claimed uniform \(\ell^1/\ell^2\) bound in all cases. In particular it works for arbitrary complex \(\lambda\) in the disk, including those extremely close to a single leaf.

Combining this estimate with (1) and the uniform column bound gives for each block matrix \(T_N\)
\[
                     \|T_N v\|_2\le C\|v\|_2                       \tag{6}
\]
whenever \(v\) is the restriction to that block of either kernel in orthonormal coordinates. No assertion like (6) holds on arbitrary vectors with the same constant, by the leaf test above.

## 4. One inner function, one symbol

Use the blocks of all depths \(N=1,2,\ldots\), with parameters
\[
 \beta_N=2^{-N},\qquad a_{0,N}=2^{-4N},\qquad
 p_N=a_{0,N}(2^{-N}q^N)^2,\qquad
 r_N=2^{-4N}\sqrt{p_N a_{0,N}} .
\]
The arcs are disjoint, with distance between blocks \(N\ne M\) at least \(c\,2^{-\min(N,M)}\), since \(r_N\le2^{-8N}\). The weights have finite positive total \(Z\), by the mass sums in §2. Divide them all by \(Z\) and take this \(\sigma\) in §1. The sole accumulation point is 1. The prescribed \(b\) vanishes on all leaves and equals \(2^{-4N}\) at the gap points of block \(N\). Let \(b_m\) agree with \(b\) through block \(m\) and vanish on the rest. The diagonal blocks of \(T_{b_m}\) are exactly \(Z^{-1}T_N\) through depth \(m\), zero elsewhere. The off-block matrices are uniformly Hilbert–Schmidt and converge in that norm, since for \(s,t\) in different blocks
\[
                   \frac{|b_m(s)-b_m(t)|}{|s-t|}\le C
\]
independently of \(m\), and the squared entries are dominated by \(C^2 w_s w_t\). Thus (6) summed in squares over the blocks, together with the off-block bound, proves the two kernel estimates uniformly for the bounded operators \(A_m=V^{-1}T_{b_m}V\).

Both \(A_m1\) and \(A_m^*1\) converge in \(K_\Theta\). For the first vector one can use (6) at \(\lambda=0\), since \(k_0=1\), and square summability of the restrictions of the constant function. For the second observe that (2) has symmetric entry moduli, so the adjoint columns satisfy the same uniform bounds. The coordinate magnitudes of \(1\) are just the square roots of the weights, so the same \(\ell^1/\ell^2\) argument applies. In both cases the off-block contributions converge by Hilbert–Schmidt convergence. Formula (3) therefore defines the single symbol
\[
                 \varphi=\lim_{m\to\infty}
            (A_m1+\overline{A_m^*1}-\langle A_m1,1\rangle)
                      \quad\text{in } L^2(dm).
\]
For every fixed \(f\in K_\Theta\cap H^\infty\), multiplication by \(f\) and then projection is continuous from \(L^2(dm)\) to the model space. Consequently \(A_m f\to A_\varphi^\Theta f\) in norm. Both kernel families consist of bounded functions, so the uniform estimates pass to the limit.

Finally each finite linear combination of coordinate vectors pulls back to a bounded model-space function by §1. In particular the unit leaf vector from any one block is an admissible input. For every \(m\ge N\), the projection of its output under \(A_m\) onto the same block has norm at least \(\sqrt N/(2Z)\). This passes to the limit for each fixed \(N\), proving unboundedness and answering Question 3 in the negative.

## Verification and limits

Three points matter in replaying the construction. First, the column sizes in (5) are independent of the weight bias, whereas (1) retains that bias. Testing only at the atoms would miss the need for the all-\(\lambda\) estimate in §3. Second, the factor \(t\) in (2) ensures the correct shift identity. The quotient without it need not have that identity. Third, replacing the global matrix by a direct sum without its off-block entries would not guarantee a truncated Toeplitz symbol. Here those entries are retained and controlled in Hilbert–Schmidt norm. All estimates are analytic and require no limiting finite-dimensional numerical conjecture. The result is a counterexample to the universal thesis and does not decide the optimal class of inner functions with a positive thesis. In particular it is distinct from the bounded-symbol characterization of [Baranov et al.'s other conjecture](https://arxiv.org/abs/2610.26232).

## References and supporting material

Anton Baranov, Isabelle Chalendar, Emmanuel Fricain, Javad Mashreghi, Dan Timotin, *Bounded symbols and reproducing kernel thesis for truncated Toeplitz operators* (2009), [arXiv:0909.0131](https://arxiv.org/abs/0909.0131).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
