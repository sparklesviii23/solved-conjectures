#!/bin/bash
# test hypothesis H(v): partition with tops >= k in which every interval with |G| = k avoids vertex v (encoding B)
P=python3; CAD=cadical
for a in "$@"; do set -- $a; $P -I gen_b.py $1 $2 $3 $TMPDIR/b$1.cnf >/dev/null; echo "n=$1 k=$2 avoid=$3 $($CAD -q $TMPDIR/b$1.cnf | head -1)"; done
