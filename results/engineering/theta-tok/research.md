(c) 2026 Vlad-Andrei Pomirleanu

# Experimental design and interpretation

## Which quantity is compressed?

The study measures three different objects. A coarse graph or sequence measures work presented to a trunk. A bitstream measures storage after recording what the coarse representation omits. A predictive score measures uncertainty in unseen targets. A smaller graph can have a longer serial preparation path. A smaller number of spans can require more bits. In particular, eight unconditional byte positions per span cannot represent an arbitrary 16-byte phrase.

The principal tests use seeds 13, 29 and 53. T1 through T4 follow the four named comparisons. The full 100-million-byte training step is the fifth systems experiment. [The protocol](protocol/schedule.json) fixes its extent and the comparison grids. Measurements are paired by seed, input and case. A seed changes trained states, prefix choices or offsets according to the test. The underlying recordings and structures are reused. Three runs do not establish population confidence bounds.

## Enrollment and access

The [input manifest](protocol/data_manifest.sha256) identifies five local public objects and seven read-only archive entries. The bounded acquisition stored 99,333,592 bytes in Phase 0. Transfer and digesting of opaque bytes precede enrollment. Training, partition extraction, held-out scoring and geometric inference follow the measurement lock. The stopped initial custody check and the revised enrollment are retained independently. [The custody record](handoff.md#custody) gives the precise exception.

The numerical interpreter installs a socket audit hook. Its inherited operating-system profile denies networking and sibling writes, including for compiled subprocesses. No data are retrieved during numerical work. Each measurement verifies the source roster before execution. Original and derived records have separate digests. The public file verifier recomputes the aggregate from the measurement receipts.

## Data

### Text and the four-symbol reference

The training code pool contains 91 numerical-array test files. The test pool contains 39 interpolation and linear-algebra test files from a different distribution. The report pools contain 20 earlier documents and five later documents in disjoint file lists. No paired train and test document files have identical content digests. This is a file-level check. Shared boilerplate and related subject matter can remain.

The public text sources are [French prose](https://www.gutenberg.org/ebooks/17489), [German prose](https://www.gutenberg.org/ebooks/2229) and [a mathematical typesetting source](https://www.gutenberg.org/ebooks/33283). The split occurs at three quarters of each decoded character sequence, before re-encoding. Training uses the earlier portions. T1 combines the later portions with a local mathematical typesetting file and a code excerpt. The T2 scientific test stream combines the later report files and the remaining mathematical text. T1 and T2 reuse some test material, so they do not supply independent replicates.

The [reference interval](https://genome.ucsc.edu/goldenPath/help/api.html) is hg38, chromosome 12, half-open range [6,000,000, 8,000,000). The first 1,500,000 symbols form the training pool and the final 500,000 form the held-out pool. Only the ordered characters enter the calculation. The archive is treated as an alphabet for lossless coding and next-symbol prediction. No annotation or functional inference is used.

### Speech

Only complete FLAC records in the first 96,000,000 compressed bytes of [LibriSpeech dev-clean](https://www.openslr.org/12/) are eligible. The stream is decoded incrementally to mono 16 kHz signed 16-bit PCM. The first 12 records of each selected speaker are retained in archive order. Speakers are sorted by identifier and split into six training, three validation and three test speakers.

| Partition | Speaker identifiers | Clips |
|---|---|---:|
| Training | 84, 777, 1673, 1988, 2035, 2086 | 72 |
| Validation | 2277, 5536, 6295 | 36 |
| Held out | 6345, 7976, 8297 | 36 |

These are local partitions of a bounded prefix. The measurements do not represent the full collection or its official benchmark split. The test duration is 221.570 seconds. [The input ledger](results/inputs.json) records individual clip hashes and the exact text pool sizes.

### Structure and surface measurements

The two crystallographic model identifiers are 7K00 and 4V88. T1 takes all non-hydrogen sites in the first model of each coordinate file and rounds at 0.001 Å. T4 uses the archived heavy-site observation definition and keeps the selected assembly intact. The two readers have different inclusion rules. The surface byte test draws a deterministic 1,048,576-row permutation prefix from the held-out scan and rounds to a safe integer grid. The geometric case uses the predecessor's mesh preparation at the same order. Only original read-only coordinates and frozen coefficients are used.

The four-symbol geometric partitions are the original R1 and R1-Scratch records. Exactly four one-hot columns enter prediction. Targets enter the metric computation only. Repeated observation words share one prediction. The frozen v3 states are indexed by 0, 1 and 2, paired in that order with the three reported seeds. EGNN uses the transferred v4 R1 coefficients. Its overlap with the other partition is disclosed and assessed separately.

## T1 · Coding and shift tests

A 786,432-byte training mix interleaves 4,096-byte excerpts from code, text and the reference alphabet, in equal proportions. The seed fixes offsets and order. The fitted vocabulary and patch span are stored per seed.

| Implementation | Decision rule | Information retained for the rate calculation |
|---|---|---|
| BPE-ByteLevel | Greedy byte-pair merges with a rank queue and 32,768 entries | Two-byte identifiers and a shared dictionary |
| Unigram-LM | Candidate strings up to ten bytes, five forward-backward updates, pruning to 32,768 entries, Viterbi decoding | Two-byte identifiers and a shared dictionary |
| FixedPatch-K | Round the training mix's measured mean Θ-Tok span to eight bytes | All bytes in each patch |
| EntropyPatch-BLT | Add-one smoothed bigram surprise with a fitted threshold, gaps from two to sixteen | Pooled mean, second moment and length. Reconstruction repeats the integer mean |
| VQ-FSQ | High-nibble scalar cells on the common byte grid | Four bits per byte. Reconstruction uses the cell midpoint |
| Θ-Tok | Causal or symmetric integer routing with a reversible shear | Span lengths, coarse words, coded innovations, header and integrity trailer |

The comparison implementations are local specifications of these algorithm families. Entropy routing uses a small empirical predictor. It does not reproduce an external large model. Rate accounting excludes previously shared dictionaries and weights. The scalar byte control has a different purpose from the fitted waveform and geometric quantizers.

The natural-extent tests report physical sites per second. Samples and triples have widths two and twelve bytes. In comparison methods working on bytes, the number of units can exceed the number of physical sites. Prefix lengths and exclusion windows are scaled into the matching byte coordinates. Agreement requires both endpoints of a complete interval. The fixed eight-byte grid can retain an aligned 24-byte shift of two triples. This explains the nonzero fixed-patch score on those streams.

The common scaling grid is 32,768, 131,072, 1,048,576, 8,388,608, 33,554,432 and 100,000,000 bytes. It starts at the seed-selected offset and extends the held-out source periodically. The native clocks cover both directions separately. Source replication, memory allocation before the timer, file reading and the external equality check are excluded. The comparison methods restart at 65,536 bytes, including long subword inference. The primary Θ-Tok clock uses one complete frame. A secondary experiment measures the same 65,536-byte framing for Θ-Tok. None of these rates measures disk I/O. The rANS profile is timed separately on the two natural byte streams.

A rigid motion preserves the symmetric scalar products before quantization. T1 applies three lattice rotations and 37 proper continuous rotations per seed and spatial domain. Rounding the rotated Cartesian sites instead of their invariant products is a distinct negative control. The shift theorem and its counterexample are in [the mathematical specification](MATHEMATICS_THETA_TOK.md).

## T2 · Next-byte prediction

All five estimators share an embedding of 32,768 by 24, twelve input positions, a 384-unit hidden layer, SiLU, dropout 0.12 and a 256-way output. The 995,968 trainable parameters start from identical arrays within a seed. Four input positions hold local bytes, four hold piece identifiers, two hold short-context combinations and two hold additional hashed summaries. Θ-Tok replaces the last two summaries by hashes of the residue channels on a decimal run. The two model inputs are lossy projections of the eight exact bytes in the original descriptor.

BPE and Unigram re-segment at most 32 visible bytes. All five interfaces build the target row before consuming the target byte. An unfinished patch can contribute its observed prefix. A fitted-state probe changes the future suffix at ten offsets in every model, seed and domain. It compares all prefix feature rows and the exact bit patterns of the predicted logits. This test complements the generated prefix checks.

The supervised pool includes 786,432 positions per text domain plus 786,432 resampled arithmetic answer positions. The last 8,192 bytes of each training domain are reserved for supervised validation. The unsupervised vocabulary stage uses excerpts from the broader training pools. The validation tails therefore measure supervised model selection within the training data. The held-out test pools are separate.

Optimization uses four CPU threads, AdamW, step size 0.002, weight decay 0.01 and batches of 2,048. The 90-second budget includes checks at about 0.5 seconds and then every five seconds. It excludes vocabulary fitting, feature preparation and test inference. The first complete update crossing the budget closes the run. The state with lowest mean validation loss is restored. Different methods complete different numbers of updates. This matches elapsed time and parameter count, with a separate preparation cost.

Each seed selects one 32,768-byte test window per domain, identical across estimators. Report mean negative log likelihood in bits per byte and next-byte top-one accuracy. For offsets one through seven, prepend the corresponding prefix of `)99+q |` and score only the original positions. Relative perplexity change is $100(2^{b_s-b_0}-1)$. Accuracy loss is the unshifted percentage minus the shifted percentage. Negative losses indicate improvement.

Each operation has 12,288 training equations and 256 different test prompts per seed. Operands have 12 decimal digits. The larger operand comes first in subtraction. The modular expression is $(a+b)\bmod 97$. Generation is greedy, ends at the first newline and is limited to the longest target length in the operation batch. An exact match includes the terminator. Digit accuracy compares aligned digits, charging missing digits as errors. The independently evaluated arithmetic control uses exact residues and explicit six-digit limbs for multiplication. It does not enter the learned answers.

Ablations mask one group of feature identifiers at a time without retraining. The zero index is itself an embedding. The changes measure sensitivity to this intervention, including distribution shift. They do not measure performance after refitting a smaller model.

## T3 · Waveform distortion

The lossless path uses the signed sample lattice. The constant-rate paths each spend 20 bytes per 320 samples after common zero padding at the end of each streamed chunk of at most 32,000 samples. Padding counts toward transmitted bits. Distortion is evaluated only on original samples. Model parameters and training cost are excluded from the per-sample rate.

- Compact Θ-Tok uses independent 16-sample lifting cells. Squared distance adds the waveform norm and one quarter of the lifted norm. The 256 centroids are quantized and stored in lifting coordinates. A 24-iteration fit on 49,152 frames is selected by error on 8,192 validation frames.
- The 50 Hz Mel path uses a 640-sample Hann window with hop 320, twenty 8-bit log-power bands and 12 phase-reconstruction iterations.
- VQ-VAE uses nonlinear widths 16, 48, 8, 48 and 16 with a 256-entry moving-average codebook. Training uses 2,000 batches of 256 frames.
- FSQ projects onto three cosine coefficients with 16, 4 and 4 learned scalar levels, giving 256 possible joint indices.

SNR is $10\log_{10}\sum x^2/\sum(x-\widehat x)^2$ over all test samples. The log-spectral distance averages per-frame frequency RMS differences of log magnitudes. Magnitudes use a Hann window of length 512, hop 256, division by 512 and floor $10^{-6}$ before $20\log_{10}$. Code usage is the count of distinct transmitted indices in the 256-label stream. Real-time factor here is audio duration divided by encode plus decode time. Scoring and file decoding are outside that timer. In lossless mode an exact signal has zero spectral error and unbounded SNR.

## T4 · Paired spatial inference

For each assembly and the scan, compare the fine Θ-Net path, EGNN, scalar-quantized restriction and lifted restriction. The latter two share the same groups and v4 trunk. Assembly ownership or bounded mesh traversal defines the groups. Weighted distance moments supply the coarse graph. Four reciprocal ports per group supplement the predecessor's global and leaf pivots. A stress correction acts on the coarse output, then local-frame transport and the original fine correction produce all coordinates. The mesh quotient also checks the boundary of each projected triangle.

The R1 paths use the released v3 live pair support. The restriction groups observed opposite rungs and short runs, averages live pair features and applies the same trunk to a masked block before pulling the predictions back to the full support. The EGNN comparator uses a different, v4 observation map. Its timing and error cannot be attributed to tokenization alone. No component is refit on the test structures.

The inference clock begins after loading and warm-up. It includes observation-derived geometry, graph preparation, the model and final correction. Alignment, scoring, visualization and mesh diagnostics occur afterward. Four-symbol times sum one prediction per distinct input. Active storage counts specified graph arrays, tape and mapping data. The whole worker peak includes additional arrays and shared allocations. For the four-symbol comparison, active graph bytes take the maximum over words and exclude transient fine reconstruction. Neither number is the device-only trunk allocation.

The orientation flag is the preference of the unconstrained orthogonal fit for a reflection. RMSD always uses proper rotations. Assembly edge MAE compares the archived local restraints, the four-symbol metric compares adjacent sites and the surface metric uses local mesh edges. Assembly contacts are interchain pairs below 8 Å. Four-symbol contacts require at least twelve positions of separation and distance below 8 Å, using the union over references for each observation. The scan has no Å contact target.

## Full causal step

The source period is the 786,432-byte training mix. Each step reads 100,000,000 consecutive bytes with a single initial state. No prefix, optimizer or tree reset occurs at period boundaries. Each seed starts from new parameters and performs one complete forward sweep, one reverse sweep with recomputation and one Adam update. The 137,216-parameter head predicts eight summaries per coarse span. These nats per categorical label cannot be substituted for T2 bits per raw byte.

The enrolled implementation uses Metal for integer routing and Accelerate for dense products padded to multiples of 64. The additional [dense Metal implementation](extensions/dense/dense.md) tests the stronger hardware condition. The small differentiable lifting experiment, the supervised next-byte model and this long update have different parameter sets. No claim is made that every operation of every comparison method uses the same matrix kernel.
