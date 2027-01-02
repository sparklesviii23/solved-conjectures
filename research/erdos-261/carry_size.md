# The carry needed by an exact word

This extends [the parity obstruction](carries.md). The statements below are necessary conditions. In particular, they rule out a restriction on the carry, without ruling out the representation.

## 1. Complete classification with zero raw carry

Let $n\ge2$, $s=H-n$, $m\ge1$, $N=2^m$, $c=H-N$ and $j=s+1-m\ge1$. Write $d=2^s-q$ for the odd complement parameter of an exact word. Allow any high block $w\ge0$ in $d=2^j w+z$ with $z$ odd and $0<z<2^j$. The raw low part of the error is $T=D(z)-cz-2$. Alternatively one may borrow a block and write $d=2^j(w+1)-b$ with $b=2^j-z$, using $T=cb-D(b)$.

**Theorem.** Without any size hypothesis on $c$ or $j$, the only possibilities for $E=0$ and $T=0$ are the following, all in the positive convention.

* $c=0$, $j2^j=3N$, $d=2^j+3$.
* $c=-2$, $(j+2)2^j=N$, $d=2^j+1$.
* $m=3$, $j=2$, $c=-2$, $d=9$, $n=2$.

Only tuples meeting $n\ge2$, $0<d<2^s$ are included. In particular, one cannot arrange separate vanishing for the start $n=5$ by choosing a more distant power of two.

**Proof.** For odd $x>0$ with highest bit $h$, $D(x)-cx\le0$ if $h\le c$. When $h>c\ge0$ the lower bound is $2^{c+1}-\sum_{i<c}(c-i)2^i=c+2$. For $c<0$ the expression is positive. These bounds and the low bit give the only possibilities for $T=0$ as $c=0,z=3$ or $c=-2,z=1$ or $c=0,b=1$. In all three cases $j\le m$, by oddness of the high coefficient for $j>m$ in [the parity proof](carries.md). Thus $s\le 2m-1$.

For $m\ge5$, $n+1=H-s+1\ge N-2m>2N/3$. By $N2^j-2=Hd-D(d)\ge(n+1)d$, we have $d<3\cdot2^{j-1}$. In the positive convention this forces $w\le1$. If $w=0$ and $T=0$, then $E=N(2^j-z)\ne0$. At $w=1$ the two possibilities give exactly the first two equations in the statement. In the borrowed convention $b=1$ forces $w=0$ by the same strict bound. Then $E=(j-2)2^j+N>0$. For $1\le m\le4$, checking $1\le j\le m$, $0\le w<2^{m-1}$ in the three cases gives exactly $(m,j,c,w,z)=(3,2,-2,2,1),(3,3,0,1,3),(4,2,-2,1,1)$. The finite check is included in [check_carry_size.py](check_carry_size.py). Substitution proves the converse.

Writing $k=m-j$ shows that the two families require $j=3\cdot2^k$ or $j=2^k-2$. Consequently this method with zero raw carry covers at most $O(\log\log X)$ starts through $X$ for $j\ge1$. The all-ones construction at $j=0$ is outside this count.

## 2. A lower bound at every deep cut

Take arbitrary $1\le m<p\le s$, $v=p-m$. Use either convention at width $p$ instead of $j$, with $N=2^m$, $c=H-N$. Write $E=NA+T$. For the positive convention,
$$
 A=2^v\big(2^{s+1-p}-(H-p)w+D(w)\big)-z.
$$
For the borrowed convention,
$$
 A=2^v\big(2^{s+1-p}-(H-p)(w+1)+D(w)-2\big)+b.
$$
In either case $A\equiv q\pmod {2^v}$. The borrowed formula uses $D(2^p-b)=(p-2)2^p+2-D(b)$.

**Theorem.** For every exact word in either convention,
$$
 |A|\ge\frac{2^{p-m}}{H},\qquad |T|\ge\frac{2^p}{H}. \tag{1}
$$

**Proof.** Put $L=2^v$, $u=q\bmod L$, so $0<u<L$ is odd. At the cut just before the last $v$ terms the scaled remainder $r$ satisfies $1\le r\le H-v+1$, since the nonempty suffix uses strictly less than the entire available tail. Therefore
$$
 Hu-D(u)=Lr,\qquad H(L-u)-D(L-u)=L(H-v+2-r)-2.
$$
In particular $Hu\ge L$. If $L-u\ge3$, then $D(L-u)\ge2$ and $H(L-u)\ge L$. Since $A\equiv u\pmod L$, this proves $H|A|\ge L$ except possibly for $L-u=1$ and $H<L$.

In that case $H+2$ is a positive multiple of $L$, so $H=L-2$ (here $H\ge4$ implies $L\ge8$). A violation of (1) would require $A=-1$ by the congruence, hence $T=N$. We show this cannot occur.

In the positive convention $z=1+Lx$ for some $x\ge0$. Substituting into $T=N$ and using $H+2=L$ gives
$$
 D(x)-(c-v)x=1.
$$
In the borrowed convention $b=Lx-1$ for some $x\ge1$. The identity $D(Lx-1)=L(D(x-1)+vx-2)+2$ gives $D(x-1)-(c-v)x=1$. In both cases parity forces $x$ odd, so $D(x-1)=D(x)$. The bounds in Section 1 imply $x=1$ and $c-v=-1$. This requires
$$
 2^m=2^v-v-1.
$$
For $v\ge4$ the right side is strictly between $2^{v-1}$ and $2^v$. For $v=3$ it gives $m=2$, $H=6$, $p=5$, contradicting $p\le H-n$ with $n\ge2$. This handles the exception and proves the first inequality. The second follows from $E=0$.

## 3. Consequence for prescribed starts that are powers of two

Choose $N$ comparable with $H$, for example $H/2\le N\le2H$, and take the original cut $p=s+1-m$. When $s\ge2m$ we have
$$
 |T/N|=|A|\ge\frac{2^{s+1}}{N^2 H}\ge\frac{2^{s-1}}{H^3}. \tag{2}
$$
Now let $n=2^a$. [The successive-block bound](multicarries.md) gives $s\ge (1/2-o(1))a^2/\log_2 a$ for every exact word at all sufficiently large $a$. This implies $s\ge2m$, since $m\le\log_2(n+s)+1$ and $s-2\log_2(n+s)$ increases with $s$ for these starts. Also $2^s/(n+s)^3$ increases with integer $s$ for $n\ge4$. Evaluating (2) at the lower bound on $s$ gives
$$
 \log_2 |A|\ge (1/2-o(1))\,\frac{a^2}{\log_2 a}.
$$
Thus any solution on these starts needs raw carry larger than every fixed power of $n$ once $a$ is sufficiently large. A search bounding this raw carry by a polynomial cannot establish universal existence. The smaller carries in the successive divisions in [the block test](carries.md) use a different normalization and remain bounded by $H+1$.
