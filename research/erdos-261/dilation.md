# Decorrelation of odd Fourier frequencies under multiplication

This estimate is used in the [second moment for endpoint residues](endpoint_moment.md). All logarithms are binary except $\ln$. For $v\ge1$ and integers $u,a$ put
$$
 w_v(u,a)=\prod_{j=1}^v \cos^2\!\big(\pi(u+j)a/2^j\big).
$$
These are the squared moduli of the Fourier coefficients of $a_v(u+v,\cdot)$ from [the fiber note](fibers.md). We set $w_0=1$.

**Theorem.** Fix $0<\delta<1$. As $v\to\infty$,
$$
 \mathbb E_{u\bmod 2^v}\
 \max_{\substack{\lambda\equiv1\pmod4\\ i=\nu_2(\lambda-1)\le(1-\delta)v}}
 \sum_{a\bmod 2^v\ \mathrm{odd}}
 \sqrt{w_v(u,a)w_v(u,\lambda a)}
 \ll_\delta 2^{-\kappa_\delta v} \tag{1}
$$
for some $\kappa_\delta>0$. The maximum of an empty set is taken as zero. The choice of multiplier may depend on the offset. This last feature matters for endpoint residues since a multiplier will be the ratio of two roots.

## 1. A uniform bound permitting a mixture at each bit

Let $U_j(a)=\cos^2(\pi(u+j)a/2^j)$. For every odd $\lambda$ we have, uniformly in it and $u$,
$$
 \sum_{a\bmod 2^v}\prod_{j=1}^v \frac{U_j(a)+U_j(\lambda a)}2\le 2^{o(v)}. \tag{2}
$$
The same bound for $\sum_a w_v(u,a)$ follows by $\lambda=1$.

To prove this fix an odd width $r$. In a block of $r$ new frequency bits following $h$ old bits, substitute $a=a_0+2^h b$, $0\le b<2^r$. For any fixed choice of $1$ or $\lambda$ in each of the $r$ factors, summation over $b$ is bounded above by that with $a_0=0$. Indeed each cosine squared has Fourier coefficients $1/2,1/4,1/4$ at frequencies $0,1,-1$ before its argument is scaled. The terms surviving the sum over $b$ have nonnegative coefficients times phases of modulus one. Setting $a_0=0$ makes all the phases one. Averaging the choices proves the same bound for the mixture. Write $L_r(u+h)$ for this upper bound, keeping $\lambda$ implicit.

The mean of $L_r(s)$ over $s\bmod 2^r$ is $1+r/2$. For a fixed choice $l_j\in\{1,\lambda\}$ in each factor, expansion and orthogonality give $2^r$ times the probability that
$$
 \sum_{j=1}^r (s+j)l_j 2^{r-j}(X_j-Y_j)\equiv0\pmod{2^r},
$$
where $X_j,Y_j$ are independent fair bits. Equal strings contribute 1 after normalization. For largest differing index $j$, the coefficient of $s$ has valuation $r-j$ and the constant is divisible by $2^{r-j}$. Thus the conditional probability over $s$ is $2^{-j}$. The probability of this last differing index is $2^{-(r-j+1)}$, giving another $1/2$ per $j$.

Sum over consecutive blocks from high to low, bounding a short final block trivially. The offsets for the full blocks increase by $r$ and therefore run through the whole period modulo $2^r$. For fixed $r$, the arithmetic-geometric mean inequality bounds the upper logarithmic rate per bit by $r^{-1}\log(1+r/2)$, uniformly even if $\lambda$ varies with $v$. An incomplete period costs $O_r(1)$ in the logarithm since $L_r\le2^r$. Let $r$ tend to infinity. This proves (2). The translated block argument with $\lambda=1$ also gives
$$
 \sum_{a\equiv a_0\bmod 2^h} w_v(u,a)
 \le w_h(u,a_0) 2^{o(v-h)}, \tag{3}
$$
where the sum uses $a$ modulo $2^v$. A bounded constant may be used for bounded lengths.

