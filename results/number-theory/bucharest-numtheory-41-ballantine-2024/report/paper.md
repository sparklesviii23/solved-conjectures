# Log-concavity after normalization

**Pomirleanu Vlad-Andrei**

Bucharest report 535 · 25 December 2026 · Proposed proof

**Abstract.** For each partition, multiply the parts in every possible selection of a fixed size and add the products. The report studies how the resulting averages change between neighboring integers. Analytic estimates handle large indices, and interval arithmetic checks the remaining finite ranges.

## Claim and scope

For every integer \(j\ge1\) let \(E(n,j)=\sum_{\lambda\vdash n}e_j(\lambda)\), with a separate variable for each part occurrence and \(e_j=0\) if there are fewer than \(j\) parts. Write \(p(n)\) for the number of partitions, including \(p(0)=1\). In [Ballantine, Beck and Merca, Conjecture 5](https://arxiv.org/abs/2408.13346) both inequalities hold on their domains:

* \(E(n,j)/p(n)\) is log-concave at all integers \(n\ge1\).
* \(E(n,j)/(np(n))\) is log-concave at all integers \(n\ge2\).

In the second assertion the printed \(n=1\) would evaluate a ratio \(0/0\). If a value at zero is wanted, extend by 1 for \(j=1\) and 0 otherwise. This also gives log-concavity at 1. The arguments do not use any assumption about a quotient at zero.

The first assertion follows from the second at \(n\ge2\), since \(n^2>n^2-1\). At \(n=1\) the left neighbor of the first sequence vanishes. For \(j=1\), \(E(n,1)=np(n)\) and for \(j\ge n\) the left neighbor vanishes. For \(2\le j<n\) all three terms are positive. The argument proves the strict inequality
\[
  Z(n,j)=\frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
       \frac{p(n)^2}{p(n-1)p(n+1)}\,\frac{n^2}{n^2-1}<1.       \tag{*}
\]
The following notes together constitute a proof proposal, including its computational parts. No estimate for fixed \(j\) is used with a threshold left implicit.

| Cases | Proof |
|---|---|
| \(n\le8000,\ 2\le j<n\) | [finite.c](finite.c) with the argument below |
| \(n\ge8000,\ n/5\le j<n\) | [Binomial mixture](large.md) |
| \(n\ge8000,\ 16\le j\le n/5\) | [Fourier inversion](fourier.md), including the [uniform cycle estimate](cycles.md) |
| \(8000\le n\le25600,\ 2\le j\le15\) | [columns.c](columns.c) |
| \(n\ge25600,\ 2\le j\le15\) | [Collision bound and additional Fourier check](deficit.md) |

The estimates for the Fourier step use [Rademacher's series](https://isa-afp.org/entries/Rademacher_Series.html) and the [Dedekind eta transformation](https://mathworld.wolfram.com/DedekindEtaFunction.html). The same proof gives [Conjecture 4](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-40-ballantine-2024/report/paper.md).

## The two finite certificates

Multiply \(\prod_{k\ge1}(1-(1+ky)q^k)^{-1}\) one factor at a time through the highest required row, storing the coefficient of \(q^n y^j\). To introduce \(k\), add \(E(n-k,j)+k E(n-k,j-1)\) to the current entry, with \(n\) increasing. This uses the already updated lower row, allowing arbitrarily many copies of \(k\). Negative indices have value zero. Initially only the entry \((0,0)\) is 1.

[columns.c](columns.c) uses this recurrence without rescaling and [finite.c](finite.c) uses five bands to keep the entries within range. In one band, define
\[
       G_n=\lfloor an/128\rfloor,\quad F_j=\operatorname{trunc}(bj/128),
       \qquad f_{n,j}=2^{-G_n-F_j}E(n,j).
\]
Here \(a>0,\ b\) may have either sign, and truncation is toward zero. The two multipliers for \(f_{n-k,j}\) and \(f_{n-k,j-1}\) are
\[
        2^{G_{n-k}-G_n},\qquad k\, 2^{F_{j-1}-F_j}\,2^{G_{n-k}-G_n}.
\]
The negative row exponent is \(-\lfloor ka/128\rfloor-i\) with \(i=0\) or 1. When \(\lfloor ka/128\rfloor>1000\), the program encloses the row factor between 0 and \(2^{-1000-i}\). Otherwise both multipliers are exact, since the column correction lies between \(-8\) and 8, \(k\le8001\) and the significands are small integers. In either case all operations preserve positivity.

The columns used form \(0\le j\le J\), restricted by \(n-j\le D\). Each predecessor has column at most \(j\) and row minus column at most \(n-j\). Thus the truncation is closed, no \(k>D+1\) can contribute, and \(j>n-k+1\) contributes nothing. In a band \(\mathrm{low}\cdot n\le100j<\mathrm{high}\cdot n\), one has \(J=\lfloor(8000\cdot\mathrm{high}-1)/100\rfloor,\ D=8001-80\cdot\mathrm{low}\). This encompasses both neighbors. The program checks these bounds and requires the count of all interior pairs over its consecutive bands.

Both programs use strict IEEE binary64 with rounding upward and store an upper endpoint and the **negative of the lower endpoint**. With the positive multipliers, directed addition and multiplication enclose the exact result. The lower update for a factor bounded below by zero simply adds zero. Rounding direction is checked and the scaled program also checks gradual underflow. The upper endpoint of \(Z\) is computed by positive ratios with upper numerators and positive lower denominators. In [finite.c](finite.c) the product for the two \(E\) ratios is rescaled by \(2^{G_{n-1}+G_{n+1}-2G_n}\), and \(p(n)\) is computed separately with no rescaling. Every strict comparison uses the unrounded binary result of these directed bounds, independent of the diagnostic printed digits. A failed bound or assertion invalidates the run.

[finite.log](finite.log) records **31,988,001** interior pairs. [columns.log](columns.log) records **246,414** checks, including the shared boundary at \(n=8000\).

## Verification and scope

Run the following from the directory of this note with Clang supporting strict floating-point arithmetic, Python 3, MPFR and GMP. Adjust the two search paths for a non-Homebrew install. Do not define NDEBUG.

~~~sh
set -e
cc -O3 -ffp-model=strict finite.c -lm -o /tmp/bc_finite
/tmp/bc_finite
cc -O3 -ffp-model=strict columns.c -lm -o /tmp/bc_columns
/tmp/bc_columns
python3 -I deficit.py
for test in cycles margin large
do
  c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib "$test.cpp" -lmpfr -lgmp -o "/tmp/bc_$test"
  "/tmp/bc_$test"
done
~~~

An earlier single rescaling of the finite triangle gave an inconclusive enclosure. A fixed-\(j\) collision estimate alone also loses uniformity as \(j\) grows. The present argument uses the one-part mixture for high \(j/n\) and a conditional variance estimate for the central Fourier integral, including when \(j\) is proportional to \(\sqrt n\). It is a computer-assisted proof proposal. The main independent review priorities are the one-cycle analytic tail bounds, the conditioning step in the Fourier estimate and signs in all directed comparisons.

## Sources and evidence

[Original question](https://arxiv.org/abs/2408.13346) · [Problem statement](../problem.md) · [Earlier material](../proof.md)

[columns.c](columns.c) · [columns.log](columns.log) · [cycles.cpp](cycles.cpp) · [cycles.log](cycles.log) · [cycles.md](cycles.md) · [deficit.log](deficit.log) · [deficit.md](deficit.md) · [deficit.py](deficit.py) · [finite.c](finite.c) · [finite.log](finite.log) · [fourier.md](fourier.md) · [interval.hpp](interval.hpp) · [large.cpp](large.cpp) · [large.log](large.log) · [large.md](large.md) · [margin.cpp](margin.cpp) · [margin.log](margin.log)
