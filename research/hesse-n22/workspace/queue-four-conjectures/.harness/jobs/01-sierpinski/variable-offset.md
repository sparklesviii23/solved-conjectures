# Choosing the offset from a divisor before choosing the first denominator

Write p = 5s−4 for a prime surviving the three tests in offset-obstructions.md. In particular s+1 is twice a product of primes congruent to 1 modulo 9, so p ≡ 1 modulo 9. Also p ≡ 1 modulo 10, and hence p+5 and p²+5 are both multiples of 6. This last property of p+5 need not hold for arbitrary primes congruent to 1 modulo 5.

## Both branches at v = x²

An admissible offset is exactly a positive R ≤ 2p with R ≡ −p modulo 5. It gives x = (p+R)/5, with p < 5x ≤ 3p. Here R is coprime to 5 and x since 0 < x < p and p is prime. The first branch R | x+x² becomes R | x+1, equivalently R | p+5. The second branch R | 5x²+1 becomes R | p²+5 on multiplying by 5 and using 5x ≡ p modulo R. Every cancellation is reversible.

Thus we need a divisor R ≡ 4 modulo 5 of either N = p+5 or N = p²+5. The size restriction is automatic after exchanging complementary divisors: N ≡ 1 modulo 5 implies N/R is also 4 modulo 5. The smaller is at most √N ≤ 2p.

For either N write N = 6h. A factor 4 modulo 5 in h gives a suitable divisor directly. A prime factor q of h congruent to 2 or 3 gives the divisor 2q or 3q respectively, using the separate factor 6. If all prime factors of h are 1 modulo 5, all divisors of N have residues in {1,2,3}. Since 5 does not divide N, these cases are exhaustive, including h = 1. Hence the two branches *both* fail exactly when every prime factor of each of (p+5)/6 and (p²+5)/6 is 1 modulo 5.

For the three-offset survivor p = 6301 the two numbers before dividing by 6 are 6306 = 6·1051 and 39702606 = 6·1021·6481. The three remaining factors are primes congruent to 1 modulo 5 (trial division up to their square roots suffices). Independently, verify_square.py directly tests both original congruences for all x from 1261 through 3780. Neither has a solution. Thus choosing v=x² fails even with freedom to choose *every* admissible offset. The earlier exclusions at R=4,9,14 allow arbitrary v; the two statements have different quantifiers.

## An unrestricted divisor criterion

Let p be any prime other than 5. For each m ≥ 1, put L(m) = product over prime powers q^e exactly dividing m of q^ceil(e/2), with L(1)=1. Then H(p) is equivalent to existence of m and a positive divisor R of **one of p+5m and p²+5m** such that

    R ≤ 2p,       R ≡ −p (mod 5L(m)).

In the forward direction use reduction.md, take m = x²/v, and note that m | x² is equivalent to L(m) | x by prime valuations. The latter is exactly the displayed congruence for R = 5x−p. We have gcd(R,5xm)=1 since R is coprime to 5 and x. Multiply x+v by m to get x(m+x); cancel x, then multiply by 5 to obtain p+5m modulo R. Multiply 5v+1 by 5m to get 25x²+5m, congruent to p²+5m. These transformations are reversible. Conversely the congruence and size bound give an admissible x divisible by L(m). Recover the integer v=x²/m and reverse the computations to apply the fixed-x criterion. This also bounds any successful m by (3p/5)². The proof includes R=1.

The criterion allows one to fix m and factor two known integers before searching any x. For p=6301 the previously failed choice m=1 can be replaced by m=4. Here L(4)=2, R=49 divides p+20=6321 and is −p modulo 10. It gives x=1270 and v=635². The resulting exact triple is (1270,52014755,163826). This repairs the construction on the witness. For a general m the complementary divisor need not have the same residue modulo 5L(m), so the size restriction has been retained.

The remaining assertion on simultaneous survivors of the three offsets and m=1 is existence of such an m ≥ 2 and R. The unrestricted equivalence is a written reduction, and the numerical exclusions and triple are independently replayable. Neither establishes that final existence assertion. The fixed claim and its attribution are recorded in problem.md and in the source audit in reduction.md.
