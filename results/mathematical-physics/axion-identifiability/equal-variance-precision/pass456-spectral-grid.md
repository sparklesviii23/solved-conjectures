# Pass456: sampling orthogonality reduces the number of gain-reference settings

In the ideal Pass454 gain model suppose f has support in [-A,A], with 0<d0<=d=s-c_-<=U. For a nonnegative integer r assume the weak derivative f^(r) exists in L2(R), with squared norm at most J_r. Choose fixed spacing h>0 with 2Uh<pi/A. For K>=2h and all integer j with K<=jh<=2K, use equal gain exposures, along with the already specified zero-frequency reading. The averaged residual signal at these frequencies is uniformly O(J_r K^(-1-2r)), with constants depending on d0,r but not on f,K or d. Hence choosing K proportional to N^(1/(2+4r)) gives the sharp gain RMS order using only O(N^(1/(2+4r))) preset nonzero settings rather than the sqrt(N) total-variation grid of Pass455. This is a sufficient setting count, not a necessity statement.

Proof: let tau=2dh. The interval of Fourier-series period L=2pi/tau contains the physical support strictly inside. Periodically extend f and its weak derivative on this interval. Zero extension and the support margin ensure there is no derivative boundary term. Fourier-series Parseval gives
     sum_(j in Z) |tau j|^(2r) |phi(tau j)|² = (2pi/tau) ||f^(r)||².
For r=0 the term at j=0 is included. Restrict the sum to observed indices, on which tau j>=2d0 K. There are M>=K/(2h) such indices, so
     (1/M)sum_(j observed) I(jh)
     <= 4pi J_r / [(2d0)^(2r+1) K^(2r+1)].
The bound is deterministic and holds simultaneously over the unknown detuning; it does not require estimating d to choose the sampling frequencies. Exposure aggregation leaves the same variance bound as continuous sweeps. The high frequency acquisition model is ideal, not a statement about hardware.
