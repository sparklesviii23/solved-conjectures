# Counting the excess of the two-sided cube-root sieve

Fix an even n ≥ 10, and put z = floor((n−2)^(1/3)). In [the preceding reduction](cube-reduction.md), S counts prime a ≤ n/2 with b=n−a free of prime divisors ≤z, and D counts those with b composite. Write G for the number of unordered prime pairs of sum n. Then S=G+D.

Call a semiprime rough here if both prime factors exceed z, with multiplicity allowed. Relax the primality test on a in D by accepting any a ≥ 2 that is either a prime ≤ z or has no prime factor ≤ z. Call the resulting count V. Every accepted a is prime or a rough semiprime, since a ≤ n−2 < (z+1)^3. Conversely both types are accepted. The larger summand b in V is always a rough semiprime. Consequently V=D+E, where E counts unordered pairs of rough semiprimes of sum n. The condition a ≤ b gives each pair one orientation, even at the midpoint. Each square has one factorization into ordered-by-size primes. Thus S−V=G−E, and strict positivity of this computable margin at each n suffices for Goldbach. The small inputs 4, 6, 8 have witnesses as recorded previously.

## A dyadic mean for the margin

Over even integers X<n≤2X, the sums of G and E are asymptotic, respectively, to

    (3/4) X²/(log X)²       and       (3/4)(log 2)² X²/(log X)².

Here and below logarithms are natural. We give the argument since a mean of pointwise ratios would be a different assertion.

First freeze the roughness threshold at Y=(cX)^(1/3), with c>0 fixed. For fixed 0<t≤2 set T=tX. The number Q(T,Y) of semiprimes ≤T with both factors >Y is

    Σ_{Y<r≤√T, r prime} [π(T/r) − π(r) + 1].

The subtracted terms cost at most π(√T)^2=O(X/log² X), and the +1 includes squares. By the prime number theorem, π(T/r) is (1+o(1))T/[r log(T/r)] uniformly in this sum since T/r≥√T. The sum of 1/[r log(T/r)] over prime r in the range equals

    ∫_Y^√T du/[u log u log(T/u)] + o(1/log T).

Indeed, partial summation with π(u)=Li(u)+o(u/log u) has endpoint errors o(1/log² T); the derivative of 1/[u log(T/u)] is O(1/[u² log T]) here. Integrating the error gives o(1/log T) since the integral of 1/(u log u) over the range is bounded. Substituting v=log u/log T gives the integral of 1/[v(1−v)] from log Y/log T to 1/2, divided by log T. Its lower endpoint tends to 1/3, so Q(tX,Y) is asymptotic to t(log 2)X/log X. For prime counts the corresponding constant is 1 by the same theorem. [Z. Rudnick, Primes in arithmetic progressions: fixed modulus](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf)

It follows by subtraction that in each fixed interval (aX,bX] with 0≤a<b≤2 the count, normalized by X/log X, tends to C(b−a), with C=log 2 for rough semiprimes and C=1 for primes. For ordered pairs in any fixed rectangle the normalized counts multiply exactly. Approximate the region 1<u+v≤2 in the nonnegative quadrant by inside and outside unions of fixed grid rectangles. After X tends to infinity let the mesh tend to zero. The boundary lines have zero area, giving a normalized ordered pair count tending to C² times the area 3/2. For unordered pairs divide by 2 with diagonal error O(X), negligible here. Rough semiprimes are odd for large X, and pairs involving the prime 2 cost O(X), so the even-sum restriction preserves the constants.

For the actual E the cutoff varies with the sum. On the entire summation interval, for large X, (X/2)^(1/3) ≤ (n−2)^(1/3) ≤ (2X)^(1/3). Requiring an integer factor to exceed the floor is equivalent to requiring it to exceed the real cutoff. The two frozen counts bound the variable count by inclusion and have the same leading constant. This proves the formula. In particular the total margin is eventually positive on every dyadic interval. This deduction supplies no lower bound for its minimum there.

## Finite audit and unresolved implication

For every even n from 10 through 4096 the smallest G−E is 1, first at n=12. On 2048<n≤4096 the sums are 62816 and 7746. The limit concerns X tending to infinity; these finite totals were not used in its derivation. Run `python3 two_sided.py` and `python3 two_sided.py --independent`. One counts reflected indicator bits of primes and explicit products; the other factors both summands directly for each a from 2 through n/2 and reuses the preceding scorer at the reported minimum.

The missing implication is a pointwise positive margin or some other proof of G>0 on every input where this certificate fails. A negative or zero margin would refute the strict certificate only. The analytic argument is written mathematics and the scripts are finite checks. Neither is a Lean proof of the fixed target.
