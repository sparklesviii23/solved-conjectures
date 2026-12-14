# Detecting the sizes of arbitrary leaf blocks with linear spacings

A partial result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The four-color scalar at t=1 alone suffices for this result.

Write the canonical nonleaf spine as
\[
 B^{e_0} A^{d_1} B^{e_1}\cdots A^{d_r}B^{e_r},
 \qquad e_i,d_j\ge1.
\]
Here B attaches one pendant leaf, A advances one edge on the spine, \(L=\sum e_i\) is the number of leaves, and \(M=\sum d_j\). Both L and M are determined by the four-color scalar F, by dec14-caterpillar-five.md §1. For M=0 the tree is a star. Suppose M>0.

**Theorem.** If equal four-color scalars arise from two caterpillars whose spacings \(d_j\) are all at least \(400L\), then they have the same unordered pair of endpoint block sizes and the same multiset of all interior block sizes. In particular r is determined. If all spacings on just the first caterpillar are at least \(400L\cdot401^{L-1}\), these conclusions hold against unrestricted caterpillar rivals, and moreover all spacings on any equal-scalar rival are at least \(400L\).

This is not a determination of the spacings or of block order. For reconstruction under a much larger spacing hypothesis with t retained, see the companion blocks.md. The result here has a different proof and short scale: dominant-eigenvalue isolation with an integral norm instead of Wronskian separation, then a nonvanishing argument in characteristic 3 for **all** cumulants of a negative-mode distribution.

## 1. Isolating the all-positive mode

