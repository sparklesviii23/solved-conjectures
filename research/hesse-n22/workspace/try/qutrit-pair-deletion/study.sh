for a in -.1 0 .025 .04 .05 .06 .07 .08 .09 .10; do
 MIN="$a" MAX="$a" SAVE="d$a" python delete.py 2 2 .4 6 8 0 >"d$a.log"
 echo "$a $(grep margin d$a.log|tail -1)"
done
