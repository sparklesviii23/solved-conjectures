# Odd and distinct triple products

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-39-ballantine-2024/report) · Proposed proof

## Abstract

Form the image of a partition by taking products of triples of distinct part positions. Write $o_3(n)$ and $d_3(n)$ for the numbers of images from odd and distinct partitions of $n$, respectively. The proposed inequality is $o_3(n)\geq d_3(n)$ for $n\geq21$. Two unit parts permit recovery of the original odd partition. Counting the excluded cases and controlling collisions give the comparison outside a finite initial range.

## Introduction

### The problem

Requiring three factors to be distinct prevents the usual trick of multiplying by two copies of one. The argument counts products lost through collisions and checks the small cases separately. This gives the proposed comparison for every integer from 21 onward.

### Method

Counting the inputs alone would overlook collisions between their images. The recovery step proves injectivity on a useful subfamily. The remaining estimates compare its size with the number of possible distinct-part images.

## Statement of the problem

[Ballantine, Beck and Merca, §4, Conjecture 1(ii)](https://arxiv.org/abs/2408.13346).
For every integer $n\ge21$, $o_3(n)\ge d_3(n)$. This completes the part left over after the earlier proof for pairs. The argument counts nonempty image partitions throughout. Including the empty image on both sides changes neither inequality.

## Two ones

Write $q(n)$ for the number of partitions into distinct parts. By Euler's product identity this also counts partitions into odd parts. Append two ones to each odd partition of $n-2$. The multiset of products of triples determines the resulting input among these inputs. Indeed, the number of occurrences of 1 in the image is $\binom h3$, strictly increasing for integers $h\ge2$, where $h$ counts the ones. For $a=2,3,\ldots,n$, subtract from the multiplicity of $a$ the contributions of triples of parts all smaller than $a$, already known. What remains is exactly $\binom h2$ times the multiplicity of $a$. Thus
$$o_3(n)\ge q(n-2).$$
This avoids any general injectivity assumption.

## Counting excluded inputs

For a distinct image from at least four parts, the input must have distinct parts. Otherwise two equal parts, together with a common pair of other indices, give equal products. Inputs of length three may have repeats. Their extra number beyond distinct inputs is at most $\lfloor(n-1)/2\rfloor$, by writing them as $(a,a,n-2a)$. This is offset by discarding all two-part distinct inputs, of which there are exactly that many.

Let $B$ be the family of subsets of $[1,12]$ containing two different pairs with equal product. The pairs are disjoint by cancellation. Each such subset combined with any **nonempty** distinct partition using only parts above 12 gives a forbidden input, by adjoining a common fifth part to both pairs. Write $b(n)$ for the number of these inputs of sum $n$. The split at 12 is unique. Hence
$$ d_3(n)\le q(n)-1-b(n). $$
The certificate counts $|B|=1756$ and verifies $q(n-2)+b(n)\ge q(n)$ for $75\le n\le4174$ by multiplying the small-subset polynomial by $\prod_{j>12}(1+x^j)-1$.

## Uniform bound

Let $t(u)$ count distinct partitions with every part above 12. It is nondecreasing for $u\ge13$, by increasing the largest part. For $n\ge4174$, all the tail arguments below exceed 12. Since subsets have sum at most 78,
$$b(n)\ge1756\,t(n-78),\qquad q(n-78)\le4096\,t(n-78).$$
By [Dong and Ji, proof of Conjecture 1.1, p. 25](https://arxiv.org/pdf/2303.05243#page=25), $q$ is log-concave from 33. The certificate checks $q(4097)/q(4096)\le 51/50=:R$. Successive ratios past this point are therefore at most $R$. Hence
$$\frac{q(n-2)+b(n)}{q(n)}
\ge R^{-2}+\frac{1756}{4096}R^{-78}>1.$$
The last comparison uses integer arithmetic.

## Verification in the finite range

For $21\le n\le74$ the certificate counts length-three outputs as a set, then upper-bounds all longer distinct images by enumerating the distinct inputs with no repeated triple product. When $q(n-2)$ is insufficient it directly counts odd images, stored as multiplicity tables. Tables of different lengths cannot coincide since $\binom\ell3$ strictly increases for $\ell\ge3$. At $n=22$ the upper and lower bounds are 81 and 83. See [check.py](check.py) and [check.log](check.log). Run `python3 -I check.py` here.

The failed approach was to assume injectivity on arbitrary triples. [Hadelyn et al.](https://arxiv.org/abs/2606.00420) give length-six collisions. An independent next check is to enumerate both image sets through 45, replacing the upper bound by an exact count.

## References and supporting material

Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
