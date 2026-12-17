### EXP 6: partition scaling

| family | order | N | far | near max | near mean | tree blocks | C_sp | A_H B^T s | H x H flops |
|---|---|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 256 | 0.250 | 4 | 3.00 | 52 | 8 | 0.002 | 2.47e+07 |
| A_outerplanar | linear_1d | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.002 | 2.78e+07 |
| A_outerplanar | dual_tree | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.002 | 2.78e+07 |
| A_outerplanar | planar_2d_spectral | 512 | 0.438 | 8 | 4.50 | 172 | 16 | 0.008 | 1.49e+08 |
| A_outerplanar | linear_1d | 512 | 0.562 | 5 | 3.50 | 136 | 7 | 0.008 | 9.32e+07 |
| A_outerplanar | dual_tree | 512 | 0.562 | 5 | 3.50 | 136 | 7 | 0.008 | 9.32e+07 |
| A_outerplanar | planar_2d_spectral | 1024 | 0.695 | 10 | 4.88 | 412 | 13 | 0.040 | 5.01e+08 |
| A_outerplanar | linear_1d | 1024 | 0.773 | 7 | 3.62 | 316 | 9 | 0.032 | 3.28e+08 |
| A_outerplanar | dual_tree | 1024 | 0.773 | 7 | 3.62 | 316 | 9 | 0.031 | 3.28e+08 |
| A_outerplanar | planar_2d_spectral | 2048 | 0.797 | 17 | 6.50 | 1072 | 30 | 0.131 | 1.99e+09 |
| A_outerplanar | linear_1d | 2048 | 0.871 | 8 | 4.12 | 736 | 12 | 0.109 | 1.11e+09 |
| A_outerplanar | dual_tree | 2048 | 0.871 | 8 | 4.12 | 736 | 12 | 0.109 | 1.11e+09 |
| A_outerplanar | planar_2d_spectral | 4096 | 0.856 | 35 | 9.22 | 3010 | 66 | 0.671 | 9.48e+09 |
| A_outerplanar | linear_1d | 4096 | 0.933 | 10 | 4.31 | 1576 | 17 | 0.388 | 3.07e+09 |
| A_outerplanar | dual_tree | 4096 | 0.933 | 10 | 4.31 | 1576 | 17 | 0.424 | 3.07e+09 |
| A_outerplanar | planar_2d_spectral | 8192 | 0.915 | 82 | 10.83 | 7084 | 163 | 6.627 | nan |
| A_outerplanar | linear_1d | 8192 | 0.968 | 10 | 4.14 | 3082 | 14 | 1.720 | nan |
| A_outerplanar | dual_tree | 8192 | 0.968 | 10 | 4.14 | 3082 | 14 | 1.674 | nan |
| B_genus2 | planar_2d_spectral | 256 | 0.000 | 4 | 4.00 | 64 | 8 | 0.001 | 3.4e+07 |
| B_genus2 | linear_1d | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.003 | 2.78e+07 |
| B_genus2 | dual_tree | 256 | 0.125 | 4 | 3.50 | 58 | 7 | 0.003 | 2.78e+07 |
| B_genus2 | planar_2d_spectral | 512 | 0.344 | 8 | 5.25 | 190 | 12 | 0.010 | 1.66e+08 |
| B_genus2 | linear_1d | 512 | 0.500 | 6 | 4.00 | 154 | 9 | 0.009 | 1.15e+08 |
| B_genus2 | dual_tree | 512 | 0.500 | 6 | 4.00 | 154 | 9 | 0.010 | 1.15e+08 |
| B_genus2 | planar_2d_spectral | 1024 | 0.578 | 14 | 6.75 | 532 | 26 | 0.049 | 7.96e+08 |
| B_genus2 | linear_1d | 1024 | 0.758 | 7 | 3.88 | 346 | 9 | 0.044 | 3.81e+08 |
| B_genus2 | dual_tree | 1024 | 0.758 | 7 | 3.88 | 346 | 9 | 0.042 | 3.81e+08 |
| B_genus2 | planar_2d_spectral | 2048 | 0.691 | 22 | 9.88 | 1528 | 40 | 0.187 | 3.68e+09 |
| B_genus2 | linear_1d | 2048 | 0.867 | 8 | 4.25 | 766 | 12 | 0.103 | 1.2e+09 |
| B_genus2 | dual_tree | 2048 | 0.867 | 8 | 4.25 | 766 | 12 | 0.120 | 1.2e+09 |
| B_genus2 | planar_2d_spectral | 4096 | 0.848 | 53 | 9.72 | 3286 | 93 | 0.764 | 1.19e+10 |
| B_genus2 | linear_1d | 4096 | 0.932 | 10 | 4.38 | 1624 | 17 | 0.458 | 3.31e+09 |
| B_genus2 | dual_tree | 4096 | 0.932 | 10 | 4.38 | 1624 | 17 | 0.469 | 3.31e+09 |
| B_genus2 | planar_2d_spectral | 8192 | 0.910 | 51 | 11.52 | 8014 | 87 | 8.122 | nan |
| B_genus2 | linear_1d | 8192 | 0.967 | 10 | 4.19 | 3154 | 14 | 1.702 | nan |
| B_genus2 | dual_tree | 8192 | 0.967 | 10 | 4.19 | 3154 | 14 | 1.599 | nan |

