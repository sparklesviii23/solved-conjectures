# Physics #13: exact two-detector witness and the readout that loses it

## Model

Two resolved incident bosonic field modes feed two independent, linear, phase-insensitive detector channels, with nonzero efficiencies η₁,η₂. Each channel has one signal mode and an independent thermal environment mixed in by a passive attenuator. The output mean thermal contributions are h₁,h₂≥0; for a genuine attenuator of transmissivity ηᵢ, hᵢ=(1−ηᵢ) times its environment occupancy. An independent detector background adds a Poisson count with fixed finite mean bᵢ, after the field detection. Assume ideal number-resolving outputs and repeated preparations for the first test. The classical null is an arbitrary positive probability mixture of coherent input amplitudes, not merely a deterministic wave. Results about existence of a classical explanation for the *whole law* must specify whether hᵢ is independently calibrated, as discussed below.

## 1. A statistic no positive P mixture can violate

For measured counts N₁,N₂ define the shot-noise-subtracted matrix

    K₁₁=Var N₁−E N₁,   K₂₂=Var N₂−E N₂,
    K₁₂=K₂₁=Cov(N₁,N₂).

A coherent-state mixture (including the effect of independent classical thermal environments) yields independent Poisson counts conditional on its coherent output amplitudes, with conditional intensity vector (|α₁|²+b₁,|α₂|²+b₂). The total covariance identity gives K as the covariance matrix of that random vector, hence K is positive semidefinite. This proof allows arbitrary classical correlations of the incident amplitudes. Independent Poisson dark counts shift means and variances equally and leave K unchanged at any fixed level; additive signal-independent calibrated non-Poisson backgrounds can instead be handled by subtracting their entire K, subject to finite moments and the validity of that independent-count model. If K has negative determinant, some weighted count difference has variance below its weighted shot-noise baseline. Negative raw covariance alone is not a witness against arbitrary correlated waves.

## 2. A strictly joint violation, and its exact boundary

Use a two-mode squeezed vacuum with mean occupation n>0 in each mode. It is a Gaussian state with local thermal marginals, zero normal cross coherence, and anomalous cross coherence m_in of modulus √[n(n+1)]. After thermal attenuation it remains zero-mean Gaussian with thermal marginals
    sᵢ=ηᵢ n+hᵢ,    |m|²=η₁η₂ n(n+1),
and zero normal cross coherence and zero local anomalous moments. Gaussian moment factoring gives Var Nᵢ−E Nᵢ=sᵢ² and Cov(N₁,N₂)=|m|² (dark counts cancel). Therefore the statistical witness is violated exactly when

    η₁η₂ n(n+1) > (η₁ n+h₁)(η₂ n+h₂).

With vacuum loss and η₁η₂>0, the determinant is negative for every n>0, even though each marginal alone has a positive P representation (thermal amplitude followed by independent Poisson dark counts). Thus the nonclassicality is genuinely joint. With hᵢ=ηᵢ h in both arms the largest tolerated h is √[n(n+1)]−n, with a strict inequality for a violation.

Moreover, the inequality is **exact for the state reaching the number-resolving counters**. For |m|²≤s₁s₂, let α₁∼CN(0,s₁) and set α₂=(m/s₁)α₁*+Z with independent circular complex Gaussian Z of variance s₂−|m|²/s₁. This positive Gaussian measure (possibly singular at equality) gives exactly the stated normal and anomalous moments. A mixture of the corresponding coherent products is Gaussian, so it equals the full output state by uniqueness of the Gaussian characteristic function, and matches the entire count law with the same dark background. Thus at or below threshold no number statistic can exclude an unconstrained classical mixture at the receiver. This does **not** claim a positive-P replacement at the original input under the same known nonzero thermal calibration. In fact, for independent *calibrated* output thermal variances hᵢ, a classical signal would have local intensity variance reduced to the underlying classical variance after subtracting hᵢ²+2hᵢ(E Nᵢ−bᵢ−hᵢ) from Kᵢᵢ, because for circular Gaussian noise ζ, Var(|β+ζ|² | β)=h²+2h|β|². Cross covariance is unaffected by these independent noises. The corrected matrix for any classical input is again PSD; for the squeezed family its diagonals are (ηᵢ n)² and its cross covariance remains η₁η₂ n(n+1), so this calibrated test has a strict violation at any finite hᵢ. This is a population-level statement, not a practical claim that arbitrarily large known backgrounds can be estimated away from finite samples.

## 3. If the apparatus reports only click/no-click

Consider the vacuum-loss case hᵢ=0. Independent Poisson backgrounds act only as an independent false-click channel (flip 0 to 1 with probability 1−e^(−bᵢ)). This linear channel on joint probabilities is invertible for finite calibrated bᵢ, so it suffices to analyze the underlying binary table before false clicks.

For a coherent mixture, conditional on its two amplitudes the binary outcomes are independent Bernoulli with success probabilities qᵢ=1−exp(−ηᵢ|αᵢ|²). With distinct resolved channels and ηᵢ>0, the null allows any qᵢ∈[0,1) independently as coordinates of a chosen deterministic amplitude pair. Any strictly positive joint 2×2 binary table has such a classical explanation. To construct it, use only qᵢ∈{δ,1−δ} in each arm. At δ=0 this product-Bernoulli mixture maps its four probability weights to the four table entries identically. At all sufficiently small δ>0 its invertible mixing matrix is near identity; its inverse sends the strictly positive table to positive weights that sum to one. Thus the explanation uses four finite-intensity pairs.

For the two-mode squeezed vacuum, vacuum loss with 0<η₁,η₂<1 yields a strictly positive table (vacuum supplies 00 and the n_pair=1 component supplies each remaining pattern with positive probability). Hence a single fixed click/no-click setting is always classically reproducible in this regime, even though number resolution supplies the witness above. By contrast, if arm 1 is lossless (η₁=1) and η₂>0 then (0,1) is impossible but arm 2 still clicks with positive probability. A finite-intensity coherent mixture would have P(0,1)=E[(1−q₁)q₂]>0 whenever E q₂>0, since q₁<1 almost surely; impossible. The same holds with arms exchanged. This classification assumes exact probabilities and calibrated finite false-click rates and no extra variable detector settings or heralding.

## Scope and prior work

The model is linear, passive and assumes two specified input modes and ideal signal/background calibration; it does not propose a source of a squeezed gravitational state or claim laboratory evidence for quantum gravity. The number-correlation mechanism is established quantum optics, not a claim of first discovery. See Arkhipov & Peřina, https://arxiv.org/abs/1710.08196 and https://arxiv.org/abs/1601.04868 for twin-beam intensity nonclassicality, and Carney, Domcke & Rodd, https://arxiv.org/abs/2308.12988 for the graviton-detection context. The note gives the two-readout distinction and the explicit thermal calibration variants for this specified model.
