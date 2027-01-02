# A lower bound for the number of admissible terminal residues

Write $D(x)=\sum_j j2^j e_j(x)$. For an odd input $x$ put $h_t(x)=D(x)/x\bmod 2^t$, and use
$$
 b_t(c)=\#\{x\bmod 2^t:x\text{ odd},\ h_t(x)=c\},\qquad
 \mathcal H_t=\{c:b_t(c)>0\}.
$$
Every member of $\mathcal H_t$ occurs at the end of actual representations of arbitrarily long span, with the start free to vary, by [the exact constructions](local_exact.md). This set records the endpoint modulo $2^t$. It does not impose the full starting equation.

**Theorem.** For some absolute $\alpha>0$,
$$
 B_t:=\mathbb E_c b_t(c)^2=t/4+O(t^{1-\alpha}),\qquad
 |\mathcal H_t|\ge (1-o(1))2^t/t. \tag{1}
$$
This strengthens the $2^{t-o(t)}$ lower bound from [the fiber theorem](fibers.md). The proof uses [the pair estimates](collision_moments.md) and [the dilation estimate](dilation.md). Averages use uniform residues at any sufficient depth. Each $b_t$ has mean $1/2$ and $\|b_t\|_\infty\le 2^{o(t)}$ by the fiber theorem. Also for $1\le s\le t$ the conditional mean of $b_t$ at fixed $c\bmod 2^s$ is $b_s$, by counting lifts of the input.

## 1. Pairs classified by their first different bit

For $1\le i<t$ let
$$
 C_{t,i}=2^{-t}\#\{(x,y)\bmod 2^t:x,y\text{ odd},\ h_t(x)=h_t(y),\ \nu_2(x-y)=i\}.
$$
Thus $B_t=1/2+\sum_{i<t,\ i\ge1} C_{t,i}$. We show uniformly that
$$
 C_{t,i}=\mathbb E_c b_i(c) H_{\min(i,t-i)}(c-i)+O(2^{-\beta i}) \tag{2}
$$
for some $\beta>0$. Here $H_j(u)$ is the mean over $X$ of $Z_j(u,X)$, where $Z_j$ counts the opposite-parity partners $Y$ satisfying $F_u(X)=F_u(Y)\bmod 2^j$ with $F_u(X)=D(X)-uX$.

Set $j=t-i$, and write $x=z+2^i X$, $y=z+2^iY$, $z$ odd with $0<z<2^i$. For $c=h_t(z+2^iX)$ the condition on $Y$ is exactly the one counted by $Z_j(c-i,X)$, since $F_c(x)$ already vanishes. Therefore
$$
 C_{t,i}=2^{-i}\sum_{z\ \mathrm{odd}}\mathbb E_X Z_j(h_t(z+2^iX)-i,X). \tag{3}
$$
For $j\le i$ the offset modulo $2^j$ is fixed by $z$. This proves (2) exactly in this range. Also $C_{t,1}=0$ for every $t\ge2$, because $h_2(1)=0$ and $h_2(3)=2$. The main term in (2) vanishes for $i=1$ since $b_1$ is supported on even offsets and $H_1$ vanishes on odd offsets.

## 2. A short extension past twice the common length

We bound the increment $C_{i+j,i}-C_{i+j-1,i}$ for $i<j\le(1+1/20)i$. In (3) the difference is exactly $Z_j-Z_{j-1}$ at the larger precision, since the quotient reduces correctly. Put $d=j-i$ and $v=\lfloor j/2\rfloor$. The offset at depth $j$ depends only on $z$ and the low $d$ bits of $X$, and $d\le j-v$. Thus we may average the top $v$ input bits first. Define
$$
 L(u,X_0)=\left|\mathbb E_W (Z_j-Z_{j-1})(u,X_0+2^{j-v}W)\right|.
$$
Here $X_0$ has $j-v$ bits and $W$ has $v$. By [the high-bit estimate (6)](collision_moments.md) and Cauchy–Schwarz,
$$
 \mathbb E_{u,X_0} L(u,X_0)\le 2^{o(j)}(3/4)^{(v-1)/2}.
