# Failure at m = 4 and a variable-m repair

Assume p survives the three offsets in offset-obstructions.md and both m=1 branches in variable-offset.md. The first two offsets imply p ≡ 1 modulo 4 and modulo 9 respectively; since p ≡ 1 modulo 5 this gives p ≡ 1 modulo 180.

For m=4, L(4)=2. The exact test asks for R ≤ 2p dividing either N=p+20 or N=p²+20 with R ≡ 9 modulo 10. Both numbers are 1 modulo 10, so the complementary divisor N/R is also 9 modulo 10. The smaller divisor is at most √N ≤ 2p since p ≥ 11. Thus the upper bound loses no certificate in either branch.

Both N are divisible by 3 and prime to 10. Such an N congruent to 1 modulo 10 lacks a divisor congruent to 9 modulo 10 exactly when its prime factors other than 1 modulo 10 have residue multiset {3,7}. Indeed, a factor of residue 9 or two occurrences of residue 3 or two of residue 7 produce the required divisor. In their absence there is one occurrence of residue 3 (the prime 3 itself) and the total residue forces one occurrence of residue 7. Conversely the only divisor residues of that multiset are 1,3,7. Multiplicities matter.

## Witness against universal coverage by the combined tests

Take p=5787181. Its primality follows by trial division through 2405. With s=(p+4)/5 the complete factorizations are

| Integer | Prime factors with multiplicity |
|---|---|
| s | 1157437 |
| s+1 | 2 · 578719 |
| s+2 | 3 · 281 · 1373 |
| p+5 | 2 · 3 · 964531 |
| p²+5 | 2 · 3 · 5581910654461 |
| p+20 | 3 · 7 · 275581 |
| p²+20 | 3 · 7 · 1594831615561 |

These factors satisfy all three offset exclusions, both m=1 exclusions and both m=4 exclusions. Reproduce the search with `python3 four_route.py --fresh`. Its trial divisions certify the displayed factorizations. Independently run `python3 verify_four.py`: it calls the original divisor scorer at the three offsets, then checks both original congruences at every admissible x for m=1 and every admissible even x for m=4. This replay uses no cache or factorizations.

## A different construction that solves the witness

Take v=x, so the complementary divisor m=x varies with the chosen denominator. The congruence R | 5v+1 is precisely R | p+1. Any divisor R ≡ 4 modulo 5 of p+1 gives x=(p+R)/5 and the other two denominators y=x(p+1)/R and py. Their reciprocals sum to (p+1)/(py)=R/(px). The size bound holds since R ≤ p+1. At the witness, R=29 gives the triple (1157442,230976810636,1336704609953257116); verify_four.py checks the exact cleared equation.

More generally, for any prime p ≠ 5 and integer c ≥ 1, a decomposition with some two denominators y and cpy exists **if and only if** cp+1 has a positive divisor congruent to either −p or −1 modulo 5c. No ordering of denominators is assumed.

Indeed, let x be the third denominator. Clearing gives c(5x−p)y=x(cp+1). Coprimality of c and cp+1 forces x=cw. Then (5cw−p)y=w(cp+1). If p does not divide w, the positive integer 5cw−p is coprime to w and divides cp+1. If w=pu, the equation reduces to (5cu−1)y=u(cp+1), so 5cu−1 divides cp+1. Conversely, given a divisor D in the first residue class set w=(D+p)/(5c), x=cw, y=w(cp+1)/D. In the second class set u=(D+1)/(5c), x=cpu, y=u(cp+1)/D. Both give positive integer denominators and satisfy the cleared equation. This includes p dividing c and overlaps of the residue classes.

For c=1 and the residual primes, the two residues coincide. Failure is exactly that every prime factor of (p+1)/2 is 1 modulo 5. To see this, a divisor 4 modulo 5 exists if a prime has residue 4, or two prime factors counted with multiplicity both have residue 2 or both have residue 3. Without those possibilities there is exactly one factor of residue 2 (the prime 2), and no residue 3 since the product is 2 modulo 5. This proves the assertion in both directions. Likewise for c=2 the two residues are 9 modulo 10 and 2p+1 ≡ 3 modulo 10 is divisible by 3. In the absence of a divisor of residue 9 the only non-1 prime residue must be the single occurrence of 3. Thus the c=2 construction fails exactly when all prime factors of (2p+1)/3 are 1 modulo 10.

Consequently only simultaneous failures of the previous tests, m=4, c=1 and c=2 need a new construction. The fixed-ratio theorem describes that family of representations exactly. Whether every remaining prime admits a representation, with arbitrary denominators, remains open here. These are written arguments with independent numerical checks on the witness.
