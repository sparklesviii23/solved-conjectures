# Problem

Source: A. Khabbazibasmenj, S. A. Vorobyov, "Robust Adaptive Beamforming for General-Rank Signal Model with Positive Semi-Definite Constraint via POTDC", arXiv:1212.3624v1, Conjecture 1.

For positive semidefinite R̂ and R_s = QᴴQ and positive γ, η (with λ_max(QᴴQ) > η²), define

```math
k(\alpha)=\min_{W\succeq0}\{\mathrm{tr}((\hat R+\gamma I)W):\mathrm{tr}(Q^HQW)=\alpha,\ \mathrm{tr}\,W\le(\sqrt\alpha-1)^2/\eta^2\}.
```

**Conjecture.** The function k is convex on [θ₁, θ₂], with θ₁ and θ₂ from equations (19) and (20) of the source.

**Outcome.** False.