## 2. A lower bound for the typical cost per digit

Consider the probability law
$$
 2\,2^{-v}\mathbf 1_{a\ \mathrm{odd}} w_v(u,a)
$$
on the pairs $(u,a)$ modulo $2^v$. Put $A_j=a/2^j\bmod 1$, $B_j=(u+j)a/2^j\bmod1$. Then $A_1=1/2$, $B_1=0$ under this law. Conditional on the old pair $(A,B)$ the next pair is
$$
 ((A+e)/2,(B+A+f)/2)\bmod1,\qquad e,f\in\{0,1\}.
$$
The bit $e$ is fair, independently of $f$, and the two probabilities for $f$ are $\cos^2(\pi(B+A+f)/2)$. This follows because before weighting, $a$ is odd uniform and $ua$ is independent uniform. Each step offers two independent lifts of $a$ and $(u+j)a$, and the two cosine squares sum to 1. This also verifies the normalization.

There is an absolute $\rho>0$ such that on any consecutive interval $I$ of $L$ steps,
$$
 \mathbb P\left(\prod_{j\in I} U_j(a)>2^{-0.53 L}\right)\ll 2^{-\rho L}. \tag{4}
$$
Here and below the probabilities concern the indicated weighted law.

For details, let $P$ denote the transition operator of this chain. On each trigonometric character $e^{2\pi i(mA+nB)}$ the iterates $P^k$ converge uniformly to a constant. For odd $m$ the operator gives zero. Otherwise the result is the mean of the characters with frequency pairs $(m/2+l,l)$, for $l=\lfloor n/2\rfloor,\lceil n/2\rceil$. Under these successive choices $n$ reaches 0 almost surely, since at absolute value 1 each step gives probability $1/2$ of reaching 0. Then the first coordinate is halved until it vanishes or is killed. Thus the sum of coefficients still attached to nonconstant characters tends to zero.

To identify the limit for functions of $B$, initialize $(A,B)$ uniformly on the two-dimensional torus. After $k\ge1$ steps the density at $(A,B)$ is
$$
 \prod_{l=0}^{k-1}\big(1+\cos(2\pi 2^l(B-lA))\big).
$$
In fact the map from the new to the old pair is $(A,B)\mapsto(2A,2B-2A)$ modulo 1 and the density multiplier at each step is $2\cos^2(\pi B)$. Integration over $A$ leaves just $1+\cos(2\pi B)$, because the largest nonzero $l2^l$, $l\ge1$, exceeds the sum of all earlier ones. By uniform approximation of continuous functions by trigonometric polynomials, $P^k g(B)$ therefore tends uniformly to the integral of $g$ against this density.

The mean of $-\log\cos^2(\pi B)$ under that density is $2-1/\ln 2>0.55$. To see this, integrate $\cos^2 x\ln\cos x$ on $[0,\pi/2]$ by writing $2\cos^2 x=1+\cos 2x$. The first integral of $\ln\cos x$ equals $-(\pi/2)\ln 2$ by the double-angle formula, and the term with $\cos 2x$ gives $\pi/4$ by integration by parts. Choose a fixed bounded continuous truncation $g=\min(K,-\log\cos^2(\pi B))$ whose mean exceeds $0.55$. For a sufficiently large fixed block length $R$, the expected block sum of $g$ from any initial state is at least $0.54 R$ by uniform convergence. The same holds for any consecutive block of $R$ subsequent steps conditional on its past. For sufficiently small fixed $s>0$ the conditional mean of $\exp(s(0.535R-\sum g))$ over such a block is at most a constant strictly less than 1. This follows by the strictly negative first derivative at zero and the uniform bound on the second derivative near zero. Multiply these estimates over full blocks and discard at most $O(R)$ boundary steps to get (4) by Markov's inequality.

## 3. Near equality of the phases

Fix an admissible multiplier and put $d=v-i\ge\delta v$. Abbreviate $U_j=U_j(a)$, $V_j=U_j(\lambda a)$. For $U_j+V_j>0$,
$$
 \sqrt{U_j V_j}\le \tfrac12(U_j+V_j)\exp(-(U_j-V_j)^2/8).
