#!/bin/bash
P=python3
CAD=cadical
for a in "7 3" "10 4" "13 5"; do set -- $a; $P -I gen_a.py $1 $2 1 a_$1.cnf; $CAD -q a_$1.cnf > a_$1.out; head -1 a_$1.out; done
