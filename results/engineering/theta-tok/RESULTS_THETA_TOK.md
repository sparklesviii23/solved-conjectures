(c) 2026 Vlad-Andrei Pomirleanu

# Θ-Tok | Results and limitations

## Gate ledger

**Five criteria were refuted, missed or left unmeasured.** The original full geometric runs also failed to show an end-to-end speedup. The learned predictor did not acquire exact long arithmetic. The comparisons below retain these outcomes even where a later implementation performed better.

| Claim | Outcome | Evidence |
| --- | --- | --- |
| Universal interior identity | Refuted | 143 of 370 generated shifts changed cuts. A constant ring admits no equivariant nontrivial bounded-gap partition. |
| Linear comparison of residue words | Refuted | Translation in a finite cyclic group cannot preserve a strict total ordering. |
| Arbitrary 24-digit products in one tuple | Out of range | The modulus is 115,425,778,890,936,064. The exact control uses multiple limbs. |
| No unused compact speech label | Miss | Seed 13 used 255 of 256 labels. Seeds 29 and 53 used all 256. |
| External SM75 parity | Unmeasured | Host verification passed. No external GPU was tested. |

Two further findings matter for interpreting the benchmarks.

- **Sequence prediction.** Byte BPE had the lowest mean bits per byte on code, prose and the four-symbol reference. None of the five fitted models produced an exact sum, difference or product on the 12-digit tests. Θ-Tok and BPE each produced 9 correct modular answers out of 768.
- **Spatial inference.** The enrolled lifted path was slower end to end on every case, despite a 4.86× scan trunk speed ratio and 76% reduction in active scan storage. The transfer comparator shares two R1-Scratch inputs with its training set and six with its validation set. A common-input sensitivity calculation is reported separately.

**Verified primary results.** The exact codec restored every measured bit. All 105 held-out prefix comparisons retained all complete interior spans. Three continuous 100-million-byte steps ran in 43.79 s on average and peaked at 634.19 MB. The slowest full-size median across the five byte streams and both codec directions was 225.41 million bytes/s.

**Exploratory results.** With the same compact rate, the revised training procedure used all 256 labels in all three speech tests and averaged 8.73 dB SNR. The separate row-binned implementation reached paired median speed ratios of 1.103×, 1.091× and 1.194× versus raw inference on 7K00, 4V88 and the scan. A separate dense Metal run measured up to 0.7766 ppm gradient difference from the matched CPU execution. These comparisons were designed after viewing primary results.

### Numerical thresholds met by the enrolled runs

| Criterion | Threshold | Observation |
| --- | --- | --- |
| Lossless round trips | Zero changed bits | 10,512 generated trials and all five held-out streams exact |
| Mean sites per coarse row | 4 through 20 | 7.460 through 16.303 across domains |
| Held-out interval agreement | At least 98% | 100% on every registered pair |
| Rigid motion | Zero intrinsic cut drift | 0 changes on 240 held-out motions |
| Surrogate parity | Below 10 ppm | 0.200761 ppm worst across local backends |
| Discrete identity and causality | Zero changes | 0 different boundaries and 0 altered prefix bits |
| 100M byte throughput | Above 50 and 100 million/s | 225.41 million/s minimum median |
| 100M combined memory | At most 2.20 GB and below 2.50 GB | 0.634192 GB peak |
| Waveform streaming | Below 200 MB | 94.11 MB peak |
| Historical and live custody | Zero changed bytes | All ten current tree inventories matched |

Tables use arithmetic means over seeds 13, 29 and 53 unless a median, maximum or pooled count is specified. The symbol ± denotes sample standard deviation over three runs. GB and MB are decimal. Primary results and secondary studies have separate source rosters. [The experimental design](research.md) specifies partitions, timing boundaries and comparators.

## T1 · Exact coding and shift retention

The natural units are bytes for text and reference, signed samples for speech and triples for the two spatial domains. A compact descriptor is a computational row. The Rice tape retains all bits and carries its own span lengths. Below, byte ratio is original size divided by tape size. A value below one indicates expansion.

| Source | Sites | Input B | Coarse rows | Sites/row | Tape B | Byte ratio | Bit errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Text | 623,730 | 623,730 | 76,257 | 8.179 | 919,053 | 0.679 | 0 |
| Reference | 500,000 | 500,000 | 61,979 | 8.067 | 632,792 | 0.790 | 0 |
| Speech | 3,545,119 | 7,090,238 | 217,453 | 16.303 | 5,650,233 | 1.255 | 0 |
| Assembly | 566,123 | 6,793,476 | 75,591 | 7.489 | 3,565,148 | 1.906 | 0 |
| Scan | 1,048,576 | 12,582,912 | 140,559 | 7.460 | 9,100,408 | 1.383 | 0 |

For the two byte streams, the optional rANS implementation uses a separate entropy model on the same modular transform. The rate includes its serialized probabilities. The natural byte-rate comparison below uses the mean of three executions.

| Stream | Rice bits/B | rANS B | rANS bits/B | Encode MB/s | Decode MB/s | Bit errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Text | 11.788 | 559,844 | 7.181 | 102.15 | 97.93 | 0 |
| Reference | 10.125 | 310,268 | 4.964 | 112.70 | 130.45 | 0 |

### Natural extents by method

Encode and decode rates are millions of physical sites per second. The comparison tokenizers operate on serialized bytes, so their counts can exceed the number of multibyte sites. Size excludes shared dictionaries and weights. Bit errors give the mean Hamming distance in bits per full stream. Retention is the mean percentage of complete interior intervals preserved over seven prefixes and three seeds.

