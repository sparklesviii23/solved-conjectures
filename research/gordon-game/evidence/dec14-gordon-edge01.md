# Gordon game: an exact endpoint correction by a two-wing pressure count

Research note, 14 December 2026. In addition to the range in dec14-gordon-middle01.md, the following endpoint works.

**Claim.** For k≥2 and n=⌊5k/2⌋, p=2n+1, start after the same 2k−1-move Walecki-and-reverse prefix. Black wins by first playing r=2k. Except for a short finite correction when k=2,4,6, a deterministic elementary response settles every branch. This is an outcome at an explicitly prescribed board, not a solution from an empty board.

Write offsets from x=3k as in middle01. Before White's turn numbered i+1, let the current offset be i. For 0≤i≤k−2 White can only use one of the k−1 pairs
\[
          \{k+1+u,-k-u\},\qquad 0\le u\le k-2.
\]
Indeed the unvisited offsets initially range from −k to k+1+B (except 0), with B=k−2 if k is odd and B=k−1 if k is even. Thus the only other possible displacement is +2k, already spent. As before, reply by 1−d after step d: this lands on i+1 since all White landings are negative or at least k+1. If White survives k−1 such replies, at i=k−1 the only possible next move is −(2k−1) to offset −k. If this is legal then after it the remaining colors are exactly [2k+1,p−2k].

## The two wings

Write L_ℓ=−k+ℓ and R_b=k+1+b, where 0≤ℓ≤k−1 and 0≤b≤B. Immediately before the last White move to L₀, each earlier White move was to one of

* L_ℓ where ℓ=i−u≥1;
* R_b where b=i+u.

The values i and u separately ran through 0,…,K−1 where K=k−1. Set f equal to the number of right hits, g=K−f the number of left hits, and write ∑_R i for the sum of the f departure indices which gave right hits. Since ∑i=∑u,
\[
 \sum \ell=\sum b-2\sum_R i.
\]
The sums are over previously hit indices on the respective wing. The three deviations
\[
 d_L=\sum \ell-g(g+1)/2,\quad
 d_R=fB-f(f-1)/2-\sum b,\quad
 d_I=\sum_R i-f(f-1)/2
\]
are nonnegative by distinctness. They satisfy
\[
 d_L+d_R+2d_I=fB-3f(f-1)/2-g(g+1)/2=:S.
\]

If k is odd, 2S=−(2f−K)(2f−K−1), forcing f=K/2 and all three deviations zero. Then R₀ is unvisited and L₁ visited.

If k=2h is even, put f=h+u′, g=h−1−u′. Now S=h−2(u′)². Suppose h≥4. In particular g≥1 and f≥1.

* If R₀ was hit then d_R≥B−f+1=g+1. Thus u′−2(u′)²≥0, so u′=0 and this lower bound is tight. The right hits are exactly 0 and the f−1 largest indices, so R₁ is free. Also d_L=0 and L₁,L₂ were both hit.
* If L₁ is free, d_L≥g. Hence 1+u′−2(u′)²≥0, giving u′=0 or 1. For u′=0, g=h−1≥3, d_L≤g+1 so L₂,L₃ are both occupied; missing either as well as L₁ would cost at least 2g−1. Since d_R≤1, R₀,R₂ are both free: to include either would cost at least h−2. For u′=1 the bound d_L≥g is tight and d_R=0, so left hits are precisely 2,…,g+1=h−1 and right hits begin at h−1. The same conclusion follows.

## Terminal response

From L₀, play to R₀ if free, otherwise R₁. These steps have positive length 2k+1+b in the remaining interval. From R_b an answer must go to some L_ℓ with ℓ≤b+1, since the only other free offset off those wings is k and all available steps have both cyclic magnitudes ≥2k. The only possible continuation is therefore b=0 with White going to L₁, in the even k≥8 case with R₂ free and L₂,L₃ occupied. Reply to R₂. This uses color 2k+2, different from the first step 2k+1 and White's 3k+1. There are no remaining replies.

For k=2,4,6 switch to exact minimax on Black turns immediately after White's move at any i≥k−3, instead of necessarily replying 1−d then. The companion standard-library Python replay dec14-gordon-edge01.py checks all such continuations literally by the rules, with 4, 82, 777 distinct minimax calls respectively. It additionally runs the elementary strategy for odd k=3,…,11 and k=8,10; the latter two include respectively 128 and 794 final negative moves to L₀ and 11 and 29 nontrivial terminal corrections through L₁.
