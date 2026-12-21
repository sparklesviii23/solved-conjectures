(c) 2026 Vlad-Andrei Pomirleanu

# Θ-Net v4 measurements

The experiment used 126 fits on a single Apple M4 Pro. Each entry below averages three independently initialized states. The measurements cover 17 held-out cases across seven task variants. All learned operators contain 749,760 coefficients. Charging the same shared numerical controls to every family gives 762,916 registered scalars per family.

## Main findings

The complete supervised update on 1,048,576 measured training vertices took 0.5424 s on average. Its maximum active buffer size was 42.53 MB. The Adam update changed the weights in each measured state. Every update reached all 182 parameter blocks. The corresponding held-out surface had RMSD 0.42874 and dRMSD 0.25721 in scan units.

The genome reconstruction contains 1,000,000 physical bins. Of these, 928,067 have retained contact support. Independent imaging covers 1,041 probes and 25,624 intrachromosomal probe pairs. Spearman ρ was 0.7744 and Pearson r was 0.7635. These correlations describe the measured subset. There is no experimental coordinate claim for the other loci.

On R1 the mean reflection rate was 18.63% and the mean grouped hit count was 0.00. The call-matched expectation was 0.19. R2 bond MAE was 0.006644 Å. A covalent decision can preserve local handedness while the complete shape still favors an improper alignment.

The recorded thresholds missed were R1 grouped hits.

The two dense families reached the limit of a private Metal heap. Deliberate exhaustion of physical host memory would have violated the combined guard. The portable SM75 implementation remains unexecuted on this machine.

## Registered thresholds

| Quantity | Observed | Relation | Threshold | Outcome |
| --- | --- | --- | --- | --- |
| Budget overrun count | 0 | = | 0 | Met |
| Combined peak bytes | 8,535,568,396 | <= | 9,250,000,000 | Met |
| Cross-system relative error | 1.527e-06 | < | 1.000e-05 | Met |
| Device bytes per real step | 42,532,864 | <= | 2,500,000,000 | Met |
| Independent tangent columns | 81,920 | > | 10,048 | Met |
| M1-AllAtom reflection | 0 | < | 0.2 | Met |
| M1-Polymer reflection | 0 | < | 0.2 | Met |
| Offline attempts | 0 | = | 0 | Met |
| Populated blocks | 182 | = | 182 | Met |
| R1 grouped hits | 0 | > | 0 | Missed |
| R1 reflection | 0.1862745 | < | 0.2 | Met |
| R2 bond MAE | 0.006644 | < | 0.012 | Met |
| Reference changes | 0 | = | 0 | Met |
| Rejections | 599 | >= | 325 | Met |
| Sequence identity | 0.2195122 | < | 0.3 | Met |
| Tile changes | 0 | = | 0 | Met |
| Unit checks | 2,016 | >= | 2,000 | Met |

Rates in the threshold table are fractions. A replay pass establishes agreement with the saved experiment, including its misses. The pass criterion for a scientific measurement remains the threshold in its own row.

## M1 · Cellular assemblies

The first variant uses one representative site per polymer unit. The second retains non-water heavy atoms and resolves alternate sites by occupancy. Distances are in Å. Each interface call joins different chains and has length below 8 Å. Agreement averages four strict distance bands on all reference pairs below 15 Å.

