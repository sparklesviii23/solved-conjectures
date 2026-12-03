# An unrestricted qutrit floor of 26833/40000

Every finite qutrit POVM is projectively simulable after depolarization at visibility **26833/40000 = 0.670825**. The exact improvement over 0.6707351564 is **224609/2500000000**. The new step is a partition by the physical trace ratio in the ordered-switch and Gram/recovery argument. The separate four-coordinate Flag-SOS experiment measures what independent-draw factorization alone can establish. Global extremality of Hesse and flagged Hesse remains open.

| Proof | Visibility | Exact cover | Proposal solves and wall time |
|---|---:|---|---:|
| Polynomial-free Flag-SOS | 315541/500000 | 1 root | 1 in 3.98 s |
| Polynomial-free adaptive replay | 15777/25000 | 3 leaves | 5 in 4.98 s |
| Full Flag-SOS | 83799827/125000000 | 1 root or 10 leaves | 1 in 0.94 s or 20 in 12.72 s |
| Ordered-switch and Gram/recovery | 26833/40000 | 6 trace-ratio leaves, 730 Bernstein cells | 11 in 4.21 s on a fresh rerun |

The polynomial-free improvement over 0.63017095 is exactly 18221/20000000. Timings are for the listed searches, excluding exploratory trials and independent verification.

## Physical proof

Use the archived qutrit contact reduction and the fixed Gram/recovery simulator from v2. At a hypothetical separating witness, choose at most nine contact rays with Parseval weights, pad with zero weights and copies of the minimum label, and put the positive cost traces in descending order. A zero cost already passes by a constant-label strategy. Scale the minimum trace to one. Put t=(1−v)/3, R=1/t−2, K=1−t, p_j=c_j/3 and M=max s_j. Binary failure implies 1≤M≤R. Write h for the first label and a for the last, b_j=Tr(P_j A_a), x_j=Tr(P_h P_j), and g_j=t(R−s_j). Then b_a=0, Σc_j b_j=1, Σc_j x_j=1, x_h=1 and 0≤x_j≤1. Write b_h=θg_h with 0≤θ≤1. The inherited switched-column inequalities are b_j≤g_j and, for all q>0,

    b_j ≤ (1+q)[g_h+(K x_j−t)(s_j−1)] + [(2+q+1/q)x_j−(1+q)] b_h.

The derivation by projection onto the complement of h is in the v2 Recovery-and-polar note. The inherited lower score is

    G = (w−v+3uv Σp_j²) Σp_j s_j + v Σs_j (A p_j³+B p_j²).

The portable checker replays the inherited simulator certificate and matches its constants. Joint failure implies G≤0. On each trace-ratio interval choose multipliers e≥0 and 0≤L_j≤e. Weight the two upper bounds by L_j and e−L_j. The stored D_j,H_j satisfy D_j,H_j≥d=e−L_j and (D_j−d)(H_j−d)≥d². For d>0 take q=D_j/d−1, so the coefficient D_j is exact and only the coefficient on a nonnegative term may grow. At d=0 the limit after division by 1+q permits the extra D_j term. At h use the exact cost θg_h and at a use zero. This yields e≤U, a summed upper bound. A strict lower bound on G−U+e contradicts joint failure.

For fixed p, overlaps and θ, G−U+e is affine in the ordered traces. For M>1, the normalized coordinates (s_j−1)/(M−1) form a decreasing sequence from one to zero. Their successive differences express the sequence as a convex combination of prefix indicators. Holding each prefix fixed, the trace vector interpolates between the two interval endpoints in M. At M=1 there is only the all-low tuple. The score is affine in θ at each such vertex. Thus it suffices to check both trace endpoints, all eligible prefix lengths k, and both θ endpoints (one if g_h=0). Multipliers are common across these tests within a leaf. Vertex-specific bounds are applied after this interpolation reduction.

On each vertex, write the overlap cost as Σc_j x_j d_j. Reserving x_h=1 gives the upper bound τ+c_h(d_h−τ)+Σ_(j≠h)c_j max(0,d_j−τ). The checker verifies each affine slope against this expression. Let z be the mass on the k high labels. The equalized group weights are z/k and (1−z)/(9−k), with the empty group omitted. At a group mean m, the cubic Taylor remainder is (p_j+2m)(p_j−m)². Together with the quadratic terms it pays at least v[s_group(B+2Am)+3u Σp_js_j] times the sum of squared deviations. Completing squares controls the unequal affine slopes; the verifier uses a lower endpoint bound for each positive denominator. Four exact Bernstein coefficients then bound the remaining cubic on each rational z interval. The strictly positive net minima cover all weights. The six outer leaves cover [1,R] exactly. The certificate is ratio_26833_40000.json and the scalar arithmetic is in ratio_proof.py.

## What the four-scalar experiment resolves

The first 302 numerical probes took 17.83 s. On the prescribed visibility grid the highest visibility at which every sampled pin closed was 13/20 in each of polynomial-free, 7A-only and full mode. All 60 closures have exact separators. At every higher tested visibility at least one full-mode pin has an exact feasible completion. In particular 13/20 is a finite-grid result; a different polynomial-free pin survives there. Pinning their own first three means excludes both historical v2 vectors at 0.670399 and 0.75. Different exact completions survive at the same triples.

The full tree reaches 0.670398616. At 0.67039862 the exact four-coordinate pin (3073/8535,8037/3607,11159/7102,1251/4729) already survives. At 3/4 the pin (2/5,21/20,3/5,2/5) survives. These coordinates are (3E[p], E[s²], E[Tr(A²)], 3E[ps]) in mean-trace normalization. Purity here is unnormalized, so imposing a unit upper bound would exclude physical frames. The 200-contact replay checks 17,000 new rows; the isotropic Hesse fixture at 0.793129 passes. Two rare-label tests use larger trial visibilities so their traces belong to the applicable failure domain. Details and complete grid results are in Pinned-diagnostics.md.

The remaining issue concerns joint geometry. At 0.671 and 0.75 finite rational one-body laws can match the represented disconnected products exactly. A localized spectral-overlap inequality cuts the first completions, and a localized rank-two Cayley–Hamilton identity cuts their replacements. Fresh exact completions survive all 14 overlap inequalities, 68 contact inequalities and three contact equalities together. These are witnesses of feasibility in a relaxation. Realizability by qutrit rays and positive costs acting on their orthogonal planes remains unresolved. The stored data single out mixed-label orientation constraints as a concrete place to strengthen the model.

## Reproduce

From an empty directory run the absolute path to verify_flag_sos_v3.pyz with python3 -IS. No solver is required. ADAPTIVE.md gives the search commands. For the physical ratio search use propose_ratio.py 26833/40000 7 with CVXPY and Clarabel. Their output only proposes rational parameters for the independent checker. The exact checks concern the certificate arithmetic. Replaying decimal contact fixtures separately tests the model against those inputs at the stated tolerance.
