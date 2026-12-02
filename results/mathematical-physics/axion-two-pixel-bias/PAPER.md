# Sharp preset-bias complexity for a two-pixel coherent receiver

**Pomirleanu Vlad-Andrei**

## Abstract

We study an ideal receiver measuring matched-coordinate quadratures in two ordered windows. The phase slope is unknown, as is the stable brightness profile within each window. For any fixed, finite menu of physical biases, a pair of different slopes can give identical raw count laws, even at infinite exposure. The exact ambiguity can be at least `exp(-C K log(K+1))` for a menu of K values, regardless of the spacing of the values. Nonetheless, with T fixed-cost count packets, a deterministic equal-dose design achieves the optimal uniform RMS error of order `T^(-1/2)` using only `Θ(log T / log log T)` distinct preset biases, provided the control range extends a fixed distance beyond the prior. The upper bound combines factorial approximation with smoothing that preserves the root exactly. The lower bound uses divided differences and interpolation localized to separate frequency groups. The result identifies a calibrated phase slope in a specified mathematical model, not a physical axion mass in uncalibrated hardware.

## 1. Experiment and theorem

Let U and V be bounded disjoint intervals of positive length with U to the left of V. Write `d <= z-y <= D` for all `y in U, z in V`, where `d>0`. The parameter m lies in a compact nondegenerate interval I. For a fixed `h>0`, suppose the control interval contains `J=I+[-h,h]` and `D(|I|+h)<π/2`. A single packet at bias b measures two complex integrated amplitudes

```text
C_X(b) = exp(iφ) ∫_X A(z) exp(i(m-b)z) dz,    X in {U,V}.
```

Here a scalar phase φ may change between packets but is common to the windows within a packet. The stable unknown real brightness A is measurable and satisfies `0<a_- <= A <= a_+<∞` on both windows, with `a_-<a_+`. A known fixed background B exceeds `a_+ max(|U|,|V|)`. At each pixel observe four independent Poisson counts with means `B±Re C_X` and `B±Im C_X`; pixels are independent conditional on the packet phase. Fresh count noise is independent between packets given the phase sequence; the results also allow a phase predictable from previous packets. This setup is an explicit balanced measurement model, not an assertion about experimental apparatus.

The two differences divided by two give a complex estimate of each `C_X`. The imaginary part of the product of the V estimate and the conjugate of the U estimate, denoted `Y(b)`, has uniformly bounded second moment and mean

```text
F(b) = ∫_V ∫_U A(z) A(y) sin((m-b)(z-y)) dy dz.
```

In particular this mean is independent of φ. Packet estimators centered at their conditional means are uncorrelated across packets.

**Theorem.** Given T packets and a predetermined menu of K distinct biases, worst-case RMS slope error is at least `c max(T^(-1/2),exp(-C K log(K+1)))`, including allocations adaptive within the fixed menu. The menu term holds for any biases in a fixed bounded interval. Conversely, for every sufficiently large T there is a fixed menu of `O(log T/log log T)` distinct settings in J and a deterministic equal-dose schedule at its angular sampling nodes achieving worst-case `O(T^(-1/2))` RMS. Thus the order of the menu size for uniform parametric RMS is sharp. Constants may depend on the intervals and brightness/background bounds. Repeated angular nodes with the same physical bias are separate batches, not additional distinct settings.

## 2. Upper bound: equal dose without a logarithmic noise penalty

On J, differentiation under the bounded integral gives `F'(b)<=-κ<0`, since the cross-window separation is positive, and the cosine is uniformly positive by the guard. F is odd about m. For an even nonnegative C¹ probability kernel w supported in `[-h,h]`, define

```text
G(t) = ∫_J w(b-t) F(b) db,    t in I.
```

Then `G(m)=0` and `G'(t)<=-κ`, so `|G(t)|>=κ|t-m|`. The averaging makes noise control possible without moving the root.