| Assembly | Sites | Family | RMSD | Agreement | Interface F1 | Bond MAE | Reflection | Clash |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1-AllAtom 4V88 | 208,282 | Dense Pairformer | Heap limit | — | — | — | — | — |
| M1-AllAtom 4V88 | 208,282 | Pairmixer | Heap limit | — | — | — | — | — |
| M1-AllAtom 4V88 | 208,282 | EGNN | 4.59833 | 0.93974 | 0.90379 | 0.022 | 0 | 0.00799 |
| M1-AllAtom 4V88 | 208,282 | EquivVec-Net | 4.59833 | 0.93962 | 0.90377 | 0.02186 | 0 | 0.00792 |
| M1-AllAtom 4V88 | 208,282 | GeoLinFormer | 4.57749 | 0.93942 | 0.90307 | 0.02184 | 0 | 0.00795 |
| M1-AllAtom 4V88 | 208,282 | Θ-Net v4 | 4.58359 | 0.93943 | 0.9033 | 0.02185 | 0 | 0.0078 |
| M1-AllAtom 7K00 | 142,090 | Dense Pairformer | Heap limit | — | — | — | — | — |
| M1-AllAtom 7K00 | 142,090 | Pairmixer | Heap limit | — | — | — | — | — |
| M1-AllAtom 7K00 | 142,090 | EGNN | 2.70818 | 0.96298 | 0.93074 | 0.01902 | 0 | 0.00291 |
| M1-AllAtom 7K00 | 142,090 | EquivVec-Net | 2.70825 | 0.96284 | 0.93069 | 0.01893 | 0 | 0.00293 |
| M1-AllAtom 7K00 | 142,090 | GeoLinFormer | 2.7033 | 0.9627 | 0.92985 | 0.01898 | 0 | 0.00292 |
| M1-AllAtom 7K00 | 142,090 | Θ-Net v4 | 2.70386 | 0.96274 | 0.93028 | 0.01899 | 0 | 0.00288 |
| M1-Polymer 7K00 | 10,133 | Dense Pairformer | Heap limit | — | — | — | — | — |
| M1-Polymer 7K00 | 10,133 | Pairmixer | 3.58689 | 0.89251 | 0.84131 | 0.14308 | 0 | 0.00546 |
| M1-Polymer 7K00 | 10,133 | EGNN | 3.61087 | 0.89654 | 0.8503 | 0.14204 | 0 | 0.00461 |
| M1-Polymer 7K00 | 10,133 | EquivVec-Net | 3.60789 | 0.89583 | 0.84936 | 0.14379 | 0 | 0.00454 |
| M1-Polymer 7K00 | 10,133 | GeoLinFormer | 3.57017 | 0.89514 | 0.84623 | 0.14265 | 0 | 0.00507 |
| M1-Polymer 7K00 | 10,133 | Θ-Net v4 | 3.56213 | 0.89667 | 0.84919 | 0.14272 | 0 | 0.00507 |

### Family separation

The split contains distinct complex families. The pairwise audit uses unique observed sequences, global alignment and the length of the longer sequence in the denominator. The first maximum includes short chains. The second includes pairs with both chains at least 30 units long. The acceptance check uses the first maximum.

| Structures | Like-type pairs | Maximum identity | Both lengths ≥ 30 |
| --- | --- | --- | --- |
| 1AON / 3WU2 | 58 | 0.11832 | 0.11832 |
| 1XCK / 3WU2 | 29 | 0.11832 | 0.11832 |
| 1AON / 7K00 | 98 | 0.20619 | 0.20619 |
| 1AON / 4V88 | 158 | 0.17526 | 0.17526 |
| 1XCK / 7K00 | 49 | 0.08588 | 0.08588 |
| 1XCK / 4V88 | 79 | 0.1145 | 0.1145 |
| 3WU2 / 7K00 | 1421 | 0.21951 | 0.21951 |
| 3WU2 / 4V88 | 2291 | 0.17518 | 0.17518 |

## M2 · Chromatin geometry

The chromosome folds use native restriction-fragment positions remapped to physical GRCh38 bins. The 1 kb and 3 kb grids are aggregations of fragment observations. The excluded genomic band spans 180 through 1,300 kb. Imaging scores use physical probe intervals. The single-chromosome test cases are disjoint from the development chromosomes. The genome case includes those development chromosomes and tests masked contacts and independent imaging within the same genome.

