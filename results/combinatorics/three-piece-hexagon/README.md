# Three-Piece Hexagon Formula

**Status: proved in the stated model.** [Replay](verify.sh) · [Verification log](verification.txt) · [Evidence ledger](../../../README.md#evidence-ledger)

An all-n proof of Érika Roldán's Conjecture 6.3 in *The Sophie Taeuber-Arp Problem*, https://arxiv.org/html/2612.12915v1#S6. Uses the author's structural theorem, sharp Y bound, cut formulas, and parallel realization. No priority claim or Lean formalization.

Write a=floor(sqrt(3)n), d=2a+1, u=3n²−a² and v=(a+1)²−3n². For n≥4 both nearest lengths a and a+1 are strictly between n and 2n, and a≥3n/2. Here u,v are positive and sum to d.

## 1. Realization and congruence

For a T-cut with chord length x, put r=x−n, α=2n−x, and take a minimizing w in [0,r−1] from Lemma 6.4. In the paper's cube coordinates the first cut is z₂=α and the second cut z₁=w. The outside trapezoid has side lengths (n,r,x,r). In (z₁,z₂) coordinates the two other pieces have consecutive vertices

* (w,−n),(n,−n),(n,0),(r,α),(w,α);
* (w,α),(w,−n),(0,−n),(−n,0),(−n,α).

The first of these is a pentagon with exactly one side longer than n. When w>0 the second is a pentagon with exactly two sides longer than n; when w=0 it is a quadrilateral with two sides of length n, versus only one for the outside trapezoid. Thus all three pieces are pairwise noncongruent, and II(x) is achieved. Reflecting by swapping z₁ with z₃ covers the other possible lattice direction of the second cut. Lemma 6.4 supplies the lower bound on defect for every T-cut at this x.

The pair of full chords of distinct nearest lengths is achieved by the parallel construction in Proposition 5.3. In any admissible full-chord partition with both outside pieces thinner than n strips the chord lengths are distinct: equal lengths give congruent outside trapezoids, including when the chords are not parallel. Its three areas depend only on these lengths because the third area is the total less the first two.

## 2. Only two lengths matter

If u,v are both at least d/3, the deviations (−u,v,u−v) from the mean of the parallel construction lie between −u and v, so its defect equals d. Otherwise choose the nearest length y with squared deviation of absolute value <d/3. The imbalance in Lemma 6.4 is at most 2(3n−y)≤d, so the achievable T-defect is at most d as well.

For any three deviations summing to zero, the range is at least 3/2 times the absolute value of each deviation. If an outside chord piece has at least n strips, its area is at least 3n² and its deviation is at least n², forcing defect ≥3n²/2>d. Otherwise a chord x outside {a,a+1} has |x²−3n²|≥d−1 (for x≤a−1 use u≥1; for x≥a+2 use v≥1). This forces defect ≥3(d−1)/2>d. The paper's Y bound 12n−5 also exceeds d. Therefore every optimal partition is a T-cut at a or a+1, or a two-full-chord partition with the pair {a,a+1}. The stated minimum follows.

## 3. Boundary cases

For n=2, the thin chord length 3 gives II=6 (w=0 gives deviations −3,3,0); thicker chord pieces force defect at least 6. The two thin full chords would be congruent, and no admissible Y exists. For n=3, chord length 5 gives II=8 (w=0 gives deviations −2,5,−3); thicker pieces force defect at least 13½ and thin length 4 forces at least 16½. Two full chords both of length 5 would be congruent. Y-defect is at least 31. These agree with the paper's rule omitting terms involving a+1=2n.

## Replay

Run python3 verify_small.py. The script uses exact lattice polygon clipping to sweep all sequential straight cuts and lattice congruence, independently of the author formulas. The theoretical Y bound rules those cuts out separately. The finite replay is not the proof of the infinite claim.

## Research updates

- 2026-12-09: Reduced the optimum to the two nearest chord lengths and verified noncongruence for the realizing cuts.
- 2026-12-10: Replayed the exact polygon checker through side length 20. The written proof covers all side lengths, not just the replay range.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
