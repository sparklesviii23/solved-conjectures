# Exact trace-ratio extension to 33/20

The [3/4 theorem and proof](Result.md) hold verbatim with R = 33/20 and N = 18. The [new integer certificate](r1.65.gz) gives a positive surplus of 7524139383781/81 in the integer normalization. The total scale is 17592186044416. This covers all positive weights, up to nine contacts. Larger trace ratios remain to be treated.

**Exact replay.** From this directory use Python 3.13 or a compatible interpreter.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/proof.py" r1.65.gz
python3 -IS "$D/audit.py" r1.65.gz
~~~

[Replay](replay165.log) · [audit](audit165.log). The check covers 36 row and 5,301 pair pieces. The acceptance decision uses rational arithmetic.

**Floating-point proposal.** [Search](tr1.65.log) · [correction](fx1.65.log). Other attempts at 1.7 through 1.85 did not produce a verified table and include solver failures, see [first run](seek.log) and [second run](seek2.log). From this directory use NumPy, SciPy, highspy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
sh seek.sh 1.85 1.65
sh seek.sh 1.7 1.75 1.8
~~~

**Separate sampling correction.** The older exploratory Grid in qutrit-cost-colors does not always list every vertex of the binary polygon. For equal traces and squared overlap 1/2, the point y=z=1/2 is allowed. At that overlap the sample had maximum y+z=5/8. This affects floating fits that use that Grid, including the early diagonal and trace-weighted trials. Positive fits on those samples are unreliable. A [replacement](../qutrit-cost-quadratic/polygon.py) enumerates all nonparallel boundary pairs and passed [1,976 independent LP comparisons](../qutrit-cost-quadratic/poly.log). Run the following in the same environment.

~~~sh
(cd ../qutrit-cost-quadratic && python testpoly.py)
~~~

The exact ratio proof uses neither sampler. It checks a rectangular outer bound on the two directed costs over continuous intervals. The earlier unrestricted 29/40 proof has its own rational polygon verifier.
