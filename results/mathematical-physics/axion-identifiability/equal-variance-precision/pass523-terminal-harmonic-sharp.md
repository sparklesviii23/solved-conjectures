# The single-terminal harmonic bandwidth bound is sharp

In the same central-only setting, restricted now to the observations at k=0 and k=m, a finite smooth aperture class with uniform periodic C^s bound has an exact b/B ambiguity of order m^-2s. Hence the improvement from the high-band average genuinely requires extra settings in this model; this does not lower-bound the risk of a full lattice scan.

Use angular period 2pi. Fix an even smooth compactly supported probability eta0, positive on an interior subinterval around zero, with slack in the norm constraint; choose an even smooth nonnegative window w, of integral one, supported in that subinterval. Set
    mu_m=integral w(z)cos(mz) dz,
    eta_1(z)=eta0(z)+c m^-s w(z)(cos(mz)-mu_m).
The perturbation has zero mass. For fixed small c the aperture is nonnegative, retains its support, and obeys the fixed C^s bound: derivatives of order r grow at most like m^r before the m^-s prefactor, and fractional Holder differences are controlled by min(2, m|z-z'|) after differentiating r times. The coefficient a0_m of eta0 decays faster than any power by repeated periodic integration by parts. The new coefficient is real and differs by
    c m^-s [ (1+mu_(2m))/2 - mu_m² ],
whose bracket tends to one-half by the same integration by parts. Consequently |a1_m|²-|a0_m|² is positive and of order m^-2s. Denote the two squares by p1 and p0. For a fixed guarded B0,b0 choose
    delta=B0(p1-p0)/(1-p1),  B1=B0+delta, b1=b0-delta.
Then F0 and Fm match exactly and both parameters remain guarded for large m. The resulting deterministic minimax floor holds also with arbitrarily many Poisson photons at those two settings. Combining the companion single-setting upper and the usual interior two-point Poisson lower yields two-setting RMS order N^-1/2+m^-2s under the guarded calibrated rates. The statement concerns the specified k=0,m menu, not all other preset or adaptive two-setting designs.