| Source | Method | Rows | Bytes | Bit errors | Retained % | Encode | Decode |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Text | Byte BPE | 172,343 | 344,687 | 0 | 99.9887 | 9.52 | 394.10 |
| Text | Unigram | 189,085 | 378,169 | 0 | 99.9871 | 29.61 | 420.92 |
| Text | Fixed K = 8 | 77,967 | 623,730 | 0 | 0.0000 | 4,546.45 | 4,556.91 |
| Text | Entropy patch | 117,502 | 470,009 | 1,959,145 | 100.0000 | 423.56 | 809.55 |
| Text | Θ-Tok | 76,257 | 919,053 | 0 | 100.0000 | 223.71 | 269.60 |
| Text | VQ-FSQ | 77,967 | 311,865 | 1,139,133 | 0.0000 | 5,336.94 | 4,468.85 |
| Reference | Byte BPE | 91,722 | 183,444 | 0 | 99.9748 | 9.01 | 540.37 |
| Reference | Unigram | 69,386 | 138,771 | 0 | 99.9132 | 11.74 | 839.73 |
| Reference | Fixed K = 8 | 62,500 | 500,000 | 0 | 0.0000 | 4,552.93 | 4,561.63 |
| Reference | Entropy patch | 31,250 | 125,000 | 1,125,455 | 0.0000 | 1,615.03 | 7,928.09 |
| Reference | Θ-Tok | 61,979 | 632,792 | 0 | 100.0000 | 226.62 | 270.92 |
| Reference | VQ-FSQ | 62,500 | 250,000 | 1,325,667 | 0.0000 | 5,445.03 | 4,560.90 |
| Speech | Byte BPE | 7,084,927 | 14,169,853 | 0 | 100.0000 | 36.42 | 385.75 |
| Speech | Unigram | 7,085,013 | 14,170,026 | 0 | 100.0000 | 72.20 | 388.16 |
| Speech | Fixed K = 8 | 886,280 | 7,090,238 | 0 | 0.0000 | 2,272.80 | 2,261.70 |
| Speech | Entropy patch | 3,544,059 | 14,176,237 | 22,909,909 | 100.0000 | 568.66 | 660.44 |
| Speech | Θ-Tok | 217,453 | 5,650,233 | 0 | 100.0000 | 89.99 | 265.45 |
| Speech | VQ-FSQ | 886,280 | 3,545,119 | 14,084,225 | 0.0000 | 2,622.07 | 2,211.51 |
| Assembly | Byte BPE | 6,766,424 | 13,532,848 | 0 | 100.0000 | 6.44 | 61.92 |
| Assembly | Unigram | 6,775,913 | 13,551,826 | 0 | 100.0000 | 11.02 | 64.19 |
| Assembly | Fixed K = 8 | 849,185 | 6,793,476 | 0 | 14.2857 | 385.23 | 386.12 |
| Assembly | Entropy patch | 3,396,738 | 13,586,952 | 15,114,317 | 100.0000 | 94.66 | 110.34 |
| Assembly | Θ-Tok | 75,591 | 3,565,148 | 0 | 100.0000 | 63.28 | 100.36 |
| Assembly | VQ-FSQ | 849,185 | 3,396,738 | 12,695,821 | 14.2857 | 451.88 | 378.93 |
| Scan | Byte BPE | 12,530,402 | 25,060,803 | 0 | 100.0000 | 5.48 | 62.42 |
| Scan | Unigram | 12,548,302 | 25,096,605 | 0 | 100.0000 | 10.74 | 63.10 |
| Scan | Fixed K = 8 | 1,572,864 | 12,582,912 | 0 | 14.2857 | 377.79 | 376.84 |
| Scan | Entropy patch | 6,288,535 | 25,154,139 | 32,454,002 | 100.0000 | 93.77 | 109.91 |
| Scan | Θ-Tok | 140,559 | 9,100,408 | 0 | 100.0000 | 63.89 | 98.40 |
| Scan | VQ-FSQ | 1,572,864 | 6,291,456 | 24,670,295 | 14.2857 | 438.25 | 371.97 |

### Prefix and rotation diagnostics

Matched endpoints after offsets of 1, 2, 3, 5, 7, 13 and 31 sites are counted beyond the physical exclusion band. Every one of the 105 Θ-Tok comparisons retained every eligible original interval. Byte BPE and Unigram also retained nearly all intervals in these data. The fixed grid recovered some shifts in the multibyte cases.

| Method | +1 | +2 | +3 | +5 | +7 | +13 | +31 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Byte BPE | 99.9947 | 99.9930 | 99.9926 | 99.9931 | 99.9918 | 99.9923 | 99.9915 |
| Unigram | 99.9843 | 99.9815 | 99.9792 | 99.9770 | 99.9814 | 99.9781 | 99.9790 |
| Fixed K = 8 | 0.0000 | 40.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| Entropy patch | 80.0000 | 80.0000 | 80.0000 | 80.0000 | 80.0000 | 80.0000 | 80.0000 |
| Θ-Tok | 100.0000 | 100.0000 | 100.0000 | 100.0000 | 100.0000 | 100.0000 | 100.0000 |
| VQ-FSQ | 0.0000 | 40.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

The preceding percentages weight each domain equally. The generated inputs below test a stronger assertion, namely equality of every interior cut. The constant ring is an exact counterexample even when the horizon is enlarged.

| Generated input | Tests | Cut disagreements | Minimum retained % | Mean retained % |
| --- | ---: | ---: | ---: | ---: |
| constant | 74 | 70 | 0.000 | 5.405 |
| numeric | 74 | 0 | 100.000 | 100.000 |
| periodic | 74 | 70 | 0.000 | 5.405 |
| random | 74 | 0 | 100.000 | 100.000 |
| runs | 74 | 3 | 99.832 | 99.993 |

The cyclic constant-word witness retained 0 of 506 intervals under a one-site cyclic shift. The two held-out geometric domains underwent 240 rigid motions in total, with zero changed intrinsic cuts. In the separate negative control, rounding rotated Cartesian coordinates first retained just 4 of 537 intervals (0.745%).

| Source | Motions | Minimum retained % | Cut differences | Max product error |
| --- | ---: | ---: | ---: | ---: |
| Assembly | 120 | 100.00 | 0 | 0.000198 |
| Scan | 120 | 100.00 | 0 | 0.00635 |

### Secondary test at every offset from one to 37

Each direction has 111 comparisons per source. Repeated cyclic shifts are identical across the three seeds. Their repetition checks consistency. The seven original prefixes per domain and seed were also matched against the primary records. The additional byte test compares the 64-byte descriptor of every complete aligned span. Typed sources instead verify equality of the aligned physical input and use the same local integer maps within each matched span.

