# An explicit cutoff for a fixed number of chains, and a v1.6 audit

This is a *quantitative extraction* from the AI-assisted preprint archived at
https://github.com/Aky-lab/graceful-asymptotic-preprint/releases/tag/v1.6,
Appendices F and B.3. The construction and its fixed-skeleton theorem are the authors' work. The explicit conservative thresholds below and the independent local checks in the companion script are not a verification of the whole paper. In particular the threshold depends on the suppressed order. It does not prove the full lobster conjecture.

## 1. Quantification

A tree with at least one edge has s maximal chains after suppressing degree-two vertices, indexed by decreasing lengths L_1,...,L_s. Write N for its total number of edges. The no-edge case is trivial. For each integer R≥1 set

    D = 400sR+5,   a=(D-1)/2,
    B = 10000(s+1)D·2048^(2s),
    U = (205D)^a · 4001^(a+1) · (B+D+10),
    C_s(R) = 2000DU.

A sufficient condition for a graceful labeling is that for some k in 1,...,s, with n=sum of L_i for i>k,

    L_1 ≤ R L_k,   L_1 ≥ C_s(R)(n+1).

Consequently set R_1=1 and R_{j+1}=2s C_s(R_j). Then N ≥ 2s C_s(R_s) suffices uniformly at this s. Indeed L_1≥N/s. Start at k=1. If the condition fails at stage k with L_1≤R_k L_k then n+1>L_1/C_s(R_k)≥2, hence k<s and L_{k+1}≥n/s > L_1/(2s C_s(R_k)). Continue. At k=s the condition must hold. The chain count of a tree with t≥2 leaves is at most 2t−3: the other nonsuppressed vertices are at most t−2 by the degree sum. Thus this also gives an explicit bound depending only on a fixed upper bound on the number of leaves (or take the maximum over all permitted s).

## 2. Derivation of the condition

Use the notation of Appendix F. All k long chains exceed 2D+3 since L_k≥L_1/R. Shorten the last k−1 of them to lengths b_i in [2D,2D+3] in their residue classes modulo four and delete the first retaining its ends. The two sides have total order at most n+(s−1)(2D+3)+2. They partition into at most 2s alpha pieces: at most s+1 retained vertices as singletons, and at most s−1 remaining nonempty chain interiors as paths. Thus B.3 gives seeds of combined order E ≤ 6·2048^(2s)(n+(s−1)(2D+3)+2). The optional odd-tail extension brings their sum to F≤6E. First even extensions have half-widths ≤F. Inverting gives common tip rank z≤F. Start the final extension at half-width z+1 and increase by at most D+2 to attain b_1≥2D with the required residue. The combined starting edge count M_0≤7F+2D+6≤B(n+1).

The D=5p choice is odd, p odd, and D>400kR. In each chain at most D−1 edges have length below D, so there are at least a+1 eligible old edges for the preparations. At a preparation M'+D+10 grows by the factor 4001 exactly. After a+1 such operations, M+D+10 ≤ 4001^(a+1)(B+D+10)(n+1). This is independent of edge choices and residue prescriptions. N−M is a nonnegative multiple of four (the size comparison also follows below). Put W=(N−M)/2.

For the layers l_j=D−2j and widths w_j use P_j=Σ_{i>j}(l_i−1+l_i w_i). Before fixing the adjustment to w_a use the maximum extra 2D−2 there, and take w_j=200(P_j+M+D+10) at each other j>0. Then P_{j-1}+M+D+10 ≤ 205D(P_j+M+D+10). In particular P_0+M+D+10 ≤ U(n+1). Reducing w_a by an even integer in [0,2D−2] makes

    w_0 = (W−2a²−Σ_{j>0} l_j w_j)/D

an even integer. This uses l_a=1, W even and the fact that the earlier widths stay fixed at the precomputed values. The bounds on P_j and the lower bounds on later widths only improve. With T=Σ_{i≤k} L_i/2 one has

    0 ≤ T−Dw_0 = (M−n)/2 + 2a² + Σ_{j>0} l_j w_j ≤ 2U(n+1).

Here M≥n because all short chains remain unchanged, and 2a²≤P_0 already from the first later width. Therefore w_0≥998U(n+1). The local operation condition w_j/2≥100(y+10) follows in every layer since y≤P_j+M. The prepared endpoints are congruent to −P_j modulo l_j as in F. Prescribing these after widths are chosen is legitimate because all preparation sizes, translations and widths were independent of those endpoints.

The rounding in F gives q_i nearest to (Dτ_i−1)/2 with τ_i=Σ_{h≤i} L_h/(2T), q_0=0. Thus q_k=a and each successive increase exceeds 190, since L_i/(2T)≥1/(kR) and D>400kR. There are at least 12(k−1) transfer groups, and no chain needs more than 120 prescribed paths for these groups. Path j is charged R_0=w_0 or R_j=4j−2+2Σ_{h<j}w_h+w_j for j>0. Indeed its initial 2j units acquire 2(j−1) interlayer advances before its own return, as well as two units per earlier stride step. The sum of R_j is W. All R_j−2w_0 for j>0 are nonnegative. The total chain demands in units sum to T. After allocating w_0 to chain one and 2w_0 per return, *all* remaining charges (seed, preparations and excess R_j) have total T−Dw_0. Thus the deficit over the first i chains is

    (Dτ_i−1−2q_i)w_0 + τ_i(T−Dw_0) − δ_i,   0≤δ_i≤T−Dw_0.

The absolute value is at most w_0+2U(n+1) ≤ 3w_0/2. It is integral by the b_i residues. Six independent transfer groups per direction suffice since 6 floor(w_0/3)≥3w_0/2 at these widths. Their pairwise disjoint path sets make adjustments across all boundaries simultaneous. This removes the unspecified large-size requirements in Appendix F, subject to the original B.3 and F constructions.

## 3. Independent checks

I found no material defect in the B.3 path recursion, seed exchange, F optional block-zero splice, modular preparations, moving rung layer transitions or five-strand transfers. In particular the optional path imposes no orientation on a layer-zero transfer group: the initial eight-term order in block zero starts on either side and its two zero ends are still available for separate extensions of lengths f and e.

The accompanying Python 3 script independently tests 4,065 endpoint orders and 60 ordinary/optional block paths (609,640 cross incidences), checks the 25 transfer sums, simulates 237,408 rung units accounting for cuts and holes, and verifies the large-integer bound arithmetic on four examples. It does not construct a full tree of the stated enormous order and is not a computational proof of the inequalities.

## 4. Separate remarks on Appendix P

I did not identify a material defect on a first symbolic pass through P.1–6 and the invoked root/tag rules, indexed paths and ordered packing (J, L, N.1). For the signed groups, a forced half can only be the input of a terminal pair; this limits the needed propagated dyadic denominators. For the adjusted layer section paths, the two cap parameters are both even and the classes split by four distinct intervening bands. The regular fibers used for the final count have positive density: selected fibers use a fraction 1−|Z|/B of their classes, overall selection tends to 1−λ, and discarded projections are smaller than λ/100. The final P proof depends on 8, 13, 15 and earlier arguments not independently validated here, and is not made effective by the fixed-skeleton estimate above. It cannot supply an all-size conclusion merely by testing small orders.
