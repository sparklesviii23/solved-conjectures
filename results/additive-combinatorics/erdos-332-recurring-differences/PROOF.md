# Finite tests for recurring differences

Let $A$ be a set of positive integers. Write $A_T=A\cap[T,\infty)$ and $\Delta_T=A_T-A_T$. Then

$$
 D=D(A)=\bigcap_{T\ge1}\Delta_T.
$$

Indeed, for a fixed difference there are only finitely many pairs with the smaller term below any given cutoff. A set of integers has **bounded gaps** if some fixed length suffices for every interval of that length to meet the set. Intervals below are integer intervals. Their length is their cardinality.

## 1. Criterion

Fix a nonempty finite set $E\subset\mathbb Z$ and an integer $d\ge1$. The basic case uses $E=\{0\}$. Consider the following condition.

For some $\delta>0$ and every positive integer $T$, there are

- an interval $I$ of length $N\ge T$,
- a compact, convex, origin-symmetric set $K\subset\mathbb R^d$, and
- a linear form $f$ with integer coefficients

such that

$$
 P=f(K\cap\mathbb Z^d)\subseteq \Delta_T+E,\qquad
 |P\cap I|\ge\delta N. \tag{1}
$$

Count distinct values of $f$. All three objects can change with $T$. The interval can move arbitrarily far from the origin. A box for $K$ gives a symmetric generalized arithmetic progression. The map can have repeated values.

**Theorem.** Condition (1) holds if and only if $D+E$ contains a set

$$
 B=\{hm\mid m\in\mathbb Z,\quad
          \|m\theta_j\|<\rho_j\quad(1\le j\le b)\}, \tag{2}
$$

where $h\ge1$ is an integer, $0\le b\le d-1$, $\theta_j\in\mathbb R$, and $0<\rho_j\le1/2$. Here $\|x\|$ is the distance from $x$ to the nearest integer. This is a Bohr neighborhood on the subgroup $h\mathbb Z$. If $b=0$, it is the entire subgroup. From (1) one can take

$$
 h\le1/\delta,\qquad \prod_{j=1}^b\rho_j\ge c_d h\delta \tag{3}
$$

with $c_d>0$ depending only on $d$. An empty product equals one.

In particular, (1) with $E=\{0\}$ suffices for bounded gaps of $D$. With any fixed finite $E$, at most $C_d |E|/\delta$ translates of $D$ cover $\mathbb Z$. For each fixed $d\ge1$, the existence of some finite $E$ in (1) is equivalent to bounded gaps of $D$.

The proof first finds short independent directions in a kernel lattice. This step uses the number of distinct image values in a moving interval. It permits a limit at the origin even if that interval escapes to infinity.

## 2. A lattice estimate

In dimension at most $d$, the symbols $\ll_d$ and $\gg_d$ allow positive constants depending only on $d$. A lattice determinant means the volume of a fundamental cell in the linear span of the lattice.

Fix one instance of (1) with $\delta N\ge2$. Form

$$
 C=K\cap\{x\mid |f(x)|\le N\}.
$$

Subtract one chosen representative of a value in $P\cap I$ from a representative of every such value. The resulting integer points belong to $2C$, since $K-K=2K$. Their $f$-values are distinct. Let $V$ be the real span of all integer points of $2C$, let $k=\dim V$, and let $L=V\cap\mathbb Z^d$. Thus $1\le k\le d$. Restrict $f$ to $V$. Put $f(L)=h\mathbb Z$ with $h>0$ and $H=L\cap\ker f$. The differences just used lie in an interval of length $N$. Consequently

$$
 \delta N\le 1+(N-1)/h. \tag{4}
$$

Choose Euclidean coordinates on $V$ in which $C\cap V$ contains the ball of radius $1/\sqrt{k}$ and is contained in the ball of radius $\sqrt{k}$. To do this, take a $k$-tuple in $C\cap V$ of maximum absolute determinant as the coordinate basis. The determinant is nonzero by the definition of $V$. Symmetry and convexity give the unit ball for the sum of absolute coordinates inside $C\cap V$. Replacing one column at a time bounds each coordinate of every point in $C\cap V$ by one in absolute value. These two inclusions give the asserted balls.

In these coordinates the operator norm of $f$ is at most $\sqrt{k}N$. The lattice $H$ has dimension $b=k-1$. A basis of $H$ together with any $v\in L$ such that $f(v)=h$ is a basis of $L$, by subtraction of integer multiples of $v$. The height of $v$ over the kernel is $h/\|f\|_{\mathrm{op}}$. Thus

$$
 \det L=\frac{h}{\|f\|_{\mathrm{op}}}\det H
          \gg_d \frac{h}{N}\det H. \tag{5}
$$

For $j=1,\ldots,b$, take a shortest vector $w_j$ of $H$ outside the span of its predecessors. Write $\lambda_j=|w_j|$ for its Euclidean length. These lengths are nondecreasing. The required estimate is

