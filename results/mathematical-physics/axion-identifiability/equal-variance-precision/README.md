# Sharp precision with equal aperture variance

**Pomirleanu Vlad-Andrei · 2 December 2026**

## Original question

Can two guarded, bracketing pressure scans recover squared axion mass at the usual shot-noise rate when the two unknown field profiles differ but have equal variance? If not, what precision is achievable on a fixed energy band?

## Model and common reduction

At pressure $c_j$, write $u_j=(s-c_j)^2$ for the detuning parameter of squared mass $s$. The measured rate is $R_j(x)=B_j+A_j F_j(u_j x)$, with $x$ squared inverse energy, positive gains $A_j$, and independent constant baselines $B_j$. Here $F_j(z)$ is the lossless intensity transform of an even probability density of bounded spatial support. With $D_j$ the difference of two independent draws from that density, $F_j(z)=\mathbb E\cos(2\sqrt z D_j)$, an entire function of $z$. Both pressures strictly bracket the compact mass prior; contrast variance and gains are bounded away from zero, and Poisson intensities stay in a compact positive range.

The rule $R_j'(0)=-2A_j u_j\mathbb E D_j^2$ follows directly from the cosine expansion. If the two unknown aperture variances are equal and the relative gain is calibrated, the gain-corrected slope ratio $r$ equals $u_-/u_+$. Thus $s=(c_-+\sqrt r\,c_+)/(1+\sqrt r)$, and a guarded slope estimate controls the mass error. The entire transform can be extrapolated from observations at positive $x$, but this extrapolation has a quantifiable statistical cost.

## Result

- **Fixed band $0<a<b$:** for dose $T$, the logarithm of $\sqrt T$ times the minimax RMS, divided by $\log T/\log\log T$, tends to $\tfrac14\log((\sqrt b+\sqrt a)/(\sqrt b-\sqrt a))$. [Fixed-band proof](fixed-positive-band.md).
- **Arbitrarily small positive $x$ accessible:** the minimax RMS is $\Theta(T^{-1/2}(\log T/\log\log T)^2)$. The estimator never has to read at zero. [Boundary-band proof](boundary-band.md).

The lower bounds allow adaptive choices of energies at the two pressures and assume local smooth profile perturbations and dilation within the declared field class. They still apply if gain and baseline are known. The two-pressure common-shape model has different hypotheses and is not constrained by these lower bounds. A preset design achieves each stated rate. These are analytic ideal-model results, not detector validation or a CAST measurement.

## Replay

From this directory, run `python3 verify_fixed_band.py` and `python3 verify_boundary_band.py`. The scripts check exact signed-convolution normalization, moments and support, and alternating derivative-weight identities. The analytic asymptotic argument is in the papers; there is no Lean formalization claimed.

