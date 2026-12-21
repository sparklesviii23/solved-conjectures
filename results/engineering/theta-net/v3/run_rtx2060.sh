#!/usr/bin/env bash
# (c) 2026 Vlad-Andrei Pomirleanu
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export PYTHONPATH="$PWD:$PWD/src:$PWD/scripts"
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 UV_OFFLINE=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
mkdir -p .work/{sm75,tmp}
export TMPDIR="$PWD/.work/tmp"
if [[ "${1:-}" = "--portable" ]]; then exec python3 -B verify_rtx2060.py "$@"; fi
command -v nvcc >/dev/null || { echo "A local CUDA compiler with sm_75 support is required." >&2; exit 2; }
nvcc -std=c++17 -arch=sm_75 --fmad=false -O3 -Xcompiler -fPIC --shared src/theta3/cuda_sm75.cu -lcublas -o .work/sm75/section.so
exec python3 -B verify_rtx2060.py "$@"