| family / order | A_H B^T slope 512-8192 | 2048-8192 | H x H op-count slope 512-4096 | block-count slope |
|---|---|---|---|---|
| A_outerplanar/planar_2d_spectral | 2.35 | 2.83 | 2.00 | 1.36 |
| A_outerplanar/linear_1d | 1.92 | 1.99 | 1.69 | 1.13 |
| A_outerplanar/dual_tree | 1.91 | 1.97 | 1.69 | 1.13 |
| B_genus2/planar_2d_spectral | 2.33 | 2.72 | 2.07 | 1.34 |
| B_genus2/linear_1d | 1.84 | 2.02 | 1.62 | 1.09 |
| B_genus2/dual_tree | 1.83 | 1.87 | 1.62 | 1.09 |

**Accuracy at N = 1024 (b = 64, eta = 1), relative Frobenius error**

| family | layout | N_pad | far | near max/mean | r=4 | r=8 | r=16 |
|---|---|---|---|---|---|---|---|
| A_outerplanar | planar_2d_spectral | 1024 | 0.695 | 10/4.88 | 2.6e-03 | 7.3e-04 | 3.5e-04 |
| A_outerplanar | linear_1d | 1024 | 0.773 | 7/3.62 | 1.5e-02 | 4.7e-03 | 1.1e-03 |
| A_outerplanar | dual_tree | 1024 | 0.773 | 7/3.62 | 1.5e-02 | 4.7e-03 | 1.1e-03 |
| A_outerplanar | dual_tree_fill0.75 | 1408 | 0.785 | 7/4.73 | 9.0e-03 | 1.8e-03 | 4.3e-04 |
| B_genus1 | planar_2d_spectral | 1024 | 0.617 | 16/6.12 | 2.2e-03 | 5.6e-04 | 3.3e-04 |
| B_genus1 | linear_1d | 1024 | 0.766 | 7/3.75 | 3.8e-02 | 6.2e-03 | 1.1e-03 |
| B_genus1 | dual_tree | 1024 | 0.766 | 7/3.75 | 3.8e-02 | 6.2e-03 | 1.1e-03 |
| B_genus1 | dual_tree_fill0.75 | 1408 | 0.781 | 7/4.82 | 1.8e-02 | 1.8e-03 | 4.9e-04 |

### EXP 5: 48-block drift vs the PyTorch float32 dense stack (N = 512, C = 128)

