for h in "1 0 0" "1.1 0 0" "1.2 0 0" "1 1.25 1" "1 0 1" "1.15 1.5 1";do
 set -- $h
 name="f$1-$2-$3"
 X="$1" Y="$2" TOP=1 IT=100 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python direct.py 2 "$3" .75 .30769 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
 python -c "import numpy as np;z=np.load('$name.npz')['z'];print('weights',z[:2],z[-1])"
done