$$
For each $z$ sum this nonnegative function over all $2^d$ possible lifts of $h_i(z)-i$, instead of taking the particular lift specified by $X_0$. After averaging over $z$ the absolute increment is bounded by
$$
 2^d\|b_i\|_\infty\mathbb E_{u,X_0}L(u,X_0).
$$
This decays exponentially in $i$, since $d\le i/20$ and $\tfrac14\log_2(4/3)>1/20$.

## 3. Longer extensions

For $t>(2+1/20)i$ let $b=\lceil t/2\rceil$, $v=t-b$. For all sufficiently large $t$ we have $i\le0.99v$. Split the offset as $c=c_0+2^b w$. Fix $c_0$ and two odd roots $x,y$ at depth $b$ with $\nu_2(x-y)=i$. For $z=x,y$ write $p_z=F_{c_0}(z)/2^b$. Because $v\le b$, the number of lifts of $z$ at offset $c$ is
$$
 a_v(c_0-b,wz-p_z),
$$
using the residue counts of [the fiber theorem](fibers.md). The lift does not change $i$. At depth $t-1$ replace $v$ by $v-1$, averaging over the same $w$ by projecting.

Both affine arguments are bijections in $w$. Changing variables to $wx-p_x$ makes the second argument an affine function with odd multiplier $\lambda=y/x\bmod 2^v$. Fourier expansion of the mean product over $w$ shows that its change from depth $v-1$ to $v$ contains **only odd frequencies**. Indeed the even-frequency terms equal the lower-depth expansion, since the residue counts average on the two lifts to the preceding count. In absolute value the change is at most
$$
 \sum_{a\ \mathrm{odd}\bmod 2^v}
 \sqrt{w_v(c_0-b-v,a)\,w_v(c_0-b-v,\lambda a)}
$$
in the notation of [the dilation estimate](dilation.md). The translation in the second argument contributes only phases of modulus one. Here $i\ge2$, so $\lambda\equiv1\pmod4$ and $\nu_2(\lambda-1)=i$.

There are at most $\|b_b\|_\infty^2=2^{o(t)}$ low pairs for each $c_0$. The dilation estimate permits the maximum over such multipliers before averaging the uniform offset $c_0-b-v\bmod 2^v$. Hence $|C_{t,i}-C_{t-1,i}|\ll 2^{-\kappa t}$ in this range for some $\kappa>0$. Combining with Section 2 and summing the errors from $2i$ onward proves (2), with bounded small depths absorbed into the constant.

## 4. Averaging over the first difference

Put $H_0=1/2$ and $G_s=H_s-H_{s-1}$. These have mean zero for $s\ge1$. By [estimate (4) for the collision moments](collision_moments.md), $\|G_s\|_2\ll2^{-\rho s}$ for some $\rho>0$. For $s\le i$ the projection of $b_i$ to depth $s$ is $b_s$. Summing (2) therefore gives
$$
 B_t=\tfrac12+\tfrac14(t-1)+O(1)
 +\sum_{1\le s\le t/2}\sum_{i=s}^{t-s}\mathbb E_c b_s(c)G_s(c-i). \tag{4}
$$
For each $s$ the summand as a function of $i$ has period $2^s$ and mean zero. Its absolute value is at most $\|b_s\|_2\|G_s\|_2\ll2^{-\rho' s}$ for a fixed $0<\rho'<\min(1,\rho)$, using subexponential growth of $b_s$. Cancel the complete periods. The total error is
$$
 \ll 1+\sum_{s\ge1}\min(2^s,t)2^{-\rho' s}\ll t^{1-\rho'}.
$$
This proves the second moment in (1). By Cauchy–Schwarz, $1/4=(\mathbb E b_t)^2\le (|\mathcal H_t|/2^t)B_t$, which proves the lower bound.

In particular the low-bit equation alone leaves at least about $2^t/t$ candidate endpoint classes at precision $t$. A proof for one prescribed start needs to connect a candidate to its actual prefix.
