# A rigorous projective score ceiling, and how to search for a disproof

## The fixed target

Use v0 = 3911649/5000000 exactly. The archive already certifies that Hesse can be simulated there. Do not optimize v and do not interpret numeric solver failure as a witness. Seek a measurement E and a Hermitian score tuple W for which
    Σ_a Tr[W_a D_v0(E)_a] > B
and prove **every** projective measurement with classical relabeling scores at most B. This is a complete disproof criterion. The candidate need not be globally extremal or remotely close to an optimizer.

## Proof of the roof

A randomized relabeling cannot increase the maximum of a linear score. Refine a projective measurement into an orthonormal basis and use deterministic labels. Group basis vectors with the same label: resulting orthogonal projectors P_a have ranks r_a summing to four, with zero ranks permitted. For each rank multiset choose a Hermitian Y and real shifts t_a such that
    Y + t_a I − W_a ≽ 0 for every occurring label a.
Then
    Σ_a Tr(W_a P_a) ≤ Σ_a Tr((Y+t_a I)P_a)
                   = Tr(Y) + Σ_a r_a t_a.
Here the first inequality uses positivity of the trace of a product of two positive semidefinite matrices. Maximizing the displayed upper bound across **all** rank patterns gives a valid projective ceiling. All 3,876 rank multisets for up to sixteen labels can be enumerated. Proved symmetries can reduce this list, as the Hesse witness reduces 715 patterns to 15. The constraints are sufficient, not always tight: if they overestimate the true projective score, do not read that failure as evidence for or against Hesse.

In `replays/verify_generic_roof.py`, rational matrix positivity is checked with all principal minors, not floating-point eigenvalues. The included fixture exercises the whole certificate on a small nonprojective example. The archived Hesse benchmark itself supplies a nontrivial four-dimensional proof with algebraic rather than rational entries. The new verifier is a general proof tool, not an actual new Hesse counterexample.

## What I would run next

1. Generate score families that reward **coherent overlaps across both putative blocks**, not more orthogonal direct sums. Use genuinely asymmetric frames or give scores different outcome-dependent scalar offsets; dropping scalar offsets can remove useful witnesses.
2. For each fixed W, find the best noisy general-measurement score by one SDP. Its optimizer gives a candidate. Construct or rationalize a positive normalized measurement before evaluating the final score.
3. In parallel, find which rank patterns can approach the candidate score and prioritize those. Solve the roof conditions for all remaining patterns, using symmetry only if exactly justified. Insist on a comfortably positive proposal margin at the fixed v0, since rounding a valid certificate can only spend that margin.
4. If a proposed gap vanishes when a missing basis is added, reject the proposal. If a gap survives but the rank-relaxed roof is too loose, certify the handful of high-scoring basis problems by an orthogonality-aware polynomial bound or explicit interval coverage. Never claim a result from a sampled basis library.

This makes the search asymmetric: **one score with a proved positive gap ends the problem; any number of failed candidates means only that this search strategy has not worked**. For a proof in the other direction, the same dual formulation shows the universal support comparison needed; no computed candidate list covers it.

## The roof and candidate score we already have

For the archived Hesse witness, write P_q for the qutrit projector, P_f for the flag projector, and P_i for the nine Hesse rank-one qutrit projectors. The score is W_i=P_i−(17/25)P_q−(19631/100000)P_f, with W_f=0. The archived exact verifier proves the projective score is at most B=549207/1000000. At v0 the largest score attainable by **any** noisy POVM with those labels is exactly Hesse's score, 0.5492057242785, below B.

Proof: put a=17/25, b=19631/100000, c=(1−v0)(1−3a−b)/4, and q=v0(1−a)+c>0. The noisy-score operator D_v0(W_i) has q along P_i, −v0 a+c<0 on the other two qutrit dimensions, and −v0 b+c<0 on the flag. Hence Y=q P_q dominates every D_v0(W_i) and D_v0(W_f)=0. For any POVM, its noisy score is at most Tr(Y)=3q. Hesse attains 3q, since its qutrit effects are P_i/3 supported on the q eigenlines and the flag contributes zero. This calculation proves that searching over more candidates with this **fixed witness and existing roof** cannot produce our target positive gap. It does not claim the roof is tight or imply any global Hesse optimality. In fact no other measurement achieves a strictly better score than Hesse on this witness at v0, regardless of how tightly its projective ceiling is later certified.

The practical next step is to change the scoring rule, not the target visibility or number of sampled rivals. Replay this rational check with `python verify_existing_roof_gate.py`.
