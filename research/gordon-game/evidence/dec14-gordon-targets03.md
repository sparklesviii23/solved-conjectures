# Gordon game: forcing a prescribed set of vertices except one

Private research checkpoint; no conclusion about the winning player. All positions and increments in this note are ordinary elements of the field F_p, p an odd prime, and V denotes the visited positions, T the spent increments together with 0. Their common size is t. A legal move e from x requires e outside T and x+e outside V.

**Theorem.** Suppose t=t₀ when a designated player is to move, and A is any set of m≥2 prescribed vertices. Put b=t₀+m. If p≥10⁶ b², the designated player can force all but at most one member of A to be visited in at most 32b rounds (one own move and one opponent move per round). In particular from the start this holds for arbitrary m≤√p/1000−1. No assumptions are made on how the initial position was reached.

Take R=32b, so t≤65b on this horizon and a linear number of legal choices persists. Stop when |U|≤1, where U=A∖V. At a round where some target in U can be reached immediately, reach such a target. Call all other rounds failures; on them U−x⊆T. We now specify the failure move.

### 1. Few denial rows are possible one step ahead

Set n=|U|≥2 and form the precomputed set

    X={z: |(U−z)∩T|≥max(1,n−2)}.

By counting incidences |X|≤nt/max(1,n−2)≤3t. Choose a legal e; write z=x+e+d for the new position after the opponent responds with d. If neither player has reached a target, and the next round is also a failure, then U−z⊆T∪{e,d}. Thus z∈X, except possibly when n=2 and neither required increment belonged to T. In that case for u≠v in U one would have u−z=e and v−z=d, hence 3e=2u−v−x. We always exclude both such values of e when n=2, so that the implication z∈X holds unconditionally.

### 2. Uniformly suppress new difference pairs

For each r∈(A−A)∖{0}, keep a weight w_r starting at 1. Say an otherwise admissible e is flagged at r when any of the following is true:

* e+r or e−r belongs to T;
* for some z∈X, the value d=z−x−e has d+r or d−r in T;
* for some z∈X, that same d satisfies d−e=r or d−e=−r.

For fixed r at most 2t+3t(2t+2)=6t²+8t choices are flagged, by counting one solution per affine equation (2 invertible). Among at least p−2t−2 admissible choices the flagged fraction is <1/32, since t≤65b and p≥10⁶b². By averaging we can choose an e whose flagged weights sum to at most 1/32 of their total. Double precisely these flagged weights. Do not update on nonfailures.

After at most R rounds the sum is at most m²(33/32)^R. Consequently no r was flagged on more than

    2 log₂ m + R log₂(33/32) ≤ 2m+2b

rounds, since (33/32)^16<2. In particular the policy is deterministic and uses no knowledge of the opposing strategy.

### 3. Contradiction from a final pair

Suppose u,v∈A are distinct and both unvisited after R rounds, and put r=v−u. Each failure row x has two distinct entries u−x, v−x in T already then. Over all failure rows these ordered pairs are distinct, since positions do not repeat. There are at least R−m failure rows.

Initially there are at most t₀ ordered pairs of difference r in T. Each round adds at most four, since each of two new entries is incident with at most two directed pairs of fixed difference. Except for the last round, rounds when a target is reached by either player, and rounds immediately preceding a nonfailure, a new such pair requires a flag at r: both rounds are failures with U unchanged in the intervening round, so §1 gives z∈X and §2 detects every possible new pair. The listed exceptions number at most 2m+1.

Thus

    R−m ≤ t₀ + 4(2m+1) + 4(2m+2b),

or R≤25b+4<32b, a contradiction.

The proof applies without any target regularity, even to a short arithmetic progression. The exponent 1/2 comes from the cost of excluding all possible next failure positions against all presently spent increments, not from an impossibility beyond that scale. It does not guarantee that the omitted vertex can be specified.
