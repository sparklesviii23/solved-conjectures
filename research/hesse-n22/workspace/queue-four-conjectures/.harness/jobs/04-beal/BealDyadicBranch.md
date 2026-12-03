# The dyadic quintic–cubic branch of Beal

Consider positive odd integers A and C satisfying A⁵ + 2ʰ = C³ with h > 2.
The previous run reduced this particular search to h ≡ 1 (mod 15) using written arguments, published results and exact twist computations. The following deductions distinguish that input from the new checks.

## Removing fourth powers

When h = 4k, the triple (−C, 2ᵏ, A) is a nonzero primitive integer solution of x³ + y⁴ + z⁵ = 0. Indeed C is odd, so the first two entries are coprime. Theorem 1.1 of Siksek and Stoll excludes every such triple. Intersecting this exclusion with the previous residue constraint leaves h ≡ 1, 31 or 46 (mod 60). The first surviving exponent greater than two is 31. [Siksek and Stoll, Theorem 1.1](https://mathe2.uni-bayreuth.de/stoll/papers/345-revised.pdf)

Writing h = 15j+1 gives u = A/2^(3j) and v = C/2^(5j). Then v³ = u⁵ + 2. Conversely the equation gives the original integer identity on clearing these denominators. The [Lean file](BealDyadicBranch.lean) checks the identity, the matching of denominator exponents for odd numerators, and the residue intersection. Its fourth-power lemma takes the needed consequence of the published classification as a hypothesis.

## The Jacobian has positive rational rank

Let X be the smooth projective curve v³ = u⁵ + 2 and J its Jacobian. The degree-three map to the u-line has six totally ramified geometric points, the five roots and infinity. Riemann–Hurwitz gives genus four. The curve has good reduction at 7 and 11. On the finite chart this follows from the two partial derivatives and the separability of u⁵ + 2. Over the other chart set s = 1/u and t = v/u². Its equation t³ = s + 2s⁶ is smooth above s = 0 and gives one rational point there, denoted by ∞. Both charts are finite over their corresponding charts of the projective line.

| p | #X over fields of orders p, p², p³, p⁴ | #J over the field of order p |
|---|---|---:|
| 7 | 8, 50, 344, 2766 | 2493 |
| 11 | 12, 154, 1332, 15274 | 16880 |

The [exact replay](beal_jacobian_counts.py) enumerates cubes and shifted fifth powers in each field, checks its defining polynomial for irreducibility, and counts the point at infinity. For each r the Frobenius power sum is pʳ + 1 − #X(F_{pʳ}). Newton's identities give the first four coefficients of the zeta numerator, and the functional equation gives the remaining four. Evaluating at 1 gives the displayed Jacobian orders.

At a prime of good reduction, rational torsion of order prime to the residue characteristic injects under reduction. The two orders are coprime. Also 7 does not divide 16880 and 11 does not divide 2493, so reduction at the other prime rules out torsion of those orders as well. Thus J(ℚ) has trivial torsion.

The rational point P = (−1,1) gives a nonzero class [P−∞]. If the class vanished, a function with this divisor would give a degree-one map to the projective line, impossible in genus four. Consequently [P−∞] has infinite order and the rational rank is at least one. This is a written deduction from exact finite-field computations. Only the arithmetic lemmas linked above were kernel-checked.

P has a negative first coordinate. The open question in this branch is whether X has a point with both coordinates positive, reduced denominators 2^(3j) and 2^(5j), and j ≥ 1. A lower bound on the Jacobian rank leaves that question open.
