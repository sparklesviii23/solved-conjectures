"""BMH-Net acceptance criteria: 24 gates, fixed before any BMH training run.

The report (src/benchmarks/make_bmh_report.py) reads every measured value from results/*.json and
every threshold from this module. Baseline values (Dense, GMT-Net v1) come from the locked v1 result
files results/bench_ab.json, results/scaling.json and results/falsifier.json.

Gates
  I1  light-cone identity            max |(-xi_i^T g xi_j) - |x_i - x_j|^2 / 2| / max(|x_i - x_j|^2 / 2) < LIGHTCONE_TOL
  I2  Woodbury dual inverse          relative Frobenius error < WOODBURY_TOL (N = 256, K_s = 64)
  I3  Bose-Einstein commutation      relative Frobenius error < COMMUTE_TOL
  I4  analytic field force           relative error against central differences < FORCE_TOL
  I5  GPU proximity search           k-NN recall >= RECALL_MIN at N = 1,024 and 4,096, and 0 NumPy calls in forward
  I6  SE(3) and Cayley-Menger        equivariance < EQUIV_TOL, sigma_6 / sigma_1 < CM_TOL, 0 triangle violations
                                     over >= TRIPLES_MIN triples
  I7  gradients                      every parameter gradient finite and non-zero
  A1  BMH-Full RMSD (3-seed mean) below Dense
  A2  BMH-Full distance agreement (3-seed mean) above Dense
  A3  BMH-Full contact recovery (3-seed mean) above CONTACT_MIN
  A4  BMH-Full overlap rate (3-seed mean) below OVERLAP_MAX
  A5  BMH-Full inference latency at N = 256 below Dense
  A6  BMH-Full peak training memory below Dense
  B1..B5  BMH-Full (seed 0) agreement above each ablation (seed 0): NoWoodbury, NoBoseSmooth,
          NoSpectralInit, NoDilated, 3DOnly; |delta| < RESOLUTION is marked "not resolved"
  C1  forward time exponent alpha <= ALPHA_MAX for N >= FIT_N_MIN (through N = 32,768)
  C2  peak memory exponent beta <= BETA_MAX at a fixed fiber chunk
  C3  E_corr preprocessing time exponent alpha <= ALPHA_MAX for N >= FIT_N_MIN (no O(N^2) path)
  D1  falsifier consistency: squared-distance error at or above the rank-5 Eckart-Young floor
  D2  falsifier: distance error <= NEAR_FLOOR_RATIO x SMACOF
  D3  falsifier: distance error below Dense after MDS

(c) 2026 Vlad-Andrei Pomirleanu.
"""
LIGHTCONE_TOL = 1e-6
WOODBURY_TOL = 1e-5
COMMUTE_TOL = 1e-5
FORCE_TOL = 1e-4
RECALL_MIN = 0.90
EQUIV_TOL = 1e-5
CM_TOL = 1e-6
TRIPLES_MIN = 2_000_000
CONTACT_MIN = 0.90
OVERLAP_MAX = 0.003
RESOLUTION = 0.03
ALPHA_MAX = 1.15
BETA_MAX = 1.05
FIT_N_MIN = 2048
NEAR_FLOOR_RATIO = 1.25
QUAD_FIT_TOL = 2e-3       # specification check for the 5-term Gaussian fit (reported, not one of the 24 gates)
SEEDS = (0, 1, 2)
FIXED_ON = "2026-12-17, before the first BMH training run"
