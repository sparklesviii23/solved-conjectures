# A simultaneous modulus and size test near powers of two

This partial result classifies a range of starts and spans. All logarithms are binary. Use the notation of [the exact equality](exact.md), with $s=H-n$, $q$ odd in $(0,2^s)$ and $E=Hq-D(q)-n2^s$. For every positive integer $M$, the simultaneous conditions $M\mid E$ and $|E|<M$ are equivalent to $E=0$.

## 1. Endpoint theorem

Let $N=2^m$, $m\ge 10$, $H=N+c$, $s=m+j-1$, $1\le j<2m$, and $n=H-s\ge2$. Assume
$$
 4(|c|+3m)^2\le 2^{\min(m,2m-j)}. \tag{1}
$$
With $M=2^{\min(m,j)}$ the simultaneous conditions are possible exactly in the following two cases.

| Endpoint offset | Required identity | Word |
|---|---|---|
| $c=0$ | $j2^j=3N$ | $q=2^s-2^j-3$ |
| $c=-2$ | $(j+2)2^j=N$ | $q=2^s-2^j-1$ |

In each case the word is unique for that span. Both rows give infinite families. In the first take $j=3\cdot2^k$, $m=j+k$. In the second take $j=2^k-2$, $m=j+k$. Condition (1) holds for all sufficiently large $k$.

### Proof

Set $d=2^s-q$, $B=d-2^j$, $A=|c|+3m$. The complement identity gives
$$
 E=N2^j-2+D(d)-(N+c)d.
$$
For an exact word, $N|B|=|D(d)-2-cd|\le A d$ since $D(d)\le(s-1)d$. Thus
$$
 1\le |B|\le 2A\,2^{j-m}<2^j,
$$
using oddness of $B$ and $A\le\sqrt N/2$. In particular $j\ge 2$ (for $j=1$ the upper bound is below 1).

Now consider **any** word in this narrow band. If $B>0$, disjoint binary addition gives
$$
 E=(j-c)2^j-NB+T,\qquad T=D(B)-cB-2.
$$
If $B=-b<0$, complementing $b-1$ in $j$ bits gives
$$
 E=(j-2-c)2^j+Nb+T,\qquad T=cb-D(b).
$$
The large terms are divisible by $M$. The same modulus bounds the small part since
$$
 |T|\le A|B|+2\le 2A^2 2^{j-m}+2\le M/2+2.
$$
This is strictly below $M$ for $j\ge3$, and $j=2$ is impossible by $|B|\le4/\sqrt N<1$. Hence $M\mid E$ already forces $T=0$ in this band.

For any odd $z>0$ with highest bit $h$, $D(z)-cz\le0$ if $h\le c$. If $h>c\ge0$, then
$$
 D(z)-cz\ge 2^{c+1}-\sum_{i=0}^{c-1}(c-i)2^i=c+2.
$$
For $B>0$ the required value is 2. Positive $c$ is excluded, $c=0$ gives $B=3$, and negative $c$ gives only $B=1,c=-2$ since $D(B)\ge2$ for odd $B\ge3$. For $B=-b<0$ the required value is zero, possible only at $b=1,c=0$ by the same bounds and strict inequality when $h=c>0$ from the low bit. Then $E=(j-2)2^j+N>0$, excluding that branch.

For the two remaining words the full errors are $j2^j-3N$ and $(j+2)2^j-N$. They are multiples of $M$, so the strict size bound gives exactly the identities in the table. Substitution proves sufficiency. Both words are positive odd integers below $2^s$.

## 2. A test given the start first

Choose $m\ge10$, $W\ge0$ integral and $|n-N|\le W$. Put
$$
 L=\lceil\log_2(4(W+6m)^2)\rceil,\qquad L\le m.
$$
Then **all** solutions of span $1\le s\le3m-L-1$ are given by the following list, keeping only entries whose start matches $n$.

* $n=N-m-1$, $s=m-1$, $q=2^s-1$.
* $n=N-m-j+1$, $j2^j=3N$, $s=m+j-1$, first row above.
* $n=N-m-j-1$, $(j+2)2^j=N$, $s=m+j-1$, second row above.

Indeed $|c|\le W+3m$, so for $s\ge m$ condition (1) follows from the span limit. Both row identities require $j\le m$. For $s<m$, even taking all terms requires $H+2\le2^{s+1}$, so $s=m-1$ since $H>N/2$. Now $N-2=Hd-D(d)\ge(H-s+1)d=(n+1)d$. As $n>N/2$, oddness forces $d=1$, giving $H=N-2$ as stated.

For example with $W=m^2$ and sufficiently large $m$, every other start in this window requires span greater than $3m-O(\log m)$. The theorem supplies no upper bound for these starts. When the span grows, the small part in the proof can become larger than the modulus, and the argument no longer forces it to vanish.
