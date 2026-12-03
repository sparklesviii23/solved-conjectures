# Finite-scale exact jitter aliases can survive a known baseline

In the same atomic inner-aperture subclass and augmented pilot observation model, suppose the science baseline is fixed and known. Define
    rho = product_j (1-1/s_j²).
If rho>1/2, there are two exact joint aliases for small symmetric jitters of width epsilon, with gain/weight gap at least order epsilon^(2q), provided the guards allow an interior weight
    t_* = 4/(4+sqrt(8/(2rho-1)))
and a compatible gain. For example, the consecutive integer scales 2,3,...,q+1 have rho=(q+2)/(2(q+1))>1/2 for all q. This is a sufficient condition for the explicit known-baseline aliases, not a necessity statement for general apertures or schedules.

Take the same cofactor two-law pair: write A_±=F_±(0), F_±=F_±(1) in this note. Using the leading determinant formula of Pass500 with last row at scale z instead of zero shows
    (F_+−F_-)/(A_+−A_-) → rho.
Indeed the column Vandermonde and factorial constants cancel, and the ratio of row Vandermondes equals the product of (1-s_j²)/(0-s_j²). If a scale equals 1, the ratio is zero exactly, a different case. Both F_± and A_± tend to the same fixed positive A_0: perturbing with the normalized cofactor changes the total by O(epsilon^(2q)), while each F is close to its own total. Therefore
    [A_+/F_+² - A_-/F_-²]/(A_+−A_-) → (1-2rho)/A_0².
For example this follows by integrating the gradient of (A,F)→A/F² along the segment joining the two points; the slope ratio above is finite. Under rho>1/2 the coefficient has opposite sign to the amplitude difference for small epsilon. Choose
    S² = -8(A_+−A_-)/(A_+/F_+² - A_-/F_-²) > 0
and define D_±=S A_±/F_± as before. The two central science coefficients now coincide exactly, because C_±=2A_±+S² A_±/(4F_±²), so the same baseline needs no adjustment. The limit S/A_0= sqrt(8/(2rho−1)) gives the stated weight guard. The two edges, sidebands, and all auxiliary pilot means agree as before. The amplitude separation still forces a separation in the guarded G,t pair. The telescope for consecutive integer pilots follows directly from (s-1)(s+1)/s².

By contrast on this same atomic subclass, if scale 1 is included and the baseline is known, the ratio of the matched science sideband coefficient to its auxiliary pilot gives D/A (the common temporal and phase factor cancels as long as it is nonzero). Then the isolated central coefficient 2A+D²/(4A) determines A, and the two parameters follow. Thus moving a coherent pilot to the sideband can remove this particular atomic alias under a known baseline. This observation does not guarantee full recovery for arbitrary diffuse aperture profiles or vanishing averaged pilot factors.
