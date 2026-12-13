# Changing costs after residual redistribution

**Floating point only.** At \(V=0.79313\), the [exact neighborhood certificates](../qutrit-adaptive-filter-triples/Result.md) exclude the original sixteen cost tuples on a fresh diagnostic set. To test other costs at the same geometries, the search added further linear inequalities of the same type whenever an unfavorable cost occurred. Every held filter and split supplies a linear inequality on costs. The constant total price is normalized to one.

For \(T=I+\sqrt\gamma E\) with \(\|E\|_{\rm op}\le1\), this implementation usually takes \(\theta=1/\lambda_{\max}(TRT^*)\) and computes an optimal spectral split of \(I-\theta TRT^*\). At simple spectra the envelope derivative gives a polar-factor search direction for \(E\). [A finite-difference check](grad.log) gave maximum directional error below \(4\times10^{-9}\). Degeneracy and local minima can affect the search. An additional BFGS search also varies \(\theta\).

[The initial run](repeat.log) returned nine positive scores, four negatives and three skips. With additional tilt searches [the next run](tight.log) returned nine positives, six rows without accepted oracle results and one unresolved iteration limit. [Continuing that case](last.log) with more cuts produced a positive score. A positive point found by a nonconvex minimization has no implication for the global minimum. In particular the gradient tests can still cut off a positive point.

For each of the sixteen sets of accumulated cuts we then [maximized the least cut value](margin.log) under three choices of cost constraints. The columns use plane positivity alone, plane positivity with binary matrices, and both of these with ternary slacks. The binary and full columns had strictly negative numerical maxima at rows 0, 1, 2, 3, 10 and 13, the same six rows with no accepted oracle result. The remaining ten maxima were positive. These figures concern the chosen cut sets.

Replay using Python, NumPy, SciPy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python grad.py
python resolve.py 8432 4 repeat
python tight.py 8432 4 tight
python last.py
python margin.py
~~~
