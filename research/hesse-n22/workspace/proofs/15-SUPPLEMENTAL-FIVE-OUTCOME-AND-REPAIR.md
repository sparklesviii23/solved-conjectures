# Two supplementary exact Hesse tools

These arguments prove simulability for selected families and permit exact correction of a near-certificate. Neither proves optimality of flagged Hesse.

## Rank-one five outcomes with balanced traces

Represent the POVM on z-perpendicular in C^5, with f_i=e_i−z_i z and effects E_i=f_i f_i*, where z is a unit vector rephased so z_i≥0. Then the trace w_i=1−z_i². Assume all w_i≥56/81, hence z_i≤5/9. Write S=1+Σ_i z_i. For each omitted label k, the four vectors u_i=f_i−z_i f_k/(1+z_k), i≠k, are orthonormal by Gram expansion. Use these bases with probabilities θ_k=z_k(1+z_k)/S. Since Σ z_i f_i=0, their mixture, at label i, is
    F_i=(1−ℓ_i)E_i+(z_i²/S)K,
    ℓ_i=z_i/[S(1+z_i)], K=Σ_k z_k E_k/(1+z_k).
For completeness the direct expansion has a cross-term contribution +2 z_i² E_i/S; omitting k=i in the K contribution subtracts z_i³ E_i/[S(1+z_i)]. Together with the diagonal 1−θ_i this gives 1−ℓ_i.

At v=98/125, sample the bases in this mixture with total probability η=v/(1−max_i ℓ_i). Keep a reported label i with conditional probability v/[η(1−ℓ_i)]; this supplies vE_i+d_i K where d_i=v z_i²/[S(1−ℓ_i)]. Relabel all non-kept outcomes by probabilities b_i=d_i/Σ d_j. The total non-kept operator is (η−v)I−(Σ d_j)K, so every K term cancels and the effects are vE_i+(η−v)b_i I. Assign the leftover probability 1−η to fixed outcomes, with weights (1−v)w_i/4−(η−v)b_i.

To certify positivity, write r=25/81. The minimum of Σ sqrt(t_i) on 0≤t_i≤r, Σt_i=1 is at a vertex, with three r's, one 6/81 and one zero. Therefore Σ z_i≥5/3+sqrt(6)/9>193/100. Obtain ℓ_i≤l=250/2051 and η≤200998/225125<1. Also b_i≤z_i²/[1−ℓ_i(1−z_i²)]≤r/[1−l(1−r)]. The leftover weights are each at least (1−v)(1−r)/4−[v l/(1−l)] r/[1−l(1−r)] = 9588362/14677924875 > 0. Thus simulability at .784 holds uniformly for the declared continuous class. Checking the positivity per instance can cover more cases than the uniform sufficient trace cutoff.

## Exact binary correction for unequal outcome weights

Given positive outcome probabilities p_i summing to one and Hermitian D_i with Σ D_i=0, put C_ij=p_j D_i−p_i D_j. Then C_ij=−C_ji and Σ_j C_ij=D_i. If Σ_j||C_ij||≤p_i for every i, implement p_i I+D_i by mixing binary measurements (I±C_ij/||C_ij||)/2 with weight 2||C_ij|| over unordered pairs, and constant-label measurements with weights p_i−Σ_j||C_ij||. Omit pairs with zero norm. Binary effects share an eigenbasis, so all these measurements are projective with classical relabeling. The simple sufficient test ||D_i||≤p_i/2 follows from Σ_j||C_ij||≤p_i(1−p_i). This is useful after exactizing numerical mixture seeds at a higher visibility v' than the desired v. Set λ=v/v', p_i=Tr E_i/4, and D_i=λ[D_v'(E)_i−F_i]/(1−λ) if F is the exact proposed simulable tuple; λF+(1−λ)(p_i I+D_i) is then the desired noisy measurement. The condition is sufficient, not a nonsimulability test.
