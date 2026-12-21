# GitHub Archive Notes (`theta-tok`)

`(c) 2026 Vlad-Andrei Pomirleanu`

The sealed local release verified all 530 published files and passed all 193 replay cases. To keep this GitHub repository lightweight, downloaded raw corpora (`data/`), local caches (`.work/`, `tmp/`), and large `.npz` language-model checkpoints (`results/t2/*.npz`) are omitted from Git tracking. All source code, native Metal/C++/CUDA files, protocols, locks, JSON measurements, reports, and vector plates are included.

**Key limitations:** Universal shift equivariance is refuted on constant/periodic rings (`143/370` adversarial shifts changed cuts); `Byte BPE` beat `Θ-Tok` on all three 90-second `T2` text BPB domains; no learned model achieved exact 12-digit addition or multiplication; primary compact speech seed 13 left `1/256` labels unused; `SM75` CUDA remains unexecuted. See [RESULTS_THETA_TOK.md](RESULTS_THETA_TOK.md) and the [parent engineering index](../README.md).
