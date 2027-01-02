# A Fourier estimate for binary divided differences

**Abandoned draft.** The displayed estimates (1) and (2) below were goals of this attempt. This fragment ends before a proof and should not be used as evidence for either estimate.

All logarithms are binary. Put $D(x)=\sum_j j2^j e_j(x)$ on nonnegative integers. Each $e_j$ is a binary digit. At precision $t$ all arguments can be reduced modulo $2^t$. We use $e(z)=\exp(2\pi i z)$, uniform averages, and normalized Fourier coefficients. With the notation of [the collision estimates](../collision_moments.md), write
$$
 H_t(c)=2^{-t}\#\{(x,y)\bmod 2^t:x-y\text{ odd},\ D(x)-D(y)\equiv c(x-y)\pmod {2^t}\}.
$$
For $t\ge1$ this has mean $1/2$. We use $H_0=1/2$ in this note. The proposed estimate was
$$
 \boxed{\max_{a\text{ odd}}|\widehat H_t(a)|\le 2^{-t/2+o(t)}.} \tag{1}
$$
In particular for the second moment $S_t(c)$ of the residue counts,
$$
 \boxed{\mathbb E_c|S_t(c)-(1+t/2)|^2\le t^{1+o(1)}.} \tag{2}
$$
The new estimate (1) controls the average of many *consecutive shifts* of the same error. For large frequencies we also use the mean-square estimate from the collision note.

## 1. Removing the upper half of the two inputs

Throughout, divisions by odd numbers inside modular expressions mean multiplication by the inverse, at the needed precision. For $x-y$ odd put
$$
 g(x,y)=\frac{D(x)-D(y)}{x-y}.
$$
Fourier inversion of the defining incidence gives
$$
 \widehat H_t(a)=\mathbb E_{x,y}\mathbf1_{x-y\ \mathrm{odd}} e(-a g(x,y)/2^t).
$$
Take $b=\lceil t/2\rceil$, $v=t-b$. Fix the low $b$ bits $x,y$ of opposite parity with $z=x-y$ and $g=g(x,y)$. For independent high inputs $X,Y$ of length $v$, the lifted quotient is
$$
 g(x+2^bX,y+2^bY)\equiv g+\frac{2^b}{z}
 \big(D(X)-D(Y)+(b-g)(X-Y)\big)\pmod {2^t}.
$$
This follows by multiplication, since $2b\ge t$. The high average factors over the independent bits. The two high inputs give complex conjugates. Taking the absolute value after their average gives
$$
 |\widehat H_t(a)|\le
 \mathbb E_{x,y}\mathbf1_{z\ \mathrm{odd}}
 \prod_{j=1}^{v}\cos^2\left(\frac{\pi a(g-t+j)}{2^j z}\right). \tag{3}
$$
The notation inside each cosine squared uses an integer representative modulo $2^j$. The coefficient $g-t+j$ arises from bit $v-j$ of $X$ or $Y$. We now estimate the positive product, with $a$ odd.

## 2. A translated block

Fix an odd positive block width $r$. In (3) the first $h$ factors depend only on the low $h$ bits of $x,y$. For $h\ge r$ and $h+r\le v$, expose the next $r$ bits $X,Y$, independently uniform. Write $z,g$ for the quotient data from just the low $h$ bits. Modulo $2^{h+r}$ the numerator of factor $j=h+l$, divided by $z$ and multiplied by $a$, becomes
$$
 \frac{a(g-t+h+l)}z+
 2^h\lambda\big(D(X)-D(Y)+(u-l)(X-Y)\big),
 \qquad \lambda=a z^{-2},\quad u=t-2g. \tag{4}
$$
Here the first term uses the unlifted low inputs. Indeed the variation of $g$ contributes $(h-g)(X-Y)$ and that of the reciprocal of $z$ contributes $-(g-t+h+l)(X-Y)$. This calculation gives **$u=t-2g$, independent of $h$**, if the coefficient and the variation are both taken with the signs in (3).

For subsequent use the sign must be checked directly from the high-bit factorization. The coefficient from bit $v-j$ in $D(X)+(b-g)X$ is $t-j-g$. Taking its negative gives $g-t+j$, and variation of the reciprocal has the sign displayed above.
