# Sharp visibility for every reducible qutrit measurement

**Exact result.** A finite qutrit POVM that commutes with a common rank-one projector is projective-simulable at visibility

$$
 V=1-3q=0.79845220447136\ldots,\qquad
 q=\frac{L-\sqrt{L^2-4k^2/3}}{2k^2},\quad
 k=3+1/\sqrt3,\quad L=2k-4/3.
$$

This constant is sharp. A tetrahedral qubit with a separate orthogonal flag attains it. The upper bound for that individual example was already known in the workspace. The new lower bound covers **every** qubit POVM and every allocation of the flag. The number of labels and the effect ranks are arbitrary.

[Heavy.md](Heavy.md) gives a separate consequence at $79313/100000>v_H$. In a strictly separating contact configuration of any size, each physical weight must be less than $1219/1220$. The distinction between that contact statement and a primal simulation theorem matters. The unrestricted qutrit problem remains open.

The lower bound uses the exact real-variable inequality in [Pair.md](Pair.md). Its proof uses exhaustive integer interval arithmetic. The replay needs a C++20 compiler with signed 128-bit integers and the Python standard library.

~~~sh
python3 -IS constants.py
sh replay.sh
CXXFLAGS='-DPAIR_BITS=40 -DCHECK_INVARIANTS -fsanitize=undefined -fno-sanitize-recover=all' sh replay.sh
~~~

The first two commands suffice. The third repeats the interval proof with a different scale, invariant checks and a sanitizer. See [constants.log](constants.log), [verify.log](verify.log) and [audit40.log](audit40.log). The numerical search that suggested the coefficients has no role in the verification.

## 1. Reduction to labeled pairs

Write $D_v(E)=vE+(1-v)\operatorname{tr}(E)I_3/3$. A simulator is a mixture of orthonormal bases with classical assignments of the three outcomes. Repeated assignments are allowed.

Let $F=|f\rangle\langle f|$ be the common flag and let $H=I-F$. Refine each block diagonal effect into its flag part and rank-one plane parts. The flag parts are obtained by splitting a single flag outcome. The plane effects are $a_iP_i$ with $P_i=(H+n_i\cdot\sigma)/2$, where $\sigma$ are Pauli matrices on the plane. Thus $|n_i|=1$, $\sum a_i=2$ and $\sum a_i n_i=0$. Merging after simulation commutes with $D_V$.

Put $p=\sqrt{1-2q}$, $s_0=1/\sqrt3$ and $d_0=\sqrt{2/3}$. The defining quadratic and $1-kq>0$ give $V=p d_0+q s_0$.

For an ordered pair of labels $i,j$, including a possible repetition, take any orthogonal unit vectors $b,d$ in real three-space. Choose qubit eigenvectors $e_\pm$ of $b\cdot\sigma$ with phases such that $|e_+\rangle\langle e_-|+\mathrm{adjoint}=d\cdot\sigma$. For a uniform random sign $\eta$, use the basis

$$
 u_i,u_j=\frac{e_+}{\sqrt2}\ \pm\left(\sqrt{1/2-q}\ e_-+\eta\sqrt q f\right),
 \qquad
 u_F=\sqrt{2q}\ e_--\eta\sqrt{1-2q}\ f.
$$

The first two columns receive their respective plane labels and the last receives the flag label. After sign averaging, each of the first two effects has flag entry $q$, plane trace $1-q$ and plane Bloch vector $q b\pm p d$. The plane block convention is $(\mathrm{trace}\ H+\mathrm{vector}\cdot\sigma)/2$.

It is enough to find a mixture of pairs with total occurrence weight $a_i$ on each label and total Bloch vector $V a_i n_i$. Each pair contributes two occurrences. The sum of the mixture weights is then one and the flag effect follows by completeness.

The cone of occurrence and Bloch data is closed because its generators are compact and have total occurrence weight two. By finite-dimensional separation, it suffices to show
$$
 \sum_i a_i t_i\ \ge\ V\sum_i a_i n_i\cdot X_i
