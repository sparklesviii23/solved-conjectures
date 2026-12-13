# The six-label contact inequality on the full finite atlas

**Exact finite result.** For all 10,515 entries enumerated by [checkrows](../qutrit-interpolation-stress/checkrows.csv.gz), use the direction arrays specified below. Permit independent changes of each projector by at most \(949212/10^{10}\) in operator norm. For every resulting array there is a subset of at most six labels that suffices simultaneously for all complementary positive semidefinite costs at \(v_H=(1+4\cos(\pi/9))/6\). The precise contact statement, the binary and ternary encodings, and both matrix tests are given in the [corpus proof](../qutrit-six-label-corpus/Result.md).

The new part covers 9,760 entries, including 760 of size eight and 9,000 of size nine. In 9,756 of them there is a fixed distribution throughout the neighborhood. In this group the smallest certified radius is \(3971841/10^{10}\). The [integer replay](proof.log) checked 9,590 binary and 154,877 ternary blocks. It also checked the full 3 by 3 inequalities at the individual certified radii, 58,536 in total. The only other new entries are the four initial geodesic points. Each is within \(10^{-14}\) per projector of the first archived corpus row by the exact rational test
\[
  1-\frac{|q^*p|^2}{(q^*q)(p^*p)}\le10^{-28}.
\]
Thus their distance to Hesse after perturbation is at most \(3(2\cdot10^{-14}+949212/10^{10})<1/350\). The [local theorem](../qutrit-hesse-six-stability/Result.md) applies, permitting reselection based on the directions.

Together with the previous 755 entries, this gives 10,509 fixed-distribution certificates, 6 Hesse-neighborhood applications and 62,997 additional ambient matrix checks. At least 7,710 entries allow radius \(1/100\) and 4,559 allow \(1/20\). Centers can coincide. These counts do not measure the fraction of frame space covered. There is no proof that an arbitrary resolving array lies in one of the neighborhoods.

## Data boundary

The first 755 entries use the literal [corpus directions](../qutrit-interpolation-stress/corpus.npz). The other 9,760 use the normalized directions in [directions.bin.gz](directions.bin.gz). Each record is a 12-byte nul-padded ASCII identifier, a one-byte size \(n\), and \(6n\) little-endian binary64 values in row order, interleaving real and imaginary parts. The exact replay treats each number as a dyadic rational. It checks disjointness and completeness against all identifiers, checks each size, and for each new entry verifies the largest squared overlap and largest triple Gram determinant against the recorded decimals within \(10^{-8}\) by integers. The finite theorem concerns the stored centers and their perturbations. Agreement of two invariants is a consistency check and would not identify input rays uniquely.

**Floating point search.** The inputs came from the archived [reconstruction procedure](../qutrit-interpolation-stress/data.py). The [search log](search.log) gives reconstruction errors and 10,094 numerical solves. The first six-set ranked by the weighted purity heuristic worked in 9,754 new entries. Two entries required a second set, and the four geodesic starts scored no strict witness in 84 tries each. These failures have no implication for impossibility. Solver output only supplied candidates for the exact proof.

## Replay

Run the standard-library checks from this directory.

~~~sh
python3 -IS ../qutrit-hesse-six-labels/proof.py
python3 -IS ../qutrit-hesse-six-stability/dual.py
python3 -IS ../qutrit-hesse-six-stability/station.py
python3 -IS ../qutrit-hesse-six-stability/constants.py
python3 -IS ../qutrit-six-label-corpus/verify.py
python3 -IS ../qutrit-six-label-corpus/audit.py
python3 -IS check.py
~~~

For a fresh floating point search in a separate copy with NumPy, SciPy and Clarabel, run

~~~sh
export PYTHONPATH=../qutrit-six-label-corpus:../qutrit-interpolation-stress:../qutrit-six-label-phased-sic:../qutrit-hesse-six-stability:../qutrit-hesse-six-labels:../qutrit-six-residual-census:../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python search.py
~~~

Reconstruction on a different numerical platform can change the binary64 record and its hash. The exact proof uses the committed file.
