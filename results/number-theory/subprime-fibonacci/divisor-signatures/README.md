# Inverse lattices for Subprime Fibonacci divisor signatures

**Pomirleanu Vlad-Andrei · 2 December 2026**

## Statements and scope

Write a step as \((a,b)\mapsto(b,(a+b)/d)\), with \(d=1\) if the sum is prime and \(d\) its least prime factor otherwise. An actual positive orbit whose divisor sequence is eventually periodic is eventually periodic as an orbit, from the first boundary of the periodic divisor tail. Separately, a finite **formal** divisor word has an exact test and density for primitive integral seeds. These tests alone do not ensure that its labels really are least prime factors. Conway’s eventual-cycling conjecture remains open. See [Guy–Khovanova–Salazar](https://arxiv.org/abs/1207.5099v2#S5) for the original signature framework and its uniqueness result for cycle signatures.

## From periodic labels to a periodic orbit

For a fixed word \(d_1,\ldots,d_L\), the forward matrix \(A\) has determinant \(\pm1/D\), where \(D=\prod_i d_i\). Its inverse is the product \(M=N_{d_1}\cdots N_{d_L}\) of integer matrices \(N_d=\left(\begin{smallmatrix}-1&d\\1&0\end{smallmatrix}\right)\). At period boundaries write \(v_j=A^jv_0\). A repeating actual word has \(D>1\), since after the first update a prime output is odd and three consecutive prime labels would require the sum of two odd primes to be prime. If \(v_0,v_1\) are independent, their nonzero determinant shrinks in absolute value by \(D^{-j}\) at successive boundaries, contradicting integrality. Thus \(Av_0=\lambda v_0\) for positive rational \(\lambda\). Integer \(v_j\) for every \(j\) forces \(\lambda\) to be an integer. Also \(1/\lambda\) is a rational eigenvalue of the integer matrix \(M\), hence integral. Therefore \(\lambda=1\), and the starting pair of the periodic tail repeats after one divisor period. The term period may divide the chosen divisor period.

For two integer seeds with the same finite signature, \(D\) divides their determinant. If the seeds have positive coordinates at most \(H\) and \(D\ge H^2\), they must be proportional; primitive seeds then coincide. Actual length-\(L\) words have \(D\ge 2^{\lfloor(L-1)/3\rfloor}\), which gives a height separation bound. Two unbounded trajectories with identical complete signatures are also proportional by the determinant identity; an unbounded actual trajectory has unbounded prime outputs since a composite quotient cannot exceed the current maximum. Proportionality and primality then force equality.

## Primitive integral seeds for a formal word

The lattice of seeds whose formal steps stay integral is exactly \(M\mathbb Z^2\): backward maps are integral, and reversing them recovers the word. Positive seeds have positive formal outputs. A primitive seed exists exactly when the gcd of entries of \(M\) is 1, by Smith normal form. In that case the invariant factors are \(1,D\). Relative to all positive pairs in \([1,H]^2\), the density of primitive integral seeds, for this fixed word and \(H\to\infty\), is
\[
\frac{1}{D\zeta(2)}\prod_{\ell\mid D}\frac{\ell}{\ell+1}.
\]
Indeed unimodular changes preserve primitivity, and in Smith coordinates \((x,Dy)\) the primitive fraction at \(\ell\mid D\) is \(1-1/\ell\), compared with \(1-1/\ell^2\) otherwise. Count finitely many local conditions by congruence classes on the fixed-shaped scaled region. Beyond a large fixed cutoff all obstructing primes are coprime to \(D\); their contribution is bounded by the count of original pairs with both coordinates divisible by some such prime, at most \(H^2\sum_{\ell>\mathrm{cutoff}}\ell^{-2}\). If the entry gcd exceeds 1 the primitive density is zero.

There is a direct local test. For a prime \(\ell\mid D\), each factor with \(\ell\mid d_i\) reduces to \(uv^{\mathsf T}\), where \(u=(-1,1)^{\mathsf T}, v=(1,0)^{\mathsf T}\). All other factors are invertible. Thus \(M=0\bmod\ell\) iff at least one product \(Q\) strictly between consecutive \(\ell\)-divisible labels satisfies \(v^{\mathsf T}Qu=0\bmod\ell\). For \(\ell=2\), the intervening factors are all \(N_1\) modulo two, and the criterion becomes a gap of length \(1\bmod3\). Testing all primes dividing \(D\) decides whether any primitive formal seed exists.

[Exact finite replay](verify.py) checks the rank-one criterion by direct matrix multiplication on 21,840 word-prime pairs. This is an analytic proof with a finite supporting replay, not a Lean formalization or a claim of priority.

## Genuine finite words

[Finite realization theorem](finite-realization.md) · [Exact local replay](verify_realization.py). For finite words with at least two prime labels, the finite local test characterizes primitive genuine realizations at arbitrarily large scale.

## Infinite formal directions

[Written proof](padic-directions.md) · [Exact residue-line replay](verify_padic_lines.py). Every recurrent prime gives a unique local direction; a common rational seed is an additional condition. Formal integrality is not the least-factor or primality test.

## Long halving gaps

[Written proof](halving-budget.md) · [Exact replay](verify_halving_budget.py). A fixed coprime seed cannot realize a schedule whose long halving gaps outpace its accumulated growth.

[Complete halving-phase bound](phase-halving-budget.md) · [Exact replay](verify_phase_halving_budget.py). The long-gap argument applies to two successive nonhalving steps after each gap; a periodic nominal block cannot have neutral growth.

[Two-phase long-gap contraction](two-phase-long-gap-contraction.md) · [Exact replay](verify_long_gap_contraction.py). Outside the five small-divisor types, two consecutive phases contract if each begins with at least three halvings.

[Neutral phase matrices](neutral-phase-matrices.md) · [Exact replay](verify_neutral_phase_matrices.py). Four individual phase matrices have eigenvalue one; their fixed points do not respect true prime division and repeat counts are arithmetically bounded.

[One-sided neutral switching](one-sided-neutral-switching.md) · [Exact replay](verify_one_sided_neutral.py). A positive integer drops across successive runs when the nontrivial divisor always stays on the same side.

[Three-phase invariant polygon](three-neutral-phases.md) · [Exact replay](verify_three_neutral_phases.py). Arbitrary switching among three of the four neutral matrices stays bounded; any escaping neutral tail needs the fourth matrix in even runs.

[Neutral run predecessor frequency](neutral-run-predecessors.md) · [Exact replay](verify_neutral_run_predecessors.js). An escaping all-neutral coprime tail must have a positive limiting lower frequency of particular predecessors; a separate modular filter forbids two spacer patterns.

[Forced growth in two neutral sectors](two-neutral-growth-sectors.md) · [Exact replay](verify_two_neutral_growth_sectors.js). Infinite coprime neutral tails of either stated type would grow at least stretched-exponentially; existence is not established.

[Neutral 2-adic cylinders](neutral-two-adic-cylinders.md) · [Exact replay](verify_neutral_two_adic_cylinders.js). Every infinite neutral word has a unique formal odd 2-adic slope; no rational seed or least-factor realization follows.

[Thin 2-adic slope sets](neutral-2adic-dimension.md) · [exact replay](verify_neutral_2adic_dimension.js). Formal dimension and rational-height bounds apply in two neutral sectors; no actual escaping rational orbit is established.

[Complete divisor products and seed-height bounds](neutral-divisor-product-height.md) · [exact replay](verify_neutral_divisor_product.js). Odd divisors sharpen the count of eligible primitive seeds in both sectors; the E/B formal 2-adic dimension is exact. This does not exclude every actual escaping seed.

[Full four-phase neutral seed sparsity](full-neutral-seed-sparsity.md) · [exact replay](verify_full_neutral_seed_sparsity.js). The complete neutral alphabet gives an upper count of order \(X^{83/100}\) in the stated central sector; it does not exclude a single persistent escaping seed.

[Factor complexity of an escaping neutral itinerary](neutral-factor-complexity.md) · [exact replay](verify_neutral_factor_complexity.js). A genuine escaping word needs more than eight distinct length-L contexts per L asymptotically in the full neutral sector, and more than 27 in the specified two-phase sector. The conjecture remains open.

[Required phase changes in an escaping neutral tail](neutral-phase-switches.md) · [exact arithmetic replay](verify_neutral_phase_switches.js). The run count through token n must grow at least on the order of its square root, with a stronger bound for a word of low factor complexity. This does not resolve Conway’s conjecture.

[Mixed neutral growth](mixed-neutral-growth.md) · [replay](verify_mixed_neutral_growth.js). Alternating E runs and B/D spacers with at most one switch gives a growth guarantee when the upper fraction of reverse spacers is at most two fifths. This excludes cycles in that class; it does not establish an escaping seed.

[Charge individual reverse changes](reverse-switch-charge.md) · [replay](verify_reverse_switch_charge.js). A weighted pair of conserved forms gives stretched-exponential growth with arbitrary-length mixed spacers when direct D-to-B changes average at most one per E-run. This does not resolve Conway.

[Common-height plateaus and four-phase growth](neutral-common-height-plateaus.md) · [exact replay](verify_neutral_common_height_plateaus.js). A nonrepeating equal-height segment using the two stated phases lasts \(O(H^{1/4})\); a separate growth criterion permits all four neutral letters under explicit frequency conditions. This does not resolve Conway.

[Prime-output sieve for equal-height plateaus](neutral-plateau-prime-output-sieve.md) · [exact replay](verify_neutral_plateau_prime_output_sieve.js). True primality restrictions improve the quarter-power time bound when the conserved height satisfies the stated coprimality guards. General eventual cycling remains open.

[Bridges between long equal-height streaks](neutral-long-streak-bridges.md) · [exact replay](verify_neutral_long_streak_bridges.js). Actual prime-output conditions force a long gap between two stated phase streaks under explicit coprimality guards. This supplies a necessary condition, not a proof of Conway.

[Neutral height congruence and minimum cycle length](neutral-e-cycle-minimum.md) · [exact replay](verify_neutral_e_cycle_minimum.js). In the stated E-containing neutral sector without D, the conserved residue is modulo 36, and any such cycle requires at least 89 ordinary updates. No existence claim.

[Spacing between long B streaks](neutral-long-b-streak-bridges.md) · [exact replay](verify_neutral_long_b_streak_bridges.js). Actual prime-output conditions force a gap of at least 25 B/C tokens under the stated fixed-height and coprimality hypotheses.

[Mod-17 period constraints](neutral-mod17-period.md) · [exact replay](verify_neutral_mod17_period.js). The stated neutral E/B/C sector without D needs at least 99 updates for an E-containing cycle, and at least 131 when 17 does not divide the height.

[Signed 3-adic period constraints](neutral-3adic-period.md) · [exact replay](verify_neutral_3adic_period.js). The neutral E/B/C sector needs periods of at least 110 or 114 updates under the stated additional height divisibility guards.

[Modular matrix exclusion of the first period windows](neutral-modular-matrix-period.md) · [exact replay](verify_neutral_modular_matrix_period.js). The stated neutral E/B/C sector without D and with height coprime to 17 requires at least 138 ordinary updates.

[Denominator-prime cycle characters](neutral-denominator-prime-characters.md) · [exact replay](verify_neutral_denominator_prime_characters.js). Two modular trace rules restrict neutral E/B/C words at any period; they are necessary conditions only.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