Write `b(θ)=b_c+R cos θ` for J. Use `N=4q+1` angles `θ_j=2πj/N` and define `K_s(θ)=|∑_{r=0}^{s-1} exp(irθ)|²/s`, `V_q=2K_{2q}-K_q`. The reconstruction is `P_q F(b(θ))=∑_j V_q(θ-θ_j)F(b(θ_j))/N`. The Fourier coefficients of a Fejér kernel are `(1-|k|/s)_+`; hence `V_q` has coefficient 1 for `|k|<=q` and vanishes for `|k|>=2q`. Discrete angular averaging of a nonconstant mode of degree below N vanishes. The reconstruction therefore reproduces polynomials in b of degree at most q. Since both Fejér kernels are nonnegative and their sampled sums are N, the absolute sum of the reconstruction weights is at most 3. The Taylor remainder of F at the center is at most `C(RD)^(q+1)/(q+1)!`, by its integral representation and bounded real derivatives of sine. Therefore

```text
sup_J |P_q F-F| <= 4C(RD)^(q+1)/(q+1)!.
```

At every angular sample use `floor(T/N)` packets, and let `Fhat_j` be the batch mean. Define `Ghat(t)=∑ W_j(t) Fhat_j`, where

```text
W_j(t) = (1/N) ∫_J w(b-t) V_q(arccos((b-b_c)/R)-θ_j) db.
```

The bias is at most the reconstruction error. Both `W_j` and `W'_j` are uniformly `O(1/N)`: change variables to θ, bound the Jacobian by R, and use `∫_0^{2π} |V_q| <= 6π`. Batch variances are `O(N/T)` when `N<=T/2`. Consequently the centered process Z and its derivative have variance `O(1/T)` pointwise. For any fixed `t_0 in I`,

```text
sup_I |Z| <= |Z(t_0)| + ∫_I |Z'(t)| dt.
```

Cauchy–Schwarz gives an expected squared supremum `O(1/T)`. Estimate m by the smallest minimizer of `|Ghat|` on I; this is measurable, for example since the data take countably many values. The inverse slope and minimization give `κ|mhat-m|<=2 sup_I |Ghat-G|`. Choosing `q=ceil(C₀ log T/log log T)` with sufficiently large fixed `C₀` makes the factorial error `O(T^(-1/2))`. Folding the angular grid uses at most `2q+1` distinct biases.

## 3. Exact aliases, including clustered preset menus

We grant the estimator known background and phase zero for this lower bound. Fix arbitrary distinct biases `b_1,...,b_K` in a bounded interval, and set `n=2K+1`. Choose `m₀` in the middle third of I separated by `c₀/(K+1)^2` from every midpoint `(b_i+b_j)/2`; the total excluded interval length is smaller than the middle third for a sufficiently small fixed `c₀`. Consider three frequency groups: `{0}`, `{m-b_j}`, `{-m+b_j}`. At `m₀` the cross-group distances are at least `g=c₀/(K+1)^2`, with no lower bound on within-group gaps. In a fixed order in each group G, let `f_{G,j}(z)=[λ₁,...,λ_j] exp(iλz)`, the j-th nested divided difference. The coordinate transformation from raw moments is invertible and independent of m: within each group all frequencies translate together. The simplex integral for divided differences bounds each entry by `|z|^(j-1)/(j-1)!`, and on varying m each nonzero group is multiplied by `exp(±i(m-m₀)z)`. Thus the Euclidean norms of f and its m-Lipschitz bound are uniform in K and the spacings.

Here is a quantitative lower bound for the Gram matrix `G_X=∫_X f(m₀,z) f(m₀,z)* dz` on either window X. Choose `a=min(|X|/n,1/(4Ω))`, where fixed `Ω>=1` bounds all absolute frequencies. Then `a>=c/n`. For x in the first subinterval of X of length a, form the square sample matrix with rows `f(m₀,x+ra)^T` for `0<=r<n`. Put `u_l=exp(iaλ_l)`. All nodes are within 1/4 of 1 and cross-group spacing is at least `d_u>=c a g>=c' n^-3`.

