# An exact visibility increase along two ququart coupling families

Write \(T\) for the flagged-Hesse threshold and \(S\) for the tetrahedron direct-sum threshold. All simulator priors are classical. The projective bases act on the same four-dimensional system as the POVM.

## The physical deformations

For flagged Hesse take two effect columns \(a=h_0/\sqrt3\) and \(b=f\), the unit flag vector. For the direct sum of two tetrahedra choose one column from each block, both of norm \(1/\sqrt2\). Replace the two columns by
\[
 c a+s b,\qquad -s a+c b,\qquad
 c=(1-t^2)/(1+t^2),\quad s=2t/(1+t^2).
\]
Every effect is its column times its adjoint. The replacement preserves the sum exactly. A relative complex phase is absorbed by conjugating an entire block by a scalar phase. Changing the sign of the mixing angle or interchanging the two output labels reduces every physical angle to \(0\le t\le\tan(\pi/8)=\sqrt2-1<83/200\). The parent symmetries carry any choice of a ray in each block to the displayed choice.

For nonzero reduced angles both families are irreducible. In the Hesse case the eight untouched, pairwise nonorthogonal rays span the qutrit, so every commuting Hermitian is scalar on that block and preserves its orthogonal complement. A tilted effect then forces the flag eigenvalue to agree. The analogous three untouched tetrahedral rays in each qubit block force one scalar per block, and a tilted effect forces agreement. All these POVMs are extremal. A real linear dependence of their effects has equal coefficients on the two moving labels by their nonzero, opposite cross blocks. Their sum equals the sum of the parent effects. The original blockwise projectors are independent, since each SIC Gram has diagonal one and a constant smaller off-diagonal entry. Thus all coefficients vanish. Independent rank-one effects are extremal by positivity of any putative convex decomposition on each effect kernel. A rank-one effect also excludes a common commuting antiunitary squaring to minus identity.

## Certified conclusions

