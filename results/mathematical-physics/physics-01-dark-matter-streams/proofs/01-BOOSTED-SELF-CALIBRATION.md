# Two-stream mass and velocity recovery without an absolute frequency zero

This exact theorem combines resolved spatial-phase ratios and kinetic line centers, in the nonrelativistic model. It uses the calibrated spatial geometry and laboratory boosts, not calibrated detector phase or an absolute frequency zero. The spatial phase model is motivated by [Dark Matter Velocimetry with Quantum Networks](https://arxiv.org/abs/2611.15878). The dispersion relation below is the assumed ideal model, not a validated instrument model.

## Assumptions

The two cold streams share an unknown rest mass m>0. In the observer frame at the reference epoch their momenta are p and p+d. The time-independent difference d≠0 is first recovered from spatial phase ratios; geometry is chosen to unwrap it on the physical momentum domain (see the accompanying earlier proof). Label consistency across epochs is required. At epoch j the observer boost relative to the reference frame is a known vector b_j, with b_0=0. Both recorded line centers have the SAME unknown constant additive frequency bias a, stable over time. Units set hbar=c=1. Thus
    Y_1(b) = a+m+|p−mb|²/(2m),
    Y_2(b) = a+m+|p+d−mb|²/(2m).
Only Y_1 is needed after the reference epoch. Arbitrary drifting, separate biases or unknown frequency scale are not covered.

## Exact global classification

Write D=Y_2(0)−Y_1(0), and T_j=Y_1(b_j)−Y_1(0). All compatible (p,m) for this value of d are exactly the solutions of the linear system
    d·p−D m=−|d|²/2,
    −b_j·p+(|b_j|²/2)m=T_j   (j≥1),
with the physically allowed prior intersections imposed. For each such solution the required bias is uniquely a=Y_1(0)−m−|p|²/(2m). The second line at any later epoch is redundant: Y_2(b)−Y_1(b)=D−b·d. The velocities are p/m and (p+d)/m in the chosen reference frame.

The equations follow by expanding the squared norms, and inserting a candidate back proves sufficiency. Full column rank gives a unique solution. If a true (p,m) is interior to the admissible prior and the coefficient matrix is rank-deficient, nonzero null displacements small enough to remain inside the prior give a continuum of exact aliases. This is an if-and-only-if rank criterion at interior solutions, not just a parameter count. If the spatial difference still wraps, repeat the classification per feasible d branch, checking the later line differences too where observed.

## Sharp number of extra boost epochs in three dimensions

After the two reference line centers, at least three distinct additional boost epochs are needed for uniform recovery on an open four-parameter prior, in the class of protocols adding only these kinetic measurements. Each adds at most one independent row even if both centers are recorded. Three suffice when the experiment can select the boosts after measuring d and D. Take an orthonormal basis with e_1=d/|d| and choose b_j=h e_j, j=1,2,3, h nonzero. The three temporal rows constrain null displacements to delta p=(h/2)(e_1+e_2+e_3) delta m, and the reference row kills this null direction exactly when h|d|/2≠D. Only one positive h can fail, so a different allowed h suffices in this design class. This is a mathematical controlled-boost result, not a claim of access to arbitrary boosts on Earth.

A simpler nonadaptive, parameter-independent design uses four extra boosts ±h e_1,h e_2,h e_3. The temporal rows alone span R^4: the ± pair gives the mass direction and e_1 projection, and the remaining rows recover the other projections. A practical conditioning guarantee needs boost size and singular value bounded away from zero.

**Circular-scan obstruction.** If observer velocities lie on one circle in an affine plane, then for their differences b_j one has |b_j|²/2=c·b_j for a common center c relative to the reference observer. Temporal row span is at most two, for arbitrarily many such epochs. Adding the one reference line gap leaves rank at most three in 3D. Thus an ideal circular planar boost alone cannot solve this particular uncalibrated inverse problem, even with noiseless scheduling. Actual motion need not trace such a circle; use the rank test rather than assume the obstruction.

## Noise and limits

For exactly known d and known boosts this is a linear inverse except that the measured D also enters the coefficient matrix. If every recorded center has error at most ε, the row gaps T_j,D have error at most 2ε. The noisy system residual at a true solution is bounded componentwise by 2ε in the temporal rows and 2mε in the reference row. With a certified smallest singular value of the measured matrix, ordinary least squares gives the corresponding Euclidean parameter bound by the residual norm divided by that singular value. Dividing by m for velocities requires a positive lower bound on mass and a bounded momentum range. No claim for line broadening, varying systematic drift, wrap branch selection under noise or real detection sensitivity.
