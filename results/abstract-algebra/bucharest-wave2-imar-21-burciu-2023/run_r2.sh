#!/bin/bash
# replay: bash run_r2.sh  (writes r2_exact.log)
P=python3
cd "$(dirname "$0")"
{
$P -I r2_exact.py A1 3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,26,28,30
$P -I r2_exact.py A2 4,5,6,7,8,9,10,11
$P -I r2_exact.py A3 5,6,7,8
$P -I r2_exact.py B2 5,7,8,9,10,11,12,13,14,15
$P -I r2_exact.py G2 8,10,11,12,13,14,15,16,17,18,19,20,21,22
$P -I r2_exact.py B3 7,9,11,12,13,14,15
$P -I r2_exact.py C3 7,9,11,13,14
$P -I r2_exact.py B4 9,11,13,16,18
} 2>&1 | grep -vi warn > r2_exact.log