| Source | Shift | Trials | With cut drift | Min kept % | Aligned spans | Changed germs |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Text | prefix | 111 | 0 | 100.00000 | 8,463,417 | 0 |
| Text | cyclic | 111 | 0 | 100.00000 | 8,463,417 | 0 |
| Reference | prefix | 111 | 0 | 100.00000 | 6,878,115 | 0 |
| Reference | cyclic | 111 | 0 | 100.00000 | 6,878,115 | 0 |
| Speech | prefix | 111 | 0 | 100.00000 | 24,135,840 | — |
| Speech | cyclic | 111 | 0 | 100.00000 | 24,135,840 | — |
| Assembly | prefix | 111 | 0 | 100.00000 | 8,389,158 | — |
| Assembly | cyclic | 111 | 0 | 100.00000 | 8,389,158 | — |
| Scan | prefix | 111 | 0 | 100.00000 | 15,600,606 | — |
| Scan | cyclic | 111 | 0 | 100.00000 | 15,600,606 | — |

These are empirical checks on five finite streams. The generated counterexample precludes a distribution-free guarantee. [Every offset and result](results/supplement/shifts.json) is available.

### Common byte scaling

All streams here are periodic extensions of a held-out byte array. A table cell is median encode / median decode in million raw bytes per second. Each median uses the three registered seeds. The common raw unit is one byte, including for serialized waveforms and coordinates.

| Source at 100M | Byte BPE | Unigram | Fixed K = 8 | Entropy patch | Θ-Tok | VQ-FSQ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Text | 9.6 / 401.2 | 29.9 / 421.0 | 4,518.7 / 4,527.5 | 448.8 / 871.3 | 232.1 / 262.5 | 5,362.8 / 4,452.0 |
| Reference | 9.1 / 564.4 | 11.9 / 832.1 | 4,548.2 / 4,549.4 | 1,592.9 / 7,947.9 | 237.3 / 263.4 | 5,361.0 / 4,463.7 |
| Speech | 73.5 / 773.2 | 144.0 / 783.4 | 4,533.2 / 4,538.9 | 1,127.5 / 1,319.3 | 225.4 / 260.9 | 5,358.3 / 4,470.0 |
| Assembly | 76.0 / 754.5 | 133.5 / 769.8 | 4,535.7 / 4,536.6 | 1,132.5 / 1,323.1 | 233.4 / 261.6 | 5,386.4 / 4,448.9 |
| Scan | 64.7 / 753.4 | 129.3 / 765.5 | 4,541.6 / 4,548.8 | 1,121.7 / 1,319.0 | 234.1 / 261.5 | 5,373.0 / 4,446.2 |

| Θ-Tok, raw bytes | Text | Reference | Speech | Assembly | Scan |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32,768 | 211.6 / 265.6 | 210.9 / 270.7 | 201.8 / 266.0 | 207.2 / 267.8 | 209.6 / 267.0 |
| 131,072 | 230.7 / 269.6 | 233.0 / 270.6 | 223.7 / 263.4 | 228.5 / 260.5 | 234.8 / 267.5 |
| 1,048,576 | 229.0 / 258.8 | 228.4 / 266.7 | 223.1 / 264.4 | 231.0 / 262.8 | 231.9 / 264.5 |
| 8,388,608 | 231.4 / 262.5 | 234.6 / 264.8 | 225.4 / 261.6 | 231.5 / 260.6 | 238.3 / 260.8 |
| 33,554,432 | 232.3 / 262.7 | 236.3 / 264.3 | 226.0 / 261.4 | 232.7 / 261.0 | 234.2 / 265.8 |
| 100,000,000 | 232.1 / 262.5 | 237.3 / 263.4 | 225.4 / 260.9 | 233.4 / 261.6 | 234.1 / 261.5 |

The fixed baseline copies blocks. The scalar and entropy paths lose information. The two subword methods use fixed two-byte identifiers. The primary Θ-Tok path allocates a single frame, while all comparison methods work in 65,536-byte blocks. Clocked operations exclude preparation, allocation and the external equality check. The complete grid of 540 size measurements is in [the scaling records](results/scaling).

### Secondary check with equal block capacity

This follow-up restarts the Θ-Tok frame at 65,536 bytes on exactly the original offsets. Per-direction rates are native medians at 100 million bytes. Loop seconds include block allocation and verification. Peak MB includes domain acquisition. It can therefore be much larger than a single block.

| Stream | Encode MB/s | Decode MB/s | Loop seconds | Tape MB | Peak MB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Text | 235.85 | 241.52 | 0.851 | 147.417 | 98.0 |
| Reference | 240.25 | 269.78 | 0.801 | 126.622 | 91.6 |
| Speech | 229.22 | 266.66 | 0.824 | 162.745 | 107.0 |
| Assembly | 236.97 | 252.41 | 0.830 | 167.106 | 952.8 |
| Scan | 238.08 | 256.57 | 0.824 | 168.519 | 519.8 |

## T2 · Equal-time causal prediction

Each architecture has 995,968 parameters. The 15 fits used identical initial arrays and held-out windows within seed. Values are mean bits per original byte ± sample standard deviation over three seeds. The three seeds also select different test windows, so the deviations combine content and training variation.

| Method | Code | Scientific prose | Reference | Mean steps | Selected step | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Byte BPE | 2.915 ± 0.144 | 3.180 ± 0.687 | 1.861 ± 0.137 | 19,824 | 7,080 | 90.001 |
| Unigram | 2.952 ± 0.221 | 3.249 ± 0.706 | 1.876 ± 0.137 | 19,901 | 7,482 | 90.004 |
| Fixed K = 8 | 3.011 ± 0.177 | 3.381 ± 0.583 | 1.929 ± 0.032 | 20,080 | 4,943 | 90.002 |
| Entropy patch | 3.045 ± 0.188 | 3.356 ± 0.672 | 1.910 ± 0.021 | 19,986 | 6,757 | 90.004 |
| Θ-Tok | 3.081 ± 0.157 | 3.432 ± 0.604 | 1.917 ± 0.052 | 20,026 | 6,392 | 90.002 |

The lowest mean score in all three domains came from Byte BPE. The corresponding Θ-Tok minus BPE gaps were +0.166, +0.252, +0.056 bits/byte. These comparisons concern the fixed causal feature interface. They provide no advantage for Θ-Tok on these three predictive scores.

### Arithmetic with 12-digit operands

Cells give complete exact answers out of 768 and, in parentheses, the mean percentage of correctly placed digits. Generation includes the newline. A correct digit is insufficient for an exact answer. The control computes integers directly and has no next-byte digit score.

