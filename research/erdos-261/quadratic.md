# A power saving for contacts beyond three binary logarithms

Write $D(q)=\sum_j j2^j e_j(q)$ for binary digits $e_j(q)$ and take logarithms in base two. A contact at step $H$ means $2r_{H-1}\in\{H,H+1,H+2\}$. This includes every possible finite ending and split. The [integer encoding](hyperbola.md) shows that a contact from $n=H-s$ requires an odd positive $q<2^s$ satisfying
$$
 Hq=T+D(q)-c,\qquad T=2^{s+1},\quad c\in\{0,1,2\}. \tag{1}
$$

**Theorem.** For $H\in[N,2N]$ there are $O(N^{1-1/5000})$ distinct pairs $(H,s)$ admitting a contact with $1\le s\le3.03\log N-1$. Consequently outside a set of natural density zero the least possible span, allowing infinity, exceeds $3.03\log n-6$. On every single positive-residue path the number of indices $k\le X$ with $|2R_k-(k+2)|\le1$ is at most
$$
 (1/3.03+o(1))X/\log X
$$
uniformly in the initial index.

For $T<N^{2.97}$ the [lattice-point argument](hyperbola.md) with $\varepsilon=0.03$ gives the required bound. Treat $T=N^{3+\delta}$ for $-0.03\le\delta\le0.03$ for fixed $s,c$, uniformly in those parameters.

## 1. Approximate the unknown digits by a nearby cell

Set $M=\lfloor N^{0.31}\rfloor$, and let $P,J$ be powers of two with
$$
 P\asymp N^{1+\delta+0.31+0.001},\qquad
 J\asymp N^{1-0.001},\qquad L=P/J\asymp N^{0.312+\delta}.
$$
Partition the integers in the range into consecutive blocks $H=A+i$, $0\le i<M$, discarding the partial end block at cost $O(M)$. From $D(q)\le s q$ and (1) we have $q\asymp N^{2+\delta}$ and
$$
 q=T/H+O(N^{1+\delta}\log N).
$$
Throughout a block the change of $T/H$ is $O(MN^{1+\delta})=o(P)$. Thus all possible multiples $q_0=P\lfloor q/P\rfloor$ come from at most two choices per block. Fix one such choice, and write $q=q_0+v$, $0\le v<P$. Since the digits are disjoint, $D(q)=D(q_0)+D(v)$. Put
$$
 f(H)=(T+D(q_0)-c)/H.
$$
Now $q=f(H)+D(v)/H$, where the correction is $O(P\log N/N)=o(J)$. Let $a=\lfloor v/J\rfloor$ and let $g(i)=f(A)+f'(A)i$. Since $|f''|\ll N^\delta$, we have
$$
 |q-g(i)|\ll P\log N/N+M^2 N^\delta=o(J).
$$
In particular $|g(i)/J-q_0/J-a|<2$. The quadratic approximation $F_A(i)=g(i)+(T/A^3)i^2$ differs from $f(A+i)$ by
$$
 O(M^3 N^{-1+\delta}+M^2 N^{-1+\delta}\log N)
 =O(N^{-0.04}+N^{-0.35}\log N).
$$
Here we used $D(q_0)\ll N^{2+\delta}\log N$ in replacing the quadratic coefficient. Also $D(v)=D(aJ)+D(v-aJ)$, where $D(v-aJ)=O(J\log N)$. Replacing $1/H$ by $1/A$ in the correction costs $O(PM\log N/N^2)$. Hence the following two tests are necessary, with $\|\cdot\|$ denoting distance to an integer:
$$
 \operatorname{dist}(g(i)/J-a,L\mathbb Z)<2,\qquad
 \|F_A(i)+D(aJ)/A\|\ll N^{-0.001}\log N. \tag{2}
$$
The first test uses $q_0/J\in L\mathbb Z$. Its slack avoids any assumption about digits at the boundary between two cells.

## 2. A Fourier estimate for the digit correction

Write $e(x)=\exp(2\pi i x)$. For any real phases $\theta_j$ and $L=2^b$, consider
$$
 w(a)=e\left(\sum_{j=0}^{b-1}\theta_j e_j(a)\right),\qquad
 \widehat w(u)=L^{-1}\sum_{a=0}^{L-1} w(a)e(-ua/L).
$$
Then
$$
 \sum_{u\bmod L}|\widehat w(u)|\le\sqrt2\,L^\rho,
 \qquad \rho=\tfrac14\log(2+\sqrt2)<0.444. \tag{3}
$$
Indeed the absolute transform is the product over $j$ of $|\cos\pi(\theta_j-u/2^{b-j})|$. Expose the bits of $u$ from low to high, in the order of increasing denominator $2^{b-j}$. For a fixed prefix, the two weights at the next bit are $|\cos\pi x|,|\sin\pi x|$. The sums of the subsequent two weights in the two branches are $S(y)$ and $S(y-1/4)$ for $S(y)=|\cos\pi y|+|\sin\pi y|$. By Cauchy–Schwarz the total two-bit weight is at most
$$
 \sqrt{S(y)^2+S(y-1/4)^2}
 =\sqrt{2+|\sin 2\pi y|+|\cos 2\pi y|}
 \le\sqrt{2+\sqrt2}.
