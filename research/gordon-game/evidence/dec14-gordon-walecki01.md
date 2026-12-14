# Gordon game: a sweep after an explicit cooperative prefix shorter than the half-prefix

Research note. Uses 03's Walecki prefix. This is a forced Black win **after** the specified cooperative prefix, NOT proof from the opening. The shorter-prefix saving is a positive fraction of the board, not a finite-size extension. A second proof in 03's lane uses lagged cancellation in the subrange n≤2k and also allows more initial Black moves there.

**Theorem.** Let p=2n+1 be odd, 2≤k≤n−1, and
\[
                      n\le(1+\sqrt{3/2})k .
\]
Starting from 0 in the ordinary vertices of the Gordon game on Z/pZ, visit [0,k−1] in Walecki order 0,k−1,1,k−2,…, then take step +k and traverse the same order reversed and translated by +k. After these 2k−1 prescribed moves, Black can win by opening the continuation with +k+1 and following a deterministic response to every legal White choice. The assertion does not require primality. For p large one can take k=⌈n/(1+√(3/2))⌉; the prescribed prefix length divided by p tends to 1/(1+√(3/2))=0.4494897….

## 1. Coordinates

Successive Walecki differences have magnitudes k−1,…,1. Hence the prefix visits [0,2k−1], ends at k and spends ±1,…,±(k−1) and k, all distinct modulo p. Remaining vertices are indexed by i=0,…,L where L=2n−2k, standing for 2k+i. Black's step k+1 to index 1 is legal. The unused colors are now −k and the interval [k+2,p−k−1]. This interval splits into pairs
\[
          P_u=\{n+1-u,n+1+u\},\quad 1\le u\le n-k-1
\]
and a singleton P₀={n+1}, under d↦1−d. A White turn at index i with 1≤i<k can only move forward: a backward index difference has magnitude at most k−1. Consequently White's landing is j=i+d with d≥k+2 and j≤L. All such d belong to the paired interval since L=p−1−2k.

## 2. Rules and invariant

Suppose this is White turn a≥1 in the continuation, first White turn being numbered 1. Its current low index is i=a+t, where t is the total number of skipped low indices so far. Initially t=0. P₀,…,P_{t−1} are exhausted, P_t has precisely the color n+1−t available (including the case t=0), and every higher pair is either exhausted or untouched. Color −k is untouched.

* If d lies in an untouched pair, Black plays its mate 1−d; this would go to i+1. Keep t unchanged.
* Otherwise d=n+1−t, and White lands at j=a+n+1. Write δ=n−2k. Since j≤L, this exception is possible only for a≤δ−1. Let t′ be the least index of any still untouched pair. Black plays n+1+t′, the mate of n+1−t′. This would go to i+1+t′−t=a+1+t′. Replace t by t′.

In the exception t′ exists and t<t′≤a. Indeed before turn a at most a−1 positive-index pairs have been touched, as each exceptional turn touches at most one new positive pair, and an ordinary one also touches at most one. There are n−k−1≥δ−1 pairs. The candidate Black colors are unused and restore the invariant. Thus the post-reply t always satisfies
\[
         0\le t\le\max(0,\delta-1).
\]
It remains only to check target legality. Until the candidate index reaches k the Black landings are strictly increasing, positive and below all White landings. They are in range as well: the presence of White's just-completed move implies L≥k+3. Thus it suffices to rule out a first candidate index ≥k.

## 3. Counting White jumps

Suppose that after White's q-th move the proposed Black index is q+1+t≥k. Use t **after** this proposal. All q White jumps d_a were forward to distinct j_a≤L. The a-th departure index i_a was a plus the number of prior skips. No skips occur after turn δ−1. Therefore
\[
  \sum_{a=1}^q i_a\ \ge\ q(q+1)/2+t(q-\delta+1),
\]
also valid if q<δ−1, when the correction is nonpositive.

At least t White colors are ≥n+2−t: if t>0, the singleton and the first t−1 pairs have been exhausted, each with exactly one color played by White. The t largest distinct White colors therefore contribute at least t(n+2−t)+t(t−1)/2. Use the basic lower endpoint k+2 for the other q−t distinct colors. Combining,
\[
  \sum_{a=1}^q d_a\ \ge\
  q(k+2)+q(q-1)/2+t(k+\delta-q).
\]
The upper bound ∑j_a≤qL−q(q−1)/2 and j_a=i_a+d_a give
\[
              F(q)=q(2k+4\delta-3-3q)-2t(k+1)\ \ge\ 0 .
\]
But q≥k−1−t. On this ray F is strictly decreasing: its initial derivative is −4k+4δ+3+6t<0 from the bound on t and δ≤(√(3/2)−1)k. If δ≤0 then t=0 and F(k−1)<0. If δ>0 then k≥5, and
\[
\begin{split}
 F(k-1-t)&=(k-1)(-k+4\delta)+(2k-4\delta-5)t-3t^2\\
 &\le k(-k+4\delta)+(2k-4\delta)^2/12
            -2(k+\delta)/3+25/12<0 .
\end{split}
\]
Indeed the first two terms sum to (4δ²+8δk−2k²)/3≤0. This contradiction proves that the proposed reply always lands below k. Every White move has a legal Black response; finiteness concludes the proof.

## 4. Replay and limits

The companion Python checker generates the actual cooperative prefix and increments modulo p, enumerates every subsequent White choice in a modest range, applies the specified rule, and checks all color, target and invariant conditions at each turn. The count argument, not finite enumeration, covers all sizes. The main unknown remains how to force a suitable arrangement against arbitrary earlier White choices. The fact that the prescribed prefix is legal does not establish such force. The provided range n=3,…,24 includes 153 prescribed boards; the exact counts are 95,858 distinct White-turn calls, 21,623 terminal calls, 149,433 ordinary arcs and 3 exceptional arcs.