$$
 \prod_{j=1}^b \max(1,\lambda_j)\ll_d \frac{1}{h\delta}. \tag{6}
$$

Here and below the determinant in dimension zero is one.

To prove (6), first use an orthonormal basis adapted to the successive spans of the $w_j$. Divide coordinate $j$ by $\lambda_j$. A nonzero lattice vector with last nonzero coordinate $j$ has original length at least $\lambda_j$. Its new length is at least one. Disjoint open balls of radius $1/2$ about the new lattice points give

$$
 \det H\gg_d\prod_j\lambda_j.
$$

Indeed, the interior of a ball of radius $1/2$ maps injectively modulo this new lattice, so its volume is at most the new determinant.

Next, any ball of fixed radius depending only on $d$ contains $\ll_d 1/\det L$ points of $L$. To see this, choose $k$ independent vectors of $L$ from $2C\cap V$. Each has length at most $2\sqrt{k}$. Their half-open parallelepiped has bounded diameter and tiles $V$ under the sublattice they generate. For a fixed coset of this sublattice, the cells based at points of the ball are disjoint and lie in a larger ball of bounded radius. Divide its volume by the sublattice determinant and sum over the cosets. The index cancels the determinant ratio.

Finally, to each of the at least $\delta N$ integer points with distinct $f$-values obtained above, add every sum

$$
 \sum_{j=1}^b a_j w_j,\qquad
 a_j\in\mathbb Z,\quad 0\le a_j\le 1/\lambda_j .
$$

The resulting points all lie in a ball of radius $2\sqrt{k}+b$. They are distinct by independence within one fiber and by the different $f$-values across fibers. Hence

$$
 \delta N\prod_j\max(1,1/\lambda_j)
 \ll_d \frac{1}{\det L}
 \ll_d \frac{N}{h\prod_j\lambda_j}.
$$

This proves (6). In particular, short kernel directions cannot compensate for one arbitrarily long direction by producing many copies of the same image value.

## 3. Passage to recurring differences

Take instances with $T\to\infty$. By (4), pass to a subsequence on which $h$ and $k$ are fixed. Letting $N\to\infty$ in (4) gives $h\le1/\delta$. The coordinates, forms and lattices can still change along this subsequence.

The distinct integer values in Section 2 include one of absolute value at least $(\delta N-1)/2$. Its representative has length at most $2\sqrt{k}$. Rescaling that representative gives a real vector $u$ with

$$
 f(u)=h,\qquad |u|\ll_d h/(\delta N).
$$

Take $v\in L$ with $f(v)=h$ and write $v-u=\sum_j\beta_j w_j$. Only a real basis of the kernel is needed here. Set

$$
 s_j=\frac{1}{8d\sqrt d\max(1,\lambda_j)} .
$$

By (6) the product of the $s_j$ is at least $c_d h\delta$ for a suitable positive constant. Pass to a further subsequence so that each $\beta_j$ modulo one tends to $\theta_j$ modulo one and each $s_j$ tends to $\rho_j$. All these limiting radii are positive. Their product satisfies (3).

Fix any $m$ obeying the strict inequalities in (2). For all sufficiently late instances one can choose integers $a_j$ with $|m\beta_j-a_j|<s_j$. The lattice point

$$
 z=mv-\sum_j a_jw_j
   =mu+\sum_j(m\beta_j-a_j)w_j
$$

satisfies $f(z)=hm$ and

$$
 |z|\le |m|\,|u|+\sum_j s_j\lambda_j
 \le |m|\,|u|+1/(8\sqrt d).
$$

For fixed $m$ this is eventually less than $1/\sqrt{k}$. Thus $z\in C\cap V\subset K$ and $hm\in\Delta_T+E$. The sets $\Delta_T$ decrease with $T$, and $E$ is finite. One offset therefore works along an unbounded subsequence for this $m$. It follows that $hm\in D+E$. This proves (2) with (3), including the case of an empty kernel basis.

## 4. Converse and bounded gaps

Suppose (2) is contained in $D+E$. For an integer $M\ge1$ use the body in $\mathbb R^{b+1}$ given by

$$
 |x|\le M,\qquad |x\theta_j-y_j|\le \rho_j/2
       \quad(1\le j\le b),
$$

and use the form $f(x,y)=hx$. If necessary, append coordinates constrained to zero. All image values of integer points belong to $B$.

Partition the unit circle in coordinate $j$ into $\lceil 2/\rho_j\rceil$ equal half-open intervals. Write $Q=\prod_j\lceil 2/\rho_j\rceil$. For the $M+1$ integers $0\le m\le M$, some product cell contains at least $(M+1)/Q$ of the points $(m\theta_j\bmod 1)_j$, counted with multiplicity. Subtract one of the corresponding integers from all the others and itself. These differences are distinct, and after multiplication by $h$ all belong to the image of the body. The interval $[-hM,hM]$ therefore gives (1) with a positive constant independent of $M$ and $T$.