| Case | Loci | Family | ρ | r | Probe MAE (nm) | Loop F1 | Hits | Expected | Excess | Clash |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chr2 | 242,194 | EGNN | 0.818268 | 0.818568 | 867.471029 | 0.000853 | 1 | 0.278022 | 0.721978 | 0.248697 |
| chr2 | 242,194 | EquivVec-Net | 0.818301 | 0.818592 | 867.091573 | 0.000853 | 1 | 0.278022 | 0.721978 | 0.251056 |
| chr2 | 242,194 | GeoLinFormer | 0.818878 | 0.819595 | 850.98645 | 0.000853 | 1 | 0.278022 | 0.721978 | 0.282338 |
| chr2 | 242,194 | Θ-Net v4 | 0.819007 | 0.81965 | 855.973775 | 0.000853 | 1 | 0.278022 | 0.721978 | 0.279353 |
| chr6 | 34,162 | EGNN | 0.737743 | 0.738354 | 872.577779 | 0 | 0 | 0.230565 | -0.230565 | 0.000293 |
| chr6 | 34,162 | EquivVec-Net | 0.737697 | 0.738261 | 872.994425 | 0 | 0 | 0.230565 | -0.230565 | 0.000263 |
| chr6 | 34,162 | GeoLinFormer | 0.73697 | 0.737618 | 862.405823 | 0 | 0 | 0.230565 | -0.230565 | 0.000703 |
| chr6 | 34,162 | Θ-Net v4 | 0.738554 | 0.739201 | 868.377625 | 0 | 0 | 0.230565 | -0.230565 | 0.0004 |
| chr8 | 14,514 | EGNN | 0.793244 | 0.793554 | 763.6368 | 0 | 0 | 0.186781 | -0.186781 | 0 |
| chr8 | 14,514 | EquivVec-Net | 0.793268 | 0.793599 | 764.186991 | 0 | 0 | 0.186781 | -0.186781 | 0 |
| chr8 | 14,514 | GeoLinFormer | 0.794358 | 0.794896 | 757.771342 | 0 | 0 | 0.186781 | -0.186781 | 0 |
| chr8 | 14,514 | Θ-Net v4 | 0.796138 | 0.796537 | 766.488932 | 0 | 0 | 0.186781 | -0.186781 | 0 |
| genome | 1,000,000 | EGNN | 0.773358 | 0.762552 | 791.591451 | 6.925e-05 | 1 | 3.31481 | -2.31481 | 0.287362 |
| genome | 1,000,000 | EquivVec-Net | 0.773352 | 0.762553 | 791.493266 | 4.617e-05 | 0.666667 | 3.31481 | -2.648143 | 0.28846 |
| genome | 1,000,000 | GeoLinFormer | 0.774118 | 0.763279 | 784.435506 | 0 | 0 | 3.31481 | -3.31481 | 0.307107 |
| genome | 1,000,000 | Θ-Net v4 | 0.774382 | 0.763532 | 787.80422 | 4.617e-05 | 0.666667 | 3.31481 | -2.648143 | 0.30796 |

| Case | Supported loci | Probes | Probe pairs | True loop pixels | Calls | Eligible pixels |
| --- | --- | --- | --- | --- | --- | --- |
| chr2 | 226,021 | 80 | 3160 | 280 | 2064 | 2,077,029 |
| chr6 | 33,289 | 55 | 1485 | 231 | 1462 | 1,463,161 |
| chr8 | 14,161 | 48 | 1128 | 193 | 1204 | 1,242,399 |
| genome | 928,067 | 1041 | 25,624 | 3343 | 25,536 | 25,637,030 |

## M3 · Amorphous silicon

The coordinate reference is a published relaxed physical simulation. Nested central crops preserve the observed atomic positions. RDF error integrates absolute differences over 0–15 Å. Strain averages the longitudinal residual in each 10 Å spatial cell, then takes a population-weighted root mean square. The axial column gives the unpooled root mean square on the same long spans.

| Crop | Atoms | Family | RMSD (Å) | Bond MAE (Å) | RDF L1 (Å) | Relative RDF | Strain | Axial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 131072 | 131,072 | EGNN | 0.112551 | 0.027459 | 0.440047 | 0.034795 | 0.000278 | 0.001336 |
| 131072 | 131,072 | EquivVec-Net | 0.108897 | 0.026095 | 0.427178 | 0.033777 | 0.00027 | 0.001288 |
| 131072 | 131,072 | GeoLinFormer | 0.107815 | 0.025463 | 0.437947 | 0.034629 | 0.000272 | 0.001274 |
| 131072 | 131,072 | Θ-Net v4 | 0.107937 | 0.025503 | 0.436968 | 0.034551 | 0.000275 | 0.001277 |
| 262144 | 262,144 | EGNN | 0.110578 | 0.027163 | 0.43244 | 0.033891 | 0.000246 | 0.001077 |
| 262144 | 262,144 | EquivVec-Net | 0.1071 | 0.025811 | 0.419101 | 0.032845 | 0.000243 | 0.001041 |
| 262144 | 262,144 | GeoLinFormer | 0.106219 | 0.025201 | 0.430023 | 0.033701 | 0.000241 | 0.001029 |
| 262144 | 262,144 | Θ-Net v4 | 0.106504 | 0.02523 | 0.430066 | 0.033705 | 0.000244 | 0.001033 |
| 32768 | 32,768 | EGNN | 0.117895 | 0.027967 | 0.456646 | 0.03703 | 0.000445 | 0.002102 |
| 32768 | 32,768 | EquivVec-Net | 0.114219 | 0.0266 | 0.448422 | 0.036363 | 0.000429 | 0.002034 |
| 32768 | 32,768 | GeoLinFormer | 0.112852 | 0.02593 | 0.456344 | 0.037006 | 0.000432 | 0.002006 |
| 32768 | 32,768 | Θ-Net v4 | 0.113158 | 0.02596 | 0.454867 | 0.036886 | 0.000435 | 0.002014 |
| 4096 | 4,096 | Dense Pairformer | 0.122753 | 0.027023 | 0.546199 | 0.047836 | 0.001141 | 0.00368 |
| 4096 | 4,096 | Pairmixer | 0.122917 | 0.027027 | 0.546813 | 0.04789 | 0.00119 | 0.003697 |
| 4096 | 4,096 | EGNN | 0.127783 | 0.02937 | 0.538692 | 0.047179 | 0.001206 | 0.003844 |
| 4096 | 4,096 | EquivVec-Net | 0.123264 | 0.027905 | 0.54108 | 0.047388 | 0.001082 | 0.003685 |
| 4096 | 4,096 | GeoLinFormer | 0.122428 | 0.027182 | 0.553573 | 0.048482 | 0.001139 | 0.003674 |
| 4096 | 4,096 | Θ-Net v4 | 0.122672 | 0.027202 | 0.550871 | 0.048246 | 0.001163 | 0.00368 |

