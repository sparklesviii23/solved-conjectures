# One bare site between runs of stars: a sufficient parity language

A spine letter E denotes a bare vertex. A letter H denotes a vertex with one off-spine neighbor, a head having c≥1 leaf children. Every occurrence may have a different c, of either parity, with no upper bound. No further vertices are present.

**Claim.** Consider all words H^r₁ E H^r₂ E … E H^rₖ, positive run lengths. Encode the run lengths by a bit word t, 0 for even and 1 for odd. This lobster is graceful if either condition holds:

1. No two consecutive *internal* runs (indices 2 through k−1) are both odd.
2. Delete the first bit or delete the last bit. In the remaining word any two occurrences of 11 must have a 000 between them. Overlapping occurrences are counted separately.

More generally, acceptance by the exact sufficient test in §4 in either direction suffices. It is not a necessary test. This does not solve arbitrary lobsters or even arbitrary strings of H and E. The unsplit chains of stars are the known firecrackers. The paired formula is the one used in 02_pairs; the pump is also independently obtained in lane 02. No priority claim.

## 1. Block convention

Use ranks 0,…,a−1 and 0,…,b−1 independently in bipartition classes A and B. An α row realizes every rank sum 0,…,a+b−2 once along its edges. A word block has input p, the first spine rank, and output q, the corank (maximum minus rank within its own class) of its last spine vertex. Reversing the word and complementing the two rank sets swaps the ports. An isolated block has a graceful labeling: if the first color is A, use a−1−x for each A rank x and a+y for each B rank y. More generally suppose an ordinary graceful prefix on labels 0 through m has last vertex labeled p or m−p. Complement so that it has label m−p, then shift the prefix up a, use a−1−x for the new A and m+a+1+y for the new B. The bridge length is m+1 and all other new lengths are m+2 plus the row sums. The final label is q or its complement. Hence each block may be appended at a matching port, and the starter need not itself be α.

Two consecutive H of widths c,d admit p→p for p=1,2. Use A rank 0 at the second head, A rank p at the first spine vertex, B corank 0 at the first head, B corank p at the second spine vertex. Children fill unused ranks in each class. The sums, minus the B maximum, are precisely −(d+1),…,−1 at the second head, 0 on the spine edge and 1,…,c+1 at the first head. Thus any positive even run has both equal-port choices. A run of any positive length alone can start with either exit 1,2: if odd, use an initial star with head 0, spine vertex labeled as the desired port, all other labels on its children, then append pairs. For a final run, input 1 always works: take pairs then if needed a final star with its spine vertex at rank 1 (the opposite class is just its head). Input 2 also works when the run is even.

## 2. A two-letter insertion

Suppose a nontrivial α row begins with a bare E at A rank 1. Insert H of widths c,d in that order directly after the E. In fact c≥1,d≥0 suffice. Keep E at A₁ and shift every other old A rank by d+2 and every B rank by c+2. Assign the following:

* First new site S=B_{c−1}, its head A₀, and children in B₀,…,B_{c+1} except B_{c−1},B_c.
* Second new site T=A_{d+3}, its head B_c, and children in A₂,…,A_{d+1}.

The old A₀ is now A_{d+2}, and the other ranks also fill without overlap. The first head contributes 0,…,c+1 except c, supplied by ES. The next head contributes c+2,…,c+d+1 and c+d+3. The edge ST supplies c+d+2. Replacing the old edge from E to its neighbor by the edge from T to that neighbor, each old rank sum has increased by c+d+4. Both ports are preserved. Reversal and rank complementation give the terminal version at output E of corank 1. The operations may be repeated, and may be applied at both ends.

## 3. Short α rows

