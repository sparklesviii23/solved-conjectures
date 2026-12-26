# Gica's strong additive conjecture

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-13-gica-2024/report) · Proposed proof

## Abstract

For every integer $n>163$ the proposed decomposition $n=a+b$ has $a,b>0$, an even number of prime factors of $ab$ counted with multiplicity, and no prime divisor of $ab$ as large as $n/4$. The proof separates a finite initial range from the argument for large integers. Short representatives of residue classes and the class-number-one theorem control the latter range. The finite calculation also checks the endpoint $163$.

## Introduction

### The problem

Every integer above 163 can be split into two positive summands whose product has an even number of prime factors counted with multiplicity, all smaller than one quarter of the original integer. The argument combines a finite check with a reduction to small fractions and the class-number-one theorem.

### Method

Replacing the number of prime factors by its parity sign gives a multiplicative function. The absence of a suitable split imposes relations on these signs. The size restriction on prime factors limits the representatives that may be used.

## Statement of the problem

For every integer $n>163$ there exist $a,b>0$ with $a+b=n$, $\Omega(ab)$ even, and every prime divisor of $ab$ strictly less than $n/4$. Here $\Omega$ counts prime factors with multiplicity. The argument uses the [source's Theorem 1.2](https://arxiv.org/abs/2401.10930) for composite reduction, and the classical imaginary quadratic class-number-one theorem for the last step. This argument therefore cannot serve as an independent proof of the latter theorem.

## 1. Reduction

[check.py](check.py) verifies the assertion for $164\le n\le12288$ and failure at 163. Suppose $n>12288$ is composite and write $n=uv$ with $u\le v$ and $u$ prime. If $u\ge5$, use the weak theorem to write $v=x+y$ with $\Omega(xy)$ even. Then $ux,uy$ work, since $x,y<v\le n/5$ and $u\le\sqrt n$. If $u=2,3$ and $v$ is composite, write $v=st$ with $2\le s\le t$. It follows that $us\ge4$, $us\le\sqrt{3n}<n/4$ and $t\ge\sqrt{n/3}>3$. Apply the weak theorem to $t$ and scale by $us$. If $v$ is prime, scale the desired prime result for $v>4096$ by $u$. It remains to handle primes $p>4096$.

## 2. A function on residues from short fractions

Assume a prime $p>4096$ fails. Write $\lambda(n)=(-1)^{\Omega(n)}$. Say that a positive integer is small-factor if all its prime factors are $<p/4$. Whenever $U+V=p$ with both integers satisfying this bound, one has $\lambda(U)=-\lambda(V)$.

For $t\in\mathbb F_p^\times$, consider representations
$$t=\sigma a/b,\qquad \sigma=\pm1,\quad 1\le a,b<p/4,\quad ab<p.$$
Assign the value $\sigma\lambda(a)\lambda(b)$. Common factors may be canceled without changing it. Here and below a fraction used as a residue means reduction modulo $p$.

**Consistency.** For coprime $a,b$ with $b\ge4$, choose $1\le d<b$ with $ad\equiv p\bmod b$ and put $c=(p-ad)/b$. Then $0<c<p/b\le p/4$ and $cd<p$. The representation $-\sigma c/d$ has the same value by applying the failure assumption to $ad+bc=p$. Descent reduces to denominators at most three. For two terminal fractions with equal signs the cross-products are each less than $3p/4$, hence congruence forces equality. With opposite signs their sum is a positive multiple of $p$ less than $3p/2$, hence $p$ and the same assumption applies. This proves consistency.

**Existence.** The lattice $x\equiv ty\bmod p$ has determinant $p$. Minkowski's convex body theorem on the diamond $|x|+|y|\le\sqrt{2p}$ supplies a nonzero lattice vector (enlarge the closed diamond and pass to the limit). Neither coordinate can vanish. Thus there is a coprime representation with $a+b\le\sqrt{2p}$, $ab\le p/2$.

Let $F$ be the resulting function. It is odd, $F(n)=\lambda(n)$ on $1\le n<p/4$, and $F(2t)=-F(t)$ by doubling the numerator of the diamond representation. Indeed $2ab<p$ since $p$ is odd.

## 3. Exactness at three

It suffices for each $t$ to find a representation of $s=\pm2^j t$ for some integer $j$ with $ab<p/3$ and $3a<p/4$. Tripling its numerator then proves $F(3s)=-F(s)$, and the laws at $-1,2$ give the same conclusion for $t$.

Start with the diamond representation. If $ab<p/3$ the result follows. If either coordinate is even, halve it, using $ab\le p/2$. In the remaining case $a,b$ are odd and $ab>p/3$. Consequently $b>\sqrt p/(3\sqrt2)>4$. Choose $c,d$ as in the descent. It follows that $c<p/b<3\sqrt{2p}$ and $d<b\le\sqrt{2p}$, so even $3c<p/4$ since $p>4096$. One of $c,d$ is even since $ad+bc=p$ with $a,b,p$ odd. Writing $y=d/b\in(0,1)$ gives
$$\frac{cd}{p}=y\left(1-\frac{ab}{p}y\right)<y(1-y/3)<2/3.$$
Halve the even coordinate of $-\sigma c/d$. This gives the required representation.

## 4. A half-interval law

The claim is $F(x)=\lambda(x)$ whenever $x<p/2$ is small-factor. For $p/4<x<p/3$, use $3x+(p-3x)=p$. The second summand is below $p/4$, and exactness at three proves the claim. For $p/3<x<p/2$, an even $x$ or a multiple of three is immediate by division. Otherwise $x$ is odd and $3\nmid x$. At least one of $p-x,p-2x$ is divisible by three. Call it $p-jx=3v$ with $j=1$ or $2$. Then $0<v<p/4$, so $\lambda(jx)=-\lambda(3v)$, and the same relation holds for $F$ by oddness. The laws at two and three prove the claim.

## 5. From local to global

The argument adapts the subgroup argument of [A Goldbach theorem for the Liouville function, Lemma 4.1 and Proposition 4.2](https://ggeta.com/papers/liouville-goldbach-gpt6-astra.pdf#page=5). Include the details since the half-interval law here has a factor restriction.

The exact multipliers $H=\{c:F(cx)=F(c)F(x)\ \forall x\ne0\}$ form a subgroup containing $-1,2,3$. If proper, let $q$ be its least missing positive integer. Then $q\ge5$ is prime and $q<p/2$ by negation. In fact $q<p/4$, since otherwise $0<|p-3q|<q$ would imply $q\in H$.

Each coset of $H$ has a least positive representative $n<p/2$, necessarily odd. The argument shows $2qn<p$. For $n=1$ this holds. Otherwise $p/n$ is nonintegral. If $2qn>p$ and $p/n<2q-1$, choose the nearest even integer $a$ to $p/n$. Then $2\le a\le2q-2$, so $a\in H$ and $0<|p-an|<n$, impossible by minimality. If $2q-1<p/n<2q$, one of $2q-1,2q+1$ is divisible by three. Choose that number for $a$. Its quotient by three is less than $q$, so $a\in H$. Now $0<|p-an|<2n$ is even, making $|p-an|/2$ a smaller positive representative of the coset, again impossible.

Thus $qn<p/2$ and both $q,n$ are below $p/4$. The half-interval law gives $F(qn)=F(q)F(n)$. This identity propagates throughout $nH$ by exactness of $H$, so $q\in H$, a contradiction.

## 6. Contradiction

The odd multiplicative function $F$ on the cyclic group $\mathbb F_p^\times$ must be the quadratic character. Hence $p\equiv3\bmod4$, and $(\ell/p)=-1$ for every prime $\ell<p/4$. In particular $p\equiv3\bmod8$. For $K=\mathbb Q(\sqrt{-p})$ the discriminant is $-p$. All these primes are inert by quadratic reciprocity and the splitting rule at two. By Minkowski's ideal-class bound every class has an integral ideal of norm at most $(2/\pi)\sqrt p<p/4$. Each prime ideal dividing it is therefore the principal ideal of an inert rational prime. All classes are trivial. The [Baker–Heegner–Stark theorem](https://math.mit.edu/~hao_peng/skyscraper.pdf#page=1666) excludes this for $p>163$. This proves the assertion.

## Checks

Run `python3 -I check.py` here. [check.log](check.log) also records checks of the neighboring-fraction inequalities. Earlier diagonal form coverings leave a residual set of primes. Here the bounded fractions allow the missing character law at three to be obtained without such a covering. A next audit should independently check that every use of a complementary pair respects the strict factor cutoff.

## References and supporting material

Alexandru Gica, *Class numbers, Ono invariants and some interesting primes* (2024), [arXiv:2401.10930](https://arxiv.org/abs/2401.10930).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
