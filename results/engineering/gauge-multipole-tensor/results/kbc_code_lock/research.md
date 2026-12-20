# KBC-Net evaluation
Vlad-Andrei Pomirleanu

The goal is to test every criterion in src/kbc/criteria.py on the fixed splits. The comparisons use the archived reference measurements. Each ablation uses the first seed only. The results apply to the measured runs on the Apple M4 Pro.

The test suite passed. A1 and A6 failed. The evidence is in ../log_kbc_verdicts.txt and ../kbc_*.json. The original memory estimate had a duplicate unit conversion. The corrected estimate has no effect on the measured peak.

Run `./reproduce_kbc.sh` from the project root with the pinned packages. Use a separate copy to retain the original timing results. The next test is a paired comparison across additional seeds for each ablation.

## Development and locked measurements

```text
KBC-Full {} 763878
  t=    90s step=  534 loss=4.916 gnorm=14.6 val_agreement=0.4755 val_rmsd=4.70 val_contacts=0.97
  t=   180s step= 1091 loss=4.055 gnorm=13.3 val_agreement=0.4935 val_rmsd=4.50 val_contacts=1.00
  t=   270s step= 1629 loss=4.127 gnorm=12.6 val_agreement=0.4967 val_rmsd=4.48 val_contacts=1.00
  t=   300s step= 1804 loss=4.375 gnorm=16.7 val_agreement=0.4965 val_rmsd=4.51 val_contacts=1.00
{'steps': 1804, 'epochs': 9.494736842105263, 'mean_step_s': {'64': 0.09107888857270607, '128': 0.13430511054648436, '256': 0.2644618796913408}, 'peak_train_mb': 2845.2917823791504, 'best_step': 1629, 'best_val_agreement': 0.49669588033959666}
64 {'rmsd': 2.8834, 'agreement': 0.5915, 'overlap': 0.0, 'contacts': 1.0, 'latency_ms': 28.9867}
128 {'rmsd': 3.9226, 'agreement': 0.4903, 'overlap': 0.0, 'contacts': 1.0, 'latency_ms': 42.874}
256 {'rmsd': 6.6389, 'agreement': 0.4083, 'overlap': 0.0, 'contacts': 1.0, 'latency_ms': 75.642}
condensate precision 0.23027453523562472 recall 1.0 edges 771.0
val terms [2.617 2.592 1.096 0.575] train terms [2.355 2.34  1.089 0.569]

[exited with code 0]
..........................................                               [100%]
42 passed in 14.48s
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  src/kbc/__init__.py
4c1f9252a6b52c9447876564f8881e10e2d1cfb34dba6e7b5bf627f7bad27f28  src/kbc/criteria.py
65ce11be7dcf063b9b20e703a16a72db5783a0f86ac1fcd4fac5f7d1a7ec35b5  src/kbc/data.py
ba6123f5a86fc98ea69d7ddb7f7ddee4e7f0044f64563c0be22b19df20539f33  src/kbc/kernels.py
a5ba4bd9c0c6d4b38075145fef5c8ce6625386fb3f3b6a3d72767db13c39c73f  src/kbc/krein.py
64e130fd0125180dc1e710586ef70672d91768bcbcdac8cae30cb4d7c4e218c2  src/kbc/model.py
904787e8045f1c9f7301841f20c81a6365e3237f6ff51399e59f166abedb8b6e  src/kbc/pairs.py
4bcee1872da2f37e204924028b513b9e858205b876a19ef3a8e621fdb812d7dc  src/kbc/train.py
22/24 PASS
I1 PASS 3.16e-06
I2 PASS 2.38e-07
I3 PASS 112%; 4.51 ms
I4 PASS 8.19e-08; 2.47e-07
I5 PASS strict; 2.24e-07; 9.51e-16; 0 of 2,097,152
I6 PASS 0; 0
I7 PASS 0 of 2104
A1 FAIL 4.50965 ± 0.06002
A2 PASS 0.495 ± 0.001
A3 PASS 0.99 ± 0.01
A4 PASS 0.000057 ± 0.000050%
A5 PASS 76.7 ± 4.4 ms
A6 FAIL 2.93 ± 0.00 GiB
B1 PASS 0.494683 vs 0.492526; Δ +0.002157 (|Δ| < 0.03)
B2 PASS 0.494683 vs 0.493053; Δ +0.001630 (|Δ| < 0.03)
B3 PASS 0.494683 vs 0.475590; Δ +0.019093 (|Δ| < 0.03)
B4 PASS 0.494683 vs 0.493621; Δ +0.001062 (|Δ| < 0.03)
B5 PASS 0.494683 vs 0.479519; Δ +0.015164 (|Δ| < 0.03)
C1 PASS α = 1.05
C2 PASS β = 0.68; 6.17 GiB
C3 PASS α = 0.99
D1 PASS 0.383
D2 PASS 0.2402 (ratio 1.08)
D3 PASS 0.240

```

The full run log is in ../log_kbc_locked.txt. The raw scaling and falsifier files retain the original estimates and undefined recovery values. The test target for Benchmark D has no marked pairs. The JSON file uses null for that ratio. The pre-run and post-run source hashes match. The protected file checks are in protected_check.txt.
