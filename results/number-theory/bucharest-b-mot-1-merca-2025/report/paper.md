# Partition numbers separated from all powers at once

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-mot-1-merca-2025/report) · Partial result

## Abstract

Let $p(n)$ be the partition function. For fixed $d\geq0$, at least a constant multiple of $\sqrt X/\log X$ integers $n\leq X$ satisfy $|p(n)-m^k|>d$ simultaneously for every integer $m$ and every $k\geq2$. The deduction uses Choi’s result for composite moduli coprime to six. It gives a lower bound for the complementary set without proving finiteness of the close encounters for any fixed exponent.

## Introduction

### The problem

The partition number counts ways to write an integer as a sum without regard to order. For any fixed distance, many partition numbers stay farther than that distance from every perfect power at once. This leaves open whether close encounters with a fixed power occur only finitely often.

### Method

For each allowed displacement, impose a congruence that forces a prime to occur to exponent one in the shifted partition number. Distinct primes make these conditions simultaneous. A single valuation equal to one excludes every exponent greater than one.

## Simultaneous avoidance by congruences

[Merca, Ono and Tsai, Conjecture 1](https://arxiv.org/abs/2501.03754) asks whether, for each fixed $k>1$ and $d\ge0$, only finitely many $n$ have $\Delta_k(n)=\min_{m\in\mathbb Z}|p(n)-m^k|\le d$.

A simultaneous lower bound on the complementary set follows from [Dohoon Choi, Theorem 1.1](https://arxiv.org/pdf/2612.33236#page=2), using the cited preprint's assertion for **composite** moduli prime to 6. For every fixed $d\ge0$,
$$\#\{1\le n\le X:\ \forall k\ge2,\ \Delta_k(n)>d\}\gg_d\sqrt X/\log X.$$
In particular $\limsup_{n\to\infty}\min_{k\ge2}\Delta_k(n)=\infty$.

For each integer $s$ with $|s|\le d$, choose a different prime $\ell_s\ge5$. Use the Chinese remainder theorem with $M=\prod_s\ell_s^2$ and $a\equiv s+\ell_s\bmod\ell_s^2$. By the cited theorem the displayed lower bound applies to $p(n)\equiv a\bmod M$. Each $p(n)-s$ has $\ell_s$-adic valuation exactly one and cannot be any integer power of exponent at least two. This includes negative bases, and the congruence excludes zero. For nonintegral $d$ take its floor.

The failure of this approach to give finiteness is precise. A prescribed residue class gives no upper bound for the count of other classes, and the constant is modulus-dependent. A remaining problem is a uniform estimate for the exceptional classes in a growing sieve. For a hand check at $d=1$, impose residues $4,7,12$ modulo $25,49,121$ for shifts $-1,0,1$ respectively.

## References and supporting material

Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
