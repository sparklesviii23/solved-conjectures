# Counting the semiprime correction in a square interval

Let n≥10 be an integer. Write I for the integers strictly between n² and (n+1)², and R for the subset with no prime factor at most ⌊n/2⌋. Write P for the primes in I. For each prime p with ⌊n/2⌋<p≤n set

    L(p) = ⌊n²/p⌋ + 1
    U(p) = ⌊((n+1)²−1)/p⌋.

Then the exact identity is

    |P| = |R| − Σ_p [π(U(p)) − π(L(p)−1)],

where π(t) counts primes at most t. In particular, positivity on the right for every n≥10 is equivalent to the full Legendre claim after checking n=1,…,9.

**Proof.** Every m in I exceeds 1. Its least prime factor exceeds ⌊n/2⌋ exactly when m belongs to R. All primes in I belong to R. For a composite survivor write m=pq with p the least prime factor. Then q≥p since any prime factor of q divides m. Also p≤n, since otherwise m≥(n+1)². If q is composite, it has two factors greater than 1, both at least p. Hence m≥p³. But 2p≥n+1 and p≥6 imply p³≥4p²≥(n+1)², impossible. Thus q is prime.

Conversely every prime q in [L(p),U(p)] gives a composite survivor pq. Indeed L(p)>n≥p and the floor bounds are equivalent to the two strict product bounds. Its least prime factor is p. This recovers p uniquely from the product, and division recovers q. The rows for different p are therefore disjoint, so summing their sizes counts every composite survivor once. Subtracting gives the identity. The lower and upper bounds exclude both squares even when p divides an endpoint.

**Row width.** Two products from one row differ by less than 2n+1. Since 4p≥2n+2, their cofactors differ by less than 4. All prime cofactors exceed n≥10 and are odd. Thus a row has at most two entries, and any two form a twin-prime pair. This upper bound is attained at n=21, p=11: both 11·41=451 and 11·43=473 lie strictly between 441 and 484. Repeated prime factors cannot contribute since I contains no square.

**Small indices.** For n from 1 through 9 respectively, the primes 2, 5, 11, 17, 29, 37, 53, 67 and 83 are strictly interior witnesses.

**Verification and remaining step.** SemiprimeSieve.lean checks the unique factor-pair characterization with the original open endpoints. The finite counting identity and row-width argument above are written deductions. No estimate here proves that the survivor count exceeds the sum for every n. The source statement and published finite-verification reference are recorded in research.md.

**Failure of the uniform row bound.** At n=13 the survivor set is {173,179,181,187,191,193} and the eligible smaller primes are 7,11,13. Twice the number of rows is 6, so this sufficient test gives no positive lower bound. The exact correction is 1, from 187=11·17, leaving five primes. The two finite sets are specified explicitly in the Lean check.
