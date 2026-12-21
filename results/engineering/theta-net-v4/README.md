(c) 2026 Vlad-Andrei Pomirleanu

# Θ-Net v4

A single geometric operator maps observed site and pair descriptors to per-site coordinate corrections. The operator uses the same parameter layout for a 16-site molecular graph and a surface with 1,048,576 vertices. The release includes the observation rules, a numerical qualification, selected coefficients, evaluation records and publication figures.

The work concerns passive structural metrology. All methods use public structural records or measured physical scans. The amorphous silicon reference comes from a published physical simulation. No analytic curve supplies an accuracy target.

## Main measurements

The registered checks met 16 of 17 thresholds. The missed threshold was R1 contact recovery. Across the three states, none of 376 grouped calls recovered a measured positive. Mean R1 reflection was 18.63%. The [group analysis](research.md) shows how the result changes when a small number of repeated chains dominate the sample.

A complete supervised update at 1,048,576 measured training vertices took 0.5424 s on average and 3.6017 s including preparation. Peak active device storage was 42.53 MB. The combined reading reached 2.227 GB. On the separate held-out surface, reconstruction took 3.4495 s with RMSD 0.42874 in scan units. EquivVec-Net had the lowest RMSD at this order.

The million-locus reconstruction gave a rank correlation of 0.7744 with 25,624 measured probe distances. An additional check using genomic separation alone gave 0.8489 on those same pairs. The [research notes](research.md) report both the unadjusted and partial correlations, including the limits of the imaging comparison.

## Read the results

Start with [the measurement tables](RESULTS_THETA_V4.md). Read [the mathematics](MATHEMATICS_THETA_V4.md) for the numerical conventions and the limits of the certificates. [Research notes](research.md) describe the design decisions. [The handoff](handoff.md) lists the artifacts, local requirements and steps for an independent check.

| Plate | Light vector file | Light raster | Dark raster |
| --- | --- | --- | --- |
| Scale and accuracy | [PDF](figures/fig1_measured_frontier_light.pdf) | [PNG](figures/fig1_measured_frontier_light.png) | [PNG](figures/fig1_measured_frontier_dark.png) |
| Assembly and chromatin | [PDF](figures/fig2_assembly_and_chromatin_light.pdf) | [PNG](figures/fig2_assembly_and_chromatin_light.png) | [PNG](figures/fig2_assembly_and_chromatin_dark.png) |
| Atomic and surface geometry | [PDF](figures/fig3_solid_surface_chirality_light.pdf) | [PNG](figures/fig3_solid_surface_chirality_light.png) | [PNG](figures/fig3_solid_surface_chirality_dark.png) |
| Tangent rank and parity | [PDF](figures/fig4_tangent_and_parity_light.pdf) | [PNG](figures/fig4_tangent_and_parity_light.png) | [PNG](figures/fig4_tangent_and_parity_dark.png) |

## Verify the published experiment

Run the following command at the root of the local release on the recorded Apple M4 Pro.

~~~sh
./verify_release.py --replay
~~~

The command checks the byte inventories and the source enrollment. It loads the selected coefficients for every family and seed. It repeats the million-site supervised updates on private copies, reconstructs the held-out coordinates and recomputes the scores. It checks the derived tables, graphics and historical inventories. It reports failure if a deterministic result differs. It does not refit a wall-clock trajectory. A successful replay can include missed scientific thresholds.

For a shorter integrity check, run the following command.

~~~sh
./verify_published.py
~~~

This command checks the stored records and all byte inventories. It does not repeat inference. Both checks use a local execution boundary. Network connections are disabled before numerical imports. Temporary compilation products remain under `.work/`.

## Local environment

The published execution uses Apple Silicon, macOS, the Metal compiler at runtime, Clang with C++20, Accelerate, zlib, a local Python 3.12 environment and Poppler. Numerical dependencies include NumPy, SciPy, MLX, PyTorch, Gemmi and Biopython. The graphics path uses ReportLab, Pillow and the installed Helvetica Neue collection. The bootstrap selects the existing read-only Python environment in the adjacent second release. The historical trees and the two earlier continuity archives must remain available at their recorded relative locations.

The volume must retain at least 6 GiB free. The local workspace, including raw files, figures, selected states and temporary data, has a 2.20 GB ceiling. The compressed scientific cache has a 900 MB ceiling. The memory guard combines peak resident bytes, active device storage and cache. It stops at 9.25 GB. The guard deliberately charges shared pages on both sides when applicable. All displayed GB values are decimal. GiB and MiB denote powers of two.

## What was measured

| Task | Observed geometry | Independent check |
| --- | --- | --- |
| M1-Polymer | Sequence, chain connectivity and noisy sparse distance restraints | Proper RMSD, agreement, interface contacts, bonds and clashes |
| M1-AllAtom | Heavy-atom topology, unit templates and sparse range measurements | Same measurements on complete assemblies |
| M2 | Masked IMR90 contact graph, insulation and compartment contrast | Probe distances and held-out loop pixels |
| M3 | Bond graph and a perturbed physical configuration | Relaxed coordinates, radial distribution and longitudinal strain |
| M4 | Oriented mesh, edge lengths, bending and 16 noisy chord ranges per vertex | Held-out scan, all-pair distance error and normals |
| R1 | Four-symbol sequence | Proper alignment, grouped long-range contacts and reflection |
| R2 | Molecular graph observables | Proper alignment and bond length error |

Each family has 749,760 trainable coefficients. The common numerical controls and the exact literal census appear in [the registration](protocol/criteria.json). The six implementations share a geometric initializer and a final restraint correction. The learned operators differ. Dense storage limits are measured with a dedicated heap. An order above that capacity has no accuracy score for the corresponding family.

The test coordinates remain separate from the reconstruction function. A stipulated measurement can depend on the physical reference. Examples include a noisy range or a mesh edge length. The scrambling test begins after these observations have been acquired. It preserves all measurements and changes the retained reference only.

## Inspect a reconstruction

Every case has a coordinate archive in [results/coordinates](results/coordinates). The three real arrays `x13`, `x29` and `x53` contain the full unaligned reconstructions for the registered states. The table on the contribution of the fitted correction links each archive. The reference coordinates used to compute errors are separate.

The following example reads one million measured surface vertices without loading the other states.

~~~python
import numpy as np

with np.load("results/coordinates/M4/1048576.npz", allow_pickle=False) as data:
    xyz = data["x13"]
    source_rows = data["source_index"]
    assert xyz.shape == (1048576, 3)
    assert np.isfinite(xyz).all()
~~~

See [the handoff](handoff.md) for units, row correspondence and the representation of grouped chains.

## Scope of the evidence

The rank calculation supplies a lower bound for the complete tangent map. It also measures sensitivity in each parameter block. The experiment has few distinct physical sources. Repeated graph sizes and random seeds do not increase the number of independent sources. The chromatin scores refer only to measured probe pairs. The whole-genome calculation includes development chromosomes and uses the same prespecified contact mask.

The [SM75 kernel](src/theta4/cuda_sm75.cu) and [portable check](verify_rtx2060.py) are supplied for a separate CUDA machine. They were unexecuted on Apple hardware. No NVIDIA timing, parity or memory result is inferred from an Apple measurement.

The authorship notice applies to this implementation and its derived records. Original repository data retain their source attribution and distribution terms. See [the file-level source register](protocol/sources.json) and [the data fingerprints](protocol/data_manifest.sha256).
