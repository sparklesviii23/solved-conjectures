# Ξ-Net experimental record

(c) 2026 Vlad-Andrei Pomirleanu

## Scope

The experiment tests a four-stage, rank-16 pair representation on frozen geometry inputs. The target is a 3D configuration. All model inputs consist of scalar features, sample fields and undirected links. The synthetic D labels have ten components. A metric comparison permits a 3D output for D. No experimental intervention is part of the task.

## Evidence sequence

1. The entry inventory is in `results/start.json`. It covers the 663 protected files and a separate inventory of the preceding revision. The source of each baseline is in `protocol/lineage.json`.
2. `results/archive_query.json` contains the live search response. The scan used sequence and position identifiers before coordinate extraction. `results/pool.json` gives the sequence conflict graph with integer match counts. `protocol/scratch.json` fixes membership. The search for a disjoint test set outside the old collection failed. A stricter variant also required independence within the test set. That optimization had no feasible assignment. The final feasible assignment requires separation between sets, keeps identical sequences together and covers every length stratum. The solver reached its time limit. There is no claim of optimality. The feasible assignment is the certificate.
3. `results/dev/` preserves numerical development variants and validation-only runs. The first implementation had unstable adjoints for repeated endpoint reads. The reverse incidence permutation removed this source of variation. A compact reduction and its padded counterpart also selected different product shapes. Matched reduction tiles removed this discrepancy. A rejected dynamic edge now has a canonical empty-slot index.
4. The first GPU capture failed in an indexed adjoint. A subsequent sparse capture failed at a scatter. The complete chart now omits the identity gather. The sparse chart uses a distinct-column insertion with a paired selection adjoint. `results/preflight-*/` preserves the failed captures and all measured timings. Separate kernels implement the normalized row map, Cayley derivative, volume derivative, radial derivative, phase energy and update. The comparison includes moments and the moving mean.
5. The first large local backward run hit the watchdog at order 4,096. Deferred evaluation moved the limit to order 32,768. A slot kernel and gradient checkpointing then reduced the live storage. The upper memory bound remained unchanged. Development orders do not count as locked measurements.
6. Calibration used only training and validation rows. The A graph retains input-only block correlations beyond the tree. Its continuum uses a sublinear function of path length. On D, a complete observed metric supports stress majorization and the final dilation. The R1 and R2 local corrector uses a smaller regularization radius. Validation showed a trade-off between pair metrics and rigid RMSD. All retained variants and failures form part of the evidence inventory.

## Controls

All rates use a synchronized update clock. The timer includes the transfer of the active example. Host construction, graph capture, validation and final scoring have separate time accounting. Each seed has its own process. For the scratch comparison, all four methods use the same examples, pseudo-random order, seeds, clock, selection rule and metrics. The prior controls retain their original numerical implementations. Each scaling point uses the same archived generator. The objective for that profile is the mean squared output coordinate, as in the two preceding profiles. That objective differs from the supervised training objective.

The tests cover all finite nonzero subnormal binary32 patterns. The bound on the capped row sums uses positivity in real arithmetic. The raw four-sweep counterexample uses integer intervals. Floating-point checks provide finite-case evidence only. See `MATHEMATICS_XI.md` for assumptions, non-closure of the restricted chart and error controls.

## Scope of the scratch comparison

