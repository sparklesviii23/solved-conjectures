# 604 · OEIS A344640 - Antidiagonal sums of poly-Cauchy permutations

**Status** · Proved for the full sequence

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Lean](Proof.lean) · [Exact checker](verify.py) · [Verification log](verification.txt)

For the number $P(m,k)$ of $(m,k)$-poly-Cauchy permutations, define $a_n=\sum_{k=0}^nP(n-k,k)$. Then

$$
\frac{a_n}{n!}=1+\frac{1+H_{n-1}}n+O\!\left(\frac{(1+\log n)^2}{n^2}\right).
$$

In particular, $a_n\sim n!$. An explicit bound valid for every positive integer $s$ is

$$
n\ge32(s^2+s)\quad\Longrightarrow\quad n!\le a_n,\qquad s a_n\le(s+1)n!.
$$

## Prior work

Vaclav Kotesovec, 26 May 2021, [OEIS A344640, Formula](https://oeis.org/A344640), conjectured $a(n)\sim n!$. Stefano Spezia introduced the sequence as the antidiagonal sums of [A344639](https://oeis.org/A344639).

Beáta Bényi and José Luis Ramírez, [Poly-Cauchy numbers – the combinatorics behind](https://arxiv.org/abs/2105.04791v1), Definition 1 and Theorem 5, give the underlying permutation model and the count by cycles.

The [October 2026 ProveIt report](https://github.com/VladimirReshetnikov/ProveIt/blob/94c980c0da840398294a78096fc78021a4150b37/SetTheory/Cardinals/docs/reports/generating-functions-and-asymptotics/oeis-sequence-asymptotics/a192563-factorial-stirling-products/README.md) treats the diagonal and a range of positive aspect ratios. It explicitly excludes the antidiagonal sums. Here the leading term occurs at the endpoint $k=0$.

The search covered the [archived conjecture](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A344/A344640.seq#L8), [revision history](https://oeis.org/history?seq=A344640), public GitHub repositories, code, commits, issues and pull requests, arXiv, Zenodo, Palomar and World Research State. Searches used A344640, A344639 and terms for poly-Cauchy asymptotics and antidiagonal sums. No earlier proof was located. Public indexing is incomplete and independent review is pending.

## Proof

Let $C_m$ count cycles in a uniform permutation of $m$ labels. A permutation in canonical cycle notation has $C_m+1$ gaps. Each of the $k$ new labels chooses one gap independently, and labels in the same gap occur in increasing order. Thus $P(m,k)=m!\,\mathbb E(1+C_m)^k$.

The cycle polynomial gives $\mathbb E(1+u)^{C_m}=\prod_{i=1}^{m}(1+u/i)$. In particular $\mathbb E C_m=H_m$. Comparing coefficients with $\exp(H_m u)$ bounds every fixed moment of $1+C_m$ of order $r$ by $O_r((1+H_m)^r)$.

For $1\le r\le k$ and $m=n-k$, bound $k-r$ factors of $1+C_m$ by $m+1$. The last $k-r$ factors of $n!/(n-k)!$ are at least $m+1$. Consequently

$$
\frac{P(n-k,k)}{n!}\le\frac{(n-r)!}{n!}\,\mathbb E(1+C_{n-k})^r.
$$

Use $r=k$ for $k=2,3$ and $r=4$ for the remaining $k\ge4$. The combined contribution from $k\ge4$ is $O((1+\log n)^4/n^3)$. The entries for $k=0,1$ are $n!$ and $(n-1)!(1+H_{n-1})$. This gives the stated expansion.

## Verification

Run `bash verify.sh` with Python 3.10 or later and Elan. The Lean proof uses the cycle-insertion recurrence and proves the explicit integer bound for every $n,s$ in its domain. The paper derives the recurrence from the counting formula and proves the sharper expansion.

The independent checker applies the defining conditions to 409,113 permutations with choices of color cutoff through size eight. It compares cycle polynomials against the array recurrence of Bényi and Ramírez, Theorem 15, for all 8,385 entries with $m+k\le128$, and checks all 24 listed terms of A344640.

A separate calculation reconstructs the [extended table](https://oeis.org/A344640/b344640.txt) through $n=448$. Let $c(n,j)$ denote the unsigned Stirling number of the first kind. Grouping by the number $j$ of cycles gives

$$
D(n,j)=\sum_{m=j}^{n} c(m,j)(j+1)^{n-m}
      =c(n,j)+(j+1)D(n-1,j),\qquad a_n=\sum_{j=0}^n D(n,j),
$$

with $D(-1,j)=0$. The checker compares the SHA-256 digest of the 449 reconstructed lines with the digest of the OEIS file retrieved on 31 December 2026. Verification requires no network access.
