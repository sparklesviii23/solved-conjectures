# A uniform drop in the Z-game exponent triangle

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report) · Proposed proof

## Abstract

In the triangle generated from the positive integers by $Z(a,b)=ab/\gcd(a,b)^2$, each prime exponent evolves by absolute differences. A uniform estimate controls the greatest surviving exponent in a triangular region in terms of the initial valuations. For each prime $p$ the relevant drop occurs before the next possible multiple of the corresponding power of $p$ reaches the edge. The proposed induction gives squarefreeness of every western entry.

## Introduction

### The problem

In the Z-game, two neighboring numbers are combined by cancelling their shared prime factors. Tracking one prime at a time turns the rule into absolute differences of exponents. A uniform bound on how quickly large exponents disappear explains why no square of a prime survives at the left edge.

### Method

The backward cone records every initial entry that can influence a cell. An exponent equal to the maximum of the cone restricts all intermediate rows. A lower valuation inside the cone then forces a drop before another large multiple can interfere.

## Statement of the problem

This proves the squarefree-edge assertion for **every** row in [Cobeli, Prunescu and Zaharescu, Conjecture 2](https://arxiv.org/abs/1511.04315). The same estimate proves their Conjectures 1 and 3, with the separate deductions in [490](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-1-cobeli-2015/report/paper.md) and [415](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-3-cobeli-2015/report/paper.md).

Use time zero for the row of positive integers. Since \(Z(a,b)=ab/\gcd(a,b)^2\), for each prime \(p\) the exponent array satisfies
\[
 A_0(k)=v_p(k),\qquad A_{t+1}(k)=|A_t(k)-A_t(k+1)|,\quad k\ge1.
\]
Write \(M_t(k)=\max_{k\le i\le k+t}v_p(i)\). In particular the row denoted \(W(m)\) in the source has \(p\)-exponent \(A_{m-1}(1)\).

**Uniform estimate.** For every prime \(p\) and every \(j\ge2\) there is an integer \(T_j=T_j(p)\le p^j-2\) such that, for all \(k\ge1\),
\[
             A_{T_j}(k)\ \le\ \max\{1,M_{T_j}(k)-j+1\}.            \tag{1}
\]
The important point is that this lowers *all* higher maxima as well as ruling out exponents at least two when the initial maximum is at most \(j\).

## Two elementary facts

1. If all entries of a finite row belong to \([0,B]\), with \(B>0\), its apex under absolute differences can equal \(B\) only if the entire initial row belongs to \(\{0,B\}\). Indeed, work backwards. A row using only 0 and \(B\) and containing \(B\) forces the same property in the preceding row. One difference \(B\) fixes its two parents to 0 and \(B\) in some order. A neighboring difference is 0 or \(B\), so the conclusion propagates in both directions. All intervening rows remain bounded by \(B\). In particular, for integral entries and \(B\ge2\), a single 1 forces the apex to be at most \(B-1\).
2. Modulo two the update is addition. If \(S(t)\) is the set of binary submasks of \(t\), that is, all sums of subsets of its distinct binary powers, then
\[
              A_t(k)\equiv\sum_{d\in S(t)}v_p(k+d)\pmod 2 .
\]
This follows by expanding \((1+X)^t\) over \(\mathbb F_2\). For a power of two only the two endpoints occur. Reversing any input interval preserves its apex.

## Odd primes — the induction step

The base \(j=2\) holds for every \(T_2\ge2p-1\). Any \(2p\) consecutive integers contain two consecutive multiples of \(p\), at least one of which has valuation exactly one. Apply fact 1 with \(B=M_{T_2}(k)\) when \(B\ge2\), and use nonincrease otherwise.

Suppose (1) holds at \(j\), put \(t=T_j\), \(t'=T_{j+1}\), and assume
\[
       t'\le p^{j+1}-2,\qquad t'\ge 2t+2h-1                        \tag{2}
\]
for a positive integer \(h\) such that for every multiple \(m\) of \(p^{j+1}\), the two intervals
\[
                    [m+h,m+h+t],\qquad [m-h-t,m-h]                \tag{3}
\]
have odd apex. Only intervals contained in the positive inputs are needed.

For the length \(t'+1\) window \([k,k+t']\) let \(H=M_{t'}(k)\). Every time-\(t\) entry within this triangle is at most \(\max(1,H-j+1)\) by (1). When \(H\le j\) the result follows. Otherwise the window contains exactly one multiple \(m\) of \(p^{j+1}\), by the upper bound in (2). One side of \(m\) inside the window has length at least \(\lceil t'/2\rceil\ge t+h\). Thus at least one of the intervals (3) fits. It does not contain \(m\), so its initial maximum is at most \(j\). Induction bounds its apex by 1, and oddness forces 1. Fact 1 now applies to the time-\(t\) row within this triangle with \(B=H-j+1\ge2\). This gives \(A_{t'}(k)\le H-j\), as desired.

It remains to supply the times and the odd apices. Because \(t+h<p^{j+1}\), for all offsets in (3) one has \(v_p(m\pm u)=v_p(u)\). It suffices to find \(h\) with
\[
                         \sum_{d\in S(t)}v_p(h+d)\text{ odd}.     \tag{4}
\]

* For \(p\ge5\), let \(T_2\) be the least power of two at least \(2p-1\), and \(T_{j+1}=4T_j\). Then \(T_2<4p-2\le p^2-2\), and the upper bound in (2) propagates since \(4<p\). Use \(h=p\). Now \(S(t)=\{0,t\}\), and \(v_p(p)=1,\ v_p(p+t)=0\), while \(4t\ge2t+2p-1\).
* For \(p=3\), take
\[
                 T_2=5,\quad T_3=12,\quad T_4=32,\qquad
                 T_{j+3}=16T_j\quad(j\ge2).
\]
The successive ratios are \(12/5,8/3,5/2\), periodically. Each is less than 3, so \(T_j\le 3^j-2\). At \(t=5\) use \(h=1\), giving the offsets \(1,2,5,6\). At \(t=12\) use \(h=2\), giving \(2,6,10,14\). In both lists only 6 contributes, and the next time satisfies (2).
For \(t\ge32\), \(t'-2t\ge(2/5)t\ge11\), so any \(1\le h\le6\) suffices for (2). Each \(t\) has at most two nonzero binary digits. If there is one, \(0,t\) have different residues modulo 3. If there are two, write \(t=u+v\) with distinct powers of two. The residues of \(0,u,v,u+v\) modulo 3 have multiplicities \(2,1,1\), since \(u,v\) are units. In either case choose a residue represented by exactly one \(d\in S(t)\). Among \(1,\ldots,6\) two choices of \(h\) make \(h+d\) divisible by 3. They differ by 3 and cannot both give a multiple of 9. Choose one giving valuation one. No other offset contributes to (4).

This proves (1) for every odd prime.

## The dyadic case

For \(p=2\) use \(T_j=2^{j-1}\). Here is a direct version of the dyadic slice calculation in the source. For every power of two \(t\), including 1,
\[
 A_t(k)=
 \begin{cases}
 0,&t\nmid k,\\
 |v_2(q)-v_2(q+1)|,&k=tq.
 \end{cases}                                                       \tag{5}
\]
The base is the one-step rule. Starting with (5), take another \(t\) steps. In a length \(t+1\) window starting off the grid there is only one possible nonzero pulse, strictly interior. A single pulse of height \(a\) evolves as \(a\) times Pascal's triangle modulo two, so the apex is zero. On the grid only the endpoints can contribute, and the apex is their absolute difference, since they first meet in the last step. At \(k=tq\) the two endpoint heights coincide for \(q\) odd. For \(q=2r\) they are \(1+v_2(r),1+v_2(r+1)\), giving (5) at \(2t\). This proves the formula. Its nonzero case is \(\max(v_2(k),v_2(k+t))-(j-1)\) for \(t=T_j\), proving (1).

## The western edge

A cell of exponent at least two has a parent of at least its value. Following such parents from a hypothetical \(A_{m-1}(1)\ge2\) reaches an initial integer \(s\le m\) of valuation \(g\ge2\). The path lasts \(m-1\ge s-1\ge p^g-1\) steps. At time \(T_g\) its dependence window contains \(s\), and has length \(T_g+1<p^g\). No other multiple of \(p^g\) is in that window. Its initial maximum is therefore \(g\), so (1) bounds that path cell by 1, a contradiction. This proves squarefreeness for every positive integer \(m\).

## Checks

The earlier two-pulse calculation handled valuation two but became complicated for three and higher. Estimate (1) bypasses any assumption of superposition at unequal heights. A central check is the factor of two in (2), which guarantees an entire exterior interval on at least one side even when the high root is central. Run `python3 -B check.py` from this directory and compare [the exact checks](check.log). These finite checks are supplementary to the proof. A further test is to sharpen the uniform times to the exact extinction depths.

## References and supporting material

Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
