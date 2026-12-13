# Antipodal routing supplements

**Additional exact coverage.** For the mixed roots 52 and 25 the case Y = 10 also always solves by descending moves. For 55 the threshold is now Y ≥ 8. Combine with 13.md.

Modify the simultaneous score there by giving the first pebble on each site one price and each additional pebble a second price. These are unrelated integers. A site with k ≥ 1 pebbles in a weighted tree has score w₀ + (k−1)w₁, and an empty site scores zero. The verifier checks the same scaled cover condition for both prices separately. Consequently the sum of scores over the transformed trees divided by |H| is still ≥ 10000 (64−Y). No change is made to the marginal savings lists, the physical strategy or the proof of correctness. A new search with this score gives:

- r = 52, t = 52: ≤ 53.8504, so Y = 10 (54 outside) is impossible on failure. This does not exclude Y = 11.
- r = 55, t = 52: ≤ 52.9346, so Y = 10, 11 solve.
- r = 55, t = 54: ≤ 54.9148, so Y = 8, 9 solve.

**Obstruction.** No proof using only strictly distance-decreasing moves can establish the full result at any of the four eccentricity-six roots. For each of (r,x) = (22,75), (52,15), (55,12) and the swap of (52,15), the interval I = {v : dist(r,v)+dist(v,x)=5} has 24 vertices. Every decreasing move from inside I stays inside I. For each Y = 0,1,2,3 put Y pebbles at y and 31−⌊Y/2⌋ on x; put 33−⌈Y/2⌉ singles outside I excluding y. When Y = 2 or 3 also exclude all layer-5 sites from this choice. There are enough sites since at most eight vertices lie in layer 5 and x is one of them.

With decreasing moves, at most one pebble can leave y. If it lands outside I it is alone on a previously empty layer-5 site. If it enters I it must enter x. No other stock outside I can move. Thus the usual potential Σ_{v∈I} c(v) 2^{-dist(r,v)} is at most 31/32 at every time. The root is unreachable by such moves.

This is **not** a counterexample to ordinary pebbling. To see the separation concretely, take all eligible intermediate sites of the following respective paths among the singles and fill the remaining singles arbitrarily. Then a legal ordinary victory follows along the indicated path by supplying each shortfall from the preceding vertex, recursively, starting at the root and working backwards:

- 75→45→35→34→33→32→22;
- 15→25→24→23→22→32→42→52;
- 12→22→21→27→25→35→45→55.

The first edge is sideways or outward, and may be used repeatedly. The replay checks every path for every stated Y.

```text
52 52 538504 540000
55 52 529346 530000
55 54 549148 550000
22 75 24 OK
52 15 24 OK
55 12 24 OK
```

[JavaScript listing 1](../checks/13_addendum-1.js).

