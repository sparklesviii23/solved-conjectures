# Resolve the unrestricted Hesse conjectures

Work in this project. Prove that every finite qutrit POVM is projectively simulable after depolarization at \(t_3=(1+4\cos(\pi/9))/6\), or give a certified counterexample. Then attack the unrestricted ququart problem at the algebraic flagged-Hesse threshold \(t_4\) in `try/Exact-threshold.md`. Allow arbitrary complex effects, traces and outcome labels. Preserve existing certificates. Put new work in `try/free-mass-cover/`.

## Start from the checks that determine the strategy

Replay `python3 -IS try/joint-certificates/verify_joint_certificates.pyz` and `python3 -IS try/verify_pgm.pyz`. The certified unrestricted lower bounds are \(2703/4000\) and \(5669/10000\), respectively. On the Weyl orbit of \((0,4,5)/\sqrt{41}\), determinant-weighted selection with optimal conditional triples and the best binary fallback already has worst-case visibility below \(0.789560<t_3\). On the archived tuple with 164 failed assignments, the surviving coordinate basis passes at \(0.999\). Use these as regressions for the selection rule and for the direction of the inequalities. Failure counts do not quantify separation.

There is a separate exact test of greedy pair selection. On the Weyl orbit of \((0,1,1)/\sqrt2\), use the costs from `try/PGM-door.md` with \(k=2477/5000\) and put \(h=(1-k)/2\). The squared spectral distance \(\lambda_{\max}(T_a-T_b)^2\) is \(3h^2\) within one missing-coordinate group and \((k-h)^2+2h^2\) across groups. Their difference is \(k(1-2k)>0\). Every completion of any of the nine top unordered pairs has visibility at most \(396379641/500000000=0.792759282<t_3\). Yet the basis \(2\mathbf1\mathbf1^\top/3-I\) on labels \((0,3,6)\) reaches \(12523/15000>t_3\). To reproduce the upper bound, apply `verify_pgm.orbit` to `try/pgm_sic_certificate.json` and take the minimum certified cost over rows \((0,1,j)\), \(3\le j\le8\). Weyl symmetry covers the other top pairs. A third label with the same missing coordinate costs at least \(k\). Use this fixture to check adaptive pattern selection.

## Eliminate the unknown costs before searching over frames

For a physical frame of rank-one projectors \(P_i\), some \(c_i>0\) satisfy \(\sum_i c_iP_i=I_d\). Set \(Q_i=I_d-P_i\) and \(\alpha=(1-v)/d\). Let \(\mathcal P\) be the convex hull of actual labeled projective measurements, allowing repeated and unused labels. For \(F\in\mathcal P\), write \(\tau_i=\operatorname{tr}F_i\). Establish and implement this fixed-frame equivalence:

\[
\text{Every complementary cost tuple has a passing labeled basis}
\quad\Longleftrightarrow\quad
\exists F\in\mathcal P\quad Q_iF_iQ_i\preceq\alpha\tau_i Q_i\quad\text{for every }i.
\]

To verify it, normalize the positive costs by \(A_i=Q_iA_iQ_i\), \(\sum_i\operatorname{tr}A_i=1\). Apply compact bilinear minimax to \(\sum_i\operatorname{tr}[A_i(F_i-\alpha\tau_i I)]\). Maximizing over costs after exchanging extrema gives the largest complementary eigenvalue over all labels. Its minimum over \(F\) is the signed joint margin. Positive means a common strict separator. A feasible mixture covers every cost on these kernels. Universal coverage implies the conjecture by the contact reduction in `try/directional-selection/Strict-counterexamples.md`.

In dimension three, let each of the 165 multisets \(S\) have a free mass \(\lambda_S\ge0\) with \(\sum_S\lambda_S=1\). If label \(i\) occurs \(n_{Si}>0\) times, introduce \(Z_{Si}\succeq0\) with

\[
\sum_i Z_{Si}=\lambda_S I_3,\qquad
\operatorname{tr} Z_{Si}=n_{Si}\lambda_S,\qquad F_i=\sum_{S\ni i}Z_{Si}.
\]