| Method | Addition | Subtraction | Multiplication | Sum mod 97 |
| --- | ---: | ---: | ---: | ---: |
| Byte BPE | 0 (12.29%) | 0 (9.58%) | 0 (5.23%) | 9 (9.86%) |
| Unigram | 0 (11.46%) | 0 (9.11%) | 0 (5.16%) | 8 (9.82%) |
| Fixed K = 8 | 0 (10.41%) | 0 (7.62%) | 0 (4.22%) | 5 (10.34%) |
| Entropy patch | 0 (12.18%) | 0 (9.21%) | 0 (5.99%) | 6 (8.15%) |
| Θ-Tok | 0 (10.80%) | 0 (8.57%) | 0 (5.40%) | 9 (9.87%) |
| CRT control | 768 | 768 | 768 | 768 |

The exact arithmetic control reconstructs bounded sums and differences. All test products exceed one residue tuple's range. Two six-digit limbs per operand, modular partial products and explicit carry propagation recover the full product. Decoding the complete result from fitted byte logits is a separate problem. No learned method produced a complete correct sum, difference or product.

### Prefix perturbations

The original test bytes are scored under all prefixes of length one through seven. Here accuracy is top-one percentage, ΔPPL is relative perplexity change in percent and loss is unshifted minus shifted accuracy in percentage points. Shift means give each of the 21 seed–shift pairs equal weight. Positive changes in the last two columns indicate deterioration.

| Method | Domain | Accuracy % | Mean ΔPPL % | Max ΔPPL % | Mean loss, pp |
| --- | --- | ---: | ---: | ---: | ---: |
| Byte BPE | code | 55.828 | −0.0258 | +0.0272 | 0.0000 |
| Byte BPE | prose | 44.865 | −0.0286 | +0.0491 | −0.0004 |
| Byte BPE | reference | 37.304 | +0.0253 | +0.0667 | 0.0000 |
| Unigram | code | 54.937 | −0.0191 | +0.0917 | +0.0004 |
| Unigram | prose | 44.115 | +0.0013 | +0.0830 | −0.0009 |
| Unigram | reference | 35.804 | +0.0175 | +0.0507 | +0.0033 |
| Fixed K = 8 | code | 53.092 | −0.2477 | +0.3943 | −0.0401 |
| Fixed K = 8 | prose | 40.760 | +0.0233 | +0.4743 | −0.1010 |
| Fixed K = 8 | reference | 33.564 | +0.0404 | +0.1843 | +0.1600 |
| Entropy patch | code | 54.002 | −0.0014 | +0.0474 | +0.0012 |
| Entropy patch | prose | 41.692 | −0.0059 | +0.0448 | −0.0003 |
| Entropy patch | reference | 35.408 | +0.0267 | +0.1352 | −0.0145 |
| Θ-Tok | code | 52.724 | −0.0419 | +0.0264 | −0.0013 |
| Θ-Tok | prose | 40.125 | −0.0201 | +0.0861 | +0.0006 |
| Θ-Tok | reference | 34.225 | +0.0171 | +0.0790 | +0.0016 |

The following table averages all 45 model, domain and seed combinations separately within each offset. The final column measures exact-answer accuracy loss in percentage points, averaged over operations, models and seeds. A near-zero change can result from an already low starting score.

| Prefix bytes | Mean ΔPPL % | Byte loss, pp | Exact loss, pp |
| --- | ---: | ---: | ---: |
| +1 | +0.0405 | +0.0085 | −0.0586 |
| +2 | −0.0133 | +0.0120 | 0.0000 |
| +3 | −0.0263 | +0.0020 | −0.0065 |
| +4 | −0.0215 | −0.0053 | −0.0130 |
| +5 | −0.0211 | −0.0039 | −0.0130 |
| +6 | −0.0248 | −0.0015 | −0.0195 |
| +7 | −0.0448 | −0.0078 | +0.0065 |

| Mean exact loss, pp | Addition | Subtraction | Multiplication | Sum mod 97 |
| --- | ---: | ---: | ---: | ---: |
| Byte BPE | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| Unigram | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| Fixed K = 8 | 0.0000 | 0.0000 | 0.0000 | −0.1116 |
| Entropy patch | 0.0000 | 0.0000 | 0.0000 | −0.0558 |
| Θ-Tok | 0.0000 | 0.0000 | 0.0000 | −0.1302 |

### Fixed-state sensitivity

Changes are masked minus original bits per byte, with weights held fixed. Masked identifiers use index zero. These effects include changes in the input distribution. They cannot establish the benefit a refitted system would obtain.

| Masked group | Code | Prose | Reference | Exact / 3,072 |
| --- | ---: | ---: | ---: | ---: |
| Two decimal summary slots | +0.00963 | +0.01308 | 0.00000 | 10 |
| Piece identifiers | +0.26094 | +0.12860 | +0.05465 | 0 |
| Local bytes and combinations | +20.72842 | +21.22910 | +3.70985 | 0 |

All 450 fitted suffix perturbations gave 0 changed prefix logit bits. [Per-seed checkpoints and score traces](results/t2) include answer digests, shifted scores and model-selection curves.

## T3 · Streaming waveform reconstruction

The held-out duration is 221.5699 s at 16 kHz. All four compact paths transmit 1,774,560 bits including final padding. A code is unused if its test occurrence count is zero. Mel bands have no comparable single joint label. Lossless reconstruction has zero error. Real time is elapsed signal duration divided by the combined encode and decode time.

| Method | Bits/sample | SNR, dB | LSD, dB | Unused % | Real time | Changed bits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Θ-Tok lossless | 12.76382 | Exact | 0.00 ± 0.00 | — | 3,618.3× | 0 |
| Θ-Tok compact | 0.50056 | 8.67 ± 0.02 | 14.93 ± 0.02 | 0.130 ± 0.226 | 4,405.5× | 22,225,862 |
| Mel 50 Hz | 0.50056 | −3.05 ± 0.01 | 9.29 ± 0.00 | — | 425.3× | 28,305,235 |
| VQ-VAE | 0.50056 | 8.40 ± 0.01 | 16.97 ± 0.31 | 0.260 ± 0.451 | 3,196.2× | 23,080,418 |
| FSQ | 0.50056 | 7.13 ± 0.01 | 19.99 ± 0.04 | 3.516 ± 0.391 | 14,685.0× | 24,369,497 |

Peak test memory reached 94.11 MB. The largest fitting job used 111.28 MB. A time-domain SNR ranking and a spectral ranking give different answers. The Mel decoder reconstructs phase iteratively. Its band magnitudes are informative for the spectral metric even when sample phase is wrong.