The response in `results/archive_query.json` contains 342 entries from the [experimental archive](https://search.rcsb.org/). The local read used the corresponding [compressed entry files](https://www.rcsb.org/docs/programmatic-access/file-download-services). Each file digest is in `results/pool.json`. The identifiers and completeness flags establish the eligible pool without a coordinate-dependent selection rule. Of 257 complete entries, the 47 additional distinct sequences in the union each have a conflict above the 40% limit with the prior 97 distinct sequences. The integer witness list and the specified global alignment convention establish the empty eligible set.

The scratch selection covers four overlapping length strata. It gives 30 distinct training sequences, eight validation sequences and 21 test sequences. The last set contains 23 entries. Nine test sequences also occur in the prior R1 collection. Two came from its training set, six from its validation set and one from its test set. At the entry level the overlap is two, six and two. The scratch assignment was fixed before coordinates were extracted for the new archive. Some of these observations were already accessible in the older collection. The scratch comparison therefore tests a common reassignment. It cannot provide an external validation of all design choices. No model inherits fitted parameters from the old splits.

The training check in `scripts/audit.py` separates distance from ladder incidence. Of 1,598 positive nonlocal pairs, 1,399 touch a vertex with at least one supplied chord. Of 3,683 supplied chords, 1,571 exceed 20 Å. Only 528 exceed that distance and have no adjacent ladder edge. A filter that admits every cooperative edge retains 1,043 distant edges. These counts give no causal proof for a change in test error.

## Execution evidence

The source lock contains 158 records. Its digest is `9529b61591b925fbe6afebc7831daf98861d2ec129f7d45cb8f059a8a1743db8`. The frozen scratch manifest has digest `6ee758d7117d3ba742525a2153ef3d6aeb76d110f0543143697bac770767e030`. The first post-lock archive construction and a second independent serialization gave digest `5a18661bd1d38e7bd4b6fc6d214425b93d64599d2dfa4b287021153e244c416a`. The four original split checks also passed. Their individual evidence is reconstructed in `scripts/audit.py`.

All five paths passed 85 inherited and 40 additional tests before the freeze. The 36 primary parity cases use two states, two input series, three orders and three comparisons to Metal. The additional 12 cases use MLX CPU. Each complete signature was generated three times. The worst gradient error was close to the strict limit. This finite qualification gives no margin estimate for other parameter states. The development checks in `results/dev/` include earlier failures. Their metrics remain separate from the qualified record.

The financial controls use the reservation bound for each application until the billing interval has closed. The captured amounts come from per-application resource rows. The [published pricing schedule](https://modal.com/pricing) serves only as a check on the reservation rates. The measured total uses the ledger.

## M4 Pro checks

The six synchronized clocks ran in seed order. The three A runs completed 17,924, 18,173 and 19,364 updates. The test mean RMSD was 4.845202. The largest of the three archived Ω-Net v1 errors on this device was 4.456454. Agreement also missed its target. The aggregate center-pair recovery of 0.984182 does not resolve the global metric error.

On D the mean distance error was 0.233653. The mean squared-distance error was 0.388950. The minimum per-entry margin above the rank bound was 0.189618. None of the 96 entry and seed combinations violated the bound. The improvement on D coexists with the regression on A. The additional observation-distance projection applies specifically to D.

All eight scaling orders completed. At order 32,768 the median forward and optimizer times were 964.671 ms and 3,954.304 ms. The active optimizer peak was 8.491 GB. The empirical forward slope was 0.989. The high-order measurements used the reduced 250 MB cache limit and the original 10.5 GB watchdog.

All 125 PyTorch CPU tests passed again after the local runs. The source digest remained unchanged. The frozen R1 test has 34 entries but nine distinct input byte strings. The multiplicities are 1, 1, 1, 2, 3, 5, 5, 7 and 9. There are 52 true pairs in 25,443 eligible pairs. The scratch test has 453 true pairs in 188,666 eligible pairs and 21 distinct input byte strings.

## Termination

At the requested stop, the active L4 application terminated. The last process lines are in [processes.log](results/closure/processes.log). One A seed finished, but the remote invocation returned no score archive. Its process status cannot establish a test value. The remaining cloud comparisons are unexecuted (stopped by user). The public split audit and validation calibration records remain distinct from test predictions.

The CLI returned an empty container list. The resource report with an explicit end date included all three charge components from the final application. Their sum was USD 0.20134237. The prior eight new applications cost USD 0.24639041. Total incremental cost was USD 0.44773278. No reservation remains open. The source lock and all earlier digests remained unchanged. The cancellation report and plotting routines reside in the separate closeout directory. They have no role in training or selection.

