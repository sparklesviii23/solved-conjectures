# GitHub Archive Notes (`theta-net-v3`)

`(c) 2026 Vlad-Andrei Pomirleanu`

The sealed local release verified all 378 files against `RELEASE.sha256` and passed `./verify_release.py --replay`. To keep this GitHub repository lightweight, large binary `.npz` checkpoint/ribbon/SM75 fixture blobs and local `.work/` caches are omitted from Git tracking. All source code, native Metal/C++/CUDA files, protocols, pre-run SHA-256 locks, JSON measurements, reports, and figures are included.

**Key limitations:** `v3` used a shared `10,048`-scalar transport map on generated graphs at `N > 512`; `R1` remained at `0/42` grouped hits and `65.69%` reflections; `SM75` CUDA was not executed on physical NVIDIA hardware. See the [parent engineering index](../../README.md), [Θ-Net index](../README.md), and [RESULTS_THETA_V3.md](RESULTS_THETA_V3.md) for full disclosures.
