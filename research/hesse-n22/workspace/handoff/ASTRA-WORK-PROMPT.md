# Resolve flagged-Hesse extremality in dimension four

Read ../README.md, ../REPLAY.md, ../NEXT-PROOF-TARGET.md and WITNESS-SEARCH-REPORT-AS-RECEIVED.txt. Check the problem against https://arxiv.org/abs/2508.03652. Replay the exact Hesse certificate and the old-score regression test. Do not publish or push. Preserve the source files.

## Finish line

For a four-dimensional POVM E, D_v(E)_a=v E_a+(1-v)Tr(E_a)I/4. Let P_N be the convex hull of all 4D PVMs with N labels, including repeated labels, zero effects and classical randomness. The conjecture says that flagged Hesse minimizes the visibility threshold v*(E)=max{v:D_v(E) in P_N}. Hesse's exact v* is not assumed known.

- **Disprove** by finding an explicit E, a Hermitian score W and a valid upper bound B over all labeled PVMs with <W,D_v0(E)> > B at the fixed rational v0=3911649/5000000, where Hesse already has an exact simulability proof. The rival need not be optimal.
- **Prove** only by universally comparing v*(E) to v*(Hesse), or by simulation at Hesse's actual threshold. Universality at v0 would be useful but does not alone suffice.
- No decimal hillclimb, candidate count, sampled maximum, or solver tolerance is a proof. Label results PROVED, DISPROVED or OPEN.

## Check the new report before repeating any searches

Locate or request the three payloads listed in START-HERE.md. Re-evaluate its strongest asymmetric witness and saved orthonormal basis. It reports a candidate score 0.1507531278, legal basis score 0.1602419802, and numerical rank-pattern upper value 0.1602425899. If confirmed, tightening this particular roof cannot rescue that candidate. These are diagnostics rather than exact certificates. In the old checked Hesse score, Hesse already maximizes the noisy POVM support function: more candidates under that score cannot help.

## Main attack: find a score while letting full PVMs try to break it

1. Characterize the *whole* active projective face near the reference Hesse score, not just one winning basis. Verify whether the 144 reported active bases are complete, up to proved symmetries. Verify the maximizing noisy POVM face too. For direction H, the directional derivative of each support function is max <H,X> over its own maximizing face. Subtract those two directional maxima to obtain the derivative of the gap. Optimize first-order directions against the whole active projective face for a fixed active noisy POVM; test truly flat directions only if no improving direction survives. Equal scores on a list of active bases do not prove flatness. In second order reoptimize the projective bases, including near-active ones; their motion can erase any apparent gain.
2. Start genuinely different asymmetric complex frames in C^4, with diverse nonzero 5–16 output counts. Normalize columns f_a by S^(-1/2) where S=sum f_a f_a^*. Test for a nontrivial common reducing projector, rather than declaring novelty from an off-block norm in one gauge. Global unitary rotations of Hesse are equivalent, not new candidates. Keep outcome-dependent scalar offsets and quotient out only common matrix gauge and overall scale. Compare margins under a fixed witness norm.
3. For fixed E, use an LP or convex QP over a library of actual PVMs to learn W with the largest margin. Then attack W by maximizing sum_i max_a <u_i,W_a u_i> over complex orthonormal bases. Add strong legal bases to the library and repeat. Numerical basis searches give lower bounds on the projective maximum, not upper bounds. For fixed W, optimize E by a separate POVM SDP: its dual is min Tr(Y) subject to Y>=D_v0(W_a) for all a. Joint E,W optimization is not convex.
4. Where practical, for fixed E optimize W and its rank-pattern roof *together* in one convex SDP with a witness norm bound. For each nonnegative integer r with sum r_a=4, require Y_r+t_(r,a)I>=W_a for occupied labels and Tr(Y_r)+sum r_a t_(r,a)<=B. Maximize <W,D_v0(E)>-B. Reuse the archived generic roof checker. A negative result may only show this relaxation is loose. Separate true PVM failures from roof looseness. For a stable gap constrained by very few patterns, certify them by orthogonality-aware exact SOS or rigorous full interval coverage. A common majorizer W_a<=Y with no rank-dependent shifts cannot furnish a gap: D_v0 is positive, so D_v0(Y) bounds every noisy score operator and has the same trace.

## Exact deliverables and pivot

Save W, E and a certificate for every rank pattern, with exact rational or explicitly algebraic entries (or verified intervals). Verify PSD, normalization, all rank certificates, and strict positive gap independently of the optimizer. For a trial E with singular effects, small mixing with a full-rank trivial POVM can create room for exact rounding; retain the score-loss budget. Test the verifier on a deliberately broken input. Report three separate numbers: certified candidate lower score, best legal PVM lower score, and certified projective upper score.

If no gap survives, record the exact bottleneck: actual adversaries, loose relaxation, or rounding. Change the proof method rather than blindly increasing seeds. For the positive direction, seek an explicit universal projective simulation or a rigorously exhaustive reduction of support-function comparisons. Verify any rank-one/extremal reduction including outcome merging. Do not treat checking a symmetric family as universal. Save all code, seeds, a proof note and a short research log. If OPEN, state the strongest verified result and one next test that could genuinely change it.
