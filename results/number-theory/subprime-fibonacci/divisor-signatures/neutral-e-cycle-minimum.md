# Subprime Fibonacci — congruence and an 89-update minimum for E-containing neutral cycles without D

Use the positive primitive E=A², B, C phase sector at the large-odd-sum mod-three central checkpoints, excluding D. A genuine cycle in this sector containing E has both B- and C-preceded E-run types. If b and c count those two types cyclically, then
    log(617/500)/log(35/34) <= c/b <= log(357/275)/log(1400/1391).
In particular c>7b and c<41b. Such a cycle has at least 89 ordinary updates (at least one B-preceded and eight C-preceded E-runs), and its integer height H=2x+5y has fixed residue modulo 36 throughout its parsed checkpoints. Unrestricted neutral cycles, D-containing cycles and Conway are not resolved. We do not claim that such an 89-update cycle exists.

**Exact neutral coordinates.** Set Z=3x−y. Directly multiplying the phase matrices gives
    B: (H,Z) -> (H,(8H−Z)/10),
    C: (H,Z) -> (H,(Z−2H)/28),
    E: (H,Z) -> (H+36Z/100,Z/100).
This exhibits two different invariants: B and C preserve H while E preserves 11H+4Z. At the start of an E^r run, Z is divisible by 100^r (the endpoint Z is integral). Its height change equals
    H_after−H_before = (4/11)(100^r−1) (Z/100^r)
                     = 36 (1+100+⋯+100^(r−1)) (Z/100^r).
This proves the residue invariant without a probabilistic approximation.

**Exact charge band.** E^r lies between E and the rank-one projector P_A for every r≥1. For a state after a B run, slope y/x is between 4/15 and 2/5; after C it is between 10/3 and 26/5. For each of E and P_A its height ratio for a prescribed starting slope is a positive-denominator linear-fractional function, whose extrema are at the slope endpoints. The exact table gives B-preceded E^r factors between 617/500 and 357/275, and C-preceded factors between 34/35 and 1391/1400. Between E-runs the height is unchanged. On a cycle the product equals one, giving
    (617/500)^b (34/35)^c <= 1 <= (357/275)^b (1391/1400)^c.
A pure E cycle is excluded by the established fixed-vector argument; if only one of b,c were positive, the corresponding strict expansion or contraction would contradict closure. The displayed logarithmic bounds follow, and the integer powers verify the looser strict bounds c>7b and c<41b exactly. Each E comprises two three-update A phases, B uses three updates and C uses four. Distinct maximal E-runs and their distinct immediate preceding phase tokens give the minimum count 9b+10c≥89. If an actual E-containing cycle revisits a central phase state, the continuation including phase segmentation is deterministic, so the count refers to an actual phase-boundary period, not to an arbitrary multiple of a divisor-word period.

The coordinate formula also gives a genuinely one-dimensional payback target at the boundaries of E runs: on an unbounded same-sector orbit, H must tend to infinity along nonrepeating states; a cumulative count band alone does not force the sequence to realize either drift direction, since both signs of Z occur.

[Exact supporting replay](verify_neutral_e_cycle_minimum.js). These finite checks support the analytic argument; this is not a full Lean formalization.