The same cells give a cover. For each cell visited as $m$ ranges over $\mathbb Z$, take one integer representative $m_0$. Every integer $m$ in that cell satisfies $h(m-m_0)\in B$. Using all residue classes modulo $h$, at most $hQ$ translates of $B$ cover $\mathbb Z$. From (3),

$$
 hQ\le \frac{3^b h}{\prod_j\rho_j}\ll_d\frac{1}{\delta}.
$$

Since $B\subset D+E$, at most $C_d |E|/\delta$ translates of $D$ suffice. A finite translate cover $\mathbb Z=D+F$ gives gaps bounded by $\max F-\min F+1$. The number of translates and their span are different quantities.

Conversely, if every interval of length $L$ meets $D$, take $E=\{0,\ldots,L-1\}$. Then $D+E=\mathbb Z$ and (1) holds even in dimension one. This proves the equivalence with a choice of finite offsets. The stronger conclusion with zero offset has its own exact test in (1)–(2).

## 5. Examples and sharpness

**Two finite progressions.** Suppose that in arbitrarily remote tails of $A$ there are two symmetric generalized arithmetic progressions with the same center, with at most $d$ generators in total. Assume that their cross-differences occupy a fixed positive fraction of intervals of unbounded length along these tails. The cross-differences form the image of a centered box, so (1) holds with $E=\{0\}$. No injectivity of the coordinate maps is needed.

**Realization by a sparse set.** Every symmetric $S\subset\mathbb Z$ containing zero occurs as $D(A)$ for some $A$ of upper Banach density zero. Choose a sequence of nonnegative members of $S$ that lists each infinitely often. For the $i$th term $s_i$, insert a block $\{a_i,a_i+s_i\}$ of one or two points, with $a_1=1$ and $a_{i+1}=a_i+s_i+i+1$. Each fixed distance occurs between different blocks only finitely often. The recurring differences are exactly $S$. For a fixed $J$, after the first $J$ blocks an interval of length $N$ contains at most $2(1+N/J)$ points. Divide by $N$, take the supremum over intervals, let $N$ tend to infinity and then let $J$ tend to infinity.

Taking $S=h\mathbb Z$ gives (1) with $\delta=1/h$ on intervals of length divisible by $h$. Exactly $h$ translates are needed to cover $\mathbb Z$. Thus the order $1/\delta$ in the cover bound is sharp for zero offset.

**The dimension bound.** For $d\ge2$ put $r=d-1$. Choose $\theta\in\mathbb R^r$ such that for every positive integer $h$ the points $mh\theta$ modulo one are dense in the $r$-dimensional torus. For completeness, enumerate the pairs of a positive $h$ and a nonempty open box with rational endpoints in the unit cube. Inside any existing closed box with nonempty interior one can find a smaller closed box with nonempty interior on which some multiple $mh$ maps every point into the prescribed open box modulo one. Indeed, the preimages of its center form a translated grid of mesh $1/(mh)$. Take $m$ large and then use continuity. Nested compact boxes starting in the unit cube give the desired $\theta$.

Fix $0<\epsilon<1/4$. Use the sparse realization above with

$$
 S=\{n\in\mathbb Z\mid \|n\theta_j\|\le\epsilon
                          \quad(1\le j\le r)\}.
$$

By Section 4, (1) holds with zero offset in dimension $d$. Suppose $S$ contains a set (2) with only $b<r$ frequencies, now denoted by $\alpha_j$, and with any stride $h$ and any positive radii $\rho_j$.

For an integer $M\ge1$, partition the $b$-dimensional torus into at most $C M^b$ cells of coordinate widths strictly less than $\rho_j/M$, where $C$ depends only on the radii and $b$. If $k\alpha$ and $\ell\alpha$ belong to the same cell modulo one, then $th(k-\ell)\in S$ for every $1\le t\le M$. In each coordinate put $x=h(k-\ell)\theta_j$. The inequalities $\|tx\|\le\epsilon$ for these $t$ imply $\|x\|\le\epsilon/M$. In fact, represent $x$ by a number of absolute value at most $\epsilon$. If the previous multiple has absolute value at most $\epsilon$, the next has absolute value at most $2\epsilon<1/2$, so its distance bound also bounds its absolute value. Induction reaches $M$.

Thus one closed box of radius $\epsilon/M$ in each coordinate suffices for the images $kh\theta$ of all integers in each occupied cell. The finite union of these closed boxes contains a dense orbit, so it covers the entire $r$-torus. Its volume is at most $C M^b(2\epsilon/M)^r$, which tends to zero. This contradiction proves that $d-1$ frequencies can be necessary even for a set $A$ of upper Banach density zero.
