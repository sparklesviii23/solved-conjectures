# Showcase Showdown: the normal players can collude

**Result: disproved.** In the three-player no-information game with a designated tiebreak winner, both ordinary players can increase their individual winning probabilities by jointly replacing their Nash thresholds with **1/2**. The privileged player keeps the published Nash strategy. The gain for **each** deviator exceeds **0.551 percentage points**.

**Target:** the strong-Nash/no-collusion prediction in Remark 9 of Bayón et al., [arXiv:2504.08822, §6.3](https://arxiv.org/html/2504.08822v1#S6.SS3), [journal DOI](https://doi.org/10.1016/j.amc.2025.129368). This is not the paper's numbered Conjecture 1 on threshold monotonicity. The result does not address uniqueness, other game variants, or formal coalition-proofness (which requires a self-enforcing deviation). It does not contradict Proposition 7: an ordinary Nash equilibrium rules out individual, not coordinated, improvements.

## Model and equations

Players independently spin uniform increments on [0,1] until the running sum reaches their chosen threshold. Exceeding 1 means a bust, recorded as score 0. If everyone busts, the privileged player wins. Positive ties have probability zero. The source's score law for threshold z has bust mass 1−exp(z)(1−z) and constant density exp(z) on [z,1]. Take a common ordinary threshold x and privileged threshold y with x≤y. Put

    a = exp(x), b = exp(y), d = 1−y,
    P = 1−a(1−x), Q = 1−bd, H(t)=1−a(1−t),
    J = ∫[x,y] H(t) dt = (y−x)[1−a(1−(x+y)/2)],
    I = ∫[y,1] H(t)² dt = d−ad²+a²d³/3,
    K = ∫[y,1] H(t)[1−b(1−t)] dt = d−(a+b)d²/2+abd³/3.

The Nash threshold system in the proof of Proposition 7 specializes to F=G=0, where

    F = PQ−QJ−K,              G = H(y)²−yP²−I.

Indeed, at the ordinary threshold the stopping payoff is PQ. If the player continues, stopping payoffs for the next positive increment integrate to QJ+K; a bust loses. At the privileged threshold stopping pays H(y)²; continuing pays I plus yP², since a bust still wins against two busts. These are precisely the two indifference identities in the source proof. Lemma 9 and Proposition 7 identify the unique threshold solution with the equilibrium under consideration.

## Enclosing the equilibrium without trusting the rounded table

Let X=[0.6685, 0.6689] and Y=[0.7399, 0.7403], with endpoints xl,xr and yl,yr. All decimals here are exact rationals. On this rectangle, a<2, P>0.33, y−x<0.08, d<0.27. Also 0<P≤H(y)≤1. Differentiating gives:

* F_y = by(P−J)+b∫[y,1]H(t)(1−t)dt > 0, since J≤y−x<P.
* G_x = −2adH(y)−2yPax + ad²−2a²d³/3 < 0: specifically 2H(y)>2(1−2·0.27)>d.
* G_y = 2aH(y)−P²+H(y)² > 0.

The two bundled exact arithmetic implementations certify the corner signs:

    F(xl,yr) < −0.000060,     F(xr,yl) > 0.000046,
    G(xl,yl) < −0.000173,     G(xr,yr) > 0.000204.

Hence G(x,yl)<0<G(x,yr) throughout X. Its strict increase in y gives a unique zero y(x) in Y for every x in X. This branch is continuous (e.g. by the implicit function theorem, since G_y>0). Because F is increasing in y, F(xl,y(xl))<0<F(xr,y(xr)). The intermediate value theorem yields a simultaneous root in X×Y. By the source's uniqueness lemma this is the equilibrium pair.

## Profitable deviation

For any such x,y the privileged winning probability is

    W(x,y) = QP² + bI.

The first term counts a three-way bust. The second integrates the density b of a successful privileged score t against the probability H(t)² of beating both opponents; it applies equally off equilibrium. On replacing x by 1/2, both ordinary players still use identical strategies, and tie-breaking never favors one of them over the other. Each thus wins with probability (1−W)/2 in both profiles. Exact interval evaluation over X×Y yields

    W(x,y) > 0.37070,         W(1/2,y) < 0.35968.

Consequently each ordinary player gains strictly more than (0.37070−0.35968)/2 = 0.00551. This one coalition at n=3 refutes the proposed strong equilibrium and the claimed safety of the privileged player's winning probability.

## Replay and verification scope

    python3 verify.py
    lean Proof.lean

No third-party packages are needed; Lean tested with 4.19.0. Python uses exact fractions for all interval operations; printed endpoints are rounded outwards. For u∈[0,1], the exponential is bounded below by the sum through degree 20 and above by that sum plus twice term 21 (later consecutive ratios are ≤1/22). Monotonicity encloses the exponential throughout an interval. Products use all four endpoint products.

Lean independently recomputes the signed corners, inputs to the monotonicity proof, and both payoff enclosures with integer intervals at scale 10¹². It rounds products and positive divisions outwards and uses the same Taylor tail estimate. Lean proves the finite arithmetic by kernel reduction. The score law, the real-analysis soundness of the enclosure arithmetic, the derivative and existence arguments and their game-theoretic interpretation are mathematical arguments above, **not an end-to-end Lean formalization**. No priority claim is made.
