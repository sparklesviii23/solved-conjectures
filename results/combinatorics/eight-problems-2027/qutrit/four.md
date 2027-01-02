# An exact optimum and a unique minimizing parameter for the merged-flag family

This is a restricted result for problem 7. The previous [merged-flag proof](https://github.com/sparklesviii23/solved-conjectures/blob/c7af865d4b220bad4c6f244bf6ba1c940b4bfa1a/research/hesse-n22/workspace/try/qutrit-merged-flag-witness/Result.md) gives this family, the two types of simulations, the cost ansatz, the compression method and an interval of width $2\cdot10^{-12}$. Here an isolated algebraic root specifies the exact value. Stationarity gives a matching dual certificate and a curvature check proves uniqueness of the minimizing parameter.

Let $Z,H,F$ be the coordinate projectors, $\omega=e^{2\pi i/3}$ and $P(v)=vv^*$. For $0\le b\le 1$ set
$$
E_f=F+(1-b)H,\qquad E_k=\tfrac13 P((1,\sqrt b\,\omega^k,0)^T),\quad k=0,1,2.
$$
These effects sum to identity. Write $v(E)$ for the largest $V$ for which $D_V(E_i)=V E_i+(1-V)\operatorname{tr}(E_i)I/3$ is a convex mixture of labelled orthonormal bases, allowing repeated labels.

## Theorem

The minimum of $v(E(b))$ is $V_*$, attained only at $b_*$. The triple $(b_*,p_*,V_*)$ is the unique root, in the box below, of
$$
G=G_b=G_p=0,\qquad
G=\sqrt{yz}+\tfrac12\sqrt{p q}+\tfrac12\sqrt{3b(b-u)}-V\sqrt b,
$$
where
$$
A=(1-V)/3,\quad u=A(1+b),\quad q=u-p,\quad z=A(1-2b)+p,\quad y=1-b-z .
$$
Use positive square roots. The closed box has coordinate radii $10^{-44}$ and center

~~~
b   0.52381833760778412276791665546932065529829702529963
p   0.08062554767638004288500908661923989529318967825410
V   0.83079597291900137315043436900531726268595634433586

~~~

The root description is algebraic since the singleton is semialgebraic over the rationals. In particular $V_*$ is an **upper bound** for the universal four-outcome visibility. The remaining universal lower bound would have to apply to nonsymmetric POVMs too.

## Achievability

The ordinary labels are the three $k$'s. Average each experiment over the cyclic relabelling and matching phase rotation, and independently dephase the flag with a random sign. Write $X,Y,U$ for total ordinary weight along the three coordinates, and $C$ for the sum of ordinary $(1,2)$ entries multiplied by the respective $\omega^k$. This makes each ordinary output a third of the aligned matrix, rotated to its label. A random sign on coordinate two can reduce any real $C\ge V\sqrt b$ to the desired value. The required diagonals are $X=V+u$, $Y=Vb+u$, $U=u$. The flag label follows by subtraction.

Choose one ordinary column and two flag labels with probability $1-b$. Assign the ordinary column label zero with squared coordinates proportional to $(y,z,0)$ and positive amplitudes. For the other experiment, of probability $b$, use two distinct ordinary labels and one flag. Rotate phases so the ordinary labels are at $\pm\pi/3$. For $0\le p,q$, $p+q=u\le b$, put
$$
N=\tfrac1b P((\sqrt q,-\sqrt p)^T),\quad S=I_2-N,\quad
Y_\pm=\tfrac12\left(S\pm\sqrt{1-u/b}
\begin{pmatrix}0&-i\\i&0\end{pmatrix}\right).
$$
The three planar compressions $N,Y_+,Y_-$ have rank at most one by their zero determinants, are positive and sum to $I_2$. Factor them as column outer products and complete the resulting two orthonormal rows to a unitary. Assign their columns to the flag, plus and minus labels respectively. In total the two experiments give
$$
X=y+b-q,\qquad Y=z+b-p,\qquad U=p+q,\qquad C=G+V\sqrt b.
$$
Thus the claimed diagonal targets hold and $G\ge0$ suffices. Omit experiments of zero probability.

On $[1/2,11/20]$ fix $V=V_*,p=p_*$. The checker proves all radicands positive and $G_{bb}>0$ throughout. Since $G=G_b=0$ at the root, feasibility follows, strict off $b_*$. By continuity in $V$, strict feasibility gives visibility strictly above $V_*$.

On the rest use $W=0.830795972920>V_*$, with $A,u$ evaluated at $W$. For $b\le B=7/100$, set $N=0$ and use $Y_\pm$ with the square-root factor set to 1 in the second experiment (all of $u$ comes from the first experiment). For the first use unnormalized squares $(W+u-b,1-W-2u,u)$, summing to $1-b$. These are nonnegative. The coherence is sufficient by
$$
\sqrt{(W+A-B)(1-W-2A(1+B))}>W\sqrt B-B\sqrt3/2 ,
$$
since $W\sqrt b-b\sqrt3/2$ increases there. On $[B,1/2]$ and $[11/20,1]$ use the main construction at endpoints $t$ of subintervals with midpoint $m$. Check $2\sqrt m\,C(t)>W(t+m)$. Mixing endpoint experiments interpolates all diagonal targets exactly and gives coherence above the tangent to $W\sqrt b$. The checker uses bisection only to choose the rational endpoint values of $p$ and verifies the inequalities independently.

## A matching witness from stationarity

In this section all unmarked parameters have their root values. Set $x=1/(1+b)$ and $r=\sqrt b/(1+b)$. Choose costs
$$
A_f=Z,\qquad A_k=dP((\sqrt{1-x},-\omega^k\sqrt x,0)^T)+hF,
$$
$$
d=\left(r(y-z)/\sqrt{yz}-(2x-1)\right)^{-1},\qquad
h=d(1-x)-1+\tfrac{dr}{2}\left(\sqrt{p/q}-\sqrt{3b/(b-u)}\right).
$$
Write $s=d+h$. The functional on a measurement $T$ is
$$
L(T)=\sum_i\operatorname{tr}[(A_i-A\operatorname{tr}(A_i)I)T_i].
$$
The costs are positive semidefinite and annihilate the original effects. Thus $L(D_{V'}(E))=(V_*-V')\sum_i\operatorname{tr}(A_i)\operatorname{tr}(E_i)/3$ is negative above $V_*$. It remains to prove nonnegativity on every basis.

For this proof vary the experiment parameters $b,z,p,q$ **independently**, keeping $x,r,d,h,A$ fixed. Set $y=1-b-z$, $U=p+q$ and
$$
C=\sqrt{yz}+\tfrac12\left(\sqrt{pq}+\sqrt{3b(b-p-q)}\right).
$$
For the two experiments together the shifted loss is
$$
\mathcal L=1-X+d[(1-x)X+xY-2rC]+hU-A[2-b+s(1+b)],
\quad X=y+b-q,\quad Y=z+b-p .
$$
It is zero at the root. Also $\mathcal L_z=\mathcal L_q=0$ there by the definitions of $d,h$. Now restrict $z,q$ as in the theorem, with $V=V_*$. Differentiating in $p$ gives zero by $G_p=0$. Differentiating in $b$ gives zero since $G_b=0$, $C_b=V_*/(2\sqrt b)$ along this restriction, $x=r/\sqrt b$ at the point, and $3A=1-V_*$. The chain rule yields $\mathcal L_p=\mathcal L_b=0$ also for the independent variables.

Write $\mathcal L=(1-b)L_1(z/(1-b))+bL_2(p/b,q/b)$ using the shifted losses of the individual experiments. The four derivatives first show that each component is stationary in its own shape variables, then, varying $b$ at fixed shapes, that their values coincide. Both values are therefore zero.

* For two flag columns and one ordinary column, the least planar loss at fixed squared second coordinate $t$ is $L_1(t)$ by phase alignment. This is convex because its only nonlinear term is $-2dr\sqrt{t(1-t)}$. The stationary value is its minimum. The pure third-coordinate option costs $1+h-A(2+s)>0$. The cost is block diagonal, so all such bases pass.
* For a flag and two distinct ordinary columns, use phases $\pm\pi/3$ as above. Compress to the plane and average with the complex conjugate after swapping the ordinary labels. This preserves the loss and produces a real flag compression $N$. Put $S=I_2-N$, and denote the ordinary compressions by $Y_1,S-Y_1$. Let $W_1,W_2$ be the planar cost projectors of the ordinary labels, and $W=(W_1+W_2)/2$. The ordinary third-coordinate contribution is $h\operatorname{tr}N$. Minimizing over $0\preceq Y_1\preceq S$ uses the negative eigenvalue of $S^{1/2}(W_1-W_2)S^{1/2}$, since $Y_1=S^{1/2}T S^{1/2}$ for a contraction $0\preceq T\preceq I$. The compressed difference is traceless and has determinant $-3r^2\det S$. The unshifted loss is at least
$$
d+\operatorname{tr}(M N)-\sqrt3 dr\sqrt{\det S},\qquad
M=Z|_{\rm plane}+hI_2-dW .
$$
The largest eigenvalue of $M$ is positive by $1+h-d(1-x)>0$. Write $\lambda$ for its smallest eigenvalue. With $t=\lambda_{\max}(N)$ the shifted loss is at least
$$
D(t)=d+\lambda t-\sqrt3 dr\sqrt{1-t}-A(1+2s),
$$
by $\det S\le1-t$ and $\operatorname{tr}(MN)\ge\lambda t$. In our second experiment the compression bound before replacing the Rayleigh quotient by $\lambda$ is attained by direct substitution. At fixed $t=(p+q)/b$, stationarity of $L_2$ in orientation implies $(\sqrt q,-\sqrt p)$ is an eigenvector of $M$. Its entries have opposite signs and $M_{12}=dr/2>0$, so it is the lower eigenvector. The attained shifted loss therefore equals $D(t)$. Varying $t$ at fixed orientation gives $D'(t)=0$ there. Convexity yields $D\ge0$ on $[0,1]$.
* For a flag and two identical ordinary labels, the unshifted loss is at least $s-\max(d,h)=\min(d,h)>A(1+2s)$. For only ordinary labels it is at least $s-2dr>3As$, by Cauchy–Schwarz on the first two rows. All flags give $1-3A>0$.

This proves the upper bound, hence equality in the family.

## Replay

Run `python3 -IS check_family.py` from this folder. All interval endpoints lie on the $10^{-80}$ grid with outward rounding. Let $f=(G,G_b,G_p)$, let $c$ be the box center and $R=f'(c)^{-1}$. The checker bounds the sup norm of $R f(c)$ by less than half the box radius and the induced sup norm of $I-R f'$ throughout the box by less than $1/2$. Consequently $w\mapsto w-Rf(w)$ is a contraction of the box into itself, proving existence and uniqueness there. The code checks the stated cost inequalities, 500 curvature subintervals, and the outer interval comparisons. The proof of the measurement and separation arguments above is mathematical, without a formal proof assistant.