$$
for every family of scalars $t_i$ and real three-vectors $X_i$ satisfying
$$
 t_i+t_j\ge f_{ij}
 =\sqrt{q^2|X_i+X_j|^2+p^2|X_i-X_j|^2+4pq|X_i\times X_j|}.
$$
Indeed, the maximum of $q b\cdot(X_i+X_j)+p d\cdot(X_i-X_j)$ is the sum of the singular values of the matrix with these two weighted vector columns. The product of its singular values is the area of their parallelogram. Repeating a label gives $t_i\ge q|X_i|$.

## 2. A weighted ball intersection theorem

The balls with centers $X_i$ and radii $t_i/V$ have a common point $T$. This implies the desired separating inequality by applying $n_i\cdot(X_i-T)\le t_i/V$ and summing.

To prove the assertion, suppose the intersection is empty. Minimize the coercive function $\max_i(V|X_i-T|-t_i)$. At a minimizer its value is positive and all active distances $r_i=|X_i-T|$ are positive. Denote the active directions by $N_i=(X_i-T)/r_i$. The convex hull of these unit vectors contains zero. Otherwise a strict separating direction decreases all active terms. Carathéodory's theorem gives at most four active directions and positive weights $b_i$ with $\sum b_i=1$ and $\sum b_iN_i=0$. On this subset
$$
 f_{ij}<V(r_i+r_j),\qquad q|X_i|<V r_i.
$$

Put $\kappa=2(V/p)^2-1\in(0,1/2)$ and $\rho=1-2\kappa$. For distinct indices write $c=N_i\cdot N_j$, $s=\sqrt{(1+c)/2}$ and $d=\sqrt{1-s^2}$. The distance term alone gives $c>-\kappa$. In fact, for $e=(r_j-r_i)/(r_i+r_j)$ it gives $p^2(d^2+s^2 e^2)<V^2$.

Set $M=\sum b_i N_i N_i^\top$. Each positive eigenvalue of $M$ is at most $\kappa$. For an eigenvector $y$ the values $N_i\cdot y$ are not all zero. They transform with that eigenvalue under the nonnegative matrix with entries $b_j(N_i\cdot N_j+\kappa)$, whose row sums are $\kappa$. Take a coordinate of maximum absolute value. Since $\operatorname{tr}M=1$, it follows that
$$
 \rho I\preceq M\preceq\kappa I.
$$
The directions span three-space and have a positive dependence. There must be exactly four.

Write $s_-=\sqrt{(1-\kappa)/2}$ and $s_+=\kappa/s_-<1$. The two conditional weighted means in any partition into two pairs are antiparallel. Their lengths are at least the corresponding pair values of $s$. Their negative dot product is at most $\kappa$ by the cross-pair lower bound on $c$. Consequently $s_-\le s\le s_+$ on every pair. Also $d_i=b_i/(1-b_i)\le\kappa$, by taking the dot product of the zero mean with $N_i$.

If $T=0$, some pair has $c\le-1/3$. Otherwise the squared norm of the mean would be positive since $\sum b_i^2\ge1/4$. Testing the unit sum and unit difference directions in the support function gives $f_{ij}\ge(qs+pd)(r_i+r_j)$. The factor is decreasing for $s\ge s_-$ and equals $V$ at $s_0$. This contradicts strict loss.

## 3. The four-direction contradiction

Suppose now that $T\ne0$. Let $\ell=T/|T|$, $x_i=|T|/r_i$, $u_i=\ell\cdot N_i$, and $D_{ij}=(\ell\cdot(N_i\times N_j))^2$. The numerical coefficients in [Pair.md](Pair.md) define real functions $F_i,B_i,G_i,H_i$ of only $(x_i,u_i)$, with $G_i,H_i\ge0$. Define
$$
 h(F)=\min_{0<t\le\kappa}\left(Ft+\frac{1}{12t}\right)
$$
and, for $i\ne j$,
$$
\begin{aligned}
 \phi_{ij}={}&F_i c+h(F_i)+\tfrac14(c-2/3)+B_i(u_j-cu_i)\\
 &+G_i[\rho(1-c)(1-u_i^2)-D_{ij}]\\
 &+H_i[u_j^2-cu_i^2-\kappa(1-c)].
