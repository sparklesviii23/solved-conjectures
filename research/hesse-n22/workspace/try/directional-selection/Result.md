# Sharp flagged-Hesse witness theorem and the remaining global problem

The exact flagged-Hesse visibility is the worst visibility for an entire four-dimensional witness family, even when the competing POVM is optimized over all ququart measurements. The unrestricted qutrit and ququart conjectures remain open.

## The sharp result

Let $F$ project onto a flag line in dimension four. In its orthogonal qutrit space take any finite list of rank-one projectors $P_i$ admitting nonnegative weights with $\sum c_iP_i=I_3$. Allow any common offsets $b,g\in\mathbb R$ and keep the flag label:
$$
 W_f=0,\qquad W_i=P_i+bI_4+gF.
$$
At $v_4^{\rm Hesse}=0.78233002283305\ldots$, the maximum over labeled projective measurements is at least the maximum over **all** noisy POVMs for every such witness. The flagged-Hesse frame and an attaining witness give equality and a ceiling, so the uniform visibility for this family is exact. Common Hermitian shifts and positive rescaling preserve the result.

Only one of the blockwise Helstrom cases requires a new proof. Its optimizer is a qutrit Parseval frame plus a sharp flag. Select three rays, with singular values $h\ge m\ge l$ of their column matrix, and tilt the smallest left singular direction into the flag with cosine $z$. With $u_H^2=(1+3v_4^{\rm Hesse})/4$, the score surplus is at least
$$
 (h+m+zl)^2/3-3u_H^2+g(u_H^2-z^2).
$$
The tilt can vary with $g$ and the selected rays. Exact determinant moments of the frame rule out simultaneous failure of all the tilts. The intermediate range of the squared-overlap defect uses 11 bounded intervals in $g$, both infinite tails, and 5,431 rational boxes for the smallest singular value. Algebraic tangent estimates cover the equality limit. Other Helstrom cases follow from the sharp qutrit equal-trace theorem or a projective optimizer. [Full proof](ququart/Tilted-selection.md)

This resolves every witness in the stated family on every input. A different witness with outcome-dependent matrices can still separate a flagged frame. The theorem does not yet give a simulator for every flagged frame.

## Other exclusions

| Contact costs and dimension | Guaranteed visibility |
|---|---:|
| Qutrit rank-one costs, arbitrary directions and traces, admitting a kernel POVM | $4/\sqrt{21}>0.87287$ |
| Ququart rank-one costs under the same hypotheses | $2087/2500=0.8348$ |
| Qutrit costs $s_i(I-P_i)/2$, arbitrary positive traces, any complex Parseval frame | $19/25=0.760$ |
| Same qutrit costs with a Parseval subframe of at most six rays, including jointly real frames | $15863/20000=0.79315$ |

The rank refers to the dual cost matrices. General witnesses can have positive cost in several perpendicular directions even when every POVM effect has rank one. The pure-cost bounds extend to arbitrary orientations and unequal traces when the second eigenvalue divided by the trace is at most $0.029$ in dimension three or $0.0142$ in dimension four. In dimension three it suffices to find a suitably conditioned subset of low-secondary-eigenvalue costs; all discarded labels can be arbitrary. [Three-dimensional proof](anisotropy/Pure-pole.md) · [Mixed subsets](anisotropy/Mixed-subframe.md) · [Four-dimensional proof](Four-dimensional-pole.md) · [Unequal isotropic traces](weights/Six-rays.md)

## A target for the unrestricted proof

A strict counterexample in either dimension can be chosen with exactly $d^2$ independent rational rank-one effects of positive weight and rational corank-one cost matrices. This follows by duplicating contacts, approximating the Parseval frame by rational row isometries and preserving the strictly separated score. Consequently a positive proof can concentrate on this one stratum. It still has to hold uniformly as contacts approach its boundary.

In dimension three there is a further exact elimination. For nine labeled effects, failure is equivalent to simultaneous feasibility of 165 small semidefinite dual certificates, one for every label multiset of size three, sharing the same physical cost and contact tuple. Each certificate uses a Hermitian $3\times3$ common matrix and three scalar offsets. Strict inequalities allow rational coefficients. With the contact equations, these give a single finite existential polynomial system. The unresolved step is to show these certificates cannot all coexist at the Hesse root, or to exhibit a rational tuple on which they do coexist below it. In dimension four the labeled roof requires an extra two-plane optimization because the trace-constrained four-slot relaxation can be strictly loose. [Reduction and checker](Strict-counterexamples.md)

The rational test case checks both sides of the proof gate. Near Hesse, every projective assignment loses at $0.79312843$. At the exact Hesse root a rational basis wins for that same witness, with visibility clearance exceeding $6\times10^{-15}$. This eliminates the test witness at the target. A floating-point residual of that order would not distinguish the two conclusions.

## Replay

Run `python3 -IS verify_directional_selection.pyz`. The package replays the previous threshold and moment checks, the new arithmetic for the analytic proofs, the interval covers, both generic contact examples and the rational witness test. It uses only the Python standard library. An independent run from an empty directory passed. [Standalone verifier](verify_directional_selection.pyz) · [Replay output](replay.txt)
