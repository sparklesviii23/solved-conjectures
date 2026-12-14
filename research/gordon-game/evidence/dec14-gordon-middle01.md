# Gordon game: a middle-start win after a prescribed two-fifths prefix

Research note, 14 December 2026. This strengthens and simplifies dec14-gordon-walecki01.md if the first Black choice may vary. It uses 03's prescribed Walecki path but a different continuation. It is **not** a game-opening strategy: White has not been forced to follow the prefix.

Let p=2n+1 be any odd modulus, k≥2 and k+1≤n≤5k/2−1. Use ordinary positions. Starting at 0, traverse [0,k−1] by any permutation starting at 0 with distinct absolute successive differences, e.g. Walecki's 0,k−1,1,k−2,… . Jump by +k and traverse the reverse permutation translated by +k. The 2k−1 moves visit exactly [0,2k−1], end at k and use ±[1,k−1] and k. This is because reverse traversal negates each difference, and their distinct magnitudes are exactly 1,…,k−1.

**Theorem.** After this prefix Black wins by any first step r in
\[
     \max(k+1,\lceil n-k/2\rceil)\le r\le\min(n,2k-1)
\]
and subsequently always replying to White's step d by 1−d, modulo p. The interval is nonempty by hypothesis. In particular, for each n≥3 one can use k=⌈(2n+2)/5⌉ and prescribe 2k−1=(2/5+o(1))p moves.

**Proof.** Black's r reaches x=k+r. The unused vertices relative to x are the signed offsets
\[
      Y=[k-r,\,2n-k-r]\setminus\{0\}.
\]
The unused colors are [k+1,p−k] except r. In this interval the involution d↦1−d exchanges j+1 with −j (k≤j≤n−1), and fixes −n. The pair j=r−1 is damaged by the use of r.

Set a=r−k−1. There are exactly a undamaged pairs with k≤j≤r−2. At White turn i+1, after i complete replies, the current offset is i. Suppose 0≤i≤a≤k−2. For any legal White step to offset y, write the actual signed displacement d=y−i, so
\[
           k-r-i\le d\le 2n-k-r-i\le r-i.
\]
In particular this is a displacement of magnitude at most n, and if d<0 then −d≤r−k+i≤r−2. The unused colors show d must either be negative with magnitude j≥k or positive of form j+1, j≥k. In the positive case d≤r but d≠r. Thus **both** cases require one of the a undamaged pairs k≤j≤r−2. Every such pair used earlier is entirely exhausted. If a White move exists, i<a, its mate 1−d is available and distinct, and Black may reply to offset i+1. This target was in Y since 2n−k−r≥r−k, and is still unvisited: each previous and current White landing has been negative or at least k+1, and Black has visited only 0,…,i since the end of the prefix. The invariant advances. Once all a pairs are spent, if play lasts that long, White has no move. This proves the theorem.

The companion replay, dec14-gordon-middle01.py, checks every subsequent White option with the actual colors and vertices for n=3,…,36, every allowed k and r, using Walecki's permutation. It visits 1,941 supplied boards, 4,311,364 distinct White-turn states, 970,228 terminal states and 6,558,565 White moves with specified Black replies. No primality or sampling is used in that range.
