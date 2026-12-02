# Pass460: exact fixed-grid gain aliases against nonlinear processing

In the ideal single-pressure gain reference, observe only zero and M deterministic nonzero settings k_i in [K,2K]. Assume d>0 fixed, B and G unknown in intervals with nonempty positive interior, compact even aperture and sufficiently slack H^r norm. For r>=1/2, K large, and separation H sufficiently large but constant, there are two admissible models matching every observed rate and differing in gain by delta=c/(M K^(2r)), where c>0 independent of grid, M and K. The full Poisson law then agrees for arbitrary exposures or processing on the given menu. This does not cover clustered, randomized or data-driven menu selection or an additional aperture monitor.

Choose a fixed even smooth probability density f0 of smaller support with slack and transform phi0. Put t_i=2d k_i and use
      f=f0[1+sum_j c_j(cos(t_j x)-phi0(t_j))].
This is normalized and even. Its change at t_i in real Fourier amplitude is (A c)_i, with
      A_ij=(phi0(t_i-t_j)+phi0(t_i+t_j))/2 - phi0(t_i)phi0(t_j).
Rapid decay and large separation make the absolute row sums of A-I/2 <1/4: the translated off-diagonal terms sum a rapidly decreasing function of H|i-j|; the sum-frequency errors and normalization have arbitrarily small total since M=O(K). A is symmetric, so the normalized inverse is bounded uniformly in both l2 and l-infinity by the geometric series and row/column operator bounds.

Starting from (G0,B0,f0), set G1=G0+delta and B1=B0-a delta, still in the interiors for small c. Require target amplitudes
       y_i = sqrt[(G0 phi0(t_i)^2+delta)/(G0+delta)].
Then equality of all rates follows at k=0 and all k_i. Define c=A^(-1)(y-phi0). Since phi0(t_i) decays faster than any power of K, the target displacement is O(sqrt(delta)) uniformly, using M=O(K). Thus ||c||_2<=C sqrt(M delta), and ||c||_1<=C M sqrt(delta). The nonnegative density condition follows from 2||c||_1<=C sqrt(c M)/K^r, uniformly small when r>=1/2 by M=O(K).

For the Sobolev bound, separated frequency modulations of the fixed f0 satisfy
   ||sum_j c_j f0 cos(t_j x)||_(H^r) <= C K^r ||c||_2.
To see this, Fourier transform and use the smooth kernel D(u)=(1+u²)^(r/2)|phi0(u)|. The weight inequality bounds the transformed weighted sum by C K^r sum_j |c_j|[D(u-t_j)+D(u+t_j)]. The signed frequency centers ±t_j are uniformly separated, so their kernel translates have uniformly bounded sum. Pointwise weighted Cauchy–Schwarz followed by integration bounds the square by C K^(2r)||c||_2². The normalization correction has norm <=||f0||_(H^r) times the rapidly decaying dot product c dot phi0(t_j). Thus the perturbation in H^r is O(sqrt(c)), preserving slack. This completes the exact alias. The uninformative menu implies minimax RMS at least delta/2 regardless of dose, by the elementary two-point bound with identical distributions.