In each seed put just one child at each head. In the table S is the list of spine ranks; H, K and I are head ranks, first-child ranks and cut positions in order of occupied sites. The first color A is used on even-numbered spine positions starting with 0. Input is always 1. A dash is an unconstrained output.

    word     S              H        K        I        q
    EH       1 1            0        0        1        -
    EHH      1 1 2          0 2      0 3      1 4      -
    EHE      1 0 0          2        1        2        2
    EHHE     1 0 3 1        0 3      2 2      0 4      2
    EHHE     1 1 2 2        0 3      0 3      1 4      1
    EHEHE    1 0 0 3 3      2 4      2 1      1 4      1
    EHEHHE   1 0 2 2 5 4    0 4 5    3 1 3    0 4 6    1
    EHHEHHE  1 0 4 3 3 6 6  0 1 5 7  2 2 5 4  0 3 6 7  1

For each head of rank h, insert its c−1 further children on the opposite axis at cut i given by I, just before the old rank i, or after all old ranks for an end cut. The following finite properties are verified directly by the table and in the script's base function.

* Each seed fills both rank intervals and its edge-sum interval. Every old edge has its endpoint in the growing axis at or above i if and only if its sum is at least i+h. The cut does not move the initial rank or change any specified final corank.
* Cuts on the same axis occur in the same strict order as their score cuts i+h. For opposite-axis insertions at (i,h),(j,g), one has h<j if and only if g≥i, equivalently i+h<j+g.

Consequently the consecutive new sums at each head start at i+h plus the total size of all insertions with earlier score cuts: for opposite axes just the earlier cut moves this head, for the same axis just the earlier cut moves its children. All old sums shift by exactly the insertions at or before them. Thus independent arbitrary positive widths are justified, not just checked up to a bound.

By §2 and the short rows:

* E H^r accepts input 1 with free output. Reversal allows the initial H^r E with output 1.
* E H^r E has 1→2 and 2→1 for every r≥1, and also 1→1 for even r≥2.
* E H^r E H^s E has 1→1 for all r,s≥1. Start with each run of length 1 or 2 of the required parity; for (2,1) reverse the (1,2) seed. Inflate both ends independently by §2.

## 4. Sufficient test and proof

The case k=1 follows from §1. Otherwise, before the next run maintain (Q,P,G). Q is a set of attainable exit ports after the previous run, P one after also taking the next E, G is a bit reserving a longer block: port 1 was available just before the E preceding the previous run. Store sets by 0=empty, 1={1}, 2={2}, 3={1,2}. All alternatives are independent, not simultaneous. Start at 310 using §1 and §3. Process **only internal runs**, one bit at a time, by the table

    state    0      1
    310      131    031
    131      331    031
    031      310    010
    331      331    031
    010      100    000
    100      031    021
    021      210    010
    210      110    010
    110      131    021
    000      000    000

Indeed Q' is P for an even run, empty for an odd one. P' includes 2 if 1∈Q; it includes 1 if 2∈Q, or if 1∈Q and the run is even, or if G is true. The last alternative appends the two-run block of §3. G' is true if 1∈Q. These rules give exactly the displayed table. At the end accept if 1∈Q or 1∈P, or if the last run is even and 2∈P, using §1 or §3. The test can be run on the reversed word instead.

With no 11 among internal bits only states 310,131,331,031 occur, all accepting for either last bit. For the second sufficient condition, orient to drop the first bit. Three consecutive 0 bits reset every nonzero state to 310,131 or 331. Between resets, before the first 11 only the four states just listed occur. The first 11 sends the state to 010. Thereafter, until the next reset, no further 11 is allowed, counting overlaps. The only transition to the dead state from a live one is from 010 on a 1; 010 itself is entered only on 1. The only live state not accepting an odd final run is 021; it too is entered only on 1, and can only occur after 11 within this segment. Hence all required words are accepted.

## Replay

Run `python3 bermond_full_04_runs.py`. The eight exact templates and their rank and score cuts are checked; the rest is regression, not the proof of the infinite statements. The script constructs concrete labelings for 7,469 accepted parity words through 13 runs (6,468 satisfying one of the two simple sufficient conditions), using varied run lengths and child widths, and checks all 2,438,980 edge differences and all vertex labels.
