# Contraction in consecutive long halving phases

**Pomirleanu Vlad-Andrei · 2 December 2026**

Use the [complete phase formula](phase-halving-budget.md), with s=z/V immediately following h halvings. Before the run z/V lies in (−1,1/2), so for h≥3, −1/16<s<1/8; for h≥4 the positive bound improves to 1/32. The phase multiplier is 2(p+q+2)/(3pq)+(2p−q−2)s/(3pq). Exclude (1,1), (1,3), (3,1), (1,5), (5,1).

If p,q≥3 the nominal multiplier is at most 16/27 and the relative correction at most 1/8, giving at most 2/3. If one divisor is 1 and the other at least 11, the same computation gives (28/33)(9/8)=21/22. For (1,7) use its slope −1/3 and s>−1/16 to get 109/112. For (7,1), slope 11/21, the bound is 31/32 for h≥4 and 57/56 for h=3. Thus only (7,1,3) may grow, and all other factors are at most 109/112.

If both consecutive phases are (7,1,3), the first leaves difference equal to the positive second coordinate just before its two nonhalving steps, since (a,b)→(b,(a+b)/7)→((a+b)/7,b+(a+b)/7). After three more halvings the difference is negative, so the second multiplier is at most 20/21. Therefore two consecutive phases meeting the stated hypotheses contract by at most (57/56)(109/112)=6213/6272<1. Iteration rules out a fixed positive primitive orbit staying forever in this class since V≥3. It does not rule out short halving phases or recurring growth types in the excluded set, and Conway’s conjecture remains open.

[Exact supporting replay](verify_long_gap_contraction.py).
