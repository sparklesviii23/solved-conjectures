# Independent adversarial audit: local window reflection

**Scope:** candidate §3, arithmetic and capped-tent estimates of the November 25 manuscript §§4–6, plus exact quantifier on the occupied right endpoint. This is an independent written/finite audit, not a Lean build or claim that the complete theorem has been independently reviewed.

## Material wording repair

The exceptional right endpoint must be contained in the deletion set of exactly one admissible window **among all admissible windows**, not just among maximal windows. That unique window must be maximal, large (scale²≥N), and delete no odd interior gap point. Candidate §4 supplies uniqueness against all finer and coarser windows, so the repair is to state explicitly what the proof and application already require.

With the weaker “unique maximal covering window” reading, the local lemma is false. Exact data at n=21, N=2,097,152:
- Endpoints σ=339285 and T=339303; σ survives; all eight odd interior points are deleted.
- W has d=9, A=83, scale q=4096, center 339968, radius 339968/511. It is maximal, scale²≥N, and its first deleted odd point is T.
- A finer admissible window has d=18, A=42413, scale 8, center 339304, radius 339304/262143. It also deletes T and is nested in W.
- The unique largest-scale center in the gap is 339296, scale 32. Yet σ+T=678588 ≠ 678592=2·339296.

The failure demonstrates why the fine reflected deletion cannot be ruled out under weak uniqueness. It is not an example against the full candidate or its actual occupied-window application.

## Transfer checks

- For any active center m<T≤(N+2)/6, integers satisfy 6m≤N−4. Even with a right exceptional window, an active center outside the endpoints would delete a forbidden endpoint, by comparison of absolute distances (exception W is inactive). The largest-scale split is inside; if the gap is nonempty, at least one of m±1 is interior. Finer windows have radius <q/5 and cannot cover that interior m±1. Thus the central window is active maximal as in the source.
- The separators m±w in (3) require safety only if strictly interior. W does not affect any such point. For reflection, candidate centers lie in the dyadic parent cell, within the admissible domain; the reflected fine scale q′<min(B,Q) satisfies q′²<N. It thus cannot be the unique exceptional endpoint window. The radius disagreement estimate uses only geometric bounds and parity, not ambient primality.
- For the first large wing, the gap U and L drift formulas follow by subtracting central radius qRH and wing radius qRw. The no-antipodal argument uses only the maximality of the central primitive-unsigned-period generator, not n. The separation, truncation and survivor calculations use only active centers or coarser candidate dyadics in the full family. A mask survivor between active central/wing centers is strictly interior, hence W cannot fill it.
- In the tent argument the signed numerator follows u↦|M−2u| and has odd parity throughout. With unsigned period k and no antipodal shift, the λ orbit has k distinct phases with corresponding signs. The cap plateau contains exactly its unique predecessor at the boundary. Before first return to λ, branch images must be uncapped affine; the chain-rule slope signs determine the next negative left phase. First-return times are nonincreasing by containment, and the earlier/later phase comparison yields the disjoint half-open phase segments. Any stable return d>1 supplies an admissible coarser pseudocenter; the strict radius estimate follows from the odd denominator of R versus the even denominator forced by equality. I found no additional proof gap or use of primality in these calculations.
- Independently checked the Tiozzo endpoint conversion against Prop8.4 and Thm8.7: θ*=(B−A)/(2B), d-bit prefix integer u=(B−A−1)/2, periodic endpoints u/(B−1) and (u+1)/(B+1), hence x=1−2θ gives A/(B−1) and A/(B+1).

## Exact diagnostic

Replay `python audit_local_gap.py 25`. This does not construct words or invoke the candidate's necklace/block algorithms. It enumerates every reduced dummy dyadic at n=3…25, counts exact strict odd-lattice deletion by all windows, identifies maximal large windows via exact interval-containment checks against coarser scales, and compares the dyadic split with each permitted pair. Results: 1,402,934 ordinary safe-endpoint gaps, 1,178 stronger exceptional-endpoint gaps, all pass. An additional 375 cases satisfy only weak maximal uniqueness; four of them fail. See `local-gap-audit.txt`. These finite checks do not replace the argument.
