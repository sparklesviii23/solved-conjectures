# Partition numbers separated from all powers at once

**Pomirleanu Vlad-Andrei**

Bucharest report 524 · 25 December 2026 · Partial result

**Abstract.** The partition number counts ways to write an integer as a sum without regard to order. For any fixed distance, many partition numbers stay farther than that distance from every perfect power at once. This leaves open whether close encounters with a fixed power occur only finitely often.

## Question and argument

[Merca, Ono and Tsai, Conjecture 1](https://arxiv.org/abs/2501.03754) asks whether, for each fixed $k>1$ and $d\ge0$, only finitely many $n$ have $\Delta_k(n)=\min_{m\in\mathbb Z}|p(n)-m^k|\le d$.

A simultaneous lower bound on the complementary set follows from [Dohoon Choi, Theorem 1.1](https://arxiv.org/pdf/2612.33236#page=2), using the cited preprint's assertion for **composite** moduli prime to 6. For every fixed $d\ge0$,
$$\#\{1\le n\le X:\ \forall k\ge2,\ \Delta_k(n)>d\}\gg_d\sqrt X/\log X.$$
In particular $\limsup_{n\to\infty}\min_{k\ge2}\Delta_k(n)=\infty$.

For each integer $s$ with $|s|\le d$, choose a different prime $\ell_s\ge5$. Use the Chinese remainder theorem with $M=\prod_s\ell_s^2$ and $a\equiv s+\ell_s\bmod\ell_s^2$. By the cited theorem the displayed lower bound applies to $p(n)\equiv a\bmod M$. Each $p(n)-s$ has $\ell_s$-adic valuation exactly one and cannot be any integer power of exponent at least two. This includes negative bases, and the congruence excludes zero. For nonintegral $d$ take its floor.

The failure of this approach to give finiteness is precise. A prescribed residue class gives no upper bound for the count of other classes, and the constant is modulus-dependent. The next test is a uniform estimate for the exceptional classes in a growing sieve. For a hand check at $d=1$, impose residues $4,7,12$ modulo $25,49,121$ for shifts $-1,0,1$ respectively.

## Sources and evidence

[Original question](https://arxiv.org/abs/2501.03754) · [Problem statement](../problem.md) · [Earlier material](../answer.md)