### Secondary check on rare waveform labels

One unused label motivated a separate fit. Low-occupancy training cells were reassigned by splitting well-populated, high-distortion cells. The table still has 256 centroids. The lift, sample width, bit rate, train/validation partitions and test speakers stay fixed. The validation-selected tables were fixed before this second scoring pass. This reuses the original test set, so the new result is exploratory.

| Seed | Unused before | After | Full frames only | Min count | SNR before | After | LSD after | Real time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 1 | 0 | 0 | 7 | 8.683 | 8.686 | 14.892 | 3,928× |
| 29 | 0 | 0 | 0 | 4 | 8.646 | 8.840 | 15.089 | 3,881× |
| 53 | 0 | 0 | 0 | 6 | 8.686 | 8.674 | 14.958 | 3,924× |

On the same 0.50056 bits/sample, mean SNR was 8.733 dB and mean log-spectral distance was 14.979 dB. Peak memory in the new fit and decode checks was 122.2 and 97.6 MB. [Secondary fit traces and usage histograms](results/supplement/refinements/results.json) retain complete and padded-frame counts.

## T4 · Paired geometric reconstruction

The assembly and mesh cases use the v4 pipeline. R1 and R1-Scratch use the exact v3 observation and coefficient partitions for all Θ-Net variants. EGNN on the four-symbol tasks uses a v4 R1 transfer and a different front end. Three-seed means are shown. Parent and compact clocks include the initial geometric solve and final correction.

### Accuracy at the original resolution

RMSD uses proper alignment. Edge MAE uses archived local restraints, adjacent pairs for R1, and local edges for the scan. Both distances are in Å except on the scan, which retains its native units. Reflection preference is the percentage of unrestricted fits with a negative determinant. Contacts require distance below 8 Å and different chains in the assemblies or a gap of at least 12 sites in the four-symbol tasks.

| Case | Path | RMSD | Edge MAE | Reflect % | Prec. % | Recall % | F1 % |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 7K00 | Raw Θ-Net | 2.7039 ± 0.0036 | 0.01899 | 0.00 | 91.703 | 94.391 | 93.028 |
| 7K00 | EGNN | 2.7082 ± 0.0004 | 0.01902 | 0.00 | 91.825 | 94.357 | 93.074 |
| 7K00 | FSQ + Θ-Net | 2.7095 ± 0.0023 | 0.01937 | 0.00 | 91.307 | 93.761 | 92.518 |
| 7K00 | Θ-Tok × Θ-Net | 2.7065 ± 0.0029 | 0.01899 | 0.00 | 91.693 | 94.195 | 92.927 |
| 4V88 | Raw Θ-Net | 4.5836 ± 0.0032 | 0.02185 | 0.00 | 87.059 | 93.856 | 90.330 |
| 4V88 | EGNN | 4.5983 ± 0.0001 | 0.02200 | 0.00 | 87.172 | 93.832 | 90.379 |
| 4V88 | FSQ + Θ-Net | 4.5889 ± 0.0042 | 0.02216 | 0.00 | 86.722 | 93.373 | 89.925 |
| 4V88 | Θ-Tok × Θ-Net | 4.5861 ± 0.0040 | 0.02184 | 0.00 | 87.056 | 93.727 | 90.269 |
| Scan | Raw Θ-Net | 0.4287 ± 0.0058 | 0.02918 | 0.00 | — | — | — |
| Scan | EGNN | 0.4205 ± 0.0003 | 0.02864 | 0.00 | — | — | — |
| Scan | FSQ + Θ-Net | 0.4292 ± 0.0097 | 0.03038 | 0.00 | — | — | — |
| Scan | Θ-Tok × Θ-Net | 0.4277 ± 0.0064 | 0.03035 | 0.00 | — | — | — |
| R1 | Raw Θ-Net | 15.8494 ± 0.1297 | 0.52619 | 65.69 | 0.000 | 0.000 | 0.000 |
| R1 | EGNN | 14.4566 ± 0.0486 | 0.28533 | 17.65 | 0.000 | 0.000 | 0.000 |
| R1 | FSQ + Θ-Net | 15.6534 ± 0.1095 | 0.67988 | 60.78 | 0.000 | 0.000 | 0.000 |
| R1 | Θ-Tok × Θ-Net | 15.6721 ± 0.3411 | 0.48948 | 59.80 | 0.000 | 0.000 | 0.000 |
| R1-Scratch | Raw Θ-Net | 22.0831 ± 0.0972 | 0.51744 | 44.93 | 0.511 | 5.197 | 0.930 |
| R1-Scratch | EGNN | 19.0629 ± 0.1805 | 0.31108 | 8.70 | 0.379 | 1.485 | 0.603 |
| R1-Scratch | FSQ + Θ-Net | 21.9994 ± 0.0695 | 0.67564 | 47.83 | 0.541 | 5.642 | 0.987 |
| R1-Scratch | Θ-Tok × Θ-Net | 22.0747 ± 0.0672 | 0.51680 | 46.38 | 0.585 | 6.236 | 1.070 |

The raw four-symbol replay matched all 102 R1 and 69 R1-Scratch reference predictions from the earlier runs, counting each seed and coordinate record. Nine distinct R1 words share 34 references and 21 distinct R1-Scratch words share 23. Long-range contacts are sparse. All paths missed every one of the 14 R1 reference pairs. On R1-Scratch the lifted path recovered a mean 28 of 449 reference pairs while making 4,783 calls. Its F1 was only 1.070%.

### Time and storage

The site count is the original order, summed over distinct words for the four-symbol tasks. Core and total times are milliseconds. Speed is the mean within-seed raw time divided by method time. Higher is faster. Graph MB is the counted active graph representation. Peak MB is the maximum measured process-tree plus device and cache bound across seeds.