* Hesse coupling: \(v^*(E_t)\ge T+t^2/25\) throughout \([10^{-4},83/200]\). In the labeled metric \(\max_i\|E_i'-E_{t,i}\|_{\rm op}\le t^2/540\), every normalized ten-outcome POVM passes at \(T\), with arbitrary effect ranks. The interval between the archived very small ten-outcome neighborhood and the first new center remains uncovered by this proof.
* Tetrahedral coupling: \(v^*(E_t)\ge0.7851\) for every physical angle and relative phase. The stronger bound \(S+t^2/40\) holds for \(1/100\le t\le83/200\). Every normalized eight-outcome POVM within operator distance \(1/4000\) of the entire bridge passes at \(T\).

These statements concern the specified curves and transverse neighborhoods. They do not locate the full boundary of the level set of visibility in ququart POVM space.

## Converting a floating proposal into an exact simulator

Each fixture stores integer bases with common denominator, deterministic labels and nonnegative integer probabilities summing to that denominator. Let \(U\) be a nominal basis and \(\eta=\|U^*U-I\|\) bounded by a rational absolute row sum. If \(\eta<1\), the exact polar basis lies within \(\eta\) of \(U\). Each column projector then changes by at most \((2+\eta)\eta\). The verifier accumulates the nominal simulator as integers and bounds its error from the exact target in operator norm by row sums, outward square-root enclosures and four times the polar correction. Write \(L_i\) for the actual polar-basis mixture and \(\|D_w(E_i)-L_i\|\le e\).

Retain mass \(a\) of that mixture. Set \(r_i=\operatorname{tr}E_i/4\) and \(Z_i=a(D_w(E_i)-L_i)\). For each unordered pair of labels \(i,j\), give its two outputs the effects
\[
 (1-a)r_iI/(n-1)+(Z_i-Z_j)/n,\qquad
 (1-a)r_jI/(n-1)-(Z_i-Z_j)/n .
\]
These sum to a scalar multiple of the identity and commute, so positivity suffices to implement them by one ordinary projective measurement and stochastic labeling. Summing over pairs restores \(Z_i\) because \(\sum_i Z_i=0\). The final target is exactly \(D_{aw}(E)\). For the Hesse curve \(r_i\ge1/12,n=10\), so \(a=(1+21.6e)^{-1}\) suffices. For the tetrahedral curve \(r_i=1/8,n=8\), use \(a=(1+14e)^{-1}\). The included exact checks use this construction at 155 Hesse nodes and 97 tetrahedral nodes. Parameter fitting uses the known landmark projective bases, deformations on the unitary group, and varying mixture weights. Fits and their optimizer tolerances play no role in the replay.

## The continuum step

On a parameter interval of width \(h\), mix the endpoint POVMs by linear interpolation to obtain \(\bar E\), simulable at their smaller certified visibility \(w\). For a target \(v<w\) use mass \(a=v/w\) on that simulator. The residual per label is
\[
 (1-a)\operatorname{tr}(\bar E_i)I/4+D_v(E_i(t)-\bar E_i).
\]
Only the two moving labels have interpolation errors and those errors are opposite, so all residuals commute. The operator norm of each error is at most \(Mh^2/8\) by the scalar interpolation remainder on every quadratic form. Indeed \(E=A P(\theta)A^*\) for a rotating real unit-line projector, whose first two derivative norms are one and two. For \(\theta=2\arctan t\), \(|\theta'|\le2\), \(|\theta''|\le4t<2\). Thus \(M=10\) suffices for Hesse and \(M=5\) for tetrahedra since \(\|A\|^2=1/2\) there. Depolarization contracts the operator norm. The checker verifies that the error is smaller than the available scalar mass, at the highest claimed target visibility in each interval. It includes the exact tetrahedral landmark at zero.

For a transverse displacement \(\rho\) at visibility \(T\), the same construction uses pair corrections as in the preceding section, now with \(Z_i=D_T(E'_i-E_i)\) of norm at most \(\rho\). Sufficient radii are \(5(1-T/w)/108\) for Hesse and \((1-T/w)/14\) for tetrahedra. Substituting the certified floors gives the advertised radii.

## All-basis upper bounds

Use the archived witness \(W_i=P_i+bI+dF, W_f=0\), with \(b=-17/25\), \(d\) the smallest positive singular root in the threshold certificate. Its unrestricted projective roof is attained by Hesse at \(T\). Its unperturbed score slope is \(m=(9-3d)/4\). The rotation above changes the score by \(s^2[(1-v)B+vA]\), where \(A=d-1/3+2b/3\) and \(B=(1+4b+d)/6\). Consequently \((mT-s^2B)/(m+s^2(A-B))\) is a global ceiling on the threshold. The denominator is positive on the checked interval. The verifier encloses this expression at six selected parameters by the monotonicity of a linear-fractional function in each scalar with the other fixed. At \(t=10^{-4}\), the strict node lower bound exceeds 0.782330024 and the upper bound is 0.78233003. This point is an engineered extremal test of the ridge, not a discovered local minimum.

A different exact mixed-rank family samples Hesse with probability \(1-\epsilon\) and its conjugate by the coordinate swap \(e_0\leftrightarrow f\) with probability \(\epsilon\). For any \(k\) of the six Hesse rays containing \(e_0\), use different output labels in the two branches, keeping the parent flag label. This gives \(10+k\) effects. There are \(7-k\) rank-two effects and the others have rank one. At \(T\), sample the branch and its known simulator, which proves the common lower bound. The coarse flag has distinct eigenvalues on \(e_0,f\); the three unchanged rays on the other two coordinates force a scalar on their plane, and the coarse mixed rays link the plane to each of \(e_0,f\). Thus the coarse tuple is irreducible and refinement preserves irreducibility. Duplicating witness scores for split labels leaves its roof unchanged. Six assigned squared overlaps in the swapped branch fall from one to one quarter. Its total SIC flag weight rises from zero to one. The resulting upper threshold is \(mT/[m-\epsilon(3/2-d)]\). These mixtures are nonextremal controls; the preceding rotations are extremal.

## Arbitrarily many split labels

The same strict improvement controls refinements with very unequal child weights. Suppose a reference POVM \(G_i\) simulates at \(w\), let \(r_i=\operatorname{tr}G_i/4>0\), and let \(E_i\) be any normalized labeled competitor. At target \(v\le w\) put \(a=v/w\) and \(Z_i=D_v(E_i-G_i)\). A sufficient condition is
\[
 \max_{i,j}\|Z_i/r_i-Z_j/r_j\|_{\rm op}\le 1-a .
\]
Keep mass \(a\) of the reference simulator. Assign the remaining mass by independent draws of two labels with law \(r\). A repeated draw reports its label. For each unordered distinct pair use two effects of scalar part \((1-a)r_i r_j I\) and opposite corrections \(\pm(r_j Z_i-r_i Z_j)\), with the plus sign at label \(i\). The displayed inequality ensures positivity and the two effects sum to a scalar. Summing the corrections at label \(i\) yields exactly \(Z_i\). This proves the sufficient condition with arbitrary finite outcome count and effect ranks.

In particular, first split any bridge center into any positive child proportions, choosing \(G_i\) to be the resulting children. If \(\|E_i-G_i\|\le\tfrac12(1-v/w)\operatorname{tr}(G_i)/4\) for every child, contraction of \(D_v\) gives the condition. Zero children may be omitted when the competitor also assigns them zero. Taking \(v=T\) gives a relative neighborhood around every such refinement wherever the bridge floor exceeds \(T\).
