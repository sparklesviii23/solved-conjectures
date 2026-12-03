# Physical mass of the isolated G2 witness triples

**float.** Replay of the degree-one full-feature G2 LP gave τ = 0.0909554333. Nine of its top fifteen dual rows came from isolated triples. The table uses up to three six-ray residual completions per isolated triple and optimizes the complementary PSD costs on the added rays with Clarabel. Original costs are fixed up to common normalization. Stop at the first positive new-pair margin. Margins and whole-frame losses below are recomputed from the returned arrays. One solver call reported reduced accuracy.

| Dual rank | Physical probability of original triple | Worst Eq(P) margin involving an added ray | Whole-frame G2 cost / S |
|---:|---:|---:|---:|
| 1 | 3.052167e-16 | +0.0094070 | 0.0451007 |
| 2 | 5.008956e-16 | -0.0356677 | 0.0406838 |
| 3 | 3.689837e-16 | +0.0452677 | 0.0287159 |
| 5 | 1.839695e-16 | +0.0029596 | 0.0215485 |
| 6 | 2.811213e-13 | +0.0166823 | 0.0199590 |
| 7 | 4.584565e-16 | +0.0082604 | 0.0334153 |
| 10 | 1.182432e-07 | -0.1429219 | 0.0196604 |
| 12 | 1.452461e-19 | +0.0601313 | 0.0386864 |
| 13 | 2.229832e-13 | +0.0676827 | 0.0409440 |

**float.** None of the tested layouts passed every strict numerical gate. Seven have positive margin on all pairs involving added rays. For these seven, the worst inherited pair has margin below the original strict numerical screening tolerance. Failure on the other two layouts sets no universal obstruction. The seven successful new-pair tests each yield full-frame G2 loss below 1/12. These costs optimize pair slack, so they do not bound the worst possible cost.

**Analytic observation.** For any Parseval frame the Cauchy–Binet triple probabilities sum to one. The probability of including label i is exactly its weight c_i, by applying Cauchy–Binet after deleting that label and using det(I−c_i P_i)=1−c_i. Therefore the probability of hitting a chosen label set A is at most the sum of its weights. On the surviving trace-cap branch, each triple loss is at most the sum of its three cost traces, at most 10 S. Thus the normalized contribution of triples hitting A is at most 10 times the sum of their label weights. A uniform proof still needs a bound on the other triples and a budget for this remainder.

CPU reproduction from this folder, using the existing atlas venv and Gemini scratch inputs on this computer:

```sh
OPENBLAS_NUM_THREADS=1 ../qutrit-lock-atlas/.venv/bin/python -Bu recover.py
OPENBLAS_NUM_THREADS=1 ../qutrit-lock-atlas/.venv/bin/python -Bu check.py
```
