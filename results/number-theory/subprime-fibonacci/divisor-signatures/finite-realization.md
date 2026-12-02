# An exact finite-word realization test for Subprime Fibonacci

**Pomirleanu Vlad-Andrei · 2 December 2026**

Fix a divisor word \(d_1,\ldots,d_L\), each label either 1 (a prime sum, so no division) or a prime \(d_i\) (the actual least prime divisor). Assume there are \(m\ge2\) instances of label 1. Call a realization large if all terms are allowed to tend to infinity along a family of primitive positive input pairs realizing this one fixed word.

**Theorem.** A large family exists if and only if the following finite sieve has a surviving projective line for every guard prime \(p\le \max_i d_i\) or \(p+1\le m\).

Represent each point of \(\mathbb P^1(\mathbb F_p)\) by a nonzero terminal pair. Use the inverse step \(N_d(x,y)=(-x+dy,x)\) to follow the values backwards. Reject if a pair (including the seed) is zero modulo \(p\), or if a sum at a label \(1\) or \(d_i>p\) is zero modulo \(p\). This is a fixed-word theorem; it gives no effective seed bound and does not realize an infinite signature on one integer pair. Conway’s conjecture stays open.

## Why the test is exact

An actual primitive input remains primitive: a common divisor of \(b\) and \((a+b)/d\) divides \(a+b\) and then \(a\). An earlier pair coming from a zero terminal residue in any fixed backwards step would itself be zero. At each composite step the least divisor excludes smaller primes, and at each prime step a large prime sum exceeds any fixed guard prime. Thus the local lines are necessary.

For sufficiency, choose a surviving terminal residue vector at each guarded prime and combine by the Chinese remainder theorem into one progression modulo \(P\), their product. In terminal coordinates all the divisor-word states are integer linear forms, because the backward matrices are integral. The original seed is positive on a nonempty open cone in these two coordinates: the forward map of the positive quadrant is open and lies in the positive quadrant. On that cone all intermediate terms are positive.

The forms for the prime labels have pairwise nonproportional linear parts, already in the initial coordinates: the original two coefficient directions are independent, and each next direction is strictly between the previous two, since it is proportional to their sum. The successive intervals nest, excluding every previous direction. The terminal-coordinate change is invertible, so preserves nonproportionality, as does substitution of the residue progression. The affine prime forms in that progression have finite complexity in the sense of Green and Tao.

At each guarded prime the chosen residue makes every prime form nonzero. Any other prime does not divide \(D=\prod_i d_i\), and every inverse step is invertible modulo \(p\). Each prime form therefore excludes just one projective line; there are \(p+1>m\) lines, so these primes also give no local obstruction. The [Green–Tao theorem on linear equations in primes](https://annals.math.princeton.edu/2010/171-3/p08), with the [Green–Tao–Ziegler inverse theorem](https://annals.math.princeton.edu/2012/176-2/p11), now gives prime values for every prime form in arbitrarily large dilates of a compact convex region inside the positive cone. Choose this region away from the hyperplane equating any two specified prime forms and inside the strict positive-term region. All terms become large there.

If a prime divided both terminal coordinates it would divide the two different prime values, impossible. Outside primes dividing \(D\) the backwards matrices preserve primitivity, and at primes dividing \(D\) the CRT guard already enforces it. Finally each composite step has its nominated prime divisor, all smaller primes were excluded, and the quotient exceeds one for large inputs. Thus the word is genuine and primitive.

## A local shortcut and replay

If no \(p\)-dividing label occurs, only the distinct excluded projective lines need to be counted. If such a label occurs and the complete inverse product is zero mod \(p\), there are no survivors. Otherwise that product has rank one, with a single kernel line; every intermediate pair before the last \(p\)-dividing label is similarly rank one with that same kernel. Before that last label, all viable terminal lines therefore give the same answer to each sum exclusion. After it, the inverse maps are invertible, so each checked sum excludes one line. The [exact finite replay](verify_realization.py) compares this counting rule with direct backwards residue evaluation. The analytic implication involving primes is not part of the finite replay; no Lean verification or priority claim.