\end{aligned}
$$
The interval lemma proves that $\phi_{ij}+\phi_{ji}>0$ on each strictly losing pair.

However, the weighted sum of $\phi_{ij}$ over ordered distinct pairs with weights $b_ib_j$ is nonpositive. To see this, bound $h(F_i)$ above using $t=d_i$. The $F_i(c+d_i)$ terms sum to zero. The remaining scalar terms sum to
$$
 -\frac16-\frac1{12}\sum b_i^2+\frac1{12}\sum(1-b_i)^2=0
$$
because there are four indices. The other three brackets vanish on the diagonal, so the sum over $j$ can include $i$. The $B_i$ bracket has mean zero. The $G_i$ bracket has nonpositive mean since
$$
 \sum_j b_jD_{ij}=(\ell\times N_i)^\top M(\ell\times N_i)\ge\rho(1-u_i^2).
$$
The $H_i$ bracket has nonpositive mean by $\ell^\top M\ell\le\kappa$. This contradicts pairwise positivity and proves the common point assertion and the universal simulation.

## 4. Sharpness

For a tetrahedral qubit with effects $P_i/2$ and a separate flag, use the four witnesses $W_i=P_i+bI+gF$, with flag witness zero, $b=-4/5$ and $2g=1-s_0+d_0/p$. Put $T_*=2(1-2q)+2qg$. The score $\sum_i\operatorname{tr}(W_iE_i)$ of any assigned basis is at most $T_*+2b$.

With zero or one useful column the bound follows from $\max(0,1+b)<T_*+2b$. With two copies of the same label use $1+g<T_*$. With two distinct labels the target qubit rays are $\sqrt{(1+s_0)/2}\ e_+\pm\sqrt{(1-s_0)/2}\ e_-$ after phasing. Let $a,c$ be half the total squared projections of the assigned columns onto $e_+,e_-$ respectively. Both are at most $1/2$. By Cauchy–Schwarz the score before the $2b$ offset is at most
$$
 (1+s_0)a+(1-s_0)c+2d_0\sqrt{ac}+2g(1-a-c).
$$
This concave expression has zero derivative in $c$ and positive derivative in $a$ at $(1/2,1/2-q)$. Its supporting tangent bounds it by its value there, $T_*$.

With three useful columns, extend the set of assigned distinct labels to a tetrahedral triple. The mean $m$ of its three unit Bloch vectors has distance $2\sqrt2/3$ from each. Thus $[(1+2\sqrt2/3)H+m\cdot\sigma]/2$ dominates each selected plane projector. The three plane compressions sum to $H$. This gives score at most $1+2\sqrt2/3+g+3b<T_*+2b$.

At visibility $w$ the target score is $2(w+(1-w)/3)+2g(1-w)/3+2b$. It equals the support bound at $w=V$ and has positive slope. [constants.py](constants.py) verifies the strict scalar bounds with rational enclosures.

## Discovery and negative results

The search used a linear program with constraints added from local minimization. [ex4.4FBGH.log](ex4.4FBGH.log) gave an apparent positive margin on its training set. [falsify.log](falsify.log) found a negative normalized margin near $s=0.521016$, $z=0.675432$, $e=0.149633$. The shifted-vector area is nearly zero there. This is a failure of the first numerical coefficients. The revised fit [ro4.4FBGH.log](ro4.4FBGH.log) explicitly samples the parallel-vector case and uses both signs of the area on the rim. [checkro.log](checkro.log) gives a separate numerical stress test. Only the rounded coefficients in the interval proof are used in the theorem.

Optional discovery replay with NumPy and SciPy installed follows.

~~~sh
SAVE=ex4.4FBGH python3 exchange.py 4 .4 FBGH
python3 falsify.py ex4.4FBGH
SAVE=ro4.4FBGH python3 robust.py 4 .4 FBGH
python3 falsify.py ro4.4FBGH
~~~
