# Coupling the two cubic moments of a qutrit frame

**Exact computer-assisted identities and sharp analytic consequence.** Let $P_i$ be unit rank-one projectors on $\mathbb C^3$ with probabilities $p_i$ satisfying $\sum p_iP_i=I/3$. For three independent draws set $S=P_i+P_j+P_k$, $D=\det S$ and
$$
 \nu=\mathbb E(\operatorname{tr}P_iP_j)^2-1/6,\qquad
 z=\frac{\mathbb E D^2}{\mathbb E D}.
$$

There is no bound on the number of labels in the following inequality.
$$
 \boxed{z\ge 3/8+(9/4)\nu-9\sqrt{3/10}\,\nu^{3/2}.} \tag{1}
$$
This is attained at **every** $0\le \nu\le1/30$ by finite resolving frames. For larger $\nu$ it is useful to combine it with the older $z\ge3/8+(45/2)\nu^2$ and the weighted variant below. The extremizers establishing sharpness here can have more than nine labels.

The point is that the two third moments in the [determinant calculation](../qutrit-sharp-polar/Result.md) come from the same tensor with a pair of indices interchanged. The worst separate third moments are incompatible. A second benefit is that the traceless part of the mean adjugate competes with the cubic error in the same inequality. This is a geometric input to N22. It does not choose a basis for arbitrary complementary costs.

## Tensor statement

Use the symmetric-square projector $P$ on $\mathbb C^3\otimes\mathbb C^3$, the second partial transpose $\Gamma$, and the second partial trace $r$. Let
$$
 M=\mathbb E(P_i\otimes P_i),\quad X=M-P/6,\quad Y=X^\Gamma .
$$
Thus $X=PXP$ is Hermitian, $r(X)=0$, and $\|X\|^2=\|Y\|^2=\nu$ in Hilbert–Schmidt norm. Define $W=r(X^2)$ and $w=\|W-\nu I/3\|^2$. Expanding $M^2$ gives $W=\mathbb E[(\operatorname{tr}P_iP_j)P_iP_j]-I/18$. In particular the [adjugate identity](../qutrit-adjugate-general/Result.md) gives
$$
 \frac{\mathbb E D\operatorname{adj}S}{\mathbb ED}
   =(3/4+3\nu/2)I-9(W-\nu I/3).
$$

For any such $X$, even without positivity of $M$, let $\Pi$ denote the orthogonal projection onto operators supported on the symmetric square with zero partial trace. Set
$$
 A=\Pi(X^2),\quad B=\Pi((Y^2)^\Gamma),\qquad
 C_M=\operatorname{tr}X^3,\quad C_N=\operatorname{tr}Y^3.
$$
The following inequalities hold with $\lambda=(1+\sqrt5)/4$.
$$
 \begin{split}
 \|A+B\|^2+(29/30) w &\le(3/10)\nu^2,\\
 \|\lambda A+B\|^2 &\le\nu^2/6 .
 \end{split} \tag{2}
$$

To see their consequence, $M^\Gamma$ is the operator $N(H)=\sum p_iP_i\operatorname{tr}(P_i H)$ in vectorized coordinates. The term $P^\Gamma/6$ acts by $1/3$ on $I$ and $1/12$ on traceless operators, and $Y$ kills $I$. Thus on expanding the two cubes in $\mathbb E D^2=2(\operatorname{tr}M^3+\operatorname{tr}N^3)-1/18-\nu$ with $\mathbb ED=2/9$ we obtain
$$
 z=3/8+(9/4)\nu+9(C_M+C_N).
$$
Since $C_M=\langle X,A\rangle$ and $C_N=\langle X,B\rangle$, Cauchy and (2) give the more precise versions
$$
 |C_M+C_N|\le\sqrt{\nu((3/10)\nu^2-(29/30)w)},\qquad
 C_M+C_N\ge -\nu^{3/2}/\sqrt6+(1-\lambda) C_M . \tag{3}
$$

## Quartic identities

Here is the algebra behind (2). Write the tensor as a polynomial $p=\sum X_{ij,kl}x_i x_j y_k y_l$ in two triples of commuting variables. Put $Z=\sum x_i y_i$, $\Delta=\sum\partial_{x_i}\partial_{y_i}$. Partial tracelessness is equivalent to $\Delta p=0$. Let $H_{ab}$ be the operation on bidegree $(a,b)$ of taking the harmonic representative modulo $Z$. Its formula is
$$
 H_{ab} f=\sum_{k=0}^{\min(a,b)}
 \frac{(-1)^k Z^k\Delta^k f}{k!(a+b+1)(a+b)\cdots(a+b+2-k)}
$$
with the empty product one. This follows by applying $\Delta$ to the sum. The squared norm of a polynomial in that bidegree is the sum of the squared moduli of its monomial coefficients, weighted by $\alpha!\beta!/(a!b!)$ for $x^\alpha y^\beta$. This is precisely the symmetric tensor norm.

