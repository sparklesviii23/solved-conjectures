# Research log

- 2026-12-06: Found a two-player deviation to stopping threshold 1/2 for Game II.3 with three players. The privileged player's unchanged threshold is the one from the paper's Nash profile.
- 2026-12-06: Replaced an interval mesh by four outward-rounded corner tests plus monotonicity on the whole rectangle. Replayed the signs and payoff separation with independent rational Python and fixed-point Lean interval computations.
- 2026-12-06: Scoped the disproof to the strong-Nash/no-collusion prediction in Remark 9. The numbered monotonicity conjecture is not resolved here.
- 2026-12-06: Generalized the strong-Nash disproof to every player count n≥3 and every coalition of at least two ordinary players via the exact indifference identity. Preserved the certified three-player payoff bounds. The all-n proof is analytic; numerical derivative and separate Lean sign checks are explicitly scoped.
- 2026-12-06: Linked the separate solution of the paper’s Conjecture 1 on threshold monotonicity, kept apart from the disproof of Remark 9.
