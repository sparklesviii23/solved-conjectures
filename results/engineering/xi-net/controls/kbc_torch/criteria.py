# (c) 2026 Vlad-Andrei Pomirleanu
"""KBC-Net acceptance criteria: 24 gates, fixed before the locked benchmark runs.

The report (src/benchmarks/make_kbc_report.py) reads every measured value from results/*.json and every
threshold from this module. Baseline values come from the locked files results/bench_ab.json,
results/bmh_ab.json, results/scaling.json, results/bmh_scaling.json, results/falsifier.json and
results/bmh_falsifier.json.

Gates
  I1  full-rank exactness            cross factorisation and both triangle products against dense products, p = N = 32
  I2  exact residual on active edges  max |(S~ + U~ V~^T)_ij - Phi(S + U V^T)_ij|
  I3  sample decomposition           share of the raw segment-pair SNR kept; time at N = 32,768
  I4  Krein operator and spectral start on exact 3D points
  I5  stress decrease; SE(3) equivariance; Cayley-Menger rank; triangle inequality
  I6  0 NumPy calls, 0 host transfers, 0 CPU-stream uses in the forward pass
  I7  every parameter gradient finite and non-zero
  A1..A6  KBC-Full (3-seed mean) against Dense, CONTACT_MIN, OVERLAP_MAX, Dense latency and Dense memory
  B1..B5  KBC-Full (seed 0) agreement above each ablation (seed 0): NoCondense, NoTriAtt, NoSMACOF, NoKreinMDS, NoSparse
  C1..C3  exponents for N >= FIT_N_MIN through N = 32,768: forward time, peak memory, preprocessing time;
          C2 also needs the N = 32,768 forward pass inside MEM_LIMIT_GB
  D1..D3  falsifier: rank-5 floor, NEAR_FLOOR_RATIO x SMACOF, Dense after MDS

(c) 2026 Vlad-Andrei Pomirleanu.
"""
EXACT_TOL = 1e-5
RESIDUAL_TOL = 1e-6
SNR_KEEP_MIN = 0.90
SVD_MS_MAX = 5.0
KREIN_TOL = 1e-6
SPECTRAL_RMSD_MAX = 1e-3
EQUIV_TOL = 1e-5
CM_TOL = 1e-6
TRIPLES_MIN = 2_000_000
CONTACT_MIN = 0.90
OVERLAP_MAX = 0.003
RESOLUTION = 0.03
ALPHA_MAX = 1.15
BETA_MAX = 1.05
FIT_N_MIN = 2048
N_MAX = 32768
MEM_LIMIT_GB = 10.5
NEAR_FLOOR_RATIO = 1.25
SEEDS = (0, 1, 2)
ABLATIONS = ("KBC-NoCondense", "KBC-NoTriAtt", "KBC-NoSMACOF", "KBC-NoKreinMDS", "KBC-NoSparse")
FIXED_ON = "2026-12-18, before the locked KBC benchmark runs"