## M4 · Surface metrology

The points are original measured scan vertices. Connectivity comes from the quotient of the oriented triangle mesh. RMSD uses a proper rigid alignment. The dRMSD calculation visits every unordered pair. The angle statistic averages the dot products of oriented vertex normals with defined reference direction.

| Scan order | Vertices | Family | RMSD | dRMSD | Normal cosine | Normal sites |
| --- | --- | --- | --- | --- | --- | --- |
| 1048576 | 1,048,576 | EGNN | 0.420527 | 0.204675 | 0.952809 | 1,048,372 |
| 1048576 | 1,048,576 | EquivVec-Net | 0.420296 | 0.204677 | 0.953156 | 1,048,372 |
| 1048576 | 1,048,576 | GeoLinFormer | 0.474162 | 0.296547 | 0.94682 | 1,048,372 |
| 1048576 | 1,048,576 | Θ-Net v4 | 0.428741 | 0.257206 | 0.947152 | 1,048,372 |
| 131072 | 131,072 | EGNN | 0.465449 | 0.248076 | 0.973575 | 131,020 |
| 131072 | 131,072 | EquivVec-Net | 0.465142 | 0.248077 | 0.973621 | 131,020 |
| 131072 | 131,072 | GeoLinFormer | 0.666003 | 0.437252 | 0.970359 | 131,020 |
| 131072 | 131,072 | Θ-Net v4 | 0.544335 | 0.350153 | 0.971233 | 131,020 |
| 32768 | 32,768 | EGNN | 0.574392 | 0.374574 | 0.979002 | 32,740 |
| 32768 | 32,768 | EquivVec-Net | 0.573797 | 0.374226 | 0.978912 | 32,740 |
| 32768 | 32,768 | GeoLinFormer | 1.279655 | 0.829055 | 0.974602 | 32,740 |
| 32768 | 32,768 | Θ-Net v4 | 0.952034 | 0.635332 | 0.976314 | 32,740 |
| 524288 | 524,288 | EGNN | 0.431046 | 0.212412 | 0.960354 | 524,193 |
| 524288 | 524,288 | EquivVec-Net | 0.430802 | 0.212429 | 0.960477 | 524,193 |
| 524288 | 524,288 | GeoLinFormer | 0.481299 | 0.301576 | 0.956879 | 524,193 |
| 524288 | 524,288 | Θ-Net v4 | 0.431628 | 0.256937 | 0.957219 | 524,193 |

### Full supervised update on the training scan

Every measured update begins at a selected fitted state and uses a fresh Adam state. Each diagnostic update is discarded after measurement. The step clock includes the full gradient and optimizer. The inclusive clock also includes the observed graph preparation, label alignment, view construction and state allocation. The raw archive decoder runs separately.

| Family | Step (s) | Sample SD (s) | Inclusive (s) | Peak active (GB) | Combined high water (GB) |
| --- | --- | --- | --- | --- | --- |
| EGNN | 2.76491 | 0.08556 | 6.01458 | 0.69025 | 3.10619 |
| EquivVec-Net | 3.11671 | 0.02794 | 6.34422 | 0.78147 | 3.17353 |
| GeoLinFormer | 3.17916 | 0.04591 | 6.86247 | 0.60135 | 3.17353 |
| Θ-Net v4 | 0.54244 | 0.01821 | 3.60168 | 0.04253 | 2.22688 |

Native active storage counts the two 16 MiB arenas, weights, gradients and rotated coefficients. Array computations use the peak active allocator counter. The separate process limit charges resident high water, the native reservation, active arrays and their cache. Unified pages can be counted twice. The reported process peaks are conservative.

