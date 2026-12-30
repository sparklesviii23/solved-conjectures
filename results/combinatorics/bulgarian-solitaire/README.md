# Three counterexamples in stochastic Bulgarian solitaire

**Original question.** Do the stated limiting shapes hold uniformly in probability for stochastic Bulgarian solitaire in the exponential, sparse and critical regimes of the 2018 paper?

**Source:** [Eriksson–Jonsson–Sjöstrand 2018](https://math.colgate.edu/~integers/s58/s58.pdf)

**Research thread:** [Research thread #11](https://github.com/sparklesviii23/solved-conjectures/issues/11).

**Individual problem pages**

- [Stochastic Bulgarian solitaire, Conjecture 1 (exponential regime)](exponential-regime/README.md)
- [Stochastic Bulgarian solitaire, Conjecture 2 (sparse regime)](sparse-regime/README.md)
- [Stochastic Bulgarian solitaire, Conjecture 3 (critical regime)](critical-regime/README.md)

Claim scope: Eriksson, Jonsson and Sjöstrand, *Integers* 18 (2018), A58, §7 and the uniform-in-probability criterion (2) in §2. Source: https://math.colgate.edu/~integers/s58/s58.pdf. This is not the separate 2020 deterministic paper. No priority claim. The authors' proved Theorem 1 is not contradicted.
 
## A common exact stationary representation
When q=1 every card is independently selected with probability p at each round, and all selected cards form one pile. Label cards and track their age since their last selection. Each age resets to 0 with probability p, otherwise increasing by 1. The stationary ages are independent with probability p(1-p)^j at j≥0. Cards sharing an age share a pile. Thus the ranked occupancies are the partition stationary law: the age update projects to the prescribed transition, and uniqueness follows from the finite irreducible chain (select all cards, then successively split into any required parts). Its profile at deterministic horizontal scale a is f_n(x)=(a/n) times the (floor(ax)+1)-st ranked occupancy. Throughout, M is the largest occupancy.
 
## Conjecture 1: exponential regime
Take the article's example p=(log log n)/n, q=1; for finitely many small n choose valid p arbitrarily. Write μ=np. Couple the n independent ages to the first N ages in the same infinite sequence, where N is independent Poisson(n/2). With probability tending to one N≤n, so any lower bound on that sample's maximum transfers to the n-card maximum. In the Poisson sample the age counts are independent Poisson variables. For the first floor(1/p) bins their means lie in [μ/8,μ/2] for sufficiently large n. For fixed K>0 and r=ceil(Kμ), each has probability at least exp(-μ/2)(μ/8)^r/r! of exactly r. Since r!≤r^r, this probability is at least exp(-O_K(μ)). The number of bins is of order n/μ; its product with the last probability diverges. Independence gives P(M≥Kμ)→1 for each K. On 0<x<p the normalized first height, with the theorem's a=1/p, is M/μ. Thus the uniform error from e^(-x) diverges in probability. Sorting puts the extreme first rather than eliminating it.
 
In fact, for q=1 and p→0, np/log n→∞ is necessary and sufficient at a=1/p. Sufficiency is the authors' Theorem 1. For necessity, take a subsequence μ≤A log n, with A finite positive. If μ→∞, Poissonize at (1−η)n and use the first floor(η/p) bins, with means at least (1−2η)μ by Bernoulli's inequality. The tail probability above ceil((1+δ)μ) is at least the Poisson point probability at that threshold for mean (1−2η)μ, by monotonicity in the mean of the tail. Stirling bounds give exp(−Iμ−O(log μ)) where I=(1+δ)log((1+δ)/(1−2η))−(1+δ)+(1−2η). Choose fixed positive η,δ small enough that AI<1/2; the number of independent bins is Ω(n/log n), so there is an exceedance with probability tending to one. Then M/μ≥1+δ prevents uniform convergence. For bounded μ take a further convergent subsequence: if μ→0 use M≥1, otherwise the fixed-threshold Poisson argument forces M→∞.
 
## Conjecture 2: sparse regime
Take p=n^(-3), q=1. A pair of independent ages coincides with probability p/(2−p), so a union bound shows that all n piles are singletons with probability tending to one. Under a=n the profile is the unit rectangle. More generally, if a/n→s in (0,∞), the profile tends pointwise except at its endpoint to the rectangle of height s and width 1/s. If a/n→0 it tends uniformly to zero, and if a/n→∞ the supremum height diverges. Every positive scale sequence has a subsequence in one of these three regimes. No nonzero triangular profile is possible.
 
## Conjecture 3: critical regime
Fix C>0 and take p=C/n, q=1 for all sufficiently large n. The same Poissonized first floor(1/p) bins have means uniformly bounded above and away from zero; each exceeds any fixed threshold with probability uniformly bounded away from zero. Thus M→∞ in probability. Put S equal to the sum of the squared pile sizes. Counting equal-age pairs gives E[S]=n+n(n−1)p/(2−p)=O_C(n). For any deterministic scale a_n with a_n/n→0, and any fixed x>0, the square of the profile satisfies f_n(x)^2≤a_n S/(x n^2), so f_n(x)→0 in probability. Otherwise there is a subsequence a_n/n bounded below by a positive number; the supremum height a_n M/n diverges in probability. A deterministic profile that is uniformly approximable by bounded diagrams with positive probability must itself be bounded. Therefore no deterministic scale gives a nonzero uniform limit, in particular none of the conjectured nondegenerate piecewise-linear interpolation shapes. Degenerate scalings can yield zero; no claim is made that convergence in weaker metrics is impossible.
 
### What survives in a weaker metric
At scale a_n=n, the limiting profile in L1 is a staircase. Put D_{n,r}=# age bins with at least r cards. For fixed integer r≥1,
D_{n,r}/n → b_r=(1/C)∫_0^∞ P(Poisson(Ce^(−t))≥r) dt in probability.
Proof: each marginal count is Bin(n,(C/n)(1−C/n)^j). On t=Cj/n in a bounded interval, the mean converges uniformly to Ce^(−t) and the Poisson approximation for binomial tails is uniform. The sum of expectations divided by n is then a Riemann sum. The tail beyond j≥nT/C is bounded after division by n by (1−C/n)^ceil(nT/C), from P(count≥r)≤E[count]; let T→∞. Changing one age changes D_{n,r} by at most two, so bounded differences imply concentration on scale n. The profile equals the sum over r≥1 of indicators [0,D_{n,r}/n); the limiting staircase is the sum of indicators [0,b_r). Since ∑_r b_r=(1/C)∫ Ce^(−t)dt=1 and ∑_r D_{n,r}/n=1 exactly, the L1 difference is at most 2∑_{r≤R}|D_{n,r}/n−b_r|+2∑_{r>R}b_r. Send n→∞ then R→∞. Since b_r>0 for every r, the limit grows without bound near zero despite having unit area.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
