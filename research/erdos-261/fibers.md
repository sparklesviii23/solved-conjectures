# A uniform subexponential bound on the number of suffixes with a prescribed carry

Here $D(x)=\sum_{j\ge0} j2^j e_j(x)$ on nonnegative integers and $F_c(x)=D(x)-cx$. For $t\ge0$ use
$$
 a_t(c,y)=\#\{0\le x<2^t : F_c(x)\equiv y\pmod {2^t}\}.
$$
Arguments of $a_t$ are residues modulo $2^t$. These counts measure the number of suffixes leading to a given low residue in the remainder recurrence at level $c$. They do not impose a starting value. All logarithms are binary.

**Theorem.** Uniformly in the integers $c,y$,
$$
 a_t(c,y)\le 2^{o(t)}. \tag{1}
$$
In particular, for every $c$ the image of $F_c$ modulo $2^t$ has size $2^{t-o(t)}$. The same size estimate holds for the set of allowable endpoint residues
$$
 \mathcal H_t=\{ D(x)/x\bmod 2^t:0<x<2^t,\ x\text{ odd}\},
$$
where division is by an odd unit. Each member of this last set is realized by [arbitrarily long actual representations](local_exact.md) if the start can vary. The [upper bound for images](image.md) still gives proportion tending to zero. Thus both the rate of exponential growth and the limiting proportion are known. Neither determines which endpoint the path from an individual start can reach.

## 1. Submultiplicative moments

Use uniform averages over residues everywhere. For positive integers $l$ define
$$
 M_l(t,c)=\mathbb E_y a_t(c,y)^l,
 \quad U_l(t)=\max_c M_l(t,c),
 \quad V_l(t)=\mathbb E_c M_l(t,c).
$$
All these quantities are at least 1 by the first moment. For $b,j\ge0$,
$$
 M_l(b+j,c)\le M_l(b,c)\,M_l(j,c-b). \tag{2}
$$
Indeed $F_c(x+2^bX)=F_c(x)+2^b F_{c-b}(X)$ for $0\le x<2^b$. Fixing the low $b$ bits of $y$, the remaining multiplicity function on the high $j$ bits is a sum of $a_b(c,y)$ translates of $a_j(c-b,\cdot)$. Its $l$-norm is bounded by the sum of their norms. Taking the $l$-th power and averaging proves (2).

The exponential rate $\lambda_l=\lim_{t\to\infty}t^{-1}\log U_l(t)$ exists by subadditivity of the logarithm, or by partitioning into equal blocks with a bounded remainder. For **any odd** $b\ge1$, iteration of (2) over many such blocks visits every offset modulo $2^b$ equally often in each group of $2^b$ consecutive blocks. Thus
$$
 \lambda_l\le \frac1b\mathbb E_c\log M_l(b,c)
 \le \frac1b\log V_l(b). \tag{3}
$$
The incomplete group at the end contributes a constant to the logarithm for fixed $b$. This converts an averaged estimate into a uniform bound on the rate, without assuming the offsets are random.

## 2. A saving from opposite parities

For $l\ge2$, $M_l(t,c)$ counts ordered $l$-tuples with equal values of $F_c$ modulo $2^t$, divided by $2^t$. The tuples with all entries of the same parity contribute exactly $M_l(t-1,c-1)$ by stripping the common low bit. For the other tuples we claim that their contribution **averaged over $c$** is at most
$$
 l^2 U_l(b)U_{l-1}(j),\qquad b=\lceil t/2\rceil,\quad j=t-b. \tag{4}
$$
It suffices by a union bound to fix two positions, say 1 and 2, of opposite parity.

Write $c=c_0+2^b v$ with $v$ uniform modulo $2^j$. Fix $c_0$ and any tuple of low $b$-bit inputs $x_1,\ldots,x_l$ of equal image $y_0\bmod 2^b$ with $x_1-x_2$ odd. Set $h_i=(F_{c_0}(x_i)-y_0)/2^b$. Since $b\ge j$, the number of lifts of this tuple with common high output $z$ is
$$
 \prod_{i=1}^l f(z+vx_i-h_i),\qquad f(w)=a_j(c_0-b,w).
$$
The normalized contribution of the lifts is its mean over $z,v$. The first two arguments are independent uniform variables $w_1,w_2$ because $x_1-x_2$ is a unit. Each further argument is $\alpha_i w_1+(1-\alpha_i)w_2+\beta_i$. In particular at least one of its two linear coefficients is a unit.

If $l=2$ this mean is 1. Otherwise use the probability measure with density $f(w_1)f(w_2)$ relative to uniform, and apply Hölder's inequality to the $l-2$ remaining factors with exponent $l-2$. Each resulting moment is at most $M_{l-1}(j,c_0-b)$. To check this when $\alpha_i$ is odd, fix $w_2$ and apply Hölder again to
$$
 \mathbb E_{w_1} f(w_1) f(\alpha_i w_1+(1-\alpha_i)w_2+\beta_i)^{l-2}.
$$
The second argument is a permutation of the first variable. The two norms with exponents $l-1$ and $(l-1)/(l-2)$ multiply to $M_{l-1}(j,c_0-b)$. Average with weight $f(w_2)$ of mean 1. If $1-\alpha_i$ is odd, exchange the variables. This proves the claimed lift bound. Summing over the low tuples and dividing by $2^b$ proves (4).

## 3. Vanishing exponential rate

We have $\lambda_1=0$. Given $\lambda_{l-1}=0$, the decomposition just proved yields
$$
 V_l(t)\le 1+l^2\sum_{a=1}^t U_l(\lceil a/2\rceil) U_{l-1}(\lfloor a/2\rfloor).
$$
The definition of the rates implies $\limsup t^{-1}\log V_l(t)\le\lambda_l/2$. Apply (3) along odd $b\to\infty$. This gives $0\le\lambda_l\le\lambda_l/2$, proving $\lambda_l=0$ for every fixed $l$.

Finally $a_t(c,y)^l\le 2^t U_l(t)$, so the upper exponential rate in (1) is at most $1/l$ for every $l$. This proves (1). For $\mathcal H_t$ there are $2^{t-1}$ odd witnesses in total and at most $a_t(c,0)$ witnesses to each residue $c$, which proves the final assertion.

The proof also gives $\max_c\max_y a_t(c,y)\le C_\eta 2^{\eta t}$ for each $\eta>0$. No polynomial bound in $t$ is asserted.
