# Whole-frame G2 budget at 1/12

**float.** The conservative rare-ray charge fit on all 14 archived rare-ray completion layouts. The smallest remaining margin on these layouts was **0.031801116**. Across all 54,615 cost evaluations the largest observed physical whole-frame loss was **0.077525513**, leaving **0.005807820** below 1/12. The cloud notebook reported an NVIDIA RTX PRO 6000 Blackwell Server Edition and PyTorch 2.11.0+cu128. The job exited successfully and the GPU was released.

## Budget and results

For a cutoff ε, take A to contain labels with weight cᵢ ≤ ε. With costs normalized to S = 1, the test subtracts the measured loss on triples disjoint from A and a charge of 10 times the total weight of A from 1/12. Positive margin means the budget covers that charge. For a Parseval frame, the triple inclusion probability of label i is cᵢ, so the probability of hitting A is at most its total weight. On the trace-cap branch each triple costs at most 10. The earlier completion audit gives the analytic argument. All measured losses, comparisons and margins here carry the **float** label.

| Cutoff ε (float) | Tuples containing rare rays | Tuples exceeding budget | Minimum margin, all tuples | Minimum margin, tuples with rare rays |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | +0.005808 | — |
| 0.000001 | 0 | 0 | +0.005808 | — |
| 0.00001 | 3 | 0 | +0.005808 | +0.038922 |
| 0.0001 | 14 | 0 | +0.005808 | +0.031801 |
| 0.0005 | 14 | 0 | +0.005808 | +0.031801 |
| 0.001 | 14 | 0 | +0.005808 | +0.031801 |
| 0.002 | 14 | 0 | +0.005808 | +0.031801 |
| 0.005 | 70 | 30 | −0.106251 | −0.106251 |
| 0.01 | 128 | 88 | −0.113445 | −0.113445 |
| 0.02 | 177 | 163 | −0.343526 | −0.343526 |

**float.** On completion/2_2, the tightest rare completion, nonrare loss was 0.051232197. That left 0.032101137 to cover a charge of 0.000300021. The measured contribution from triples touching rare rays was 0.000002460 at that cost. Across the archive there were no weights in (0.0001, 0.002]. The identical margins on those cutoffs are repeated measurements of the same split.

**float.** At ε = 0.005 the tightest budget was n12/21/Core-4. Its rare weights totaled 0.011534049, so the charge was 0.115340486. Its nonrare loss left 0.009089283 of slack and its measured rare contribution was 0.000525609. Its whole-frame loss was 0.074769660. Here the charge alone exceeds the entire target. A finer estimate of the contribution of triples touching several small labels could retain frames like this.

## Scope and reproduction

**float.** The input contains 1,655 distinct frame and starting-cost tuples from the eight archived frame sizes, including 596 byte-distinct ordered geometries. The calculation kept each geometry fixed. At each starting tuple it evaluated one normalized contact-plane PSD cost and 32 randomized cost perturbations, with seed 87631. It mixed normalized proposals with the incumbent at four decreasing scales. Each tuple used one assigned cutoff to accept updates and retained the largest nonrare loss seen at every cutoff. The baseline trace-cap check flagged 212 starts. The run imposed the trace cap and did not screen the remaining irreducibility gates. All-evaluations maxima give sampled lower bounds on worst-case loss. Uniform control of the nonrare contribution for admissible frames and costs remains open.

**float.** As an independent implementation check, applying the CPU version of the loss to the original 14 completion costs reproduced the earlier NumPy whole-frame losses within 3.5 × 10⁻¹⁷. The result export passed SHA-256 verification. Local checks reproduced the failure counts and verified the decomposition into rare and nonrare loss in all 16,550 exported tuple/cutoff entries.

Run from this directory. The supplied cases.npz is the input used on the GPU. Regenerating it with prepare.py requires NumPy and the sibling research archives. For a CPU smoke check, copy budget.py and cases.npz into a scratch directory with NumPy and PyTorch available and run the first command there. Run the second command alongside the same two files on the requested CUDA device.

```sh
python3 budget.py --cpu --limit 4
python3 -u budget.py
```

The runner writes summary.json and rows.json. Local copies of the cloud outputs are rtx-summary.json and rtx-rows.json. The cloud notebook is whole-frame-budget.ipynb in the [Quadrillion workspace](https://app.quadrillion.ai/w/workspace-3968572a-41c5-497f-ac38-84c6a7facb3c).