[Problem home](../README.md) · [Research Issue #13](https://github.com/sparklesviii23/solved-conjectures/issues/13)

## 2026-12-02 · Moving lower edge

[Proof](moving-band.md) · [Exact replay](verify_moving_band.py). If the lower energy-coordinate edge approaches zero with total dose, the scale of that edge determines which precision regime applies. The replay checks 147 constrained Chebyshev normalization, variance and support identities.

## 2026-12-02 · Calibrating the aperture variance

- [Uncertain variance ratio](variance-ratio.md) · [Exact replay](verify_variance_ratio.py): identified interval and sharp systematic floor in the ideal two-pressure model.
- [Separate sensor dose](calibration-dose.md) · [Exact replay](verify_calibration_dose.py): matching science and calibration error bounds under independent exposure limits.
- [Minimal mask monitor](moment-monitor.md) · [Exact replay](verify_moment_monitor.py): three or four preset masks under a certified aperture transfer, not a demonstrated apparatus.

## 2026-12-02 · Spatial monitor blur and gain

- [Independent and common blur](monitor-blur.md) · [Exact replay](verify_monitor_blur.py): a joint alias if independently uncertain blur is allowed, and a cancellation formula with shared blur and calibrated absolute science gains.
- [Relative gains and finite jets](relative-gain-shared-blur.md) · [Exact replay](verify_relative_gain.py): an explicit guarded single-root branch and a finite candidate equation.
- [Two-mass jet ambiguity and a three-root ceiling](shared-blur-multiroot.md) · [Exact replay](verify_shared_blur_multiroot.py): finite data can admit distinct masses despite shared blur; no full-spectrum alias is claimed here.

### Three data-equivalent masses and a gain reference

- [Three exact finite-data aliases](pass452-three-shared-blur-roots.md) · [Replay](verify_pass452_three_roots.py). The previous algebraic ceiling is attained by admissible moments, not by identical whole spectra.
- [Integrated gain reference](pass453-high-frequency-gain-tiebreaker.md) · [Replay](verify_pass453_gain_tiebreaker.py) · [Fixed-band synthesis](pass453-fixed-band-gain-tiebreaker.md) · [Replay](verify_pass453_band_weights.py). One extra scalar separates the candidates under the stated aperture bound; fixed-band extrapolation may be ill-conditioned.
- [Sharp ideal gain dose rate](pass454-gain-band-dose.md) · [Replay](verify_pass454_gain_band.py) · [Stable mass inversion with gain](pass454-gain-stable-mass.md) · [Replay](verify_pass454_gain_mass.py). The inverse remains stable through zero variance contrast. The bandwidth scaling is sufficient, not known necessary; no detector validation is claimed.

### Gain-reference settings, bandwidth, and allocation

- [Contrast-guided pilot](pass455-contrast-adaptive-dose.md) · [Replay](verify_pass455_dose.py) · [Discrete exposures](pass455-discrete-gain-exposure.md) · [Replay](verify_pass455_discrete.py).
- [Fixed-spaced spectral grid](pass456-spectral-grid.md) · [Replay](verify_pass456_spectral_grid.py) · [Positive-average setting lower bound](pass456-positive-grid-lower.md) · [Replay](verify_pass456_modulation.py).
- [Bandwidth–settings tradeoff](pass457-gain-pareto.md) · [Replay](verify_pass457_tradeoff.py) · [Independent randomized presets](pass457-randomized-reference.md) · [Replay](verify_pass457_randomized.py).

The bias-versus-settings bounds concern positive reference averages, not arbitrary gain estimators or demonstrated hardware.

### Fractional smoothness, signed weights, and exact gain aliases

- [Fractional aperture smoothness](pass458-fractional-sampling.md) · [Replay](verify_pass458_fractional_sampling.py).
- [Separated signed estimates](pass458-separated-signed-lower.md) · [Replay](verify_pass458_signed_bias.py).
- [Clustered signed estimates](pass459-clustered-signed-reference.md) · [Replay](verify_pass459_signed_union.py) · [Independent randomized signed estimates](pass459-random-signed-reference.md) · [Replay](verify_pass459_random_signed.py).
- [Exact identical-rate gain aliases on separated menus](pass460-exact-gain-aliases.md) · [Replay](verify_pass460_gain_aliases.py) · [Extension to all positive smoothness orders](pass460-positive-density-signs.md) · [Replay](verify_pass460_sign_grid.py).

The exact aliases limit any estimator on the stated deterministic separated menu, even with unlimited dose, if there is no extra monitor. The signed clustered results concern affine estimators. None of these claims is a hardware validation or an unrestricted count-adaptive lower bound.

### Fixed menus and calibrated moments

- [Arbitrarily tight frequency clusters](pass461-confluent-gain-aliases.md) · [Replay](verify_pass461_newton.py) · [Any fixed-size high-band menu](pass461-any-fixed-menu.md) · [Replay](verify_pass461_clusters.py).
- [Fixed-size menus across frequency scales](pass462-any-bounded-menu.md) · [Replay](verify_pass462_low_newton.py) · [Aliases matching aperture moments away from zero](pass462-moment-matched-gain.md) · [Replay](verify_pass462_moment_match.py).
- [Estimator with exact moments](pass463-calibrated-moment-gain-upper.md) · [Replay](verify_pass463_stencil.py) · [Matching lower bound](pass463-calibrated-moment-gain-lower.md) · [Replay](verify_pass463_lower_scaling.py). For the stated shrinking ratios, q exact spatial even moments and m nonzero measurements give sharp RMS order N^(-(q+m-1)/(2(q+m))). Exact moment calibration is assumed, not acquired with this budget.

### Noisy calibration and common affine monitor response

- [Upper bound with noisy calibrated moments](pass464-noisy-moment-gain-upper.md) · [Replay](verify_pass464_plugin.py) · [Matching lower bound](pass464-noisy-moment-gain-lower.md) · [Replay](verify_pass464_budget.py).
- [Two-candidate rule for three jets and an unknown common affine response](pass465-affine-monitor-quadratic.md) · [Replay](verify_pass465_quadratic.py) · [Sharp aliases](pass465-affine-monitor-two-gains.md) · [Replay](verify_pass465_two_gains.py).
- [Endpoint or exterior standards in the two-jet design](pass466-safe-affine-anchor.md) · [Replay](verify_pass466_anchors.py) · [Interior standards can alias](pass466-interior-anchor-alias.md) · [Replay](verify_pass466_interior_anchors.py).

The independently calibrated noisy response, the blind three-jet model and the anchored two-jet design are different acquisition models. No hardware validation is claimed.

### Minimal calibration, approximate dark standards, and a fourth jet

- [Two-jet and two-moment minimality with one standard](pass467-anchor-minimality.md) · [Replay](verify_pass467_minimum.py). [High-moment substitute for the dark standard](pass467-high-moment-dark-anchor.md) · [Replay](verify_pass467_dark_anchor.py).
- [Sharp aperture norm dependence](pass468-dark-anchor-lp.md) · [Replay](verify_pass468_lp_scale.py). [Bounded-variance signed affine references do not improve the order](pass468-signed-dark-anchor-limit.md) · [Replay](verify_pass468_dark_limit.py).
- [Fourth-jet uniqueness guard](pass469-fourth-jet-discriminator.md) · [Replay](verify_pass469_fourth.py). [Exact four-jet gain aliases](pass469-fourth-jet-alias.md) · [Replay](verify_pass469_alias.py). Without an anchor, a fourth jet still permits two gains, but uniqueness holds at measured moment contrast ratio at least 5/4. The threshold is sufficient; sharpness is not claimed.

All three updates concern the specified ideal receiver and monitor models, not measured apparatus performance.

### Exact self-calibration from five coefficients and moments

- [Sharp fourth-coefficient contrast](pass470-sharp-fourth-jet-contrast.md) · [Exact replay](verify_pass470_sharp_contrast.py) · [Fourth-coefficient noise margin](pass470-fourth-jet-noise-margin.md) · [Exact replay](verify_pass470_fourth_margin.py).
- [Five coefficients and moments always identify the gain](pass471-five-jet-identifiability.md) · [Two-coefficient noise margin](pass471-five-jet-noise-margin.md) · [Exact replay](verify_pass471_five_jets.py). This is sharp among matched prefixes in the ideal affine monitor model.
- [Joint noisy-data stability on guarded classes](pass472-joint-jet-stability.md) · [Six-frequency upper rate](pass472-six-frequency-rate.md) · [Exact replay](verify_pass472_joint_calibration.py).
- [Exact finite-menu ambiguity](pass473-fixed-ratio-exact-alias.md) · [Matching minimax lower rate](pass473-fixed-ratio-minimax.md) · [Exact replay](verify_pass473_minimax.py). The optimized RMS order is N^(-1/12) for the stated shrinking fixed-ratio Poisson design, not arbitrary menus or laboratory apparatus.

### Sharp rates for any fixed tone count

[Exact finite-tone ambiguity](pass474-many-tone-alias.md) · [Sharp Poisson minimax rate](pass474-many-tone-minimax.md) · [Exact replay](verify_pass474_many_tones.py). With zero plus m≥5 fixed-ratio frequencies and five shared-affine monitor levels, the optimized worst-case RMS order is N^(-(m−4)/(2(m+1))) on the stated guarded class. Constants are not uniform in m or the ratios. This is not an apparatus claim.

### Growing frequency menus and accessible zeros

- [Chebyshev growing-menu upper bound](pass475-chebyshev-growing-menu.md) · [Optimal linear coefficient weights](pass475-chebyshev-jet-weights.md) · [Exact replay](verify_pass475_chebyshev.py).
- [Adaptive minimax lower bound](pass476-small-band-minimax.md) · [Verification scope](pass476-verification-scope.md) · [Exact replay](verify_pass476_small_band.py). With only five affine moment levels, the fixed-band RMS order is N^(-1/2)(log N/log log N)^10 on the stated hard class.
- [Hard subclass on any prescribed finite band](pass477-any-fixed-band-hard-class.md) · [Shot-noise recovery when a zero is bracketed](pass477-accessible-zero.md) · [Exact replay](verify_pass477_band_and_zero.py). The hard subclass has band-dependent guards. An available zero with the stated curvature bound gives a different acquisition problem and a different rate.

These are ideal receiver-model results, not experimental performance claims.

[Unknown regular zero: shot-noise recovery without a prior bracket](pass478-unknown-zero-bracket.md) · [Uniform order ceiling](pass478-zero-order-ceiling.md) · [Exact replay](verify_pass478_zero_order.py). The location and multiplicity may be unknown, but a uniformly regular zero is still required. No apparatus claim.

### Null access and fixed-band aperture resolution

- [Nonadaptive calibration with a guaranteed zero](pass479-merely-guaranteed-zero.md) and [uniform critical-point count](pass479-uniform-critical-count.md) · [replay](verify_pass479_cardinal_norm.py). The upper rate is `sqrt(log N/N)`.
- [Adaptive shot-noise calibration with a guaranteed zero](pass480-mere-zero-shot-noise.md) and [uniform sublevel lemma](pass480-uniform-sublevels.md) · [replay](verify_pass480_sublevel.py). No prior bracket, order, slope margin or zero separation is required.
- [Nearby amplitude minima](pass481-near-zero-bias.md) and [exact continuum identifiability for even apertures](pass481-atomic-continuum.md) · [replay](verify_pass481_continuum.py). A near-zero bias term is an estimator bound, not an identifiability floor.
- [Fixed-band calibration without a real null](pass482-fixed-band-calibration.md) and [sharp whole-aperture resolution](pass482-aperture-wasserstein.md) · [replay](verify_pass482_moments.py). With a variance guard, nonadaptive gain and baseline RMS is at most `N^(-1/2+o(1))`; full aperture recovery in Wasserstein distance is much slower, `log log N / log N` in the unrestricted even class.
- [Sharp smooth-aperture resolution](pass483-smooth-aperture.md) and [bounded spectral-rate errors](pass483-aperture-bias-modulus.md) · [replay](verify_pass483_smooth_moments.py). Smoothness raises the exponent of the logarithmic resolution rate, while arbitrary uniform rate error can impose a nonzero aperture-recovery floor.

These are ideal receiver results. None establishes lab performance, a physical mass-estimation floor, or nonadaptive root-N on the mere-zero class.

### Structured and compact-transform detector backgrounds

- [Polynomial backgrounds without a real null](pass484-polynomial-background.md) · [Structured versus arbitrary residual errors](pass484-structured-rate-error.md) · [Exact Hermite replay](verify_pass484_hermite.py). A bounded-degree polynomial background does not change the stated fixed-band aperture rates. A separate arbitrary residual can impose a floor.
- [Sharp support threshold for Fourier-domain backgrounds](pass485-support-threshold.md) · [Separated edge-pilot aperture recovery](pass485-separated-edge-profile.md) · [Exact band and alias replay](verify_pass485_support.py). With aperture radius normalized to one, an unknown signed compact-transform background of radius below one permits exact continuum identification. At the endpoint the only aperture ambiguity is weighted central-atom exchange; above it smooth central ambiguities are possible. The separate edge-pilot subclass has a sharp logarithmic whole-aperture rate.

These ideal model conclusions are not statements about a physical detector's actual background, experimental performance or mass error.

### Scalar calibration, scan bandwidth and common detuning

- [Fixed-band edge-pilot calibration upper](pass486-edge-scalar-upper.md) and [adaptive lower](pass486-edge-scalar-lower.md) · [exact scalar replay](verify_pass486_scalar.py). With nontrivial compact signed nuisance, gain and pilot weight have sharp exponent-scale RMS rather than an exposure power law at fixed band.
- [Log-band shot noise](pass487-log-band-shot-noise.md) and [sub-log bandwidth transition](pass487-bandwidth-transition.md) · [exact design replay](verify_pass487_design.py). A sufficiently large logarithmic bandwidth achieves ordinary shot noise, while sub-log bandwidth cannot achieve even a fixed exposure power on the stated hard class.
- [Signed readings with a common detuning](pass488-signed-detuning.md) and [averaging alias](pass488-averaged-detuning-alias.md) · [exact detuning replay](verify_pass488_detuning.py). Keeping both readings restores ordinary shot noise in the stated signed design; keeping only their sum can leave a quadratic calibration floor.

The bandwidth threshold and detuning conclusions are for the separated edge-pilot receiver model, not an instrument or mass-estimation claim.

### One-sided scans, phase wraps, and time-dependent detuning

- [One-sided scan](pass489-one-sided-detuning.md) and [wide signed phase guard](pass489-wide-phase-guard.md) · [exact replay](verify_pass489_phase.py). A two-stage nonnegative-only scan also calibrates a fixed detuning at shot noise.
- [Exact wrap classification](pass490-unbounded-wraps.md) and [diffuse unwrapping](pass490-diffuse-unwrapping.md) · [exact replay](verify_pass490_wraps.py). Gain and pilot weight stay identifiable even when the absolute detuning wraps; a diffuse guard separates the possible shifts.
- [Resolved block drift](pass491-block-drift.md) and [unresolved jitter](pass491-unresolved-jitter.md) · [exact replay](verify_pass491_jackknife.py). The pooled upper bound can remove bias to arbitrarily fixed order across time blocks, while unresolved jitter admits exact aliases.

These are ideal receiver-model results, not experimental or axion-mass conclusions.

### Pooling many resolved detuning blocks

- [Phase-invariant block products](pass492-block-invariants.md) and [unknown separated atom locations](pass492-unknown-atom-grid.md) · [replay](verify_pass492_invariants.py). Shot-noise calibration even for linearly many known blocks in the separated atomic class.
- [General inner aperture upper bound](pass493-continuous-sideband.md) and [positive density improvement](pass493-density-improvement.md) · [replay](verify_pass493_cells.py). Widening bandwidth gives polynomial precision without locating each shift; no matching lower bound is claimed.
- [Finite detuning menu](pass494-finite-shift-menu.md) and [learning the unknown menu](pass494-learn-shift-menu.md) · [replay](verify_pass494_menu.py). A guarded fixed number of shift levels gives shot-noise calibration for arbitrary inner profiles, without knowing assignments.

All conclusions concern the specified ideal receiver and do not claim instrument performance or axion-mass inference.

### Continuous shifts with logarithmic scan bandwidth

- [Polynomial dephasing](pass495-continuous-shift-polynomial.md), [unequal exposure version](pass495-block-exposure-weighting.md), and [exact replay](verify_pass495_polynomial.py). Gives a uniform finite-exposure upper bound for common calibration with arbitrary guarded shifts.
- [Factorial moments](pass496-factorial-edge.md) and [broad-guard extension](pass496-factorial-broad-guard.md) · [moment](verify_pass496_factorial.py) and [affine](verify_pass496_affine.py) replays. With at least a sufficiently large multiple of log(total exposure) per block, common gain and pilot weight reach ordinary shot-noise precision.
- [Short-block interpolation](pass497-exposure-interpolation.md) and [bias-aware pooling](pass497-heterogeneous-charge.md) · [exact replay](verify_pass497_charges.py). Bounds shorter blocks and gives a reproducible weighting rule for unequal exposures. A matching lower bound is not claimed.

These are mathematical results for the stated ideal counting experiment, not experimental calibration or axion-mass inference.

### Time-resolved and unresolved drift

- [Coarse anchors](pass498-local-center-dephasing.md) and [bounded temporal variation](pass498-bounded-variation.md) · [replay](verify_pass498_anchors.py). In the ideal resolved-block model, bounded total variation allows shot-noise calibration with unit-scale exposures, including unknown jumps.
- [Timing mismatch](pass499-averaged-time-shares.md) and [sufficient timing conditions](pass499-timing-consequences.md) · [replay](verify_pass499_timing.py). Variance and mean mismatch control the additional bias from unresolved within-window motion.
- [Extra pilot scales](pass500-multiscale-jitter.md) and [pilot-only alias order](pass500-pilot-identifiability-order.md) · [replay](verify_pass500_scales.py). Higher-order symmetric-jitter compensation uses an explicitly augmented receiver; the matching obstruction is only for pilot-only calibration, not the joint receiver.

### Joint jitter limits and diffuse identification

- [Coherent nonsymmetric jitter correction](pass501-coherent-nonsymmetric.md) and [moment-matched timing](pass501-moment-matched-timing.md) · [replay](verify_pass501_coherent.py). The augmented receiver can use conjugate observations to double the interpolation nodes.
- [Joint atomic aliases](pass502-joint-jitter-alias.md) and [known-baseline cases](pass502-known-baseline.md) · [replay](verify_pass502_joint.py). Distinct jitter worlds can match both the auxiliary pilots and the science scan in the stated cases.
- [Diffuse exact identification](pass503-diffuse-exact-jitter.md) and [statistical limitation](pass503-diffuse-statistical-limit.md) · [replay](verify_pass503_reflections.py). An infinitely supported inner aperture can identify the full detuning law, but smoothness alone does not ensure uniform statistical calibration. These are ideal-model proofs, not apparatus or axion-mass inference.

### Quantitative diffuse calibration

- [First bounded-Lipschitz modulus](pass504-diffuse-stability.md), [fixed-band consistency rate](pass504-fixed-band-modulus.md), and [replay](verify_pass504_extrapolation.py). A density cap makes the exact reflection proof quantitatively stable.
- [Sharper direct interpolation](pass505-near-log-stability.md), [widening-band acquisition](pass505-growing-band.md), and [replay](verify_pass505_lemmas.py). A polynomially widening scan gives near inverse-log calibration error with the stated guard.
- [Known-profile modulus](pass506-known-profile-stability.md), [near shot-noise calibration](pass506-near-shot-noise.md), and [replay](verify_pass506_representer.py). The faster result assumes the inner aperture is calibrated. These are ideal statistical upper bounds, not hardware results or sharp lower bounds.

### What the calibration reference must measure

- [Finite aperture moments](pass507-moment-calibrated-aperture.md) or [aperture-coordinate samples](pass507-sampled-profile-calibration.md) suffice for near shot-noise precision under a fixed lower-density guard. [Exact replay](verify_pass507_moments.py).
- [Direct detuning samples](pass508-direct-jitter-calibration.md) yield the shot-noise rate at preset logarithmic science bandwidth without knowing the aperture shape. The [matching lower bound](pass508-calibration-lower-bound.md) assumes the class permits an inner atom and an unknown baseline. [Replay](verify_pass508_reference.py).
- [Known additive readout noise](pass509-noisy-jitter-reference.md) preserves the rate under its stated finite-multiplicity and moment guards; [deterministic rounding](pass509-rounded-jitter-reference.md) introduces an exact resolution floor in the atom-inclusive, free-baseline class. [Exact replay](verify_pass509_reference.py).

These are results for the stated ideal receiver model, not claims about an operating instrument or measured axion mass.

### Local transfer guards and binary references

- [Localized reciprocal](pass510-localized-reciprocal.md): compact detuning can be broad if the transfer is guarded on the science supports. [Known-baseline reference lower](pass510-known-baseline-reference-limit.md) and [exact replay](verify_pass510_reference.py).
- [Randomized threshold comparator](pass511-binary-reference.md): a one-bit response at a recorded continuous threshold recovers the root calibration rate. [Deterministic rounding versus recorded dither](pass511-quantization-and-dither.md) and [exact replay](verify_pass511_reference.py).
- [Sharp preset menu size](pass512-finite-comparator-menu.md) and [calibrated misclassification correction](pass512-biased-comparator.md) · [exact replay](verify_pass512_comparators.py). A menu of K thresholds has an order 1/(K+1) floor in the atom-inclusive model.

These are ideal receiver results, not experimental calibration or axion-mass inference.

### Active comparator calibration

- [Finite atomic reference](pass513-active-atom-reference.md) and [matching threshold-count lower bound](pass513-adaptive-threshold-lower.md): order log M distinct adaptive thresholds suffice and are needed in the stated reference class. [Exact replay](verify_pass513_active.py).
- [Mixed atomic and Lipschitz reference](pass514-mixed-adaptive-reference.md) and [deterministic floor](pass514-deterministic-smooth-floor.md): antithetic randomized quadrature handles the smooth part after atom localization. [Exact replay](verify_pass514_quadrature.py).
- [Sharp randomized threshold lower bound](pass515-randomized-sharp-floor.md) and [smooth sample bound](pass515-smooth-reference-sample-bound.md): in the specified Lipschitz detuning model with an admitted inner atom, the randomized threshold error term has order (K+1)^(-5/2), even with a known baseline. [Exact replay](verify_pass515_hiding.py).

These are ideal receiver results, not instrument validation.

### Smooth reference laws and mirrored science zeros

- [Hölder upper](pass516-holder-reference-upper.md) and [matched randomized lower](pass516-holder-reference-lower.md): CDF smoothness s ≥ 1 yields an order (K+1)^(-s-1/2) threshold term in the stated class. [Exact replay](verify_pass516_holder.py).
- [Analytic reference upper](pass517-analytic-gauss-reference.md) and [deterministic exact-CDF lower](pass517-analytic-deterministic-floor.md): Gaussian quadrature needs logarithmically many reference levels; the lower has a deterministic scope. [Exact replay](verify_pass517_analytic.py).
- [Reflected jitter inverse](pass518-reflected-jitter-guard.md) and [paired-zero modulus](pass518-paired-zero-modulus.md): an even aperture can tolerate individual transfer zeros with nonzero mirrors; the paired-zero lower is sideband-only. [Exact replay](verify_pass518_reflected.py).

These are ideal receiver results, not experimental calibration or axion-mass inference.

### Paired-zero exposure and smooth central backgrounds

- [Sideband-only Poisson rate](pass519-paired-zero-statistics.md) and [central-band bypass](pass519-central-band-recovery.md): paired zeros give the sharp order in the restricted sideband experiment, but the guarded central band restores the root-exposure rate with known baseline. [Exact checks](verify_pass519_scales.py).
- [Free-baseline recovery](pass520-free-baseline-peak.md) and [bounded-background lattice floor](pass520-central-lattice-floor.md): a notch removes the atom; the bandwidth lower bound concerns the central-only model. [Exact checks](verify_pass520_central.py).
- [Smooth-background lattice floor](pass521-smooth-lattice-floor.md) and [matching Poisson rate](pass521-central-poisson.md): in the calibrated central-only problem the rate is order N^(-1/2)+(m+1)^(-s-1). [Exact checks](verify_pass521_smooth.py). This lower bound does not apply to a structured aperture autocorrelation or the full receiver.

### Smooth aperture autocorrelations and scan size

- [Exact smooth-aperture aliases](pass522-autocorrelation-alias.md) and [single-harmonic upper](pass522-smooth-aperture-upper.md): finite central data can still hide the baseline even when the diffuse component is a genuine autocorrelation. [Exact checks](verify_pass522_aperture.py).
- [High-band averaging](pass523-averaged-aperture-shell.md) gains a bandwidth power, while the [two-setting result](pass523-terminal-harmonic-sharp.md) proves the single-harmonic floor. [Exact checks](verify_pass523_shell.py).
- [Fixed frequency counts](pass524-fixed-menu-aperture-lower.md) retain the same floor for deterministic noiseless adaptive placement. [Well-separated high-band menus](pass524-separated-menu-aperture-lower.md) have a lower bound within one logarithm of the upper. [Exact checks](verify_pass524_menu.py). No dense-lattice sharp lower or apparatus claim.

### Sharp rates for structured central scans

- [Arithmetic progression aliases](pass525-progression-aperture-lower.md) and [the matched exposure tradeoff](pass525-progression-exposure.md) remove the logarithmic gap on this preset menu. [Exact checks](verify_pass525_progression.py).
- [Gapped arithmetic menus](pass526-gapped-aperture-menus.md) retain the sharp rate for bounded run count; [a window-spacing threshold](pass526-window-spacing-threshold.md) limits stable linear moment interpolation. [Exact checks](verify_pass526_spacing.py).
- [Dual windows for multiple residues](pass527-multiresidue-dual-windows.md) give the sharp bandwidth order for [bounded-run interleaved high bands](pass527-multiresidue-matching-rate.md) above the support threshold. [Exact checks](verify_pass527_residues.py). These are central-only models, not dense-lattice sharp bounds or apparatus evidence.

### Dense central-lattice aperture ambiguity

- [Polynomial alias](pass528-dense-aperture-polynomial-alias.md) and [weighted endpoint reproduction](pass528-weighted-endpoint-reproduction.md): positive fixed-support apertures can have different calibrated masses and identical samples across the entire central lattice through order m. [Exact checks](verify_pass528_bezout.py).
- [Sharper finite-smoothness exponent](pass529-arc-markov-dense-lower.md) and [centered bounded-aperture construction](pass529-centered-source-bounded-aperture.md). [Exact checks](verify_pass529_centered.py).
- [Even-order support obstruction](pass530-even-source-positivity-obstruction.md) and [sharp first-order reproduction cost](pass530-centered-reproducer-sharp.md) concern specific centered constructions, not the general dense minimax problem. [Exact checks](verify_pass530_peak.py).

### The remaining dense-scan exponent gap

- [Odd centered construction](pass531-odd-centered-smooth-alias.md) and [sharp fixed-source cost](pass531-odd-centered-sharp-reproduction.md) address the smooth aperture model. [Exact checks](verify_pass531_centered.py).
- [Filtered exact reproducer](pass532-filtered-exact-reproducer.md) and [improved dense lower](pass532-near-matched-dense-lower.md) leave a one-power gap in uniform C^s aperture bandwidth. [Exact checks](verify_pass532_filter.py).
- [Centered-source obstruction](pass533-centered-strength-obstruction.md) and [matching construction](pass533-low-odd-orders-attain.md) show that varying the strength of the stated odd-order source does not close that gap. [Exact checks](verify_pass533_scaling.py). No general dense minimax or apparatus result is claimed.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
