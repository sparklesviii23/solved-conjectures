# Interrupted benchmark · N2 training and validation only

(c) 2026 Vlad-Andrei Pomirleanu

## Executive summary

| Question | Observed before the stop |
|---|---|
| Where was SchurOp-16 faster? | N2 training at 2,048 sites took 19.49 ms versus 2,340.50 ms for Dense-TriMul, approximately 120 times faster on prepared inputs. |
| Where did competitors do better? | The mean N2 validation objective was 0.072287 for SchurOp-16, 0.035313 for Dense-TriMul and 0.034758 for PaiNN. Point-FNO-3D trained in 6.56 ms at 2,048 sites. |
| What did Morton order change? | N2 validation loss was 11.6% lower than Random-16. The N3b test comparison is incomplete. |
| What was the determinism cost? | The same-weight N4 comparison was never run. Independently trained paths cannot establish that cost. |

**The experiment stopped by request during N3b.** Only the 36 completed N2 fits enter the table. The [matched schedule check](results/matched/N2.json) covers all 144,000 updates. The loss is the mean of the three selected validation objectives. Time is the mean of the three within-seed median training times for 2,048 sites. The objective combines potential and force errors. These measurements do not establish held-out accuracy.

| Model | Validation loss | Prepared update, ms |
|---|---:|---:|
| Dense-TriMul | 0.035313 | 2,340.50 |
| Pairmixer | 0.048003 | 1,422.13 |
| Point-FNO-3D | 0.065793 | 6.56 |
| PaiNN | 0.034758 | 51.79 |
| GeoLinAttn | 0.038305 | 21.13 |
| SchurOp-16 | 0.072287 | 19.49 |
| SchurOp-32 | 0.067114 | 19.76 |
| Standard-16 | 0.072287 | 7.24 |
| Global-16 | 0.077736 | 19.76 |
| Random-16 | 0.081756 | 19.73 |
| Fast-16 | 0.072287 | 15.23 |
| BF16-16 | 0.072249 | 4.49 |

The first N3b fit reached a logged validation at update 1,250. It had no completed state. N1 and N3a training, held-out scoring, N4, the four figures, final replay and the after-run custody and release checks are outstanding. The 1,048,576-site sum was reference preparation only.

The identity rule excluded all R1 and Scratch groups. The independent validation parity checks passed, while two repeated-training-example stress cases exceeded 5 ppm. See [research.md](research.md) for the numerical and partition limitations and [handoff.md](handoff.md) for the initial inventory discrepancy. The source lock is unchanged.
