# Long spans require a nonzero carry

This note concerns the finite representation question in Erdős 261(ii). It rules out one proposed extension of [the short-span argument](modulus.md). It also gives a test at every span that keeps the carry. The existence of a successful endpoint for every prescribed start is unresolved here.

Let $n\ge2$, $s=H-n\ge1$, and $q$ odd with $0<q<2^s$. For the binary digits $e_i$ put $D(x)=\sum_i i2^i e_i(x)$. The word selects $H-i$ whenever $e_i(q)=1$. Set
$$
 E=Hq-D(q)-n2^s,\qquad d=2^s-q.
$$
Since $q,d-1$ are complementary $s$-bit words and $d$ is odd,
$$
 E=2^{s+1}-Hd+D(d)-2. \tag{1}
$$

## 1. Parity obstruction at every sufficiently deep cut

Write $N=2^m$, $H=N+c$, $m\ge1$. Cut the word $d$ after its low $p$ bits with $m<p\le s$. Write $d=2^p w+z$, $0<z<2^p$. Define
$$
 P=2^{s+1-p}-(H-p)w+D(w),\quad
 A=2^{p-m}P-z,\quad T=D(z)-cz-2.
$$
Using $D(d)=2^p(D(w)+pw)+D(z)$ in (1) gives
$$
 E=NA+T. \tag{2}
$$
**For every candidate word, $A$ is odd.** Indeed $z$ is odd and $p>m$. Hence every exact solution satisfies
$$
 T\equiv N\pmod {2N},\quad |T|\ge N,\quad A=-T/N\ne0. \tag{3}
$$
In particular $T$ has exactly $m$ factors of two. This does not depend on $n$, on the size or sign of $c$, or on how many high blocks there are.

For $p=j=s+1-m$ and $w=1$ the split is precisely the positive branch in the short-span note, with $z=B$. The negative branch also has an odd coefficient. Indeed with $d=2^j-b$, $0<b<2^j$ odd, it gives $A=(j-2-c)2^{j-m}+b$ and $T=cb-D(b)$. Thus when $s\ge2m$ the old requirement $T=A=0$ cannot be used in either branch. Only the sum in (2) should vanish.

### Two checks with exact words

* $n=17$, $H=32$, $m=5$, $j=11$. Take $q=29773$, so $d=2995=2^{11}+947$. The original positive branch gives $T=7776$ and $A=-243$. Here $32(-243)+7776=0$.
* $n=5$, $H=14$, $m=3$, $j=7$. Take $q=395$, so $d=117$. The split in (2) gives $w=0$, $z=117$, $A=11$, $T=-88$. In the original negative branch $b=11$, $A=-5$, $T=40$. Both give the same zero error.

In fact for $n=5$ no endpoint can give separate vanishing in (2) with $p=j$ and $2^m\le 2H$. To see this, start at $r_5=5$, update by $r_k=2r_{k-1}-kb_k$ with $b_k\in\{0,1\}$, retaining $0\le r_k<k+2$. These bounds follow for any finite solution since the entire available tail after $k$ has scaled mass $k+2$ and a finite sum uses strictly less. At levels 6 through 13 the reachable sets are respectively
$$
 \{4\},\ \{1,8\},\ \{2,8\},\ \{4,7\},\
 \{4,8\},\ \{5,8\},\ \{4,10\},\ \{7,8\}.
$$
Hence $H\ge14$. At $H=14,15$ we have $s\ge9$ and $m\le4$. At $H\ge16$, putting $a=\lfloor\log_2 H\rfloor\ge4$ gives $s\ge 2^a-5\ge2(a+1)\ge2m$. In both ranges $j>m$. This is an obstruction to the proposed proof strategy. The example $q=395$ already solves the representation problem for 5.

## 2. Carrying the correct multiple

Use the Euclidean division $T=NC+T_0$, $0\le T_0<N$. The exact conditions are
$$
 T_0=0,\qquad A+C=0. \tag{4}
$$
In particular the carry $C$ in an exact word must be odd. A single exponent at which (4) holds is sufficient. There is no requirement that it hold at every exponent.

There is a way to make the second equation automatic conditional on the first, at every span with $s>m$. Choose $m=\lceil\log_2 H\rceil$, $N=2^m$, and a strict prefix through $H-1$ with $0<r_{H-1}<H$. Append a one. Then
$$
 E=H-2r_{H-1},\qquad |E|<H\le N.
$$
Consequently $N\mid T$ alone gives (4). A prefix satisfying the bound always exists by keeping $1\le r_k\le k$, subtracting $k$ when $2r_{k-1}>k$. For an exhaustive test one can take every prefix with $0<r_k<k+2$ and apply the final bound at $H-1$. This loses no success since a finishing prefix has $r_{H-1}=H/2$.

Let $u=d\bmod N$, so $u$ is odd. As $p>m$, $D(z)\equiv D(u)\pmod N$. Hence the remaining condition is the low-bit equation
$$
 H\equiv (D(u)-2)u^{-1}\pmod N. \tag{5}
$$
This condition uses the low bits from the **same prefix**. Freely varying $u$ could break the error bound.

## 3. Integer block tests of bounded size for arbitrary spans

The following version works with any $s$, even $s\le m$. It can be implemented without storing a large error or the whole integer $q$. Partition the binary word of $q$ from low to high into consecutive blocks of positive widths $l_i\le m$. Put $p_0=0$, $p_{i+1}=p_i+l_i$ and $p_t=s$. Let $v_i$ be the value of block $i$ and $K_i=H-p_i$. Starting at $a_0=0$, require at each block
$$
 2^{l_i}\mid a_i+K_i v_i-D(v_i),\qquad
 a_{i+1}=\frac{a_i+K_i v_i-D(v_i)}{2^{l_i}}. \tag{6}
$$
The final test is $a_t=n$. In fact $2^{p_i}a_i$ is the total contribution of the bits of $q$ below $p_i$ in $Hq-D(q)$. The higher bits contribute multiples of $2^{p_i}$. This proves necessity by induction for exact words and sufficiency at $i=t$.

For any successful divisions with odd $v_0$, the carries satisfy $0<a_i<K_i+2$ for $i\ge1$. Indeed the carry is the scaled sum of a nonempty finite subset of indices greater than $K_i$ and the whole infinite tail has scaled sum $K_i+2$. With $m=\lceil\log_2 H\rceil$, the numerators in (6) are less than $(H+2)2^m$. They have only $O(\log H)$ bits regardless of the span.

For a fixed $H$ one can also meet a forward prefix at any cut $K_i$. Equation (6) gives the necessary and sufficient condition $a_i=r_{K_i}$ for the two pieces to fit. This checks exact equality at arbitrary span. It does not show that one of the tested endpoints will succeed for a prescribed $n$.
