# A two-congruence reduction for Sierpiński's 5/n problem

The fixed claim asks for three positive integer denominators for every integer n ≥ 2. Repetition is allowed. Write H(n) for this property. The case n = 1 would be impossible since three positive unit fractions sum to at most 3. The case n = 2 is attained by (1,1,2), and n = 5 by (3,3,3). If p divides n and H(p) holds, multiply all three denominators by n/p. Every n ≥ 2 has a prime divisor. Thus H for every prime is equivalent to the full claim.

## Characterization

For any prime p other than 5, H(p) holds if and only if there are integers x,v such that

    p < 5x ≤ 3p,    v > 0,    v | x²,
    5x − p divides x + v or 5v + 1.

In the forward direction choose a smallest denominator x. Positivity of the other two fractions gives 5/p > 1/x, and minimality gives 5/p ≤ 3/x. In particular 0 < x < p. Put R = 5x − p and D = px. We have gcd(R,x) = gcd(p,x) = 1 and gcd(R,p) = gcd(5x,p) = 1. Thus gcd(R,D) = 1.

For fixed x in this interval, the remaining equation is R/D = 1/y + 1/z. Equivalently there are positive factors a,b with ab = D² and a ≡ b ≡ −D modulo R. Indeed take a = Ry − D and b = Rz − D, positive because each summand is strictly smaller than R/D. Conversely take y = (D+a)/R, z = (D+b)/R and expand the factorization. It suffices to impose the congruence on a: since a divides D² it is coprime to R, and ab ≡ D² ≡ a(−D) modulo R. This includes R = 1, when every congruence holds.

As p does not divide x, the exponents of p in a,b sum to 2. If they are 1,1, write a = pv with v | x². Its congruence becomes R | x+v by cancellation of p. Conversely such a v gives the required factor a = pv.

Otherwise exchange a,b to make a prime to p. Then a divides x². Set v = x²/a. Since p ≡ 5x modulo R, the congruence R | a+px becomes R | a+5x², that is, R | a(1+5v). Cancel a. Conversely any such v gives a = x²/v with the required congruence. The constructions give positive y,z even if x is not smallest in the reconstructed triple. The equivalence for a *fixed* admissible x concerns a distinguished denominator without an ordering condition on y,z relative to x.

## The residual implication

For p congruent to 2, 3, or 4 modulo 5 take x = ceil(p/5). Then R is respectively 3, 2, or 1, and v = 1 works since R divides 6. The displayed interval holds for p ≥ 2 in these classes (5x ≤ p+3 ≤ 3p).

For p ≡ 1 modulo 5, put s = (p+4)/5. At x = s we have R = 4. The criterion works exactly when s is even or has a prime factor congruent to 3 modulo 4. Indeed for even s take v = s. For odd s ≡ 3 modulo 4 take v = 1. For s ≡ 1 modulo 4 having a prime divisor q ≡ 3 modulo 4 take v = q. In the remaining case all prime divisors of s are 1 modulo 4, so s and every v dividing s² are 1 modulo 4. Both expressions then equal 2 modulo 4.

Consequently the sole remaining assertion is that for every prime p = 5s − 4 where every prime factor of s is 1 modulo 4, there exist t ≥ 1 and v dividing (s+t)², v > 0, such that 5(s+t) ≤ 3p and 4+5t divides s+t+v or 5v+1. The prime hypothesis excludes s = 1. This is an equivalence throughout the residual domain, with no distribution hypothesis on its primes.

For example p = 181 gives s = 37 and no completion at x = 37. At x = 38, R = 9 and x² = 2²·19². Its divisors reduce to 1, 2 or 4 modulo 9, whereas x+v and 5v+1 both require v ≡ 7. At x = 39, R = 14 and v = 13 satisfies 14 | 39+13. The resulting denominators are (39,507,91767). Thus even allowing the first two candidate values of x cannot cover every residual prime.

## Verification and scope

The derivation is a written proof. The supplied FourConjectureAttempts.lean contains the rational factorization. The integer reduction above has not been kernel-checked. To check the two-congruence test computationally, run `python3 replay.py --fresh` in the job directory and compare its output to replay.json. For each prime p ≤ 500 except 5 and every admissible x, the independent test enumerates D/R < y ≤ 2D/R (order y ≤ z) and checks whether Dy/(Ry−D) is integral. It also checks the offset-four characterization against the direct test. The finite calculation tests boundary behavior and both successful and unsuccessful fixed x. The universal existence of t,v in the residual implication remains open here.

The [Formal Conjectures catalogue](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/Wikipedia/SierpinskiEgyptianFractionConjecture/) records the fixed statement, its attribution to Sierpiński (1956), and density results of Webb and Vaughan. Historical context and more general numerator bounds appear in [Exceptions to the Erdős–Straus–Schinzel conjecture](https://arxiv.org/abs/2511.16817). No claim of priority is made for this elementary reduction.