$$
Both sides vanish when both entries vanish. Thus by (2), any fixed positive lower bound on $v^{-1}\sum_j(U_j-V_j)^2$ gives exponential decay of the contribution of such $a$, uniformly in $u,\lambda$.

Fix $r=4096$ and a small constant $\epsilon<2^{-r-6}$. For a sufficiently small fixed $\tau>0$, whenever $|U_j-V_j|\le\tau$ at least one sign $\sigma\in\{1,-1\}$ gives
$$
 \left\|(u+j)(\lambda-\sigma)a/2^j\right\|_{\mathbb R/\mathbb Z}\le\epsilon. \tag{5}
$$
This follows by compactness, since equality of the two cosine squares is exactly equality of their arguments modulo 1 up to sign when the factor $\pi$ is removed.

Partition the indices $i+1,\ldots,v$ into consecutive blocks of $r$ and a final remainder. Discard frequencies for which $|U_j-V_j|>\tau$ at more than $10^{-3}d/r$ positions there. By the preceding exponential estimate this costs $O_\delta(2^{-\alpha_\delta v})$ in the sum of (1). For each remaining frequency, all but at most $10^{-3}d/r$ full blocks have (5) at all three final positions. Two of these three positions have the same sign. Write them as $j,j+h$, $h=1$ or 2, and put $Z=(\lambda-\sigma)a$. Multiplying the later inequality by $2^h$ and subtracting the earlier one gives $\|h Z/2^j\|\le5\epsilon$. Thus
$$
 \|Z/2^{j-1}\|\le10\epsilon.
$$
For a block $k+1,\ldots,k+r$ this forces bits $k$ through $k+r-4$ of $Z$ to be all zero or all one. Indeed $k+r-3\le j-1\le k+r-2$, and the fractional part is within $2^{-r-1}$ of an integer. The bit assertions use residues modulo powers of two, even for negative $Z$.

One common sign works on at least half the good full blocks. For sign $+1$, write $Z=2^i l a$ with $l$ odd. This fixes bits in disjoint intervals of $la\bmod 2^d$ after specifying the chosen blocks and their constant bits. For sign $-1$ write $Z=2la$, since $\lambda\equiv1\pmod4$. This fixes bits of $la$ at positions $i$ through $v-1$ with a possible loss of the very first bit. For sufficiently large $d$, either alternative fixes at least $0.49d$ bits. Specifying the block subset and its constant bits takes at most $2d/r+2$ bits. Consequently

* in the first case there are at most $2^{0.52d}$ choices of $a\bmod 2^d$,
* in the second case, for **each** fixed $a\bmod 2^i$, there are at most $2^{0.52d}$ choices of the remaining $d$ bits of $a$.

Both statements use invertibility of $l$, which also preserves the partition into low-bit classes.

## 4. Summing the restricted frequencies

Exclude the frequencies for which either of the products of the $U_j(a)$ over $[1,d]$ and $[i+1,v]$ exceeds $2^{-0.53 d}$. To allow the maximum in (1), exclude these for every $d\ge\delta v$ at once. The $u$-average of their total $w_v(u,a)$ weight is exponentially small by (4) and a union bound. By Cauchy–Schwarz and (2) at $\lambda=1$, the same is true of their contribution to the maximum of the square-root sums, since multiplication by any odd number permutes the odd residues.

For the other frequencies the first case of Section 3 gives total $w_v(u,a)$ weight at most $2^{0.52d-0.53d+o(v)}$ by (3). In the second case the same bound follows by first fixing $a\bmod 2^i$, using the small product on the last $d$ factors and summing $w_i$ on the low bits by (2). These estimates are uniform for every multiplier. A further Cauchy–Schwarz against the full sum of $w_v(u,\lambda a)$ proves (1).

All savings here are asymptotic. The fixed block widths and truncations serve to prove existence of a positive exponent and are not intended as efficient numerical bounds.
