#!/bin/zsh
# (c) 2026 Vlad-Andrei Pomirleanu
set -eu
cd "${0:A:h}"
[[ ! -e results/theta_v3_code_lock/sha256_before_runs.txt ]] || { echo "Frozen build" >&2; exit 1; }
mkdir -p .work/{tmp,cache/clang,home}
export HOME="$PWD/.work/home" TMPDIR="$PWD/.work/tmp" PYTHONDONTWRITEBYTECODE=1
export CLANG_MODULE_CACHE_PATH="$PWD/.work/cache/clang"
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 UV_OFFLINE=1
if [[ "${THETA_BUILD:-}" != "$PWD" ]]; then
    export THETA_BUILD="$PWD"
    exec /usr/bin/sandbox-exec -p "(version 1)(allow default)(deny network*)(deny file-write* (subpath \"${PWD:h:h}\"))(allow file-write* (subpath \"$PWD\"))" /bin/zsh -f ./build.sh
fi
typeset -a flags
flags=(-std=c++20 -O3 -mcpu=apple-m4 -ffp-contract=off -dynamiclib -Wl,-rpath,@loader_path)
for stem in partition corridor cells hankel ribbon; do
    /usr/bin/clang++ $flags "-Wl,-install_name,@rpath/$stem.dylib" "native/$stem.cpp" -framework Accelerate -o "native/$stem.dylib"
done
/usr/bin/clang++ $flags -Wl,-install_name,@rpath/sweep.dylib -fobjc-arc native/sweep.mm native/hankel.dylib -framework Accelerate -framework Foundation -framework Metal -framework CoreML -o native/sweep.dylib
PYTHONPATH="$PWD" /opt/homebrew/bin/python3 -B src/theta3/ane_assist.py
