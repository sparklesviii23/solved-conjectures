# A four-outcome obstruction and a two-sided family theorem

For a POVM $E$, write $v(E)$ for the largest $V$ such that the effects
$D_V(E_i)=V E_i+(1-V)\operatorname{tr}(E_i)I/3$ are a convex combination
of labelled orthonormal bases. Labels may repeat. The set of such mixtures
is compact and contains $D_0(E)$.

Let $F$ be the projector onto the last coordinate of $\mathbb C^3$, with
$Z$ and $H$ the first and second coordinate projectors. For $1\le s\le2$
put $x=1/s$, $\omega=\exp(2\pi i/3)$ and
$$
v_k=(\sqrt x,\omega^k\sqrt{1-x},0),\qquad
w_k=(\sqrt{1-x},-\omega^k\sqrt x,0),\qquad k=0,1,2.
$$
Write $P(v)=vv^*$. Merge the flag with the fourth planar outcome by setting
$$
E_f=F+(2-s)H,\qquad E_k=(s/3)P(v_k).
$$
Indeed the ordinary effects sum to $Z+(s-1)H$. The following interval
has rational endpoints and width $2\cdot10^{-12}$.

**Theorem.**
$$
0.830795972918\ \le\ \inf_{1\le s\le2}v(E(s))\ <\ 0.830795972920 .
$$
In particular $5/6$ fails for four arbitrary qutrit outcomes. This
distinction matters when filtering after deleting a contact. The theorem
does not disprove $5/6$ for four resolving rays, and the obstruction is
above the conjectured qutrit Hesse visibility.

## Upper endpoint by separation

Fix the exact decimals
$$
x=0.6562462023729254,\quad d=1.8148143764622164,\quad h=0.48520886483137804.
$$
Let $A_f=Z$, $A_k=dP(w_k)+hF$, $p=d+h$, $r=\sqrt{x(1-x)}$. All $A_i E_i=0$.
For $U=0.830795972920$ put $\alpha=(1-U)/3$. The functional
$$
L(T)=\sum_i\operatorname{tr}[(A_i-\alpha\operatorname{tr}(A_i)I)T_i]
$$
vanishes on $D_U(E)$. For bases we lower bound the unshifted loss divided
by the sum of the three assigned prices, counting repetitions.
Write $K,L$ for distinct ordinary labels and set
$$
u=\frac{1+d-\sqrt{(1+d)^2-4d(1-x)}}2.
$$

* Three identical labels give $1/3$. For $ffK$ the minimum unshifted loss is
  $1+\lambda_{\min}(A_K-Z)=u$. For $fKK$ it is
  $p+\lambda_{\min}(Z-A_K)=\min(d,u+h)$. The denominators are $2+p$ and
  $1+2p$, respectively.
* With only ordinary labels the flag contributes $h$. The planar diagonal
  terms contribute $d$ and the cross terms are bounded below by $-2dr$ by
  Cauchy applied to the first two rows of the basis. Divide by $3p$.
* For $fKL$, compress the three columns' projectors to the plane. Denote
  their compressions by $X,Y,S-Y$, where $S=I_2-X$, $0\le Y\le S$ and
  $0\le X\le I_2$. The ordinary flag contribution is $h\operatorname{tr}X$.
  Choose the planar phase so $K,L$ have phases $\pm\pi/3$. Average the
  compressions with their conjugates after swapping $K,L$. This preserves
  loss and positivity and makes $X$ real. It is legitimate to enlarge the
  class of compressions for a lower bound.

  Write $W_K,W_L$ for the planar $P(w)$ matrices. Their average $W$ has
  diagonal $1-x,x$ and off-diagonal $-r/2$. Minimize over $Y$ by writing
  $Y=S^{1/2}T S^{1/2}$ with $0\le T\le I_2$ on the support. The matrix
  $S^{1/2}(W_K-W_L)S^{1/2}$ is traceless and has eigenvalues
  $\pm\sqrt3 r\sqrt{\det S}$, since $S$ is real. Hence the loss is at least
  $$
  d+\operatorname{tr}(CX)-2g\sqrt{\det S},\qquad C=Z|_{\rm plane}+hI_2-dW,
  \qquad g=\sqrt3\,dr/2.
  $$
  Its coefficient $C$ has positive largest eigenvalue since $1+h-d(1-x)>0$,
  and smaller eigenvalue
  $$
  \lambda=(1+2h-d-\sqrt{(1-d(1-2x))^2+d^2r^2})/2.
  $$
  With $t=\lambda_{\max}(X)$, one has
  $\operatorname{tr}(CX)\ge\lambda t$ and $\det S\le1-t$.
  Here $\lambda<-g$, so minimizing $d+\lambda t-2g\sqrt{1-t}$ over $[0,1]$
  gives $m=d+\lambda+g^2/\lambda$. Divide by $1+2p$.

