# Second and third moments of the residue counts

This note uses [the subexponential fiber bound](fibers.md) and [the Fourier cube estimate](uniformity.md). All probabilities and norms of functions of $c$ use uniform residues at any sufficient depth. Expressions periodic at a smaller depth are viewed at the larger depth by projection.

Use $F_c(x)=D(x)-cx$, $a_t(c,y)$ as in the fiber bound and
$$
 S_t(c)=\mathbb E_y a_t(c,y)^2,\qquad M_3(t,c)=\mathbb E_y a_t(c,y)^3.
$$
The following estimates give a lower bound on the mass of suffixes belonging to large fibers, needed for [a quantitative endpoint bound](endpoint_rate.md).

**Theorem.** For every fixed $p\ge1$,
$$
 \|M_3(t,c)-\tfrac32 S_t(c)^2\|_{L^p(c)}\ll_p t+1. \tag{1}
$$
With $\gamma=\tfrac12\log_2(4/3)$ and any $\eta>0$,
$$
 \mathbb P_c(S_t(c)<t/8)\ll_\eta t^{-\gamma+\eta}. \tag{2}
$$
Both estimates are uniform after conditioning on **any** residue class of $c$ modulo $2^b$ with $2^b\le t/4$, in (1) with a possible change in the implied constant. The proof of the conditional assertion for (1) is given at the end.

## 1. First disagreement

For $t\ge1$ let $Z_t(c,x)$ count all $y\bmod 2^t$ of parity opposite to $x$ with $F_c(y)\equiv F_c(x)\pmod {2^t}$. Write $H_t(c)=\mathbb E_x Z_t(c,x)$. Then $\mathbb E_c H_t=1/2$ since $x-y$ is a unit. Put $x_i=\lfloor x/2^i\rfloor$. Partitioning at the first differing bit gives
$$
 a_t(c,F_c(x))=1+\sum_{i=0}^{t-1} Z_{t-i}(c-i,x_i),\qquad
 S_t(c)=1+\sum_{i=0}^{t-1} H_{t-i}(c-i). \tag{3}
$$
For $1\le s\le t$, $1\le i<t$, put
$$
 J_{s,t,i}(c)=\mathbb E_x Z_s(c,x) Z_{t-i}(c-i,x_i).
$$
Here a large enough uniform input $x$ supplies every bit needed. Our main estimates are
$$
 \|H_j-H_{j-1}\|_2^2\le 2^{o(j)}(3/4)^{j/2} \quad(j\to\infty),\tag{4}
$$
$$
 \|J_{t,t,i}(c)-H_t(c)H_{t-i}(c-i)\|_{p}\ll_p 2^{-\delta_p i} \quad(\delta_p>0). \tag{5}
$$
The constants in (5) need not be explicit.

## 2. Averaging the high digits in a pair

A useful stronger version of (4) is as follows. Split $j=d+v$ with $1\le v\le d$. Average only over the highest $v$ input bits $X$, retaining the low $d$ bits $x$. Then
$$
 \mathbb E_{c,x}\left|\mathbb E_X
   (Z_j-Z_{j-1})(c,x+2^d X)\right|^2
 \le 2^{o(j)} (3/4)^{v-1}. \tag{6}
$$
Here the outer $x$ is uniform over $d$ bits. To verify this fix $c_0=c\bmod 2^d$, write $c=c_0+2^d w$ and fix $x$. Each low $d$-bit candidate $y$ of opposite parity with the same low image contributes the correlation of two high count functions $a_v(c_0-d,\cdot)$ at a shift of the form $h+(x-y)w$. This follows by the same lift as [Section 2 of the fiber argument](fibers.md), now averaging the high input for $x$ and counting the high input for $y$. Explicitly the two high outputs must be equal, so the normalized contribution is
$$
 \mathbb E_z a_v(c_0-d,z)a_v(c_0-d,z+h+(x-y)w)
$$
with a suitable constant $h$. At depth $j-1$ the same formula holds with $a_{v-1}$, the shift reduced, and the same averaging normalization. The difference is the Fourier sum over the odd frequencies alone, with coefficients $|\widehat a_v(b)|^2$. The mean square over $w$ is $\sum_{b\text{ odd}}|\widehat a_v(b)|^4$ by invertibility of $x-y$. The number of low candidates is at most $2^{o(j)}$ uniformly. Apply the triangle inequality in $L^2(w)$, then average the resulting square over $c_0$ using [inequality (3) for the Fourier weights](uniformity.md). The offset $c_0-d$ is uniform modulo $2^v$. This proves (6). Taking $v=\lfloor j/2\rfloor$ and averaging over $x$ proves (4).

