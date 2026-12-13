# Parity-aware antipodal routing certificates

For r = 22 and t = 50 the score method gives 50.9666 < 51, excluding Y = 12 and 13 as well. Together with the previous two certificates 13.md and 13_addendum.md this proves that Y ≥ 12 always suffices for all eccentricity-six roots.

The only change from the addendum is that each site with k pebbles in a weighted tree contributes (k mod 2) w₀ + (k − (k mod 2)) w₁. So price zero applies to the unpaired pebble (if any), and price one to all paired stock. Both prices are covered separately on averaging; no sign constraint on their difference is necessary. Scoring need not be monotone because the verifier enumerates every possible k and only optimizes by identical marginal list. This score has no physical meaning: the same geodesic plans and the same cap t as in 09 are used. Replay prints "22 50 509666 510000".

[JavaScript listing 1](../checks/13_parity-1.js).

