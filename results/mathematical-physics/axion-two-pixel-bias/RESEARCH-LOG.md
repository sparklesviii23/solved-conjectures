# Research log: two-pixel coherent axion receiver

## 2026-12-02 | Exact polynomial calibration penalty in a fixed band

With one fixed science setting per pixel, calibrated tunable reference quadratures and the stated signal guards, the optimal slope RMS scales as inverse square root exposure times a logarithmic factor. The exponent is the higher of the two polynomial calibration degrees when the common phase is unknown and the flattening tilt is admissible. It is the lower degree with calibrated phase and a guarded lower-degree anchor. This is a minimax result in the stated coherent receiver model, not hardware validation or a claim about multiple science settings.

[Written proof and assumptions](polynomial-calibration-proof.md) · [Exact finite Python checks](verify_polynomial_calibration.py). The original manuscript and Lean audit are unchanged.

## 2026-12-02 | Wideband reference calibration and aperture edges

This update extends the calibration model, not the original bounded-control theorem. Rather than reconstructing the unknown spatial phase screen or certifying its reflection symmetry everywhere, the receiver estimates the specific aperture transform the science channel needs.

- **Edge-tapered transfer.** With independently tunable reference quadratures, a known reference-to-science transfer that vanishes at both aperture edges, and bounded per-reading noise, a predetermined frequency menu with bandwidth of order $T^{1/3}$ suffices for uniform $T^{-1/2}$ RMS error in the science transform. Two spatially ordered windows then recover the slope at the same rate under the angular and no-wrap guards, even with an unknown common relative phase. [Written proof](wideband-apodized-proof.md)
- **Hard edge.** An uncancelled edge produces $1/|n|$ interpolation weights at a generic off-grid slope. For arbitrary bounded complex aperture envelopes and lattice-only reference queries, the optimal interpolation RMS is of order $(\log T)/\sqrt T$, even with adaptive choice of lattice readings. This lower bound does **not** cover fixed-amplitude phase-only screens or off-lattice reference controls, and is for interpolation rather than a mass-estimation lower bound. [Written proof](wideband-hard-edge-proof.md)
- **Why target the transform?** A fixed finite menu can hide phase asymmetry, while certifying the entire reflection defect requires a separate high-frequency tail bound. Estimating the science transform directly removes the need to prove exact reflection symmetry in the tapered model.

**Verification.** These supplements are written analytic arguments. The Python replay checks the distinct $1/n$ and $1/n^2$ tails against explicit Fourier integrals; it is a numerical sanity check, not a proof of the statistical rates. The existing Lean files and their scope are unchanged.

```sh
python3 results/mathematical-physics/axion-two-pixel-bias/verify_wideband_edges.py
```

The results assume a common static reference/science screen, independently calibrated reference detuning, and noise control over the stated bandwidth. They do not establish that CAST or any other apparatus offers these controls and do not validate a detector or an axion measurement. No priority claim.

[Back to the problem](README.md)