$$
Iterate in pairs, using $\sqrt2$ for a remaining bit. This proves (3). It applies to $w(a)=e(hD(aJ)/A)$ for every integer $h$, because $J$ is a power of two.

To impose the first test in (2), put $\psi(x)=2\max(1-|x|/4,0)$ and
$$
 G_h(t)=\sum_{a=0}^{L-1}w(a)\sum_{z\in\mathbb Z}\psi(Lt-a-Lz).
$$
Its Fourier coefficients are $\widehat w(u)\widehat\psi(u/L)$ for $u\in\mathbb Z$, by integration on the real line. The triangular function is a constant multiple of the convolution of two interval indicators, giving $|\widehat\psi(v)|\ll (1+|v|)^{-2}$. Summing first in each class modulo $L$ yields $\sum_{u\in\mathbb Z}|\widehat G_h(u)|\ll L^\rho$. Also $G_0(t)\ll1$ pointwise by compact support.

## 3. Averaged quadratic cancellation

Take $B=\lfloor N^{0.0005}\rfloor$ and the nonnegative kernel
$$
 \Phi_B(x)=B^{-1}\left|\sum_{j=0}^{B-1}e(jx)\right|^2
 =\sum_{|h|<B}(1-|h|/B)e(hx).
$$
It is at least a constant times $B$ if $\|x\|\le 1/(4B)$, by the sine quotient formula. The right side in (2) is smaller than this distance for sufficiently large $N$. Count contributing indices $i$ by summing $\Phi_B(F_A(i)+D(aJ)/A)$ over $a,i$, multiplied by the nonnegative weights $\sum_z\psi(g(i)/J-a-Lz)$ and dividing by a constant times $B$. Each solution is counted since $\psi\ge1$ on $[-2,2]$.

After expanding, the zero harmonic contributes $O(M/B)$. For $h\ne0$ expand $G_h(g(i)/P)$ in its absolutely convergent Fourier series. The argument is affine in $i$, so every frequency changes only the linear and constant terms. Including both possible $q_0$, the block count is at most a constant times
$$
 M/B + (L^\rho/B)\sum_{h=1}^{B-1} V_h(A),\qquad
 V_h(A)=\sup_{u\in\mathbb R}
 \left|\sum_{i=0}^{M-1}e\left(h(T/A^3)i^2+ui\right)\right|. \tag{4}
$$
The quadratic coefficient no longer depends on the unknown digits or on $q_0$.

For fixed $h$ the mean over the block starts $A$ satisfies
$$
 \operatorname{mean}_A V_h(A)^2\ll M\log(2M)(1+N^{-\delta}). \tag{5}
$$
To prove it, expand the square by shifts $1\le v<M$ and bound each geometric sum in absolute value. This gives
$$
 V_h(A)^2\le M+2\sum_{v=1}^{M-1}
 \min\left(M,\frac1{2\|2hvT/A^3\|}\right),
$$
with the minimum interpreted as $M$ at integers. The argument $2hvT/x^3$ varies by at most $O(hvMN^{\delta-1})=o(1/M)$ on a block, since $BM^3N^{\delta-1}=O(N^{-0.0395})$. The truncated reciprocal at the left endpoint is therefore at most a constant times its value at any other point of that block. Bound the mean by the corresponding integral average over $[N,2N+1]$ up to an absolute factor. The substitution $y=2hvT/x^3$ has derivative in absolute value comparable to $hv N^{\delta-1}$, and the length of the image is $O(hv N^\delta)$. The truncated reciprocal has integral $O(\log(2M))$ over each unit interval. This bounds the mean for each $v$ by $O((1+(hvN^\delta)^{-1})\log(2M))$ and proves (5).

By Cauchy–Schwarz the fraction of indices counted in (4), averaged over blocks, is
$$
 \ll B^{-1} + L^\rho M^{-1/2}(1+N^{-\delta})^{1/2}\sqrt{\log(2M)}.
$$
The second term before its logarithmic factor has exponent at most
$$
 0.444(0.312+\delta)-0.155+\max(0,-\delta)/2
 \le -0.0031
$$
on the entire specified interval for $\delta$. Thus for fixed $s,c$ the number of possible levels is $O(N^{1-0.0005})$. Summing over the three choices of $c$ and $O(\log N)$ choices of $s$ proves the theorem, with room in the exponent. $\square$

## 4. Consequences and limits

For $n\in[N,2N]$ any span $s\le 3.03\log n-6$ ends in $[N,4N]$ and satisfies the cutoff in one of the two relevant slabs. Summing over dyadic slabs gives a density-zero exceptional set. For the contact count on a fixed path, a contact at level $k$ of the absolute path resets to a fresh start at $k+1$ or $k+2$, as shown in [contacts.md](contacts.md). In $[N,2N]$ each contact step $H$ preceded by another within $3.03\log N-1$ steps therefore gives a pair in the theorem. The remaining contact steps in the interval are separated by more than $3.03\log N-1$. Summing for levels above $X/(\log X)^2$ gives the stated uniform bound. This argument also improves the constant in the representation-count estimate of [contacts.md](contacts.md) from $1/3$ to $1/3.03$.

These upper bounds allow zero contacts. They do not prove any lower bound on visits to the required boundary.
