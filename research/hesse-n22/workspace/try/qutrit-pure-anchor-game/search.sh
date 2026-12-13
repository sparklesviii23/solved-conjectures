#!/bin/bash
set -eo pipefail
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python constrained.py >grad.log
python constrained.py 0 77 9 65 1 .35 .19 .46 .5 >basic.log
python constrained.py 1 77 5 65 1 .35 .19 >all.log
python audit.py
