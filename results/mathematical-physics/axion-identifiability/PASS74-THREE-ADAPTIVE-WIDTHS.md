# Two exterior widths plus one adaptive center width recover the mass

In the passive normalized Born phase model of Pass73, assume the field is a probability measure of full support [a,b] in a known aperture and the known plasma p is C² strictly increasing with p'>0 and strictly convex or strictly concave. Let s be the squared mass, and W(c) the support width of the law of (s−c)Z−P(Z), determined from the support of the difference law using the exact intensity spectrum. Assume as a control-capability premise that two settings c_L<c_R are guaranteed to bracket the resonant window strictly: c_L<s−p(b)<s−p(a)<c_R. For example a known compact s interval and p range on the aperture supply such settings if physically available.

Let ell=b−a and tbar(a,ell)=(P(a+ell)−P(a))/ell. The two monotone-phase observations give
  W_L=ell(c_*−c_L), W_R=ell(c_R−c_*), c_*=s−tbar.
Thus ell=(W_L+W_R)/(c_R−c_L) and c_*=c_L+W_L/ell. Choose c_* as the THIRD offset, adaptively. Since p(a)<tbar<p(b), this is strictly resonant, with both phase endpoints tied as minima. Its width is
  Q(a,ell)=H(tbar)−tbar a+P(a),  H(t)=t p⁻¹(t)−P(p⁻¹(t)).
For fixed ell let x=p⁻¹(tbar). Since H'=x and tbar_a=(p(a+ell)−p(a))/ell, differentiation gives
  Q_a=p(a)+(x−a)(p(a+ell)−p(a))/ell−p(x).
This is exactly the difference between the endpoint secant line of p and p evaluated at x. Strict convexity makes it positive throughout the valid translation interval and strict concavity makes it negative. Hence the adaptive center width uniquely identifies a, and then b and s=c_*+tbar. This proves three passive exposures sufficient in the exact width model with adaptivity and exterior range. It does not require edge orders or exact recovery of the field density. Two exterior widths alone cannot identify a: any admissible translation with s shifted to keep c_* fixed preserves both widths. This last observation concerns width data, not exact spectra.

There is also an independent resonance diagnostic: the exterior data determine the chord-width baseline ell|c−c_*|. W(c) exceeds it if and only if c is strictly resonant. Inside the window the excess is the smaller of the two phase excursions above the endpoints, at least min(|s−c−p(a)|,|s−c−p(b)|)^2/(2 sup p') by integrating the derivative of H. This provides a direct calibration or falsification test wherever widths can be estimated.