| family | order | far | r | dtype | block 1 | 12 | 24 | 36 | 48 |
|---|---|---|---|---|---|---|---|---|---|
| A_outerplanar | dual_tree | 0.76 | 8 | fp32 | 2.23e-02 | 4.24e-02 | 4.86e-02 | 5.41e-02 | 5.46e-02 |
| A_outerplanar | dual_tree | 0.76 | 16 | fp32 | 6.00e-03 | 1.13e-02 | 1.27e-02 | 1.36e-02 | 1.35e-02 |
| A_outerplanar | dual_tree | 0.76 | 32 | fp32 | 1.23e-07 | 2.88e-07 | 3.15e-07 | 3.35e-07 | 3.38e-07 |
| A_outerplanar | dual_tree | 0.76 | 16 | fp16 | 6.04e-03 | 1.16e-02 | 1.32e-02 | 1.41e-02 | 1.41e-02 |
| B_genus1 | dual_tree | 0.75 | 8 | fp32 | 2.11e-02 | 3.91e-02 | 4.30e-02 | 4.57e-02 | 4.57e-02 |
| B_genus1 | dual_tree | 0.75 | 16 | fp32 | 5.97e-03 | 1.13e-02 | 1.26e-02 | 1.33e-02 | 1.32e-02 |
| B_genus1 | dual_tree | 0.75 | 32 | fp32 | 1.25e-07 | 2.92e-07 | 3.13e-07 | 3.33e-07 | 3.38e-07 |
| B_genus1 | dual_tree | 0.75 | 16 | fp16 | 6.01e-03 | 1.15e-02 | 1.30e-02 | 1.40e-02 | 1.40e-02 |
| C_delaunay | planar_2d_spectral | 0.33 | 8 | fp32 | 8.46e-03 | 1.53e-02 | 1.54e-02 | 1.59e-02 | 1.73e-02 |
| C_delaunay | planar_2d_spectral | 0.33 | 16 | fp32 | 3.43e-03 | 6.63e-03 | 6.63e-03 | 6.80e-03 | 7.39e-03 |
| C_delaunay | planar_2d_spectral | 0.33 | 32 | fp32 | 1.64e-07 | 3.54e-07 | 3.69e-07 | 3.90e-07 | 4.21e-07 |
| C_delaunay | planar_2d_spectral | 0.33 | 16 | fp16 | 3.46e-03 | 6.80e-03 | 6.92e-03 | 7.21e-03 | 7.98e-03 |

### EXP 5: one full block (C = 128, family A, dual-tree order)

**fp32, b = 64**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense r=0 ms | 10 | 57 | 261 | 1,438 | skipped | skipped |
| v1_flat_h2 r=8 ms | 46 (0.22x) | 162 (0.35x) | 580 (0.45x) | - | skipped | skipped |
| v1_flat_h2 r=16 ms | 67 (0.15x) | 222 (0.25x) | 645 (0.40x) | - | skipped | skipped |
| persistent r=8 ms | 34 (0.30x) | 121 (0.47x) | 663 (0.39x) | 2,414 (0.60x) | skipped | skipped |
| persistent r=16 ms | 57 (0.18x) | 185 (0.31x) | 770 (0.34x) | 2,976 (0.48x) | skipped | skipped |
| dense r=0 GB | 0.38 | 1.06 | 3.31 | 12.31 | - | - |
| v1_flat_h2 r=8 GB | 1.52 | 2.55 | 6.14 | - | - | - |
| v1_flat_h2 r=16 GB | 1.65 | 2.83 | 6.59 | - | - | - |
| persistent r=8 GB | 0.47 (1.26x) | 1.00 (0.94x) | 2.02 (0.61x) | 3.85 (0.31x) | - | - |
| persistent r=16 GB | 0.63 (1.68x) | 1.35 (1.27x) | 2.38 (0.72x) | 6.20 (0.50x) | - | - |
| dense lower bound GB | 0.12 | 0.50 | 2.00 | 8.00 | 32.00 | 128.00 |