Set
\(x=(1,q,q^2,q^3)^{\mathsf T},\ D=\operatorname{diag}(x),\ S=\sum x_i,\ A=\mathbf1 x^{\mathsf T}-D,\ B=SI-D\).
The scalar F evaluates the word between \(x^{\mathsf T}\) and \(\mathbf1\). The four eigenvalues of A are conjugate over \(\mathbf C(q)\) by tail.md §1, with characteristic polynomial
\(p(y)=y^4-e_2 y^2-2e_3 y-3e_4\)
in the elementary symmetric functions of x. At positive real q take the positive eigenvalue \(\lambda\). Its eigenprojector is
\[
 \Pi=\frac{\operatorname{adj}(\lambda I-A)}{p'(\lambda)}
     =\mu vv^{\mathsf T}D,\qquad
 v_i=\frac1{\lambda+x_i},\quad
 \mu=\frac1{v^{\mathsf T}Dv},\qquad x^{\mathsf T}v=1.
\]
For a word \(U_0 A^{d_1}U_1\cdots A^{d_k}U_k\) of canonical motifs (each U starts and ends in B), put
\[
 C(U)=x^{\mathsf T}U_0\Pi U_1\cdots\Pi U_k\mathbf1
 =\mu K_{U_0^{\rm rev}}K_{U_k}\prod_{j=1}^{k-1}H_{U_j},
\quad
 K_U=v^{\mathsf T}D U\mathbf1,\quad H_U=\mu v^{\mathsf T}D U v .
\]
Here A and B are D-self-adjoint. Use \(k\ge1\).

In the two-sided hypothesis expand all gaps on both sides, calling the all-positive coefficients C and C' and setting R=0. In the one-sided hypothesis, expand all gaps on the first side. On the rival fold into the U motifs any gap of size \(<400(L+R)\), starting at R=0 and increasing R by its size each time. After at most L−1 steps \(P=L+R\le L\cdot401^{L-1}\), so we cannot have folded every gap since \(M\ge400L\cdot401^{L-1}\). Now write C' for the folded all-positive coefficient. In either case all *displayed* gaps on each side have length at least \(400P\); P counts all letters of the folded motifs on the second side.

On the interval \(1<q\le9/8\), conjugation by \(D^{1/2}\) makes A symmetric and leaves B unchanged. Both have norm at most 6 (positive row sums of A at most \(3q^3<5\)), with \(\lambda\in[3,5]\). The other eigenvalues are negative, by the rank-one expression for the symmetric conjugate, and their absolute values are at most \(\max x_i=(9/8)^3<3/2\). They are distinct here, by strict interlacing, and each eigenprojector has norm one in these coordinates. The initial and terminal vectors both become \(D^{1/2}\mathbf1\) of squared norm \(S<6\). Expanding just the displayed powers of A and dividing the identity \(F=F'\) by \(\lambda^{M-R}\) yields
\[
 |\lambda^R C-C'|\le 2\cdot4^L 6^{P+1}2^{-400P}.
\]
Indeed all nonconstant-mode errors include at least one factor \((\lambda_i/\lambda)^d\) with modulus at most \(2^{-400P}\). The factor \(\lambda^R\) needed on the first side is included in \(6^{P+1}\).

Set \(Y=(p'(\lambda))^L(\lambda^R C-C')\). It is an integer polynomial expression in q and \(\lambda\) of weighted degree at most \(12P+3\), assigning weight 1 to q and 3 to \(\lambda\): each adjugate or derivative has weight at most 9. Its norm over the four roots is an integer polynomial of degree at most \(48P+12\) by symmetry or the monic equation. If nonzero, its supremum on \([1,9/8]\) is at least \(48^{-(48P+12)}\): for actual degree d≥1, take the d-th finite difference on the equidistant mesh of step \(1/(8d)\) and use \(d!\ge(d/3)^d\); degree zero is immediate. But \(|p'(\lambda_i)|\le10^3\le2^{10}\), so all four conjugates of Y are bounded by
\(2\cdot6^{P+1}2^{10L}\)
using just operator norms, the positive conjugate having the additional factor \(4^L2^{-400P}\) above. The norm is therefore bounded by
\(2^{54P+16-400P}<2^{-288P-72}\)
since \(P\ge L\ge2\). This contradicts the lower bound. Consequently
\[
 \lambda^R C=C'                                                     \tag{1}
\]
exactly, on all four branches.

In the one-sided case specialize (1) at \(q=1+3z\) on the branch with constant term 3. As in tail.md §2, \(\lambda/3\) and \(\mu\) are integral 3-locally and nonzero modulo 3. After one division by 3 per B letter, every K and H of a canonical motif reduces to the corresponding normalized F modulo 3 because \(v\equiv\mathbf1,\ \mu\equiv1\). This is nonzero by five.md §1. Thus comparing 3-adic contents in (1) gives R=0, proving the assertion on the rival spacings.

## 2. Endpoint sizes

Write \(K_e=K_{B^e}, H_e=H_{B^e}\). We may now cancel the common \(\mu\) in (1), obtaining equality of
\[
 K_{e_0}K_{e_r}\prod_{j=1}^{r-1} H_{e_j} .                          \tag{2}
\]
Set \(q=e^z\) and use centered colors \(x_i=e^{\gamma_i z},\ \gamma_i=i-3/2,\ i=0,\ldots,3\), dividing (2) by the corresponding common scaling of degree L. Choose the negative eigenvalue branch
\(\lambda=-1-\alpha z+O(z^2),\ \alpha=\sqrt5/2\).
The secular equation multiplied by z at z=0 is \(\sum 1/(\gamma_i-\alpha)=0\); the roots \(0,\pm\sqrt5/2\) are simple, giving the stated formal branch. Also
\(\sum1/(\gamma_i-\alpha)^2=10\)
so \(\mu=z^2/10+O(z^3)\). We have
\[
 K_e/3^e=k(e)+\alpha f(e)z+O(z^2),\qquad
 H_e/3^e=1-\alpha e z/3+O(z^2),
\quad k(e)=1-4e/3,\quad f(e)=e(2e-5)/9.
\]
Indeed \(K_1=\lambda\), \(B_{ii}/3=1-\gamma_i z/3+O(z^2)\), and in the binomial expansion of \(K_e/3^e\) the quadratic correction to \(1+e(K_1/3-1)\) at order z is
\(\binom e2\sum\gamma_i^2/(\gamma_i-\alpha)/9=4\alpha\binom e2/9\).
For H use weights
\(\pi_i=\mu x_i/(\lambda+x_i)^2\)
summing to one, with constants
\(\pi_i^0=1/(10(\gamma_i-\alpha)^2)\)
and mean \(\sum\pi_i^0\gamma_i=\alpha\).

Write \(u=e_0,\ v_*=e_r,\ T=u+v_*\). After dividing by \(3^L\), the constant of (2) times 9 is \(J=(4u-3)(4v_*-3)>0\). Its logarithmic derivative at zero divided by \(\alpha\), plus \(L/3\), is
\[
 \sum_{e=u,v_*}\left(\frac{f(e)}{k(e)}+\frac e3\right)
 =\frac T6+\frac7{12}+\frac{7(4T-6)}{8J}.
\]
This is strictly increasing in T for fixed J. Thus the unordered endpoint pair is determined, and these two factors may be cancelled from (2).

## 3. Interior multiset

For \(m\ge1\) the coefficient of \(z^m\) in \(\log(H_e/3^e)\) is a polynomial in e of degree at most m with no constant term. Its leading coefficient is
\[
 \frac{(-1/3)^m}{m!}\kappa_m,\qquad
 \kappa_m=[t^m]\,m!\log\sum_i\pi_i^0 e^{t\gamma_i}.
\]
This follows directly by writing each term of \(H_e/3^e\) as
\(\pi_i\exp(e\log(B_{ii}/3))\):
only the constant \(\pi_i^0\) and the linear term of \(\log(B_{ii}/3)\) contribute to the diagonal degree of any product, hence also to that of the logarithm.

Here **every cumulant is nonzero**. The first is \(\alpha\). For \(m\ge2\) translating all \(\gamma_i\) by \(3/2\) does not change \(\kappa_m\). With \(G(y)=\sum_i\pi_i^0y^i,\ \mathcal D=y\,d/dy\), we obtain
\[
 \kappa_m=\left.\mathcal D^{m-1}\frac{\mathcal D G}{G}\right|_{y=1}.
\]
This expression reduces modulo 3: \(G(1)=1\), and in \(\mathbf F_9\) with \(\bar\alpha^2=-1\) the weights reduce to
\((-1,-\bar\alpha,\bar\alpha,-1)\).
The first three raw moments reduce to \(\bar\alpha,0,\bar\alpha\), so the second and third cumulants are \(1,-\bar\alpha\). On rational functions in characteristic 3, \(\mathcal D^3=\mathcal D\) since the cube is a derivation and they agree on y. Thus every even cumulant of positive order is nonzero modulo 3, as is every odd one of order at least three. This proves nonvanishing in characteristic zero.

Taking logs of the equal normalized interior products and comparing successively now determines all positive power sums of interior sizes. By Vandermonde inversion on the union of distinct positive sizes, the two multisets agree. This proves the theorem.