### Measured allocation boundary

| Family | Largest completed order | First failed order | Bytes per pair | Heap cap (bytes) |
| --- | --- | --- | --- | --- |
| Dense Pairformer | 7904 | 7905 | 128 | 7,999,995,904 |
| Pairmixer | 11176 | 11177 | 64 | 7,999,995,904 |

The combined guard leaves a fixed 1.25 GB for the host, cache and auxiliary buffers. The remaining 8.00 GB, rounded down to the device page size, defines a reproducible private heap. These are allocation limits under the registered memory policy. The 24 GB machine could support other limits under a different policy.

Both pair tables must coexist. Their leading dimensions round up to multiples of eight. At the first failed order the Metal heap refused the second allocation. Each larger order is explicitly censored in the case records. Timing and score tables omit unavailable measurements.

## R1 and R2 · Continuity

An R1 hit has separation of at least 12 symbols and distance below 8 Å. Identical observed inputs share one prediction. A pair is positive if it is positive in any reference for that input. Hit counts and call-matched expectations average the three complete grouped evaluations.

| Family | R1 RMSD | Reflection | Hits | Calls | Expected | Micro-F1 | R2 RMSD | R2 bond MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense Pairformer | 14.592578 | 0.196078 | 0 | 136.666667 | 0.23628 | 0 | 1.3025 | 0.006644 |
| Pairmixer | 14.613447 | 0.196078 | 0 | 140.666667 | 0.23059 | 0 | 1.2998 | 0.006644 |
| EGNN | 14.456608 | 0.176471 | 0 | 137.666667 | 0.233764 | 0 | 1.34085 | 0.006646 |
| EquivVec-Net | 14.466953 | 0.176471 | 0 | 134 | 0.225775 | 0 | 1.34153 | 0.006646 |
| GeoLinFormer | 14.594316 | 0.196078 | 0 | 136.666667 | 0.227272 | 0 | 1.29954 | 0.006645 |
| Θ-Net v4 | 14.558305 | 0.186275 | 0 | 125.333333 | 0.185831 | 0 | 1.32761 | 0.006644 |

### Individual states

| Task | Seed | RMSD | Reflection | Hits | Calls | Expected | Micro-F1 | Bond MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 13 | 14.465048 | 0.176471 | 0 | 124 | 0.182184 | 0 | 0.287041 |
| R1 | 29 | 14.574427 | 0.205882 | 0 | 125 | 0.177696 | 0 | 0.285927 |
| R1 | 53 | 14.635438 | 0.176471 | 0 | 127 | 0.197614 | 0 | 0.285293 |
| R2 | 13 | 1.327536 | 0.508 | — | — | — | — | 0.006644 |
| R2 | 29 | 1.324537 | 0.508 | — | — | — | — | 0.006644 |
| R2 | 53 | 1.330751 | 0.508 | — | — | — | — | 0.006644 |

## Contribution of the fitted correction

The zero-correction column uses the shared physical initializer and complete geometric readout with every learned displacement set to zero. The fitted column averages three Θ-Net v4 states. A negative change favors the fit on RMSD and bond error. A positive change favors the fit on rank correlation or F1. The archives contain all three unaligned point sets and their site indices.

