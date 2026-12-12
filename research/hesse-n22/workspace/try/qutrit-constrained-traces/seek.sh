for r in "$@"; do
 SAVE=tr$r TARGET=.007 python uniform.py 10 18 "$r" 8 18 >tr$r.log 2>&1
 echo "$r $(tail -1 tr$r.log)"
 if test -f tr$r.npz && grep -q 'lp 0\.' tr$r.log; then
   python alternating.py tr$r.npz f$r 1100 >fx$r.log 2>&1 && python pack.py f$r.npz r$r.gz >r$r.log 2>&1
   echo "$r $(head -2 r$r.log |tail -1) $(tail -1 r$r.log)"
 fi
done
