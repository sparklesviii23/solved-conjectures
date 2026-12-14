set -eu
export ROT=.14
for spec in '0 .65 0' '1 .7 0' '2 .7 1'; do
    set -- $spec
    python -u simulator.py .625 "$2" "$3" > "star$1.log"
    python -u choose.py "star$1" > "check$1.log"
    for m in 65 67 70 73 76 80 90; do
        python -u faster.py .625 .$m .$(($m+2)) "star$1" 6 8
    done
done