By interpolation with the uniform subexponential bound on the $Z$'s, (4) gives an exponential tail in every fixed $L^p$. In particular $\|H_j\|_p\ll_p1$ and
$$
 \|H_j-H_l\|_p\ll_p2^{-\epsilon_p l}\qquad(j\ge l\ge1) \tag{7}
$$
for some $\epsilon_p>0$.

## 3. Shortening the first factor of a product

We claim that for $s\ge d'=\lceil 3t/4\rceil$ and all $1\le i<t$,
$$
 \|J_{s,t,i}-J_{d',t,i}\|_p\ll_p 2^{-\epsilon'_p t}. \tag{8}
$$
It suffices to prove this in $L^1$, since each product is uniformly at most $2^{o(t)}$. First record an elementary inequality. For functions of modulus at most 1 on $G=\mathbb Z/2^v$,
$$
 \big|\mathbb E_{z,w} f(z)g(w)h(z+A w)l(z+B w)\big|\le\|f\|_{U^3}
 \tag{9}
$$
if $A,B$ are odd. Indeed consider the three directions in $(z,w)$ given by $(1,0),(-A,1),(-B,1)$. Each keeps one of the three other arguments fixed. Average the expression over translations by a uniform multiple of the first direction, then apply Cauchy–Schwarz to remove its fixed factor. Expanding the square and shifting the basepoint produces the conjugated product at a uniform difference in that direction. Repeating for the second and third directions removes the other two factors, with all previous differences held fixed in each Cauchy–Schwarz step. After three squarings one gets the cube average of $f$ since the first coordinates of the directions are units. This also applies if $l=1$, or if $f$ is a function on a smaller quotient, with its $U^3$ norm unchanged under lifting.

For (8), telescope in $s$, so the first factor is $Z_j-Z_{j-1}$ for $d'<j\le t$. Use $b=\lceil t/2\rceil$, $v=t-b$, $c=c_0+2^b w$. By duality for $L^1$ we may insert any test function $g(c)$ bounded by 1. In the first count let $y$ be the opposite-parity partner of $x$. In the second count let $z$ be a partner agreeing with $x$ up to but excluding bit $i$, and differing there. Both counts are of full inputs up to their respective precisions.

First suppose $i<b$. Fix the low $b$ bits $x_0,y_0,z_0$ with equal image at $c_0$ and the specified parity and agreement restrictions. Use $r_0$ for their common low output and write $h_u=(F_{c_0}(u)-r_0)/2^b$ for these three low inputs. With common high output $a$ the high arguments for their count functions are
$$
 a+w u-h_u.
$$
The factors for $x,z$ are $a_v(c_0-b,\cdot)$, and for $y$ the difference is exactly $f_{j-b,c_0-b}$ on the quotient of depth $j-b$. This formula averages over $a$ because $x$ was uniform, and the high bits of $y$ only run through the precision needed in its own count. Change $a$ to $a+w y_0-h_{y_0}$, so the other slopes become $x_0-y_0,z_0-y_0$, both odd. Absorb translations of the arguments into the functions. Apply (9), with the other factors bounded by $2^{o(t)}$, to obtain a bound
$$
 2^{o(t)}\|f_{j-b,c_0-b}\|_{U^3}.
$$

If $i\ge b$, $z$ has the same low input as $x$. Replace the two high functions for $x,z$ by a single function of $a+w x_0-h_{x_0}$. Its value at $r$ counts high inputs $X$ with $F_{c_0-b}(X)=r\bmod 2^v$, weighted by $Z_{t-i}(c_0-i,\lfloor X/2^{i-b}\rfloor)$. This weight is independent of $w$ since $t-i\le b$. The combined function is bounded by $2^{o(t)}$ and (9) applies with one missing factor. In both cases for each $x_0$ the number of choices of low partners is at most $2^{o(t)}$. Average over $x_0,c_0$ and use [the Fourier cube estimate](uniformity.md) since $t/4-O(1)\le j-b\le b$. This gives exponential decay, still valid after summing over $j$, proving (8).

## 4. Shortening the second factor

