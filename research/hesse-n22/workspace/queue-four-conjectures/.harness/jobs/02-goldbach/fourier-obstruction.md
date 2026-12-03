# A limit on individual-mode Fourier bounds for the Goldbach sieve margin

For each even n ≥ 10 let M=2n. On the cyclic group of order M, let f indicate primes in [2,n−2] and h indicate semiprimes in that interval with least prime factor cubed greater than n−2. Write P and Q for their cardinalities. Let G,E be their respective unordered representation counts at n, including a repeated summand once. The earlier [two-sided sieve](two-sided-reduction.md) would certify the fixed claim if G>E for every such n. The smaller inputs 4, 6 and 8 have the prime pairs (2,2), (3,3) and (3,5).

Use the unnormalized transform with negative exponential. Put H(k)=f̂(k)²−ĥ(k)² and d=f(n/2)−h(n/2). Fourier inversion gives

    2M(G−E) = Md + Σ_k (−1)^k H(k).

Indeed the phase at n is exp(2πikn/M)=(−1)^k. All ordinary sums lie between 4 and 2n−4, so cyclic convolution has no alias at n or at 0. An unordered count is half the sum of the ordered count and its diagonal. In particular the squares in H are complex squares; replacing them by squared moduli would count differences.

## Necessary number of sign-retaining modes

For any set K of frequencies, keep their exact real contributions and bound the other contributions below by minus their individual magnitudes. Denote the resulting lower bound on 2M(G−E) by B(K). Even with K chosen separately for each n,

    B(K) ≤ Md + 2 Σ_{k in K} |H(k)| − M(P−Q)
         ≤ Md + 2 |K| (P²+Q²) − M(P−Q).

For the first line use |u²−v²| ≥ |u|²−|v|² and sum over all k. Character orthogonality gives Σ|f̂|²=MP and Σ|ĥ|²=MQ since the inputs are indicators. For the second line each individual transform is bounded by its support size.

By the one-variable count in the [previous proof](two-sided-reduction.md), P ∼ n/log n and Q ∼ (log 2)n/log n. To match the upper endpoint and cutoff exactly, take its scale X=n−2, t=c=1. Thus B(K)>0 requires

    |K| > M(P−Q−d)/(2(P²+Q²))
        = ((1−log 2)/(1+(log 2)²) + o(1)) log n.

In particular the zero mode cannot dominate the absolute tail at any sufficiently large even n. The obstruction persists for every adaptive choice of o(log n) modes. The threshold is necessary only. It gives no sufficient choice of frequencies.

## A phase obstruction beyond counting modes

If K consists entirely of even indices, the phase at n agrees with the phase at 0 on K. The ordered difference at 0 is exactly zero by the support bounds, hence Σ_k H(k)=0. It follows that the absolute tail outside K is at least |Σ_{k in K} H(k)|. Consequently B(K)≤Md for *any number* of even indices. For n divisible by 8 with n≥16, n/2 is an even composite with factor 2 below or at the cutoff, so d=0. No such selection can certify positivity at these inputs. In particular exact rational modes whose reduced denominators divide n all have even indices in this padding. A successful bound of this type there must exploit an odd-index phase or a sharper signed treatment of the tail. This is a statement about this specific triangle bound.

## Integer replay

At n=1024, P=172, Q=65 and d=0. H(0)=25359. At the parity mode k=M/2 all rough semiprimes and all primes except 2 are odd, so H(k)=(P−2)²−Q²=24675. Both have positive phase. Parseval gives total magnitude at least 219136. The resulting upper bounds on B are −168418 for the zero mode alone and −119068 after including parity. Direct unordered counts give G=22, E=2. Thus the rejected certificate has a negative upper bound at an input with positive true margin.

Run `python3 fourier_replay.py` and `python3 fourier_replay.py --independent`. Both use integer arithmetic on [2,1022]. The first uses the prior prime sieve and ordered factor products. The second independently classifies every integer by trial division and uses the same certificate formula. The two inequalities and their asymptotic consequence are written proofs, with no floating-point spectral estimates or Lean kernel check involved.
