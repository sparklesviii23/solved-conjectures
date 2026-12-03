# Ten fixed-frame G2 certificates

**exact.** For each stored geometry below and every PSD contact cost of positive normalization S, G2 loss divided by S is at most the listed rational bound. Their largest bound is 97/1250. Its margin below 1/12 is 43/7500.

| Saved case | Rays | Triples | CUDA maximum (float) | Verified upper bound (exact decimal) |
|---|---:|---:|---:|---:|
| support/30 | 9 | 84 | 0.076403394278 | 0.0766 |
| support/11 | 9 | 84 | 0.072079347886 | 0.0722 |
| support/8 | 7 | 35 | 0.077438646774 | 0.0776 |
| support/28 | 9 | 84 | 0.070279348951 | 0.0704 |
| support/9 | 9 | 84 | 0.073098137664 | 0.0732 |
| support/4 | 9 | 84 | 0.073958628318 | 0.0741 |
| support/22 | 6 | 20 | 0.071164591605 | 0.0713 |
| support/19 | 5 | 10 | 0.070445437600 | 0.0706 |
| support/14 | 5 | 10 | 0.071813029610 | 0.072 |
| support/26 | 5 | 10 | 0.058687401010 | 0.0588 |

**float.** Selection follows the prior strict numerical irreducibility screen. A CPU linear program constructed the mixtures. A cloud NVIDIA RTX PRO 6000 Blackwell Server Edition independently rebuilt the anchor and polar projectors in complex128 and evaluated the largest eigenvalue over the compressed label matrices. The GPU was released after the ten-case replay.

**exact.** The checker matches each geometry to the archive bytes, encloses the polar factor errors, and verifies each compressed matrix inequality with rational arithmetic. The same mixture works for all costs on that geometry. Each case passed standalone and rejected the substituted bound 0.01. The inequalities establish sufficient upper bounds. Optimal values and bounds under geometry perturbations remain open. See ../qutrit-irreducible-frame-proof/Result.md for the argument.

From this folder run the standalone checks:

```sh
verifier="$PWD/verify.py"
(cd /tmp && for id in 30 11 8 28 9 4 22 19 14 26; do python3 -IS "$verifier" "$id" || exit 1; done)
```

For CUDA replay, place gpu.py and the ten numbered JSON certificates beside the whole-frame-budget directory containing cases.npz, then run:

```sh
python3 -c "import gpu,json; [gpu.run(json.load(open(str(i)+'.json'))) for i in (30,11,8,28,9,4,22,19,14,26)]"
```
