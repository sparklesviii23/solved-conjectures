# Two complete signed-cycle classifications and a finite exact period spectrum

Use C(z)=z/lpf(|z|) when |z| is composite, and z otherwise, as in [On Subprime Recurrences](https://sites.math.rutgers.edu/~zeilberg/EM26/SubPrime.pdf). These are variants of the recurrence, not a result on Conway's positive plus/plus conjecture. No novelty priority claim.

**Theorem.** For coefficients (a,b)=(1,−1), every signed integer seed other than (0,0) eventually has exact period 6. The cycles are precisely those starting at (x,y) for which |x|, |y|, |y−x| are all noncomposite. The six terms are x,y,y−x,−x,−y,x−y. For (a,b)=(−1,−1), every nonzero seed eventually has exact period 3, with cycles precisely those for which |x|,|y|,|x+y| are all noncomposite. The three terms are x,y,−x−y. A zero pair is absorbing and under these coefficients has no other preimage.

Proof. For (1,−1) write H(x,y)=max(|x|,|y|,|y−x|). If p is the actual divisor (≥1), next term z=(y−x)/p has |z|≤H, and y−z=(1−1/p)y+x/p also has absolute value ≤H. Thus H never increases and every orbit is bounded. On a nonzero cycle H must be fixed; changing all signs preserves the dynamics. The cycle has a state with |y|=H: if both coordinates are strictly interior and |y−x|=H, then dividing by p>1 would strictly lower H by the convex-combination bound, and without division the next y has absolute value H. If only x is on the boundary, the preceding state already had y on the boundary. Normalize a section visit to (x,H), 0≤x≤H.

If H is composite, neither x=H nor x=0 can persist on this shell: x=H passes to (H,0) and then (0,C(−H)) with strictly lower H. For x=0 or 0<x<H, the next scalar z=C(H−x) is strictly between 0 and H. From (H,z), a division makes the norm strictly lower (the difference has strictly smaller magnitude than H and the convex combination strictly reduces H); otherwise the next scalar is v=z−H, yielding two interior coordinates (z,v) with difference −H. Dividing −H strictly lowers the norm. This excludes composite H in every cycle.

For noncomposite H, if x is either endpoint the explicit undivided six-cycle follows. Otherwise the scalar z=C(H−x) is strictly interior. A division on the next scalar z−H strictly reduces H, so it cannot occur on a cycle. Thus the next scalar is z−H, and then the next is C(−H)=−H. At the next sign-normalized section the state is (H−z,H), with new first coordinate ≥x and strictly greater if p>1 at the first step. The section repeats within the same cycle, so there is no such strict increase. All three steps on each section return are undivided. The endpoints have the same property. The undivided recurrence acts by matrix A(x,y)=(y,y−x), with A^3=−I, A^6=I; neither A nor A² has a nonzero fixed vector, and A³ fixes only zero. So exact period is 6. Starting from any three indicated noncomposite magnitudes the undivided orbit indeed follows. Replacing x_n by (−1)^n x_n conjugates the first recurrence to (−1,−1) and changes its undivided antiperiodic six-cycle to exact period 3. It transforms the difference guard to the sum guard. This proves both full seed classifications.

**General sign twist.** For any coefficients (a,b), the transformation x_n→(−1)^n x_n changes a→−a by oddness of C. For a nonzero odd exact cycle of period N its twisted period M cannot be odd: N divides 2M, hence M, which would force both x_(n+M)=x_n and x_(n+M)=−x_n. Even M is a multiple of N, and 2N is a period. Thus M=2N. For even N the twisted period is N unless N/2 is odd and shifting x by N/2 gives −x; in that case it is N/2. This follows because an odd M requires N|2M and M|N, while an even M requires N|M.

**Exact finite slice of Conjecture 15.** The accompanying replay, rechecked independently from trial division, contains 52 distinct exact periods, including each integer from 1 through 15, with largest listed 238. This is coverage, not an upper bound on periods, and not a solution of Conjecture 15. For example (-3,-7) gives exact period 7 from (-31,31), and (5,-4) gives exact period 8 from (5,25). In any cycle where each nonzero raw input is composite, multiplying all terms by any positive integer whose prime factors are at least the largest actual divisor preserves the divisors and the exact period. This condition applies to the two examples but is not assumed for the entire table.

**Correction to the source example after Proposition 9.** At (a,b)=(2,1), (2,4) returns via C(10)=5, not 2. At the same coefficients (5,10) is an exact two-cycle: 25→5 and 20→10.

Replay verified 52 witnesses, 21 odd sign twists, 80,802 signed seed/parameter combinations for the two classified systems (all through magnitude 100), and the correction. The all-seed theorem is analytical, not inferred from search. The 52-row witness list and sign-twist observation were independently obtained in the companion research pass; the section argument proves the stronger full classification in these two fixed cases.

[Replay the witness table and finite checks](verify.js) with `node verify.js`.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
