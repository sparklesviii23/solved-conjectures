# Divisibility in two-cycles of subprime recurrences

**Pomirleanu Vlad-Andrei · 2 December 2026**

This answers Conjecture 10 in the nonzero-coefficient setting of [Ponomarenko, Rhinehart, Schwarz and Tong, On Subprime Recurrences](https://doi.org/10.1080/00029890.2025.2594388) ([article, page 5](https://sites.math.rutgers.edu/~zeilberg/EM26/SubPrime.pdf#page=5)). It does not concern the earlier two-even-term restriction or Conway's general question.

For an integer z, let C(z) be z divided by the least positive prime factor of |z| when |z| is composite, and z otherwise. Consider C(a times the last entry plus b times the previous entry). For a nontrivial exact two-cycle (x,y) with a≠0, both terms are nonzero: if one were zero its equation would force a times the other equal to zero. Let g=gcd(|x|,|y|), u=x/g, v=y/g. Write d_x,d_y for the actual divisors used, each positive and either 1 or prime. The equations a v=(d_x−b)u, a u=(d_y−b)v imply u and v divide a, so a=k u v for some nonzero integer k. Hence d_x=b+k v² and d_y=b+k u².

If neither term divides the other, both |u|,|v| exceed one, and their magnitudes are distinct since they are coprime. For M=max(|u|,|v|), the divisor gap is at least 2M−1 and so the larger divisor is at least 2M. It is prime, but the corresponding absolute input has a prime factor at most M because the output is a multiple of one of u,v, each nonunit. This contradicts the least-factor rule. Thus one term divides the other. The literal formulation allowing a=0 is false: a=0,b=1 alternates 2 and 3. The proof does allow b=0.

For unequal magnitudes rotate so y=t x, with integral |t|≥2. The equations give a=k t, d_y=p=b+k, d_x=q=b+k t². Since t divides y, p≤|t| whether p is prime or 1. Having q<p would make p≥t² from the gap and positivity, impossible, and a≠0 implies p≠q. Thus q>p and k>0. Since q is an actual prime divisor, |x|≥2; otherwise the input magnitude q would itself be prime and not divided. Now |t x| is composite, so p cannot be one. The least-factor conditions are exactly p,q prime, lpf(|t|)≥p, lpf(|x|)≥q. Conversely they ensure the two proposed divisions actually occur. This proves necessity as well as sufficiency of the paper's Proposition 9 family on this branch, allowing negative b.

The statement c2>0 in Corollary 7(6) fails: take a=6,b=−1, x=11,y=22, giving inputs 44 and 121. Their least factors are 2 and 11, and the respective outputs are 22 and 11. This does not depend on zero coefficients or signed cycle entries.

The proof above is analytic. The independent integer replay checked 4,892,160 bounded tuples, found 24 unequal-magnitude exact two-cycles, and confirmed 8 of those have negative b. No Lean check or priority claim.

[Exact integer replay](verify.js), using Node.js.

[Fermat-prime characterization, arbitrarily negative coefficients and counting](follow-up.md) · [exact replay](verify-follow-up.js).

A second source correction: after Proposition 9 the printed cycle (2,4) at (2,1) is invalid because the return is 5, not 2. At those coefficients (5,10) is an exact two-cycle. See the [signed-cycle note](../signed-periods/README.md).

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