| Case | Path | Sites | Groups | Core ms | Total ms | Sites/s | Speed | Graph MB | Peak MB |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7K00 | Raw Θ-Net | 142,090 | 142,090 | 32.15 | 789.81 | 179,906 | 1.000× | 122.499 | 728.5 |
| 7K00 | EGNN | 142,090 | 142,090 | 163.78 | 940.09 | 151,146 | 0.840× | 142.960 | 1,024.5 |
| 7K00 | FSQ + Θ-Net | 142,090 | 10,471 | 8.32 | 796.37 | 178,425 | 0.992× | 17.756 | 602.8 |
| 7K00 | Θ-Tok × Θ-Net | 142,090 | 10,471 | 7.63 | 800.40 | 177,524 | 0.987× | 18.398 | 603.0 |
| 4V88 | Raw Θ-Net | 208,282 | 208,282 | 42.13 | 1,197.65 | 173,909 | 1.000× | 179.748 | 1,023.7 |
| 4V88 | EGNN | 208,282 | 208,282 | 230.83 | 1,412.35 | 147,476 | 0.848× | 209.740 | 1,298.3 |
| 4V88 | FSQ + Θ-Net | 208,282 | 18,736 | 11.66 | 1,221.58 | 170,504 | 0.980× | 31.563 | 1,023.1 |
| 4V88 | Θ-Tok × Θ-Net | 208,282 | 18,736 | 14.52 | 1,223.15 | 170,284 | 0.979× | 32.470 | 1,023.9 |
| Scan | Raw Θ-Net | 1,048,576 | 1,048,576 | 147.26 | 3,404.59 | 307,992 | 1.000× | 811.150 | 2,082.8 |
| Scan | EGNN | 1,048,576 | 1,048,576 | 1,306.89 | 4,759.76 | 220,301 | 0.715× | 962.145 | 2,522.0 |
| Scan | FSQ + Θ-Net | 1,048,576 | 119,395 | 30.27 | 3,959.29 | 264,844 | 0.860× | 190.616 | 1,340.0 |
| Scan | Θ-Tok × Θ-Net | 1,048,576 | 119,395 | 30.43 | 3,956.99 | 264,998 | 0.860× | 194.935 | 1,355.9 |
| R1 | Raw Θ-Net | 445 | 445 | 38.41 | 280.31 | 1,588 | 1.000× | 0.489 | 449.0 |
| R1 | EGNN | 445 | 445 | 18.03 | 742.35 | 599 | 0.378× | 0.008 | 203.8 |
| R1 | FSQ + Θ-Net | 445 | 67 | 42.68 | 306.29 | 1,453 | 0.915× | 0.749 | 318.3 |
| R1 | Θ-Tok × Θ-Net | 445 | 67 | 41.60 | 306.26 | 1,453 | 0.915× | 0.750 | 315.3 |
| R1-Scratch | Raw Θ-Net | 2,438 | 2,438 | 121.27 | 1,591.91 | 1,532 | 1.000× | 1.753 | 1,283.9 |
| R1-Scratch | EGNN | 2,438 | 2,438 | 47.60 | 4,995.12 | 488 | 0.319× | 0.042 | 531.5 |
| R1-Scratch | FSQ + Θ-Net | 2,438 | 388 | 88.68 | 1,690.74 | 1,442 | 0.942× | 0.779 | 1,281.0 |
| R1-Scratch | Θ-Tok × Θ-Net | 2,438 | 388 | 89.56 | 1,696.98 | 1,437 | 0.938× | 0.781 | 1,266.4 |

Each factor below is paired with the original Θ-Net estimate at the same seed. A ratio below one is a regression. The graph count excludes transient parts of the fine solver and must be read alongside whole-process peaks.

| Lifted case | Sites/group | Core speed | Full speed | Graph reduction | Peak reduction |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7K00 | 13.570 ± 0.000 | 4.216 ± 0.171 | 0.987 ± 0.004 | 6.658 ± 0.000 | 1.207 ± 0.001 |
| 4V88 | 11.117 ± 0.000 | 2.900 ± 0.049 | 0.979 ± 0.005 | 5.536 ± 0.000 | 1.000 ± 0.002 |
| Scan | 8.782 ± 0.000 | 4.860 ± 0.451 | 0.860 ± 0.007 | 4.161 ± 0.000 | 1.546 ± 0.009 |
| R1 | 6.642 ± 0.000 | 0.923 ± 0.086 | 0.915 ± 0.026 | 0.652 ± 0.000 | 1.444 ± 0.027 |
| R1-Scratch | 6.284 ± 0.000 | 1.356 ± 0.103 | 0.938 ± 0.002 | 2.245 ± 0.000 | 1.020 ± 0.033 |

The raw and lifted scan cores differ by almost a factor of five. The measured restriction and assembly cost more than the saved core time. For the small R1 cases, padding and mapping can make the active representation larger. None of the five enrolled lifted paths had a mean full speed ratio above one.

| Case | Path | Geometry ms | Assembly ms | Trunk ms | Correction ms | Directed ports | Rank loss |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 7K00 | Raw Θ-Net | 598.74 | 85.87 | 32.15 | 73.06 | 568,360 | — |
| 7K00 | Θ-Tok × Θ-Net | 599.11 | 114.75 | 7.63 | 78.91 | 41,884 | 0 |
| 4V88 | Raw Θ-Net | 917.04 | 130.44 | 42.13 | 108.06 | 833,128 | — |
| 4V88 | Θ-Tok × Θ-Net | 913.27 | 177.84 | 14.52 | 117.52 | 74,944 | 0 |
| Scan | Raw Θ-Net | 1,375.48 | 754.43 | 147.26 | 1,127.42 | 4,194,304 | — |
| Scan | Θ-Tok × Θ-Net | 1,378.23 | 1,353.82 | 30.43 | 1,194.51 | 477,580 | 0 |

The scan grouped 1,048,576 sites into 119,395 patches. Of 2,107,574 original triangles, 1,868,244 collapsed and 239,330 remained nondegenerate under projection. The chain check found 0 nonzero boundaries of projected face boundaries. This checks incidence consistency. It gives no guarantee of identical topology.

### Secondary common-word comparison

The primary v3 test words do not recur in the training split of their own task. Two R1-Scratch test words also occur in the v4 transfer model's R1 training split and six more occur in R1 validation. Removing the union from every method leaves 13 distinct R1-Scratch inputs, 15 references and 59 true long-range contacts. R1 keeps all nine inputs. No prediction was regenerated for this check.

| R1-Scratch, common inputs | RMSD | Word RMSD | Edge MAE | Reflect % | Recall % | F1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Raw Θ-Net | 18.35089 | 18.36373 | 0.51001 | 28.889 | 9.040 | 1.492 |
| EGNN | 14.96956 | 15.25250 | 0.30343 | 13.333 | 2.825 | 0.696 |
| FSQ + Θ-Net | 18.08009 | 18.04437 | 0.67251 | 28.889 | 10.169 | 1.703 |
| Θ-Tok × Θ-Net | 18.34623 | 18.35190 | 0.51323 | 31.111 | 10.169 | 1.668 |

