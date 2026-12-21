# Secondary checks on codec blocks and acoustic code use

(c) 2026 Vlad-Andrei Pomirleanu

The primary protocols and all thresholds remain unchanged. The two questions below arose after observation of the original T1 and T3 results. Neither check supplies a new independent test set. Secondary code and these choices are separately hashed before executing the checks.

## Equal block capacity

The primary scaler keeps a whole Θ-Tok extent in memory and runs all five comparison implementations in 65,536-byte blocks. Recompute just the 100-million-byte Θ-Tok extent at the same block size as the comparisons. Use all registered domains, offsets and seeds. Each block is independently framed. Include checksums, any pad bits and header bytes. The native timer excludes allocation, replication of the periodic input and verification, as in the enrolled measurements. Also report the full wall time for the block loop, including allocation and bitwise verification. The worker high-water mark includes domain loading. This is a sensitivity analysis of implementation costs.

## Preventing rare codewords

The enrolled compact table included one unused held-out codeword in one seed. Keep the 16-sample frame, 256 labels, lift, metric, speakers, random samples and decoder fixed. Initialize only from the training and validation fit. At each of 16 extra Lloyd iterations flag a cluster with fewer than one eighth of the balanced training occupancy. Replace each flagged center by bisecting a distinct well-populated cluster with high total waveform distortion. A donor must have at least half the balanced training occupancy. Bisect at the training median along the largest within-cluster principal axis. Disable splitting if no eligible donor exists. Unsplit means are updated from assigned frames.

Select a single table per seed by minimizing the number of underoccupied training clusters, then validation mean squared sample error, then iteration. No held-out sample or usage histogram enters fitting or selection. Save table digests in three separate records before any secondary test decoding. Inspect all three seeds with the same test rate and zero padding. Report use both on the entire stream and after excluding every partially padded frame. No index is emitted solely to populate a histogram. The unmodified lossless path remains available.

Run `./extensions/refinements.py --check` to verify the secondary receipts or `./extensions/refinements.py --replay` to repeat fitting, acoustic decoding and all 15 blocked byte passes. Only numerical identities and deterministic counts are compared on replay.