For each pair (G,j) construct a row of the inverse by an interpolating polynomial `P(u)=∑_{r<n}p_r u^r`. Prescribe P to vanish at the nodes in other groups and, at the nodes of G, prescribe

```text
P(exp(iaλ)) = exp(-ixλ) ∏_{l<j}(λ-λ_l).
```

Then applying this coefficient row to the sample matrix gives the unit row at (G,j): the nested divided differences of the Newton basis polynomial on the right, after cancellation of the exponential, vanish except at index j, where the value is 1. To control P uniformly, use any global Newton ordering of the nodes. Extend the nonzero data holomorphically on `|u-1|<1/2` by replacing λ in the right-hand side by `log(u)/(ia)`. Its supremum on a smaller disk containing all the contours below is at most `exp(C/a)(C/a+Ω)^(j-1)`. For the k-th global Newton coefficient integrate this extension divided by the product of the k node factors, on the positively oriented boundary of the union of radius `r_0` disks about G nodes, with generic `d_u/12 <= r_0 <= d_u/8`. The residue formula yields the divided difference of the prescribed data. The boundary has length at most `2π n r_0`, and all active denominator factors are at least `r_0` there. Thus the coefficient magnitude is bounded by `n r_0^(1-k)` times the extension supremum. Since each node has modulus 1, expanding the global Newton products costs at most `2^(k-1)` in coefficient l¹ norm. We obtain an inverse matrix norm at most `exp(C n log(n+1))`, uniformly in x. Integrating the squared sample inequality over the first length-a subinterval, whose sample translates are disjoint up to endpoints, gives

```text
λ_min(G_X) >= a exp(-C' n log(n+1)).
```

(The sample inequality itself bounds the transpose Gram form; conjugating coefficient vectors gives the same bound for `G_X`.)

Take the baseline brightness `A₀=(a_-+a_+)/2` and `m'=m₀+Δ`, where `Δ=exp(-C''n log(n+1))` for a sufficiently large constant. The cross matrix `M_X=∫_X f(m',z) f(m₀,z)* dz` differs from `G_X` by at most O(Δ) and is invertible by the preceding bound. On X set the tentative perturbation to be

```text
A'(z)-A₀ = f(m₀,z)* M_X^(-1) ∫_X A₀ (f(m₀,s)-f(m',s)) ds.
```

The perturbation is smaller than the brightness guard margin in supremum norm, and matches the full vector of moments exactly. The raw targets are conjugate paired (including the real zero frequency), and taking the real part of `A'` preserves them because the frequency set is invariant under negation. Transforming back to raw coordinates therefore gives identical amplitudes and identical conditional count laws for every menu choice, so even adaptive allocation cannot distinguish the pair. For identical data laws, the triangle inequality for L² implies maximum RMS at least Δ/2.

For the remaining exposure lower bound, fix the same constant brightness in two worlds and separate m by `c/√T` within I. Quadrature means are uniformly positive and their differences at any bounded bias are `O(c/√T)`. Each packet's Poisson KL divergence is bounded by a constant times the sum of squared rate differences; e.g. `x log(x/y)-x+y <= (x-y)²/y`. The chain rule bounds total KL by `O(c²)` even for adaptive allocations. With c small, Pinsker's inequality and the two-point test imply RMS at least `c'/√T`. Inverting `K log(K+1) >= c log T-O(1)` gives the stated necessary menu order.

## 4. Limits and reproducibility

The theorem requires matched-coordinate local coherence before summation, stable subpixel brightness across bias commands, and a fixed quadrature phase shared by both windows within each packet. Unknown differential phase ramps can be indistinguishable from m. Spatially resolved readout, a bias-dependent shape, or a randomized continuum of physical biases changes the statistical experiment. No claims about laboratory feasibility, existing detector data, or axion detection are made.

The companion Python program checks the exact rational Fourier arithmetic and finite no-alias step of the polynomial reproducer and reports deterministic numerical illustrations of the score and averaging. The Lean companion checks denominator-cleared integer finite Fourier identities underlying that reproducer; it is not a formalization of the analytic minimax proof.
