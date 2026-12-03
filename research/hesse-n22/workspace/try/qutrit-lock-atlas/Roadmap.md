# Proof roadmap for the qutrit lock

Set $v_{\mathrm H}=0.793128413857\ldots$ and $D_* = \max_{i<j<k}\det(\langle\psi_a,\psi_b\rangle)_{a,b\in\{i,j,k\}}$. Use $C$ for mean Bargmann phase coherence $\mathbb E\cos(3\arg\Delta_{ijk})$ over nonzero Bargmann products, and $\sigma_x$ for the standard deviation of squared pair overlaps. The atlas places all 31 frames within $1/2000$ of the Hesse visibility on the low side of a gap in $D_*$. Its exact determinant is a practical first coordinate because it is polynomial in overlaps and Bargmann products. [Empirical report](data/empirical_report.json)

## Disjoint regimes

For a generic nine-ray frame, the 36 real ray coordinates modulo simultaneous $PU(3)$ give a 28-dimensional chamber. The open cone condition requires positive coefficients for a nondegenerate centered simplex. The following priority order assigns each frame to the first satisfied predicate. The outcome-count controls and rank-degenerate limits are included as adjacent strata. The max/min weight tests use the supplied Parseval coefficients, which are unique in the nondegenerate nine-ray chamber.

| Priority | Predicate | Corpus count | Numerical fixed-POVM floor |
| ---: | --- | ---: | --- |
| 1 | $n\le6$ | 57 | 0.798452, `R03-042` |
| 2 | Some triple has all pair amplitudes at most $(\sqrt{88}-1)/24$ | 509 | 0.828834, `R03-021` |
| 3 | Some squared overlap exceeds 0.90 | 44 | 0.822208, `R05-020` |
| 4 | $c_{\min}<0.01$, $c_{\max}>0.90$ or finite $\kappa_K\ge20$ | 12 | 0.849165, `R09-045` |
| 5 | $n=9$ and $\kappa_K\le1.1$ | 57 | 0.793128, `R01-000` |
| 6 | Remaining frames | 76 | 0.795459, `R01-039` |

The geometric tests have different implications. The Ramsey-blue criterion already guarantees a three-label leakage key at $3/4$ using the polar factor of a qualifying triple. It suffices to show that the squared ray-to-column overlaps are at least $11/12$. For the collision stratum, exact coincident labels can be merged. At a collision split the conditional leakage matrices of both children equal the conditional matrix of their parent. A perturbative proof needs to retain positive slack in the chosen support as the child rays separate. The high-weight exclusions in the archive give a route to treat part of the skewed stratum, including trace maxima arbitrarily close to one. [Ramsey-blue criterion](../qutrit-ramsey-harmonic/ramsey/Ramsey-clique.md) · [High-weight exclusions](../qutrit-075-direct/Result.md)

A three-label requirement has an elementary exact lower bound at $3/4$. The leakage constraint forces total ray fidelity $\sum_i\operatorname{Tr}(P_iM_i)\ge1+2v$. For any labelled basis on at most two labels the same sum is at most two. This also gives a necessary trace-score test for any proposed subset. The atlas records restricted and unrestricted support results independently of the geometric partition.

## Three falsifiable candidate theorems

### 1. Exclude the high-determinant region from the Hesse minimum

For every nine-ray Parseval qutrit frame with $D_*\ge161/400$, conjecture
\[
v^*(E)\ge v_{\mathrm H}+1/2000.
\]
The cut lies in the observed separating interval $[0.4004470743,0.4048620903)$. Across the corpus and path samples, 712 nine-label rows met the test. The tightest was `R02-004`, with $D_*=0.4048620903$ and $v^*=0.7938184627$, leaving **0.000190049** above the proposed threshold. The nearby `R01-025` has $D_*\approx0.400447$ and visibility only **0.000152021** above Hesse. It already falsifies replacing $161/400$ by $2/5$.

A proof needs to use the remaining six rays and their weights. A large determinant for a single triple alone does not realize the fixed measurement. Start by holding the maximizing triple’s Gram parameters fixed and imposing the Parseval completion on the other six rays. Test certificates from the exact rank-pattern SDP on the boundary $D_*=161/400$, with continuation toward high-determinant collision and skew limits.

### 2. Quantitative local rigidity using overlaps and Bargmann phase

For a nine-ray Parseval frame with $\sigma_x\le1/20$ and $C\le-9/10$, conjecture
\[
v^*(E)\ge v_{\mathrm H}+\frac14\left[\sigma_x^2+\frac{1+C}{16}\right].
\]
The 56 qualifying atlas rows include exact Hesse copies and nontrivially phased SICs. Among the tested rows with $\sigma_x^2+(1+C)/16>10^{-8}$, the smallest observed ratio of visibility increase to that expression was **0.367132** at `R02-002`. The smallest absolute slack above the proposed bound among those rows was **$5.78\times10^{-7}$** at `R01-005`. The denominator is positive on the measured non-Hesse phase deformations even when the centered-simplex condition number and pairwise overlaps equal their Hesse values.

