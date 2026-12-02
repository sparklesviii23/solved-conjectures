# finite-jet self-calibration under shared monitor blur

Two pressures c_-<c_+ strictly bracket the squared-mass prior s. Let u_j=(s−c_j)^2 and let science rates be R_j(x)=B_j+G a_j F_j(u_j x), where positive relative gains a_j are known but the common positive scale G is not. F_j(t) is the bounded-aperture lossless intensity function. The monitor sees Z_j+U_j with independent blur and identical second and fourth blur cumulants across pressures; the aperture distributions may differ. The monitor differences Δ=v_-−v_+ and K=κ_{4,-}−κ_{4,+} are then exactly unaffected by the blur. Here v_j is spatial variance and κ4 the ordinary fourth cumulant. No assumed physical monitor availability.

## Identified finite candidate set

Using Taylor coefficients of the complete science spectra at x=0, set d_j=−R_j'(0)/(4a_j) and e_j=R_j''(0)/(2a_j). The characteristic-cumulant expansion gives
      d_j=G v_j u_j,
      e_j=G u_j²[(4/3)κ_{4,j}+8v_j²].
Indeed |φ_Z(t)|²=1−v t²+(κ4/12+v²/2)t⁴+O(t⁶), with t=2√(u_j x). Independent unknown offsets disappear.

If Δ=0, the d-ratio already determines s. Otherwise put
      L_- = 8Δ+(4/3)K/Δ,     L_+ = 8Δ−(4/3)K/Δ.
Every feasible mass satisfies
      H(s) = e_-/u_-² − e_+/u_+² − L_- d_-/u_- − L_+ d_+/u_+ = 0.
To derive it, write w_j=d_j/u_j=Gv_j. Then G=(w_-−w_+)/Δ, and the difference e_-/u_-²−e_+/u_+² equals (4/3)GK+8Δ(w_-+w_+). Multiply through by u_-²u_+². The polynomial in s has degree at most six and at s=c_- its value is e_-(c_+−c_-)^4>0 (the fourth intensity coefficient is positive for nondegenerate variance). Thus these finite jets yield at most six candidates; also discard candidate roots with a nonpositive inferred G or outside the physical priors. This is a containment in general, not a claim all roots are attainable or that the full continuum requires all six.

## A sufficient single-root regime and statistical upper

If K/Δ≤−6|Δ|, then L_-≤0 and L_+≥0. Each contribution to H is nonincreasing on the bracket, and the first two make the derivative strictly negative and uniformly bounded away from zero under compact strict guards. Thus the unique root, when the data come from this regime, identifies s and G from the four science jets and two monitor contrasts, without large-frequency gain estimation. The Δ=0 separate formula needs only the ratio of d. For robustness take |Δ|≥Δ_min>0 in the fourth-cumulant regime and enforce the known coefficient signs by projection if noisy. The calibrated monotone inversion is then Lipschitz in the measured inputs; clip at prior endpoints. On a certified simple-root neighborhood one can instead use local stability, without the global sign condition.

A boundary-access science band permits extrapolation of both first and second derivatives using Chebyshev extreme nodes on [b/(m+1)^2,b]. Up to affine factors, the absolute second-derivative weight sum equals |T_m''(y_0)|: every summand of each differentiated Lagrange product has the same sign to the left of the nodes, signs alternate across nodes, and T_m takes alternating values. For −y_0=cosh α with α asymptotic to 2/m, the explicit derivatives of cosh(mα) give |T_m''(y_0)|=O(m⁴). Allocate a fixed fraction of science dose to each derivative functional and proportional to absolute weights within it. Factorial Taylor tails and m comparable to log S/log log S give RMS upper O(S^(-1/2)(log S/log log S)^4) for the second-derivative estimate, and no worse for the first. Bounded-support centered fourth cumulants can be computed from calibrated raw moment mask readings at O(C^(-1/2)) monitor RMS. Thus on the guarded monotone regime the combined upper is their sum. It is not a matching minimax rate, does not cover unguarded root mergers, and does not infer a real blur law or detector response.

