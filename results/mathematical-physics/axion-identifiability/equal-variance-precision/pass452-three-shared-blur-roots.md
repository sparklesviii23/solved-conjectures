# Pass452: the three-candidate ceiling for shared-blur finite jets is attained

Use the finite-jet model from Pass450–451: pressures 0 and 1, common unknown absolute science gain G with known equal relative gain scales, independent offsets, two available science Taylor coefficients per pressure plus monitor moments through order four, and within each world unknown common additive blur. The algebraic upper from Pass451 is three admissible masses when Δ≠0 and one when Δ=0. Here three distinct, physically moment-realizable masses give identical finite data.

## Exact construction

Take candidate squared masses s∈{3/4,4/5,41/50}, set D=Δ=1/100 and fix the first normalized science derivatives d_-=28/1000,d_+=1/1000. At any candidate put u=s²,v=(1−s)², a=d_-/u,b=d_+/v, G=(a−b)/D and variances V_-=a/G,V_+=b/G. Define rational e_-,e_+,L_- by the exact linear system, one row per candidate,
        e_-/u² − e_+/v² + L_-(b−a) = 16 D b.
Its determinant is nonzero (independently verified by exact Gaussian elimination). Put L_+=16D−L_- and K=(3/4)D(L_-−8D). Then the equation in Pass450 holds at every designated candidate, with the same d_j,e_j,Δ,K. The exact replay verifies G between 1 and 4 and all variances positive. Define W_j=e_j/(G u_j²), κ4_j=(3/4)(W_j−8 V_j²) and μ4_j=κ4_j+3 V_j². These choices give the same K in every world and satisfy V_j²<μ4_j<V_j for all six pairs. Report the exact fractions by running the supplied independent replay if desired.

As in Pass451, each strict interior pair of moments is realized by a smooth even probability supported in [-1,1]: take a symmetric center-plus-two-atom mixture after compensating the second/fourth moments of a sufficiently narrow even smoothing bump, then convolve. The science constants R_j(0) can all equal 5 by B_j=5−G, which is positive in all worlds. The science coefficients through x² are therefore identical, not just proportional.

For all three worlds indexed q choose the common monitor blur U^q independently from the convolution of a fixed even smooth η and the two minus-aperture densities belonging to the other two worlds. The observed minus monitor distributions are then the identical three-fold convolution in all worlds. Because the contrasts Δ and K match, the second and fourth cumulants of the observed plus monitor distribution also match across worlds; first and third are zero by evenness. Thus the selected pressure-wise monitor moments and science jets are identical for the three possible masses. No whole-spectrum alias or equality of the entire plus monitor laws is asserted.

Together with the Descartes ceiling this closes the finite-jet multiplicity exactly at three under the stated model with nonbinding compact guards. It is not a limit on another experiment with additional data or a detector validation.