Use the archived Hesse Hessian certificate to bound the two terms in the proposed inequality after eliminating common-unitary directions. In a neighborhood with all overlaps positive, the Bargmann expression has a smooth Taylor expansion. Continuation to the stated cutoffs requires controlling the Taylor remainder and verifying that qualifying frames far from the chosen Hesse chart admit a second chart or an independent certificate. This extends the archived local radius and adds a quantitative growth statement. [Local Hesse curvature](../variational/Local-curvature.md)

### 3. A four-label leakage key at $39/50$

For every positive qutrit Parseval cone with $4\le n\le9$, conjecture that there is a subset of at most four labels supporting leakage visibility at least $39/50$. The threshold leaves room below the smallest sampled four-label estimate of **0.781473376** at `R02-027`, with a numerical margin of **0.001473376**. The witness on Hesse below shows that the proposed bound survives the lowest-visibility measurement in the atlas even though three labels fail there. When $n=3$, tightness forces an orthonormal basis. Proving this candidate would establish the universal qutrit guarantee at $39/50$ by the minimax reduction. [Universal equivalence](../qutrit-three-quarters-nullstellensatz/System.md)

For the $3/4$ target, the exact Ramsey-blue reduction handles frames with a qualifying triple. For the stronger proposed threshold, test the same polar argument with each ray-to-column overlap squared at least $139/150$. On the remainder, search for four-label keys from a short list of triple-rank blocks. The Hesse witness uses an equal mixture over the four triples of its selected subset, with tilted bases. On collision strata, classify the quotient after merging identical rays before transferring these witnesses to small splits. A four-ray cone with every four-label witness below $39/50$, or any larger cone for which all four-label subsets fall below it, would falsify the conjecture.

## Exact four-label support at Hesse

Use the four triples within Hesse labels $0,3,5,8$ in the ordering of `R01-000`. The replay constructs one tilted basis for each triple using exact Gram–Schmidt on three Gaussian-integer vectors. It mixes the four bases uniformly, so all active labels have mass $3/4$. A rational enclosure of $\sqrt3/2$ incurs less than $10^{-6}$ operator error in each compressed effect. Sylvester's criterion verifies positive compression slack after paying that error at $v=39/50$. For comparison, the four ordinary intended polar bases with uniform weights give numerical visibility $0.7147154$. [Rational witness replay](verify_hesse_support.py)

For the matching support lower bound at $3/4$, a dependent Hesse triple lies in a plane and has total ray fidelity at most two. Let $T$ instead be the column matrix of an independent Hesse triple. Its Gram matrix has off-diagonal moduli $1/2$ and determinant $3/8$. Its smallest eigenvalue $\lambda$ satisfies $0<\lambda<1/4$, since the characteristic polynomial has value $-3/8$ at zero and $1/64$ at $1/4$. Rephase the three columns so the Gram matrix is circulant. A unit eigenvector $e$ for $\lambda$ has equal-modulus coordinates. Thus $u=Te/\sqrt{\lambda}$ is a unit vector with $|\langle\psi_i,u\rangle|^2=\lambda/3$ for each of the three rays. [Hesse triple Gram determinants](../tilted-planted/Tilted-planted.md)

Put $q=1-\lambda/3$ and $a_i=K_i u/\sqrt q$. Then $u=\sqrt q\,a_i+d_i$, with $\|d_i\|^2=\lambda/3$. For any orthonormal basis $(b_j)$ and assignment $j\mapsto i(j)$ taking values among the three labels, the Euclidean triangle inequality gives
\[
1\le \sqrt q\left(\sum_j|\langle a_{i(j)},b_j\rangle|^2\right)^{1/2}+\sqrt\lambda.
\]
The sum of costs is at least $(1-\sqrt\lambda)^2/q>1/4$ for every labelled basis, so the same holds for a mixture. At $v=3/4$ the leakage bound tested against the three unit-trace costs $|a_i\rangle\langle a_i|$ would instead bound the total by $(1/12)\sum_i t_i=1/4$. Therefore no three-label key clears $3/4$ on Hesse.

## Certification sequence

Promote the sampled extremizers on the conjectured boundaries to exact or interval-replayed witnesses with strict slack. A leakage witness requires nonnegative basis weights and positive complement slacks on its active labels. The fixed-POVM certificate additionally requires the complete matrix marginals. For the phase/overlap chamber, check exact Hesse first and use a transverse second-order bound there. For the collision, skew and low-outcome regimes, handle limits before covering the interior. The determinant cutoff and phase cutoff were selected using the corpus, so repeat the search with starts concentrated on the stated boundaries before attempting a covering proof.
