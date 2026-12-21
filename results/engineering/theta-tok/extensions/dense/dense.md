# Dense Metal training comparison

(c) 2026 Vlad-Andrei Pomirleanu

The enrolled large-stream benchmark uses integer Metal compaction followed by dense Accelerate matrix products. This secondary implementation tests a more specific hardware claim using the identical causal inputs, targets, initialization, labels and objective. Its sources are separately frozen after generated qualification and before the additional long-stream trials. It has no role in the enrolled ranking.

## Computation

A slab holds at most 1,024 spans and ends on a padded multiple of 64. One native prefix scan and the forward and reverse sweeps share the same two 16 MiB arenas. C++ constructs the fixed integer Fenwick tree, creates features and checks the inverse. Every trainable matrix product goes through 8 by 8 Metal SIMD-group operations. Each FP32 input is split into binary16 high and low parts. Four products accumulate in FP32 before recombination. This includes the input projection, all eight output projections and both transposed products in the reverse sweep.

Eight SIMD groups jointly compute eight 256-way categorical distributions. They write the scores of the eight rows to 8,192 bytes of threadgroup storage. After a barrier, one SIMD group per row reduces the maximum and the sum of exponentials. Only one scalar loss per row and head goes to global storage in the forward pass. Bias is included before the maximum. All eight heads run in the same dispatch.

The reverse sweep regenerates the logits and stores the unnormalized errors as high and low binary16 parts within the current slab. Padded rows receive zero error. The derivative of the hidden activation uses the sum of eight partial cotangents. The device computes both matrix derivatives and the bias sum. The host accumulates slab derivatives in binary64, divides by the total number of labels, checks all values and applies the same first Adam update. Delaying the scalar division avoids representing numbers of order one part in a hundred million directly in a binary16 gradient. The transfer retains no previous slab activations.

## Verification

Thirteen generated streams exercise one-byte input, tails, tile boundaries and multiple slabs. An independent binary64 calculation computes the full gradient and updated state directly on these small cases. A separate generated stream checks both the initial coefficients and the coefficients after 160 common first-step updates with moments reset. These are numerical probes of a shared fitted state. They are separate from the 160-step reversible-shear experiment.

For each of seeds 13, 29 and 53, load exactly the 100,000,000-byte periodic mix of the corresponding enrolled case. Precompile and warm the two Metal paths using zero data. Time partition, pyramid construction, forward, reverse, inversion and update. Check boundary digests, label counts and reversed merges. Afterwards rerun the enrolled Accelerate computation from the same input and compare its gradient and state digests with the original record. Store relative gradient and state errors, plus absolute objective differences. The reference rerun is outside the GPU step time. The conservative process peak includes the reference rerun.

The comparison thresholds are less than 10 ppm relative error in gradient and updated parameter vector, absolute loss error below 0.00001 nats, unchanged discrete cuts and a full step under 2.50 GB combined memory. The preferred peak is 2.20 GB. Record every outcome, including misses. The state measure divides by the norm of the complete updated vector. A small state error is not evidence that every nearly zero individual update has small relative error.

Run `./extensions/dense/trials.py --check` for stored checks or `./extensions/dense/trials.py --replay` for the three device passes, independent CPU references and generated qualification.
