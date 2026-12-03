# Varying the center-source strength cannot close the last dense bandwidth power

The previous positive-aperture lower of order m^(-2s-2) is optimal within a broad symmetric perturbation architecture, even when the average aperture and derivative-source strength vary with bandwidth. Fix s>=0, an odd order L>=1 with s>=L−1, and a real fixed even polynomial Q of degree at most L−1. For each m suppose a real average aperture h_m has uniformly bounded zero-extended periodic C^s norm, and on |k|<=m obeys
    Re[(Q(ik)+epsilon_m^(-1)(ik)^L) h_m_hat(k)] = 1.
Then |epsilon_m|<=C m^(L−1−s). If the two unnormalized apertures are h_m±a_m q_m, remain uniformly C^s, and q_m reproduces the corresponding centered D_m=[Q(-D)+epsilon_m^(-1)(-D)^L]delta_0 through the same lattice, then |a_m|<=C m^(-2s-2). This is an upper on attainable mass ambiguity in this explicit ansatz, not an upper for general dense lattice data.

Take the normalized Fejér peak P_m of the preceding notes and use T_m=Delta P_m, where Delta=(2I−T_(1/m)−T_(−1/m))^r with fixed 2r>s. T_m is even, of degree m−1, and has T_m(0)>=c>0, by the nonnegative Fourier coefficients and the middle shell [m/3,2m/3] where the shift multiplier stays bounded away from zero. The measured identity gives, in testing against T_m,
    <Q(D) h_{m,e},T_m> + epsilon_m^(-1)<D^L h_{m,o},T_m> = T_m(0).
Here h_e,o are the even and odd parts. The zero-order term of Q is O(m^-1) by ||P_m||_1=O(m^-1) and bounded ||Delta||_{L1->L1}; any even derivative term k>=2 is O(m^(k−1−s)) by shifting the derivative onto P_m and the finite difference onto h_e. Indeed ||P_m^(k)||_1=O(m^(k−1)) and ||Delta h_e||∞≤Cm^-s as in Pass531. Since k≤L−1 and s≥L−1, the Q term is O(m^-1). The odd derivative pairing is O(m^(L−1−s)) by the same bounds. Thus it must have magnitude at least c |epsilon_m|, proving the source-strength restriction.

Now test D_m and q_m against Delta P_m^(L). This is odd, so all even Q terms vanish identically at the center. The leading derivative pairing is of magnitude ≥c|epsilon_m|^-1 m^(2L) by shell positivity. Moving Delta onto q_m while keeping P_m^(L) in L1 gives ≤C ||q_m||_{C^s} m^(L−1−s), so
    ||q_m||_{C^s}>=c|epsilon_m|^-1 m^(s+L+1).
The uniform C^s guards on the two unnormalized apertures give |a_m| ||q_m||_{C^s}≤C by subtraction (the same holds if normalized apertures and their scale factors are guarded). Hence |a_m|≤C |epsilon_m| m^(-s-L-1)≤C m^(-2s-2). Such pairs shift the two measured masses by 4a_m, so this is their precise order limitation.