| Case and coordinates | Statistic | Zero correction | Fitted | Change |
| --- | --- | --- | --- | --- |
| [M1-AllAtom/4V88](results/coordinates/M1-AllAtom/4V88.npz) | rmsd | 4.5998426 | 4.5835877 | -0.0162549 |
| [M1-AllAtom/7K00](results/coordinates/M1-AllAtom/7K00.npz) | rmsd | 2.7094305 | 2.7038587 | -0.0055718 |
| [M1-Polymer/7K00](results/coordinates/M1-Polymer/7K00.npz) | rmsd | 3.6233166 | 3.5621263 | -0.0611903 |
| [M2/chr2](results/coordinates/M2/chr2.npz) | rho | 0.8174717 | 0.8190068 | +0.0015351 |
| [M2/chr2](results/coordinates/M2/chr2.npz) | loop_f1 | 0 | 0.0008532 | +0.0008532 |
| [M2/chr6](results/coordinates/M2/chr6.npz) | rho | 0.7364037 | 0.7385535 | +0.0021498 |
| [M2/chr6](results/coordinates/M2/chr6.npz) | loop_f1 | 0.0011813 | 0 | -0.0011813 |
| [M2/chr8](results/coordinates/M2/chr8.npz) | rho | 0.7912635 | 0.7961381 | +0.0048746 |
| [M2/chr8](results/coordinates/M2/chr8.npz) | loop_f1 | 0 | 0 | +0.0000000 |
| [M2/genome](results/coordinates/M2/genome.npz) | rho | 0.7722967 | 0.7743823 | +0.0020856 |
| [M2/genome](results/coordinates/M2/genome.npz) | loop_f1 | 0.0001385 | 4.617e-05 | -0.0000923 |
| [M3/131072](results/coordinates/M3/131072.npz) | rmsd | 0.1080602 | 0.1079368 | -0.0001233 |
| [M3/262144](results/coordinates/M3/262144.npz) | rmsd | 0.1062548 | 0.1065037 | +0.0002489 |
| [M3/32768](results/coordinates/M3/32768.npz) | rmsd | 0.1133774 | 0.1131581 | -0.0002193 |
| [M3/4096](results/coordinates/M3/4096.npz) | rmsd | 0.1223307 | 0.1226723 | +0.0003416 |
| [M4/1048576](results/coordinates/M4/1048576.npz) | rmsd | 0.4219514 | 0.4287413 | +0.0067899 |
| [M4/131072](results/coordinates/M4/131072.npz) | rmsd | 0.466121 | 0.544335 | +0.0782140 |
| [M4/32768](results/coordinates/M4/32768.npz) | rmsd | 0.5709894 | 0.9520335 | +0.3810441 |
| [M4/524288](results/coordinates/M4/524288.npz) | rmsd | 0.4322344 | 0.4316281 | -0.0006063 |
| [R1/continuity](results/coordinates/R1/continuity.npz) | rmsd | 14.5906961 | 14.5583045 | -0.0323915 |
| [R1/continuity](results/coordinates/R1/continuity.npz) | f1 | 0 | 0 | +0.0000000 |
| [R2/continuity](results/coordinates/R2/continuity.npz) | rmsd | 1.3826005 | 1.327608 | -0.0549925 |
| [R2/continuity](results/coordinates/R2/continuity.npz) | bond_mae | 0.0066484 | 0.006644 | -0.0000044 |

## Paired removal of geometric terms

Each row uses the same three coefficient files. The reported change is the ablated value minus the complete value. Lower RMSD and reflection are preferable. Higher contact F1 and Spearman ρ are preferable. Covalent removal applies to tasks with a signed covalent decision.

| Case | Statistic | Complete | No local pivots | No signed jump | No chirality |
| --- | --- | --- | --- | --- | --- |
| M1-AllAtom/4V88 | rmsd | 4.583588 | +0.001921 | +0.000093 | +0.000000 |
| M1-AllAtom/4V88 | reflected | 0 | +0.000000 | +0.000000 | +0.000000 |
| M1-AllAtom/7K00 | rmsd | 2.703859 | -0.000610 | -0.000090 | +73.437416 |
| M1-AllAtom/7K00 | reflected | 0 | +0.000000 | +0.000000 | +1.000000 |
| M1-Polymer/7K00 | rmsd | 3.562126 | +0.000974 | +0.000263 | +0.000000 |
| M1-Polymer/7K00 | reflected | 0 | +0.000000 | +0.000000 | +0.000000 |
| M2/chr2 | rho | 0.819007 | +0.000051 | -0.000012 | — |
| M2/chr2 | loop_f1 | 0.000853 | +0.000000 | +0.000000 | — |
| M2/chr6 | rho | 0.738554 | +0.000092 | -0.000075 | — |
| M2/chr6 | loop_f1 | 0 | +0.000000 | +0.000000 | — |
| M2/chr8 | rho | 0.796138 | +0.000282 | -0.000021 | — |
| M2/chr8 | loop_f1 | 0 | +0.000000 | +0.000000 | — |
| M2/genome | rho | 0.774382 | +0.000047 | +0.000006 | — |
| M2/genome | loop_f1 | 4.617e-05 | +0.000023 | +0.000023 | — |
| M3/131072 | rmsd | 0.107937 | +0.000023 | -0.000023 | — |
| M3/262144 | rmsd | 0.106504 | +0.000004 | -0.000015 | — |
| M3/32768 | rmsd | 0.113158 | -0.000004 | -0.000019 | — |
| M3/4096 | rmsd | 0.122672 | +0.000005 | +0.000002 | — |
| M4/1048576 | rmsd | 0.428741 | -0.000551 | +0.000500 | — |
| M4/131072 | rmsd | 0.544335 | -0.000396 | +0.001534 | — |
| M4/32768 | rmsd | 0.952034 | +0.004975 | +0.003403 | — |
| M4/524288 | rmsd | 0.431628 | +0.001270 | +0.000543 | — |
| R1/continuity | rmsd | 14.558305 | -0.052894 | -0.029251 | +0.584501 |
| R1/continuity | reflected | 0.186275 | -0.009804 | -0.009804 | +0.078431 |
| R1/continuity | f1 | 0 | +0.000000 | +0.000000 | +0.000000 |
| R2/continuity | rmsd | 1.327608 | +0.000440 | +0.000022 | — |

