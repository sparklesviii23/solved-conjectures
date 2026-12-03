# A trace-independent STAR certificate using only the range of contact weights

For a normalized dual contact tuple put \(w_i=c_i/3\), \(\sum_iw_iP_i=I/3\), \(\sum_iw_is_i=1\), and \(y=p_{ij}=\operatorname{tr}(A_iP_j)/s_i\). There are \(n\) positive labels. Let \(w_*,h_*,U,V,b_X,b_Y\) be the archived STAR coefficients for the all-distinct ternary assignment at trial visibility \(v\). The standalone verifier includes the rational polynomial definitions, the earlier assignment proof, and the previous threshold replay. The raw distinct-draw surplus can be rearranged as
\[
 \sum_i w_is_i\left[w_*-v+3v h_*w_i^2+
 3\sum_{j\ne i}w_j\{w_jU(x)+w_iV(x)+[w_jb_Y(x)-w_i b_X(x)]p_{ij}\}\right].
\]
The transposition in the last term comes from collecting both directed draws for a pair. This gives a test with unrestricted cost traces, eigenvalue ratios, phases and overlaps.

Suppose each \(w_j\) is in \([l,h]\). At each pivot-weight knot \(t\), certify a plane
\[
 w U(x)+tV(x)+(w b_Y(x)-t b_X(x))y
 \ge A_t+B_t x+C_t y+(D^+_t-D^-_t)w .
\]
It suffices to check both endpoints of \(w\), and \(y=0,1-x\). The resulting cubics in \(x\) are certified by rational Bernstein subdivision throughout \([0,1]\). Interpolating in \(t\) proves the inequalities between knots. Both \(D^\pm\) are nonnegative. The remaining row moments are exactly \(1-t,\ 1/3-t,\ 1/3\) for \(1,x,y\). The fourth moment satisfies
\[
 (1-t)^2/(n-1)\le\sum_{j\ne i} w_j^2\le(l+h)(1-t)-(n-1)lh .
\]
The lower bound follows by Cauchy–Schwarz and the upper bound by summing \((w_j-l)(h-w_j)\ge0\). The resulting guaranteed row surplus is a cubic in \(t\) on every knot interval. The verifier certifies all four Bernstein coefficients strictly positive. Taking the weighted mean completes the proof. These weight conditions apply to the Helstrom contact representation. In general one cannot substitute the traces of an arbitrary input POVM for its dual contact weights.

For nine labels the allowed weight ranges \(c_i\) include \([437/1500,563/1500]\) at \(143/200\) and \([991/3000,1009/3000]\) at \(29/40\). The latter includes every equal-weight nine-contact Parseval frame. Each statement covers the entire trace interval \([0,1]\) and all frame excesses. The replay prints all 20 certified bands for \(4\le n\le9\) across the four target visibilities. No optimality of a band width is needed.

## Uniform excess-only branch

Pad the list to nine slots. Expansion of the frame potential gives
\[
 E=2\sum_{j<k} c_jc_k(x_{jk}-1/4)^2+
 \tfrac9{16}\sum_{j=1}^9(c_j-1/3)^2 .
\]
If \((4/3)\sqrt E<1/3\), there are nine positive labels. Put \(d_c=(4/3)\sqrt E\). Every \(w_i\) lies in \([(1/3-d_c)/3,(1/3+d_c)/3]\), and every off-diagonal overlap lies within \(\sqrt{E/2}/(1/3-d_c)\) of \(1/4\). On this common box, minimize \(w_jU+w_iV\) and \(w_j b_Y-w_i b_X\) separately. Both are affine in the weights and quadratic in the overlap, so the weight corners and the overlap endpoints or stationary point suffice. Denote the two lower bounds by \(C,D\). The displayed row surplus is at least \(w_*-v+D+3[C(1-w_i)+v h_*w_i^2]\). The code checks the exact univariate minimum in \(w_i\) and rounds square roots outward. This gives the larger small-excess slabs in the report. No classification of SICs enters either proof.
