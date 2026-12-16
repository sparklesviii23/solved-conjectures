#!/bin/sh
set -eu
cd "$(dirname "$0")"
Singular -q code/cex.sing