The exact qutrit three-slot theorem makes this a finite SDP. Repeated slots can share their aggregated effect equally. Leave both \(\lambda_S\) and \(\tau_i\) free. On the cost side use the 9 constants, 72 ordered pair tests and 84 distinct triples on the **same** costs. For \(S=(a,a,b)\), passing is \(\lambda_{\max}(T_a-T_b)\ge v(2s_a+s_b)/3\), where \(s_i=\operatorname{tr}A_i\) and \(T_i=A_i-s_iI/3\). Any omitted pattern must be restored or bounded before declaring separation. See `try/joint-certificates/qutrit-structure/Three-median.md`.

## Turn a successful mixture into a theorem about nearby frames

This is the main proof target. For each used label of a *fixed* mixture put \(u_i=\tau_i-\operatorname{tr}(P_iF_i)\). The qutrit compression condition is exactly

\[
2\alpha\tau_i-u_i\ge0,\qquad
\alpha^2\tau_i^2-\alpha\tau_i u_i+\operatorname{tr}(P_i\operatorname{adj}F_i)\ge0.
\]

These are the trace and determinant tests on the two-dimensional complement. **Both are affine in the variable projector \(P_i\).** Every verified mixture therefore describes an explicit region of frames. Unused labels can be anywhere. A subset of labeled rays suffices if its mixture satisfies the tests. Allow common unitary rotations and track label permutations explicitly.

First recover a sharp certificate at Hesse, a passing certificate on the determinant-law obstruction, and the three-ray certificate on the one-survivor fixture. On the latter, total fidelity exceeds \(2.998\), so each used ray leaks less than \(1/500\). That basis covers every complementary cost on those kernels at \(497/500\), regardless of the other six rays. For a coverage radius optimize slack relative to \(\tau_i\) on used labels. A zero absolute slack on an unused label is automatic.

Then alternate two workers on the **same unresolved configurations**. One builds sparse mixtures and proves where their affine tests hold. The other seeks a physical support outside every verified region and optimizes the full signed margin there. Use the sharp equal-trace isotropic theorem in `try/global-door/Sharp-qutrit-isotropic.md` and the reducible theorem in `try/reducible/Reducible.md` under their separate hypotheses. Prioritize an analytic selection or exchange lemma completing the cover. For a computational proof, exploit \(I_3/3\in\operatorname{conv}\{P_i\}\) to prune impossible collections of ray cells by a traceless separating matrix. At equality use the existing labeled POVM neighborhoods in `try/variational/Local-curvature.md`, checking the effect-norm hypotheses when transferring from rays. Justify completeness at degeneracies, at region boundaries and for all necessary support sizes, or invoke the archived full-support strict-counterexample reduction with its hypotheses. Replay the proof independently. A feasible point at one frame certifies precisely the cost family that the mixture covers.

## Accept either sign and continue to dimension four

- **Qutrit disproof.** From a strictly positive joint margin extract one physical rational tuple at a rational \(v<t_3\). Verify PSD, normalization, contact and strict failure for every labeled multiset with `python3 -IS try/directional-selection/strict-gap/check_qutrit.py --below-hesse candidate.json`. A trial median center gives an upper bound on its minimum. A passing triple needs a certified lower bound on that minimum or a primal projective certificate.
- **Qutrit proof.** Supply the universal covering theorem or an exhaustively verified cover at the exact algebraic target. Record any uncovered region precisely if the proof stalls. An improved lower bound is a separate result.
- **Ququarts.** Carry the fixed-frame minimax identity over with \(\alpha=(1-t_4)/4\). For a mixture of genuine ququart bases, the three nonleading coefficients in \(\operatorname{tr}\!\left[P_i\operatorname{adj}((z+\alpha\tau_i)I_4-F_i)\right]\) are affine tests in \(P_i\). Their nonnegativity is equivalent to the three-dimensional compression being PSD by real-rootedness. Start with actual bases and test the unresolved qutrit-plus-flag and irreducible families. For a proposed separator, certify the entire labeled ONB roof via the rank-two plane and its complement in `try/global-door/geometry/Geometry.md` if the rank-pattern relaxation is loose. A fractional four-slot solution alone cannot certify a physical simulator. Begin this work after the qutrit verdict or a precisely documented qutrit obstruction, with no intermediate visibility requirement.

Report each dimension separately. For a resolution, deliver the proof or strict counterexample plus a standalone exact or rigorous interval verifier runnable from an empty directory. If a dimension remains open, give the strongest verified statement, the first unclosed inequality or uncovered family, and the data needed to reproduce it.
