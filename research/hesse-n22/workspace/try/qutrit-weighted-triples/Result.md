# Unequal-weight distinct triples at 3/4

**Outcome.** An exact cancellation identity extends the [equal-weight test](../qutrit-distinct-triples/Result.md) to all qutrit frames with at most nine contacts. The needed sign inequality was not obtained. The experiments below are floating point.

Let \(\sum c_iP_i=I\), with zero-weight padding to nine slots. The projectors, including padded ones, are rank one. Padded labels can duplicate an existing label with its cost. On ordered distinct triples set
\[
 L_{ijk}=3c_kP_k-(3I-3c_iP_i-3c_jP_j)/7,\qquad
 R_{ij}=3c_jP_j-(3I-3c_iP_i)/8 .
\]
For fixed \(i,j\), summing \(L\) over the seven remaining slots gives zero. Summing \(R\) over the eight slots other than \(i\) also gives zero. These statements follow directly from the resolution of the identity. The test in [lift.py](lift.py) takes contractions linear in \(L\) with coefficients depending on the first two labels, and analogous terms linear in \(R\) with coefficients depending on the first label. After summing the six orders the resulting scalar function sums to zero over the 84 triples. The coefficients include powers of squared overlap up to degree two and polynomials in the two weight deviations \(3c_i-1,3c_j-1\). [Moment checks](moments.log) have residuals below \(3\times10^{-13}\) on examples of each support size.

For a fixed triple the program minimizes the function over normalized costs satisfying the necessary losing conditions from the earlier experiment. The exchange loop adds these costs as constraints to the coefficient fit. Unresolved conic solves were skipped. These diagnostics cannot establish a universal inequality or a counterexample.

* [Affine weight dependence](lift75.log) reached zero fitted margin at round five, with 91 active cuts in the numerical dual.
* [Quadratic dependence](quadratic.log) retained fitted margin 0.002848, but the final separation step still found a violation around -0.079. This is inconclusive about feasibility. A positive fitting objective without a nonnegative separation bound is insufficient.

From this directory, with the same dependencies as the earlier distinct-triple experiment, replay in a scratch copy to keep the numerical checkpoints unchanged.

```sh
export PYTHONPATH=../qutrit-distinct-triples
python lift.py
python lift.py .75 100 2 1
python lift.py .75 40 2 2
```

The separate [18/25 certificate](../qutrit-tilted-bands/Result.md) does not depend on these runs.