RMSD weights coordinate records equally. Word RMSD first averages the records of each observed word. The raw and lifted record-weighted means differ by less than 0.005 Å. The small, paired subset does not support a general accuracy advantage. [Exact set membership and results](results/supplement/disjoint.json) are retained.

### Secondary timing with stable row binning

This implementation replaces the two coarse-edge sorts with stable row binning and one short sort of distinct neighbors per row. It also fuses channel means and short-circuits the ordered frame search. Across the three cases, each of three seeds is repeated three times in a rotated order with all three paths. The table gives medians of nine times per path, then the median and range of nine paired raw-to-binned time ratios. Cases above one ran faster with the new implementation.

| Case | Raw ms | Lifted ms | Binned ms | Speed | Range | Faster | Equal outputs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7K00 | 790.9 | 802.3 | 716.9 | 1.103× | 1.094–1.113 | 9/9 | 27/27 |
| 4V88 | 1,196.4 | 1,227.6 | 1,092.2 | 1.091× | 1.088–1.105 | 9/9 | 27/27 |
| Scan | 3,415.5 | 3,960.9 | 2,860.9 | 1.194× | 1.187–1.200 | 9/9 | 27/27 |

| Case | Binned sites/s | Binned peak MB | Lifted / binned | Max constant gap |
| --- | ---: | ---: | ---: | ---: |
| 4V88 | 190,707 | 1,024.7 | 1.125× | 6.57e-14 |
| 7K00 | 198,203 | 628.1 | 1.120× | 9.14e-14 |
| Scan | 366,518 | 1,359.7 | 1.385× | 5.67e-14 |

Of 81 fresh coordinate arrays, 81 matched their enrolled digests byte for byte. Of the 27 row-binned estimates, 27 preserved the internal lattice digest and 27 preserved the pivot digest. The constant gap is the largest absolute difference in the additive quadratic term divided by the larger of one and its original magnitude. That term is recorded outside the predictor. These are exploratory implementation measurements on known cases. [All 81 timings](results/supplement/paired/results.json) remain distinct from T4.

## Full causal update over 100 million raw bytes

This is an end-to-end systems measurement of the 137,216-parameter predictor. Each run has one starting state and one parameter update. The training period is 786,432 bytes. The cut count varies with the seed. Per-span labels are a coarse byte, a length and six folded innovation bytes. The eight 256-way factors predict summaries, while the independent tape retains exact invertibility.

| Seed | Spans | Leaves | Labels | Nats/label | Gradient norm | Update norm | Total s | Peak MB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 12,218,915 | 190,921 | 97,751,320 | 5.564411 | 0.225634 | 0.369903 | 43.826 | 630.60 |
| 29 | 12,251,760 | 191,434 | 98,014,080 | 5.548542 | 0.229709 | 0.369992 | 43.903 | 634.19 |
| 53 | 12,191,772 | 190,497 | 97,534,176 | 5.549377 | 0.224735 | 0.369853 | 43.648 | 628.65 |

The primary mean time was 43.792 ± 0.131 s, or 2,283,532 raw bytes/s. The largest combined peak was 0.634192 GB. The native head scratch is 524,288 bytes for 512 rows by 256 FP32 scores. No full-stream logit or per-layer activation array is kept.

| Seed | Cuts s | Pyramid s | Forward s | Reverse s | Adam ms | Reversed merges | Pyramid MB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 0.1294 | 0.2438 | 18.1525 | 25.2963 | 0.225 | 190,911 | 248.20 |
| 29 | 0.1297 | 0.2461 | 18.1553 | 25.3677 | 0.204 | 191,423 | 248.87 |
| 53 | 0.1266 | 0.2433 | 18.0483 | 25.2257 | 0.277 | 190,490 | 247.65 |

The prefix tree stores four signed 64-byte anchors per leaf and parallel aggregate words. A down-sweep subtracts each contribution and verifies every original leaf. Per-block hidden and loss arrays are recomputed. The reverse sweep covers all labels before the first Adam update. Exact backward refers to that analytical derivative with fixed integer features. The floating arithmetic has finite precision.

### Secondary dense Metal training

The primary run uses Metal routing followed by Accelerate matrix products on dense, padded blocks. In the following separate implementation all trainable matrix products use Metal 8 by 8 SIMD-group operations with four high/low products per pair. Eight heads execute together. A threadgroup holds the 8 by 256 score tile in 8,192 bytes. Global memory holds only the current slab's errors during reverse accumulation. Fixed feature construction, summation across slabs and Adam are on the host.

The generated comparison against an independent binary64 calculation covered 13 lengths plus initial and 160-update fitted states. Worst gradient error was 0.4628 ppm. Worst parameter-vector error was 1.4596 ppm. Long runs below compare against a complete, separate Accelerate evaluation of the same stream and starting weights.

| Seed | Slabs | Pad | Forward s | Reverse s | Total s | Peak MB | Grad ppm | State ppm | Loss gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 11,933 | 29 | 5.181 | 15.613 | 21.225 | 644.56 | 0.7766 | 0.1770 | 1.44e-07 |
| 29 | 11,965 | 16 | 5.210 | 15.676 | 21.278 | 647.46 | 0.4919 | 0.1269 | 1.37e-07 |
| 53 | 11,907 | 36 | 5.182 | 15.615 | 21.193 | 648.92 | 0.5487 | 0.2349 | 1.43e-07 |

All three cut digests and label counts matched. In 3/3 reference reruns, both the CPU state and gradient digests reproduced the original values exactly. The three Metal steps averaged 21.232 s. The largest combined bound, including the later reference rerun, was 0.648921 GB. The reference clock is excluded from Metal step time. The measured errors use full-vector norms, including all biases. [Dense step receipts](results/supplement/dense/results.json) give the complete record.

| Secondary criterion | Observation | Result |
| --- | ---: | ---: |
| Gradient error below 10 ppm | 0.7766 ppm | Pass |
| Updated state error below 10 ppm | 0.2349 ppm | Pass |
| Loss gap below 0.00001 nats | 1.443e-07 nats | Pass |
| Combined memory below 2.50 GB | 0.6489 GB | Pass |
| Combined memory at most 2.20 GB | 0.6489 GB | Pass |

