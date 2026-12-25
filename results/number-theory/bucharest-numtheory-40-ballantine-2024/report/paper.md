# Log-concavity of the unnormalized partition sums

**Pomirleanu Vlad-Andrei**

Bucharest report 430 · 25 December 2026 · Proposed proof

**Abstract.** For each partition of an integer, products of a fixed number of parts contribute to a total. The question compares three consecutive totals. A bound for the corresponding averages, combined with a bound for the number of partitions, gives the required inequality in the large range. Direct computation covers the remaining cases.

## Question and argument

Let \(E(n,j)=\sum_{\lambda\vdash n} e_j(\lambda)\), and let \(p(n)\) count partitions. [Ballantine, Beck and Merca, Conjecture 4](https://arxiv.org/abs/2408.13346) asks for
\[
 E(n,j)^2\ \ge\ E(n-1,j)E(n+1,j)
\]
for integers \(j=1,n\ge24\), \(j=2,n\ge18\), and \(j\ge3,n\ge1\).

For \(j\ge n\) the left neighbor is zero. For \(1\le j<n,\ n\ge26\), [the proof of Conjecture 5(ii)](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-41-ballantine-2024/report/paper.md) gives
\[
 \frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
 \le \frac{n^2-1}{n^2}\frac{p(n-1)p(n+1)}{p(n)^2}<1
\]
using [DeSalvo and Pak, Log-Concavity of the Partition Function](https://arxiv.org/abs/1310.7982). For the remaining \(n<26,\ j<n\), the elementary generating function recurrence given there suffices. The small exact run below also checks that the two stated exceptional-column thresholds cannot be lowered by one.

Run `python3 -I short.py` and compare [short.log](short.log). The full computational dependency for \(n\ge26\) is listed in [535](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-41-ballantine-2024/report/paper.md), including the proof of the infinite ranges. The finite run alone would leave the unbounded middle range untreated.

## Sources and evidence

[Original question](https://arxiv.org/abs/2408.13346) · [Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[short.log](short.log) · [short.py](short.py)