## Forward times

Seconds per complete case. Preparation starts with decoded observations. It includes the geometric initializer, site and sparse inputs, family-specific views, learned operator and final refinement. Scoring and disk access are outside the clock. The operator column isolates the learned map. Each entry averages three states.

| Case | Family | Inputs (s) | Operator (s) | End to end (s) | Sample SD (s) |
| --- | --- | --- | --- | --- | --- |
| M1-AllAtom/4V88 | EGNN | 1.02654 | 0.18692 | 1.32195 | 0.01036 |
| M1-AllAtom/4V88 | EquivVec-Net | 1.02595 | 0.22318 | 1.35911 | 0.01585 |
| M1-AllAtom/4V88 | GeoLinFormer | 1.07396 | 0.20619 | 1.38903 | 0.00696 |
| M1-AllAtom/4V88 | Θ-Net v4 | 1.06804 | 0.03694 | 1.2126 | 0.00675 |
| M1-AllAtom/7K00 | EGNN | 0.657 | 0.13408 | 0.86319 | 0.00866 |
| M1-AllAtom/7K00 | EquivVec-Net | 0.65746 | 0.15382 | 0.88441 | 0.00677 |
| M1-AllAtom/7K00 | GeoLinFormer | 0.69106 | 0.14802 | 0.91321 | 0.00796 |
| M1-AllAtom/7K00 | Θ-Net v4 | 0.68621 | 0.02918 | 0.78773 | 0.01212 |
| M1-Polymer/7K00 | Pairmixer | 0.24155 | 0.55647 | 0.80713 | 0.04631 |
| M1-Polymer/7K00 | EGNN | 0.24272 | 0.01219 | 0.26352 | 0.00059 |
| M1-Polymer/7K00 | EquivVec-Net | 0.24272 | 0.01256 | 0.26396 | 0.0013 |
| M1-Polymer/7K00 | GeoLinFormer | 0.24478 | 0.01209 | 0.26549 | 0.00096 |
| M1-Polymer/7K00 | Θ-Net v4 | 0.24509 | 0.00278 | 0.25649 | 0.00116 |
| M2/chr2 | EGNN | 2.96449 | 0.22313 | 3.55379 | 0.01005 |
| M2/chr2 | EquivVec-Net | 2.9643 | 0.25072 | 3.59193 | 0.00884 |
| M2/chr2 | GeoLinFormer | 3.02395 | 0.25108 | 3.6614 | 0.01317 |
| M2/chr2 | Θ-Net v4 | 3.00652 | 0.04487 | 3.4424 | 0.00227 |
| M2/chr6 | EGNN | 0.12057 | 0.03929 | 0.20774 | 0.00851 |
| M2/chr6 | EquivVec-Net | 0.12059 | 0.03913 | 0.20534 | 0.00183 |
| M2/chr6 | GeoLinFormer | 0.12924 | 0.03866 | 0.21399 | 0.00194 |
| M2/chr6 | Θ-Net v4 | 0.12517 | 0.00752 | 0.17878 | 0.00484 |
| M2/chr8 | EGNN | 0.04252 | 0.01944 | 0.10502 | 0.00662 |
| M2/chr8 | EquivVec-Net | 0.04309 | 0.01741 | 0.1038 | 0.00044 |
| M2/chr8 | GeoLinFormer | 0.04537 | 0.01704 | 0.10604 | 0.00052 |
| M2/chr8 | Θ-Net v4 | 0.04613 | 0.00672 | 0.0965 | 0.00313 |
| M2/genome | EGNN | 4.87065 | 0.84907 | 7.49202 | 0.04875 |
| M2/genome | EquivVec-Net | 4.86928 | 1.00428 | 7.68674 | 0.03567 |
| M2/genome | GeoLinFormer | 5.13653 | 0.99564 | 7.94526 | 0.06747 |
| M2/genome | Θ-Net v4 | 4.9989 | 0.13714 | 7.01942 | 0.05803 |
| M3/131072 | EGNN | 0.07914 | 0.11878 | 0.2032 | 0.00667 |
| M3/131072 | EquivVec-Net | 0.07893 | 0.1342 | 0.21833 | 0.00176 |
| M3/131072 | GeoLinFormer | 0.10687 | 0.12786 | 0.2401 | 0.00228 |
| M3/131072 | Θ-Net v4 | 0.10441 | 0.01803 | 0.12802 | 0.00291 |
| M3/262144 | EGNN | 0.1732 | 0.22877 | 0.41207 | 0.00942 |
| M3/262144 | EquivVec-Net | 0.17216 | 0.26182 | 0.44436 | 0.00559 |
| M3/262144 | GeoLinFormer | 0.23142 | 0.25036 | 0.49189 | 0.0014 |
| M3/262144 | Θ-Net v4 | 0.21707 | 0.03266 | 0.25997 | 0.00226 |
| M3/32768 | EGNN | 0.0215 | 0.0372 | 0.06031 | 0.00493 |
| M3/32768 | EquivVec-Net | 0.02145 | 0.03637 | 0.0594 | 0.00031 |
| M3/32768 | GeoLinFormer | 0.02787 | 0.03465 | 0.06424 | 0.00035 |
| M3/32768 | Θ-Net v4 | 0.02792 | 0.00497 | 0.03459 | 0.00087 |
| M3/4096 | Dense Pairformer | 0.00346 | 2.76407 | 2.76791 | 0.11278 |
| M3/4096 | Pairmixer | 0.00347 | 0.05805 | 0.06188 | 0.00108 |
| M3/4096 | EGNN | 0.00396 | 0.00519 | 0.00946 | 0.00064 |
| M3/4096 | EquivVec-Net | 0.00398 | 0.0055 | 0.00981 | 0.00032 |
| M3/4096 | GeoLinFormer | 0.00519 | 0.0051 | 0.01062 | 0.00039 |
| M3/4096 | Θ-Net v4 | 0.00581 | 0.0016 | 0.00775 | 0.00054 |
| M4/1048576 | EGNN | 2.00221 | 1.06795 | 4.26425 | 0.09048 |
| M4/1048576 | EquivVec-Net | 2.00194 | 1.21507 | 4.36567 | 0.00457 |
| M4/1048576 | GeoLinFormer | 2.39901 | 1.18205 | 4.7116 | 0.04213 |
| M4/1048576 | Θ-Net v4 | 2.17716 | 0.13018 | 3.4495 | 0.04469 |
| M4/131072 | EGNN | 0.28132 | 0.12661 | 0.53404 | 0.00531 |
| M4/131072 | EquivVec-Net | 0.28152 | 0.14572 | 0.55316 | 0.00534 |
| M4/131072 | GeoLinFormer | 0.31426 | 0.1397 | 0.57769 | 0.00479 |
| M4/131072 | Θ-Net v4 | 0.3073 | 0.01614 | 0.449 | 0.00095 |
| M4/32768 | EGNN | 0.1135 | 0.03449 | 0.17851 | 0.00033 |
| M4/32768 | EquivVec-Net | 0.11318 | 0.0389 | 0.18301 | 0.00127 |
| M4/32768 | GeoLinFormer | 0.12057 | 0.04104 | 0.2002 | 0.01816 |
| M4/32768 | Θ-Net v4 | 0.11977 | 0.00496 | 0.15461 | 0.00135 |
| M4/524288 | EGNN | 0.99672 | 0.52259 | 2.06503 | 0.03343 |
| M4/524288 | EquivVec-Net | 0.99949 | 0.6046 | 2.16058 | 0.02999 |
| M4/524288 | GeoLinFormer | 1.16513 | 0.57412 | 2.27973 | 0.01053 |
| M4/524288 | Θ-Net v4 | 1.09556 | 0.06381 | 1.73453 | 0.02649 |

## Verification and scope

The numerical tangent rank lower bound is 81,920 at 32,768 sites. This calculation covers the last twenty routed blocks. A nonzero gradient in each block is a separate observation. Neither result establishes full column rank of the complete coefficient vector.

The arithmetic checks used 2,016 cases across three backends, 599 distinct corruption tests and two states separated by 160 updates. See [the qualification record](results/phase1/qualification.json) for the phase-specific spectra, residual trace, direct stress evaluations, tile witnesses and memory receipts.

The collection is small at the level of physical sources. Multiple orders of the same scan and atomic configuration are correlated. The three seeds measure optimization variability. No population-level inference follows from these three fits alone.

The complete case records retain all seed measurements, state checksums, censored orders and coordinate digests. The [machine-readable aggregate](results/theta_v4_measurements.json) gives standard deviations for each scalar outcome.
