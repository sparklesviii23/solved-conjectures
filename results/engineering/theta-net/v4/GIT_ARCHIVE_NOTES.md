# GitHub Archive Notes (`theta-net-v4`)

`(c) 2026 Vlad-Andrei Pomirleanu`

The sealed local release passed both `./verify_release.py --replay` and `./verify_published.py` (`16/17` registered thresholds met; `RELEASE.sha256` SHA-256: `bdaf6dfab5e26170c5daff9d23b320ade8e14ed9eb402366465dcb9d559e20f6`). To keep this GitHub repository lightweight, downloaded public raw archives (`data/`), local scratch caches (`.work/`), and large binary `.npz` checkpoint/coordinate dumps are omitted from Git tracking. All source code, native Metal/C++/CUDA kernels, protocols, pre-run locks, JSON measurements, fit traces, reports, and figures are included.

**Key limitations:** Shared classical physical/range initializers dominate `M1-M4` accuracy (see the zero-correction table in [RESULTS_THETA_V4.md](RESULTS_THETA_V4.md)); `R1` recovered `0/42` contacts; 1D genomic separation exceeded the reconstructed genome's DNA-FISH correlation; `Dense`/`Pairmixer` limits reflect a guarded `8.00 GB` Metal heap; `SM75` CUDA remains unexecuted. See the [parent engineering index](../../README.md) and [Θ-Net index](../README.md) for full disclosures.