Define two nonnegative quartics with $\epsilon_{ijk}$ the alternating tensor.
$$
 \begin{split}
 G &=\left\|H_{33}\sum_i(\partial_{x_i}p)(\partial_{y_i}p)\right\|^2,\\
 J &=\left\|H_{41}\sum_{ijkl}\epsilon_{ijk}x_i
  (\partial_{x_l}\partial_{y_j}p)(\partial_{y_k}\partial_{y_l}p)\right\|^2 .
 \end{split}
$$
The exact identities are
$$
 \begin{aligned}
 \|A\|^2 &= (8/15)\nu^2-(22/15)w-(7/16)G-J/48,\\
 \|B\|^2 &= \nu^2/30+(29/30)w+(7/64)G-J/96,\\
 \langle A,B\rangle &= -(2/15)\nu^2-(7/30)w+(7/64)G+J/192.
 \end{aligned} \tag{4}
$$
For the first line of (2) add the first two rows and twice the third, leaving the explicit gap $7G/64+J/48$. For the second, the coefficient of $G$ is $7(1+2\lambda-4\lambda^2)/64=0$, those of $w,J$ are negative, and the leading constant is $(4\lambda-1)^2/30=1/6$.

### Coefficient proof of (4)

The self-contained [verifier](verify.py) uses integer arithmetic. Run

~~~sh
python3 -IS verify.py
~~~

There are 36 monomials of bidegree $(2,2)$. Discard the nine divisible by $x_3 y_3$ (the last coordinates). This gives a basis modulo $Z$ by taking that term as leading. Apply $H_{22}$ and scale each element by a positive rational to make its tensor entries integral. The resulting 27 basis elements are permuted by tensor adjoint. For an arbitrary real Hermitian tensor written with complex coefficients in this basis, conjugating a coefficient therefore just permutes the corresponding index. This implements the conjugation in $J$. The $(3,3)$ polynomial has conjugate coefficients given by exchanging the two triples. Consequently each norm is computed by ordinary polynomial products in 27 variables. No assumption of real symmetric matrix entries is used.

For operators $U,V$ first compressed to the symmetric square, the projection pairing in the code is
$$
 \operatorname{tr}(\Pi U\Pi V)=
 \operatorname{tr}(UV)-(4/5)\operatorname{tr}(rU\,rV)
                   +(1/10)\operatorname{tr}U\operatorname{tr}V.
$$
Indeed $r(P(L\otimes I)P)=(5L+(\operatorname{tr}L)I)/4$. Subtracting $P(L\otimes I)P$ with $L=(4rU-(\operatorname{tr}U)I/2)/5$ removes exactly the component orthogonal to the kernel of $r$.

The code stores each symmetrized product scaled by four, its projected pairing scaled by 160, and the two harmonic representatives scaled by 1260 and 6. It collects all $\binom{30}{4}=27405$ quartic coefficients per identity and compares them after clearing denominators. Seven single-coefficient mutations are rejected. See [proof.log](proof.log).

## Sharpness

Take $a=\sqrt{(1+u)/2}$ and $b=e^{i\theta}\sqrt{(1-u)/2}$. Form the unit qutrit $v=(a^2,\sqrt2ab,b^2)$. Choose the phase uniformly from the fifth roots of unity and $u$ independently from $0,\pm\sqrt{3/5}$ with probabilities $4/9,5/18,5/18$. The latter rule integrates the uniform measure on $[-1,1]$ through degree five by direct moments.

The tensor $v\otimes v$ has five orthogonal phase components with squared norms $\binom4j |a|^{8-2j}|b|^{2j}$ for $0\le j\le4$. Averaging gives $1/5$ for each. The missing symmetric unit vector is $\phi=(e_1\otimes e_3+e_3\otimes e_1-e_2\otimes e_2)/\sqrt3$. Thus $M=(P-[\phi])/5$, where brackets denote the rank-one projector. Partial trace gives $I/3$. In a common unitary basis $\phi=\sum e_i\otimes e_i/\sqrt3$ because its symmetric coefficient matrix times $\sqrt3$ is real orthogonal and eigenvalue signs can be absorbed in phases.

Here $X$ on the symmetric square has eigenvalues $-1/6,1/30$ with multiplicities one and five. Partial transpose gives $Y$ with eigenvalues $0,-1/20,1/12$ with multiplicities one, five and three. Hence $\nu=1/30$, $C_M=-1/225$ and $C_N=1/900$, attaining (1). Mixing with a qutrit SIC, whose second moment is $P/6$, scales $X$ by any number in $[0,1]$ and preserves equality.

## Floating-point discovery

A power iteration on the traceless tensor space first located the constant $\sqrt{3/10}$. A numerical decomposition of its symmetric square suggested the quartic terms. These calculations are independent of the exact verifier. With NumPy and SciPy run

~~~sh
python3 cube.py
python3 grams.py
~~~

See [cube.log](cube.log) and [grams.log](grams.log).
