# Pass468: exact dark moment order for intermediate norm guards

Let f be the even aperture density on [-1,1] with a fixed L^p bound, 1<=p<=infinity. Write beta=1−1/p. For L>=1 the dark moment m_L=E Z^(2L) has worst-case order L^(-beta) under strict norm slack around a smooth baseline and any fixed open gain-relevant low-moment guards. For p>1 this follows by Hölder with conjugate p' from
    || |Z|^(2L) ||_(p') = (2/(2Lp'+1))^(1/p')
(with p'=1 when p=infinity). When p=1 the upper is one and no uniform convergence holds.

For the matching lower, take a fixed guarded smooth baseline and mix a mass c L^(-beta) into even smooth probability bumps of width 1/(8L) within distance 1/(2L) of either endpoint. Their L^p norm is a constant times L^beta, so the mixture stays within the norm bound by small fixed c, even at p=1. The factor |Z|^(2L) remains bounded below on the bump supports uniformly in L. Choosing c sufficiently small preserves the low-moment guards. This proves sharpness. It does not say any one fixed density has nonvanishing high moments: for each density without boundary atoms dominated convergence still applies.

In the stated high-moment dark-reference protocol, with stable science coefficients and monitor response, this gives deterministic approximation error order L^(-beta) at worst. For a fixed monitor dose C and beta>0, L of order C^(1/(2beta)) is sufficient to keep this term at the reference's Poisson shot-noise order C^(-1/2), and necessary in order within bounded-variance signed unbiased-in-offset references of maximum moment degree L by the companion endpoint bound. This is a mathematical degree requirement, not a practical implementation cost or a general nonlinear identifiability claim.
