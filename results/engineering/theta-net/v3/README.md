# Θ-Net v3

(c) 2026 Vlad-Andrei Pomirleanu

Θ-Net v3 maps observed fields to points in three dimensions. It has a finite graph calculation and a two-pass calculation for long sections. It also has a four-sheet method for a linear chain of four symbols.

Use this directory to check the records. Keep all other release directories unchanged. This work is an experiment. A correct replay confirms the recorded computation. See [the results](RESULTS_THETA_V3.md) for the outcome of each scientific test.

## Start here

1. Read [the measurement report](RESULTS_THETA_V3.md).
2. Read [the mathematical specification](MATHEMATICS_THETA_V3.md) for the assumptions.
3. Use [the handoff](handoff.md) to locate a file or check a value.
4. See [the research notes](research.md) for limitations and open questions.

The following files contain the main records.

| File | Use |
| --- | --- |
| [Criteria](protocol/criteria.json) | Read the thresholds, seeds and time budgets. |
| [Parameter register](protocol/parameters.json) | Check the scalar count. |
| [Protected releases](protocol/custody.json) | Check the earlier publication inventories. |
| [Earlier source lists](protocol/inventories.json) | Check the other source and archive digests. |
| [Source list](results/theta_v3_code_lock/sha256_before_runs.txt) | Check the program and pre-run evidence. |
| [Qualification](results/theta_v3_code_lock/precheck.json) | Check the pre-run totals and bounds. |
| [Schedule](results/locked/schedule.json) | Check the order of the 40 jobs. |
| [Measurements](results/theta_v3_measurements.json) | Read the tables used for the figures. |
| [Restoration](results/verification.json) | Check the restored predictions. |
| [Figure checks](results/plates.json) | Check the page and image properties. |
| [Publication list](RELEASE.sha256) | Check the complete release. |

## Check the release on the original Mac

Use a terminal in this directory. Keep the network off. Use the existing local arithmetic environment. Do not install packages or change the source list.

Run this command for the full check.

```sh
./verify_release.py --replay
```

The program checks each protected list. It checks the training archives and the assignment digests. It reconstructs the scores, the update schedules and the selected checkpoints. It repeats the forward calculations for all 16 graph orders and nine ribbon orders. It also repeats the three optional Core ML runs. It compares all coordinates with the stored digests or arrays.

The program reads all 15 selected parameter archives. It repeats the selected validation calculation and then the held-out calculation. It checks the energy choice and the contact funnel where these apply. It checks all published files. Allow time for the largest sections. The program does not repeat the timed training schedule.

Use the following command for a file and publication check without prediction replay.

```sh
./verify_published.py
```

Use the following command to check the qualification evidence on the frozen list.

```sh
./verify_release.py --precheck
```

A successful command returns status 0. Treat any other status as a failed check. Stop if a source, archive or release digest differs. Keep the failed record. Record the first error. Check the directory layout, local software and available memory. Do not edit the evidence to clear an error.

### Local requirements

- Use the Apple M4 Pro with 24 GB of unified memory for the registered Apple calculation.
- Keep the original local Python 3.12 environment at `../theta-net-v2/.cache/env`. The entry point selects it.
- Keep the original signed releases, graph archives and chain archives at their existing relative locations. The data are separate from this publication.
- Use the existing MLX, PyTorch, NumPy, SciPy, Pillow and ReportLab packages. Use the local Helvetica Neue collection and the Poppler commands in `/opt/homebrew/bin`.
- The native libraries use Metal, Accelerate, Foundation and Core ML. A new compiler, system library or device can change a last bit. Keep the build fixed for verification.
- Keep space for temporary files in `.work`. This area contains no publication data. The entry point can create it again.

The launcher sets a local temporary directory. It disables bytecode output and package lookup. The operating system blocks network access and writes to the other project directories. A Python audit hook blocks socket creation and address lookup. The run has no cloud component.

## Read the measurements

Use decimal seconds and decimal GB. One GB is 1,000,000,000 bytes. A tile has at most 4,096 sites. A leaf has at most 64 sites. One short last leaf is valid.

The scale jobs use a deterministic generated graph. They use the full parameter vector. The graph selects the local transport coefficients. A generated target gives the squared error for each supervised step. The finite benchmark jobs use each task's own observed fields, loss and coordinate solver. Do not use the generated-graph latency as a timing for the finite benchmark solver.

Each scale mode has one warmup and three measured repetitions. The record gives each time and its median. Forward time starts after preparation. Gross forward time includes preparation, transfer to the output array and the finite-value check. Setup and the digest check have separate roles. Setup creates the two reusable arenas. The digest check starts after the synchronized forward time.

