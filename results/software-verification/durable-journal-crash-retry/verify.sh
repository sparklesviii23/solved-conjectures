#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version | grep -F 'version 4.36.0'
printf '%s\n' 'f21a5f96a0e3247f830d8be8ac98b96cceebcd8f342dfae0c385ba4f1b45a048  DurableJournal.lean' | sha256sum -c
lean -DwarningAsError=true DurableJournal.lean