Put $t'=\lfloor 7t/8\rfloor$. If $i<d'$ and $t$ is sufficiently large, then
$$
 \|J_{d',t,i}-J_{d',t',i}\|_p\ll_p 2^{-\epsilon''_p t}. \tag{10}
$$
Telescope the second factor, using $Z_{j-i}-Z_{j-i-1}$ at offset $c-i$ and input $x_i$, with $t'<j\le t$. Apply (6) at full depth $j-i$ with $v=\lfloor t/32\rfloor$. We have $2v\le j-i$ and $j-v\ge d'$. The first factor is independent of these highest $v$ input bits, and bounded by $2^{o(t)}$. Thus (6) and Cauchy–Schwarz give exponential decay of the $L^1(c)$ norm after averaging over $x$. Interpolation and summation prove (10).

Subtract $H_s(c)H_{t-i}(c-i)$ from $J_{s,t,i}$. Estimates (8) and (10) still hold for these centered quantities by (7) and Hölder. Indeed every depth changed in the products of the $H$'s remains at least a constant times $t$, and any unchanged factor has bounded $L^{2p}$ norm. Apply (8) and then, if $i<d'$, (10). The new pair of depths is $s_{\rm new}=d'$, $t_{\rm new}=t'$ and still $s_{\rm new}\ge\lceil 3t_{\rm new}/4\rceil$. If $i\ge d'$ after the first shortening, the centered quantity vanishes exactly since the two factors depend on disjoint input bits for fixed $c$. Otherwise repeat, stopping also when $t$ is bounded, in which case $i$ is bounded. The sum of the exponentially small errors over the distinct depths $t>i$ is $O_p(2^{-\delta_p i})$. This proves (5).

## 5. The third moment

Let $B_t(c)=\mathbb E_x Z_t(c,x)^2$. Count the two ordered partners $y,z$ of $x$ of opposite parity to $x$. The case $y=z$ contributes $H_t$. Otherwise $y,z$ have the same parity and their first disagreement is at a position $i\ge1$. Interchanging $x,y$ in the count gives exactly $J_{t,t,i}$. Consequently (3) and (5) give
$$
 B_t(c)=H_t(c)S_{t-1}(c-1)+E_t(c),\qquad \|E_t\|_p\ll_p1. \tag{11}
$$
Among triples with equal image, those with all inputs of the same parity give $M_3(t-1,c-1)$ after division by $2^t$. Each of the three choices of an input of isolated parity gives $B_t$. Thus
$$
 M_3(t,c)=M_3(t-1,c-1)+3B_t(c).
$$
Since $S_t(c)=S_{t-1}(c-1)+H_t(c)$, the difference $M_3-\tfrac32 S^2$ has one-step increment $3E_t(c)-\tfrac32 H_t(c)^2$, bounded in every fixed $L^p$ by (7) and (11). Summing over shifts proves (1).

## 6. The second moment and arbitrary low offset bits

For any nonnegative periodic function $A$ of the offset and $2^b\le t$, averaging over a fixed class $c\equiv c_*\pmod {2^b}$ gives
$$
 \mathbb E_{c\equiv c_*}\frac1t\sum_{i<t} A(c-i)\le2\mathbb E_c A(c). \tag{12}
$$
This holds because the shifts distribute the specified class among all low classes with multiplicity at most $\lceil t/2^b\rceil$.

Let $B=\lfloor\log_2(t/4)\rfloor$ for large $t$. By (4) and the triangle inequality the periodic function
$$
 A(c)=\sum_{j=B+1}^t |H_j(c)-H_{j-1}(c)|
$$
has $\mathbb E A^2\le 2^{-\gamma B+o(B)}$. The first $t-B$ terms of (3) have sum at least
$$
 \sum_{i<t-B} H_B(c-i)-\sum_{i<t} A(c-i).
$$
The first sum is at least $(t-B-2^B)/2\ge t/4$, since $H_B$ is nonnegative, periodic of period $2^B$, and has mean $1/2$. Apply Cauchy–Schwarz, (12) to $A^2$, and Markov's inequality. This proves (2), even after the stated conditioning.

For the conditional version of (1) we give the needed uniform majorant. In (11), write
$$
 D_{s,t,i}(c)=J_{s,t,i}(c)-H_s(c)H_{t-i}(c-i).
$$
For each $t$ and each $i<t$, sum the absolute values of the **one-step differences** of $D$ in (8) and (10), allowing all possible initial values $\lceil3t/4\rceil\le s\le t$. Include (10) only if $i<\lceil3t/4\rceil$ and the indices are sufficiently large. Each such difference has exponentially small $L^p$ norm in $t$, and there are at most $O(t^2)$ of them per $t$. Include all the absolute centered values at the finitely many small depths as well. The sum of all these functions through any finite maximum depth has $L^p$ norm $O_p(1)$ by the triangle inequality. It bounds $|E_j(c)|$ at every $j$ up to that maximum, since the telescoping in Section 4 for each $i$ never repeats a depth. Similarly $|H_j|$ is bounded by $|H_1|+\sum_{a\ge2}|H_a-H_{a-1}|$ truncated at that maximum, of bounded $L^{2p}$ norm. We now have a common nonnegative majorant $L(c)$ of the absolute one-step increments in Section 5 with $\|L\|_p\ll_p1$. Apply (12) to $L^p$ and Jensen's inequality to the sum of the shifted increments. This proves (1) with the asserted conditioning.

These are inequalities about many suffixes and offsets. A successful representation still needs an appropriate suffix reached from the prescribed starting integer.