The training time includes the forward calculation, derivative, Adam update, moment transport when due and the evaluation readout. The record also gives the readout time. The 15 benchmark budgets count synchronized updates. Preparation, validation and evaluation do not consume those budgets.

The active peak includes the allocated section buffers and the MLX active peak. The combined check adds the host resident high-water mark to active device storage and the MLX cache. This conservative sum can count shared pages twice. The monitor samples at a nominal interval of 2 ms. It also checks allocation boundaries. It stops a process at 9.25 GB to protect the 9.50 GB limit. It cannot observe every internal allocation in a system library.

Use the raw trace to check a comparison. The first minimum or maximum of the registered validation objective selects the checkpoint. Each task uses seeds 0, 1 and 2. A uses orthogonal alignment. R1, R1-Scratch and R2 use proper rotation. D measures a relative distance error. D also has a rank-five lower bound for squared distances.

For R1 and R1-Scratch, use the same observed word as the cluster key. One key can have several labeled entries. Form the union of the positive pairs in the cluster. Count each call once per seed and cluster. Use the pooled counts to calculate micro-F1. See the report for the entry and group tables.

## Read the physical implementation

| Part | Location |
| --- | --- |
| Germ and integer fluctuation modes | [germ.h](src/theta3/germ.h), [synthetic.h](src/theta3/synthetic.h), [lattice.py](src/theta3/lattice.py) |
| Folded section and terminal derivative | [folded.py](src/theta3/folded.py), [section.metal](src/theta3/section.metal), [fiber.h](src/theta3/fiber.h) |
| Native arenas and concurrent CPU work | [sweep.mm](native/sweep.mm), [spectrum.h](native/spectrum.h), [hankel.cpp](native/hankel.cpp) |
| Finite geometry and parameter updates | [model.py](src/theta3/model.py), [trunk.py](src/theta3/trunk.py), [training.py](src/theta3/training.py) |
| Orthogonal projections | [isometry.py](src/theta3/isometry.py) |
| Handedness, recruitment and closure | [chirality.py](src/theta3/chirality.py), [recruit.py](src/theta3/recruit.py), [contour.py](src/theta3/contour.py) |
| Ribbon and molecular graph | [long_ribbon.py](src/theta3/long_ribbon.py), [covalent.py](src/theta3/covalent.py) |
| Optional inference lift | [ane_assist.py](src/theta3/ane_assist.py), [ane.h](native/ane.h) |
| Turing implementation | [cuda_sm75.cu](src/theta3/cuda_sm75.cu) |

The two-engine calculation uses Metal and the CPU. The optional calculation enables a pointwise Core ML operation. It requests the CPU and Neural Engine compute units. The next tile can start this operation during the current Metal tile. Core ML can choose a CPU implementation. Device preference and time overlap are recorded separately. The optional lift changes the input to the heads. Keep it out of the training and parity calculations.

## Check a Turing device

Use a separate local Linux machine with an RTX 2060 or 2060 Super. Use a copy of the complete v3 directory. Keep the files and relative paths unchanged. Use a local Python environment with NumPy, SciPy and PyTorch. Use a local CUDA compiler that accepts `sm_75`. Include the CUDA runtime and cuBLAS libraries. No download is part of the command.

First check the host calculation.

```sh
./run_rtx2060.sh --portable
```

This checks the parameter map and the pullback with stored Metal cotangents. It makes no device claim.

Then run the device check.

```sh
./run_rtx2060.sh
```

The command compiles the kernel into `.work/sm75`. It checks the device generation, the signed integer dot products and the finite fixtures. It checks both initial and fitted weights. It then runs the live sweeps. Read `.work/sm75/rtx2060.json` only after a successful exit. The CUDA calculation uses device kernels for the section and host PyTorch for parameter transport and Adam. A memory estimate on the Mac is insufficient to certify a Turing device.

## Keep the run closed

The run is single-use. The program creates one directory per job. It records the start before loading the numerical job. A failed job consumes its slot. A source change invalidates enrollment.

The historical build sequence was `./build.sh`, bounded qualification, then `./run_locked.py --ane-heterogeneous`. The last qualification calls the precheck before the source list is written. The final commands restore predictions, render the plates and seal the publication. Do not run that sequence again in this directory. Use the verification commands above.

The results apply to the stated inputs and devices. A timing target is a hypothesis until a measurement supports it. A small fitted error or a synthetic mirror check does not guarantee performance on a new graph.