**fp32, b = 32**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 |
|---|---|---|---|---|---|
| persistent r=8 ms | 54 (0.19x) | 250 (0.23x) | 857 (0.30x) | 3,411 (0.42x) | skipped |
| persistent r=16 ms | 93 (0.11x) | 353 (0.16x) | 1,368 (0.19x) | skipped | skipped |
| persistent r=8 GB | 0.39 (1.03x) | 0.92 (0.87x) | 1.79 (0.54x) | 4.59 (0.37x) | - |
| persistent r=16 GB | 0.73 (1.95x) | 1.73 (1.63x) | 4.10 (1.24x) | - | - |
| dense lower bound GB | 0.12 | 0.50 | 2.00 | 8.00 | 32.00 |

**fp16, b = 64**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 | N=8192 |
|---|---|---|---|---|---|---|
| dense r=0 ms | 8 | 32 | 172 | 1,005 | skipped | skipped |
| v1_flat_h2 r=8 ms | 46 (0.17x) | 165 (0.19x) | 387 (0.44x) | skipped | skipped | skipped |
| v1_flat_h2 r=16 ms | 68 (0.11x) | 220 (0.14x) | 495 (0.35x) | skipped | skipped | skipped |
| persistent r=8 ms | 33 (0.23x) | 114 (0.28x) | 529 (0.32x) | 1,974 (0.51x) | 8,648 | skipped |
| persistent r=16 ms | 55 (0.14x) | 166 (0.19x) | 688 (0.25x) | 2,610 (0.39x) | skipped | skipped |
| dense r=0 GB | 0.19 | 0.75 | 1.81 | 6.31 | - | - |
| v1_flat_h2 r=8 GB | 0.76 | 1.38 | 3.29 | - | - | - |
| v1_flat_h2 r=16 GB | 0.83 | 1.43 | 3.51 | - | - | - |
| persistent r=8 GB | 0.49 (2.59x) | 1.01 (1.35x) | 1.87 (1.03x) | 3.30 (0.52x) | 6.23 (0.39x LB) | - |
| persistent r=16 GB | 0.64 (3.44x) | 1.29 (1.73x) | 2.11 (1.17x) | 4.53 (0.72x) | - | - |
| dense lower bound GB | 0.06 | 0.25 | 1.00 | 4.00 | 16.00 | 64.00 |

**fp16, b = 32**: latency ms (x = dense / method) and peak footprint GB

| method | N=256 | N=512 | N=1024 | N=2048 | N=4096 |
|---|---|---|---|---|---|
| persistent r=8 ms | 57 (0.13x) | 209 (0.15x) | 899 (0.19x) | 3,059 (0.33x) | 13,290 |
| persistent r=16 ms | 96 (0.08x) | 301 (0.11x) | 1,189 (0.14x) | 5,546 (0.18x) | skipped |
| persistent r=8 GB | 0.38 (2.05x) | 0.87 (1.16x) | 1.52 (0.84x) | 2.87 (0.45x) | 9.34 (0.58x LB) |
| persistent r=16 GB | 0.68 (3.63x) | 1.29 (1.72x) | 2.73 (1.50x) | 7.91 (1.25x) | - |
| dense lower bound GB | 0.06 | 0.25 | 1.00 | 4.00 | 16.00 |

(x) after a latency: dense time / method time. (x) after a footprint: persistent / dense measured; 'LB' = persistent / dense lower bound where dense could not run.

### EXP 5: 48-block stacks (seconds, end to end; persistent includes compression)

| N | dtype | dense | persistent r=16 | ratio |
|---|---|---|---|---|
| 1024 | fp16 | 7.9 | 35.7 (compress 2.3) | 0.22 |
| 1024 | fp32 | 11.4 | 39.2 (compress 2.4) | 0.29 |
| 2048 | fp16 | 44.0 | 136.3 (compress 10.3) | 0.32 |
| 4096 | fp16 | - | 532.1 (compress 32.1) | nan |

