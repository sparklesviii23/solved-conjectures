# Summing away unmarked vertices on six contacts

**Exact identities, numerical searches.** The calculations use all six slots through permutation averages and the resolution of the identity. The smaller, normalized program recovers a positive numerical estimate at 0.74. The larger one also recovers a positive value at 0.78. Adding the new raw or five- and six-label blocks has not given a positive value at 0.79313. These results are for discovery. The separate [0.78 certificate](../qutrit-support-descent/Six-seven.md) remains the exact general lower bound for six contacts.

## Contraction rules

Use $u_i=3a_i$ so that $\sum_i u_iP_i=3I$, $\sum_i u_i=9$. A matrix word has a terminal $v_a v_b^*$ or $I$ and edges $v_i^*v_j$. There is an independent weight monomial $\prod_i u_i^{e_i}$. Keep the average over injections of every unmarked label into the remaining slots. For cost terms only the cost index is marked. For completeness and the trace requirements of a ternary strategy its three assigned labels are marked. Conjugate words have the same real or Hermitian contribution.

If an unmarked vertex has exponent one and occurs once as a projector, sum it out. At fixed values of the other vertices use
$$
 \frac{3I-\sum_{j\in J}u_jP_j}{6-|J|},
$$
where $J$ includes the marked vertices and all other vertices present. The same rule with numerator $9-\sum_{j\in J}u_j$ applies when the vertex has exponent one and is absent from the geometry. Vertices of exponent zero absent from the geometry can be forgotten. A diagonal edge in unit-ray coordinates is always one, including an edge created when taking a trace. An early diagnostic omitted this simplification for the latter edges, confusing a scalar sum with an operator sum. Its estimates were discarded. The checks below use the corrected rule.

For scalar matrices containing a directed triangle, use
$\det(G)I=V\operatorname{adj}(G)V^*$ on the three vertices, as in the [original proof](../qutrit-three-quarters/Result.md). The difference of the multiplicities of the two cycle orientations decreases under substitution. Equal conjugate terms are combined at the last step. Scalar trace-balance conditions do not use the matrix identity. [contract.py](contract.py) implements the contractions. [together.py](together.py) collects the ordinary local tests, the quartet terms and the weighted-column blocks in this representation. In the conditional kernel the three-label diagonal has a relative factor $1/(6-3)$ when the four-label term uses an average over injections.

The separate [raw program](raw.py) uses weighted vectors $w_i=\sqrt{2a_i}v_i$, for which $\sum_i w_iw_i^*=2I$. In these coordinates the loops are squared norms, and each unmarked vertex with a single occurrence can be eliminated, with a factor 2 for an operator or 6 for a scalar. The generators are scalar, vector and conjugated vector-product monomials grouped by column phase. In the mixed program these blocks are converted to unit-ray coordinates using occurrence counts and $u_i$ as weights. This rescales raw degrees. [many.py](many.py) also uses entire products of five or six distinct weights times angular squares. A six-weight target in this test presumes all six weights are positive.

## Results

[Base fit](joint.log) · [Raw six](raw65.log) · [Mixed six](mix65.log) · [Larger 0.78 control](base4.log) · [Product fit](prod.log) · [Six-weight target](prod6.log) · [Harmonic fit](ang.log).

In [check.py](check.py) a sum over all 720 permutations of a random physical frame checks the cost block spectra at zero noise coefficient, the zero identities and 600 random contractions. This checks the implementation numerically. It does not certify a visibility. See [base checks](check.log), [six-label checks](check65.log) and [the saved-iterate check](spot.log). None of the search logs is an exact infeasibility proof.

## Replay

Run from this directory in the numerical environment of the earlier six-contact experiments. The scatter compilation command is for macOS. Raw and normalized lower controls evaluate the strength of the representations.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
SAVE=joint python together.py 3 8 6 4
python check.py 3 8 6 4
python spot.py joint 3 8 6 4
RAW=65 SAVE=mix65 python together.py 3 8 6 4
MANY=55,64 MINLEN=2 IT=42 OBJECT=6 SAVE=prod6 python many.py 3 8 6 4
for n in 3 4 6
do
  SAVE=raw${n}5 python raw.py run "$n" 5
  RAW=${n}5 SAVE=mix${n}5 python together.py 3 8 6 4
done
for v in .3 .5 .6 .66
do
  VIS=$v SAVE=bound$v python raw.py run 3 5
done
for v in .7 .74 .76 .78
do
  VIS=$v TOL=1e-8 SAVE=low$v python raw.py run 4 5
done
for v in .7 .74 .76 .78 .85
do
  VIS=$v SAVE=control$v python together.py 3 8 6 4
done
SAVE=small python together.py 0 8 6 4
RAW=45 VIS=.78 SAVE=base4 python together.py 4 10 8 6
RAW=65 python check.py 3 8 6 4
MANY=55,64 MINLEN=2 IT=42 SAVE=prod python many.py 3 8 6 4
MANY=55 ANG=1 LEVEL=1 RAW=45 MINLEN=2 IT=42 SAVE=ang python many.py 4 8 6 4
~~~