Full update timings and prediction quality should be read separately. With a fresh random initialization, a uniform factor would give about 5.545 nats per label. These single steps are a gradient and resource test. The next-byte language experiment above estimates learned prediction quality.

## Qualification and determinism

The pre-run suite recorded 18,196 checks. It exercised 10,512 modular round trips covering 9,601,150 input values, including malformed byte sequences, arbitrary words, subnormal and exceptional floating-point bit patterns, prime lengths, short tails, samples and triples. The total bit error was zero.

| Adversarial family | Round trips |
| --- | ---: |
| byte | 1,501 |
| fields | 1,501 |
| ieee32 | 1,501 |
| other | 5 |
| points | 1,501 |
| symbols | 1,501 |
| utf8 | 1,501 |
| wave | 1,501 |

Metal, MLX and PyTorch were each compared on 2,048 generated streams. All 503,127 coarse intervals gave identical cuts. The Metal gather matched native germ bytes and zero-filled tail entries. Integer device contractions matched all 8,192 reference entries. The fitted surrogate comparison included Accelerate. Reported discrepancies below are parts per million in relative norm.

| Backends | Forward 0 | Input 0 | Weight 0 | Forward 160 | Input 160 | Weight 160 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| MLX / Accelerate | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| MLX / Metal | 0.000000 | 0.050939 | 0.158645 | 0.000000 | 0.132002 | 0.200761 |
| Metal / Accelerate | 0.000000 | 0.050939 | 0.158645 | 0.000000 | 0.132002 | 0.200761 |
| PyTorch / Accelerate | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| PyTorch / MLX | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| PyTorch / Metal | 0.000000 | 0.050939 | 0.158645 | 0.000000 | 0.132002 | 0.200761 |

The independent 684-position dense-head check against binary64 differentiation had an absolute loss difference of 4.921e-10 nats. The analytical gradient differed by 0.296041 ppm and the updated parameter vector by 0.184007 ppm. This measurement is independent of the two-shear surrogate shown in the table.

The causal probes scrambled 1,024 suffixes, checked 4,296,792 state words and compared 32 paired training traces. All prefix bits were unchanged. Each of five tokenizer interfaces passed 12 additional prefix tests. All 516 corruption labels were unique. The negative tests reject damaged inputs and inconsistent framing. The [qualification file](results/phase1/qualification.json) records every label, example and value.

The portable host check reproduced 65,537 input bytes, 8,174 spans and 16 numerical cases. It reported zero changed bits, zero changed cuts and maximum error 0.121682 ppm. It identifies itself as SM 0. No SM75 device result was observed. Local cross-backend agreement does not certify external execution.

## Custody and resources

The initial preflight stopped before evaluation when six extra desktop metadata files were found relative to the historical planar tree. They totaled 36,888 bytes. All were retained and individually inventoried. The effective premeasurement and postmeasurement checks cover the historical digests and complete current trees separately. The two recorded custody files are byte-identical. All ten directories had equal complete inventories across these measurements.

| Directory | Files | Bytes | Links | Live digest prefix | Changed B |
| --- | ---: | ---: | ---: | ---: | ---: |
| kbc-net-release | 1,082 | 28,834,958 | 0 | 40e6c0a0c5621542 | 0 |
| omega-net | 2,357 | 387,713,558 | 3 | c80248e5b473fb79 | 0 |
| omega2-net | 583 | 204,330,432 | 0 | 0839fd2f3e58a26a | 0 |
| planar-trimul-paper | 34,513 | 936,743,201 | 93 | 7acc02a1564056e6 | 0 |
| sigma-net | 23,079 | 2,423,008,435 | 3 | 313f15fa0669698d | 0 |
| theta-net | 23,029 | 2,554,027,616 | 3 | 4795a4698855bce2 | 0 |
| theta-net-v2 | 24,080 | 2,782,407,748 | 3 | 72aa5ccbe94954db | 0 |
| theta-net-v3 | 379 | 121,002,390 | 0 | c3877e3c44ddee45 | 0 |
| xi-net | 22,886 | 1,159,838,772 | 3 | d83715efcea84af5 | 0 |
| theta-net-v4 | 498 | 1,368,663,602 | 0 | 69098653b351b5e7 | 0 |

Θ-Net v4 had a locked code and data inventory without a public release roster at enrollment. Its 56 measurement entries, 103 data entries and whole-tree snapshot were verified separately. All 12 local data-manifest entries matched. The comparison used read-only predecessor data and coefficients. See [the complete custody records](results/custody) and [the preflight history](protocol/enrollment_history.json).

The 193 primary worker receipts cover 35.19 minutes of elapsed worker time. The largest combined measurement was 2.521973 GB. The largest workspace observation during primary measurement was 175.03 MB and the minimum observed free space was 10.805 GiB. Publication assembly and follow-ups occurred after that workspace sample. The local run used no cloud resources, for a cloud cost of $0.00.

The numerical workers inherited a network-denying profile and the Python socket audit hook. The acquisition receipts total 99,333,592 bytes in Phase 0. No subsequent network access was required. The sampled accounting and the distinction between the local, public and external verification paths are detailed in [handoff.md](handoff.md).

## Evidence index

[Source freeze](results/theta_tok_code_lock/sha256_before_runs.txt) · [Raw receipts](results/resources) · [Aggregate data](results/summary.json) · [Mathematics](MATHEMATICS_THETA_TOK.md) · [Experimental methods](research.md) · [Reproduction](handoff.md)

| Plate | Light vector | Light raster | Dark raster |
| --- | ---: | ---: | ---: |
| Scaling and memory | [PDF](output/pdf/plate_1_light.pdf) | [PNG](output/pdf/plate_1_light.png) | [PNG](output/pdf/plate_1_dark.png) |
| Lifting, shifts and arithmetic | [PDF](output/pdf/plate_2_light.pdf) | [PNG](output/pdf/plate_2_light.png) | [PNG](output/pdf/plate_2_dark.png) |
| Speech and spatial graphs | [PDF](output/pdf/plate_3_light.pdf) | [PNG](output/pdf/plate_3_light.png) | [PNG](output/pdf/plate_3_dark.png) |
| Causality and ablations | [PDF](output/pdf/plate_4_light.pdf) | [PNG](output/pdf/plate_4_light.png) | [PNG](output/pdf/plate_4_dark.png) |