The checker bounds square roots by integer square roots and rounds outward.
The formula for $m$ increases with $\lambda$ on $\lambda<-g$.
Each normalized lower bound exceeds $\alpha$ by more than $3/10^{13}$.
Thus $L$ is strictly positive on every labelled basis. This excludes $U$.

## Lower endpoint by explicit simulations

Set $V=0.830795972918$, $A=(1-V)/3$, $b=s-1$, $a=1-b$, $u=A(1+b)$.
In this section $u$ denotes the target ordinary flag weight. Average each
strategy over the three cyclic shifts of the labels and the corresponding
rotation of the second coordinate, and dephase the flag with a random sign.
It suffices to realize ordinary total trace $1+b$, total flag $u$, total
first diagonal $V+u$, and real aligned coherence at least $V\sqrt b$.
The aligned coherence is the sum of the ordinary $(0,1)$ entries multiplied
by their respective phases $\omega^k$. Each ordinary label then receives
one third in its own coordinates. A further random sign on the second
coordinate reduces the coherence to the required value. The remaining
effect follows by normalization.

Use two types of bases with probabilities $a$ and $b$.

1. For $ffK$ choose one unit column for $K$ and complete it arbitrarily.
2. For $fKL$ choose phases $\pm\pi/3$ as above. Pick $q,\ell\in[0,1]$.
   Use qubit compressions
   $$
   X=qP((\sqrt{1-\ell},-\sqrt\ell)),\quad S=I_2-X,\quad
   Y=\tfrac12\left(S+\sqrt{1-q}\begin{pmatrix}0&-i\\i&0\end{pmatrix}\right),
   \quad \overline{Y}.
   $$
   They sum to $I_2$, are positive and have rank at most one by their
   diagonals and zero determinants. Factor the three as column outer
   products. The resulting two orthonormal rows can be completed to a
   unitary, including when a column vanishes in the plane. The ordinary
   pair has total flag $q$, first diagonal $1-q(1-\ell)$, and aligned
   coherence $(q\sqrt{\ell(1-\ell)}+\sqrt{3(1-q)})/2$ by multiplication.

For $0\le b\le B=7/100$, use $q=0$. In the first type take the three squared
coordinates of the ordinary column, multiplied by $a$, to be
$V+u-b,1-V-2u,u$ with phase aligned. They are nonnegative and sum to $a$.
The required estimate follows from
$$
\sqrt{(V+A-B)(1-V-2A(1+B))}> V\sqrt B-B\sqrt3/2,
$$
since $V\sqrt b-b\sqrt3/2$ is increasing there.

For $B\le b\le1$, use $q=u/b\le1$. In the first type use scaled squares
$y=V+u-b+u(1-\ell), z=a-y,0$. If $a=0$ use $\ell=1/2$ and omit that type.
The available coherence is
$$
C(b,\ell)=\sqrt{yz}+\tfrac12(u\sqrt{\ell(1-\ell)}+\sqrt{3b(b-u)}).
$$
At each endpoint of an interval $[l,h]$ the checker chooses a rational
$\ell$ and verifies $y,z\ge0$. The choice by bisection requires no
optimality assumption. With $m=(l+h)/2$ the two endpoint coherences satisfy
$$
2\sqrt m\,C(t,\ell_t)>V(t+m),\qquad t=l,h .
$$
Mix the endpoint simulations linearly in $b$. All required diagonal
quantities and traces are affine. The coherence dominates the tangent
$V(b+m)/(2\sqrt m)\ge V\sqrt b$ throughout. This covers the closed interval
in 38 pieces. No continuity approximation enters the proof.

## Replay

~~~sh
python3 -IS witness.py
~~~

[Exact log](witness.log). The optional discovery runs use NumPy, SciPy,
CVXPY and Clarabel. [Primal search](merged.log) and [dual search](dual.log)
are floating point only. In the dual log the four entries following the
marker x are $d,h,x,\alpha$ in that order. The exact proof uses neither
optimization run.

~~~sh
python merged.py
python dual.py
~~~

The preceding unsuccessful outer searches are recorded in
[the four-outcome scan](../qutrit-four-five-sixths/Result.md) and
[the Schur residual scan](../qutrit-four-schur-residual/Result.md).
