# Verification of the four-parameter inequality

Read the [theorem and local matrices](Result.md) first. The proof uses [integer coefficient data](../qutrit-pure-symmetric-cone/coeff.json), the formula for the additional Gram term and the compressed field in this directory. The numerical search, examples and intermediate grids have no role in the positive certificate.

## Domain and archive

The mandatory root list is constructed in [domains.py](domains.py). Divide each of the first two axes into eight intervals of length \(1/16\), and each of the other axes into eight intervals of length \(1/8\). Take both signs of the real part. Retain the cells with the first interval index no larger than the second. In the last diagonal cell of the first two axes, split each of these axes at \(57/128\) and again retain the three ordered cells. The four lists exhaust \(z_1\le z_2\). The coefficients are \(0,9/80,3/20,1/5\) as in (2).

Each region has a tree.json.gz and a list of verticesNNN.xz shards. A tree node is 0 for a leaf, otherwise an array consisting of a coordinate and the children of the midpoint split in that coordinate, lower before upper. A child with lower first coordinate at least the upper second coordinate is omitted. The retained closed boxes cover the strictly ordered points and their closure in the region. All diagonal points required by a region are limits of strictly ordered points of that region. Every interval endpoint is represented in units \(1/65536\). The [replay](replay.py) checks strict interior splits, child counts, the complete root lists, every vertex key and the full set of leaf corners. The separate sample and region options do not constitute a full replay.

Each vertex record contains five little-endian 32-bit signed integers followed by 693 little-endian 64-bit signed integers. The key consists of the sign bit (0 for negative), then the four coordinates. The 63 complex Hermitian matrices use the dimensions in [forms.py](../qutrit-pure-anchor-trace-witness/forms.py). Each square array in row-major order stores the real lower triangle including the diagonal, with the imaginary part of each strict lower entry in the opposite upper position. Scale by \(10^{-9}\). Positive definiteness of the realification implies positive definiteness of the Hermitian matrix.

On one leaf interpolate each multiplier from the 16 vertices with the tensor product of affine weights. The weights are nonnegative and sum to one. Hence all multipliers stay positive semidefinite.

## Algebra and univariate controls

[ring.py](ring.py) expands the 63 quadratic forms and \(H_0\) in exact rational polynomials. For each of the four trigonometric pairs the square of the second component is replaced by one minus the square of the first. Substituting the sign in the seventh component is compatible with this reduction. The last term of (2) is inserted in [exact.py](exact.py). The real symmetric coefficient matrix uses half the coefficient on each off-diagonal monomial \(X_iX_j\). The trace pairing of two Hermitian matrices multiplies matching lower real and imaginary parts, counting off-diagonals twice.

For a single axis use \(z=l+(h-l)u\), \(0\le u\le1\), and write \(S=2z/(1+z^2)\), \(C=(1-z^2)/(1+z^2)\). A scalar factor \(f\) is a product of \(d\) factors \(S,C\). Use the common positive denominator \(D=(1+z^2)^2\) and its strictly positive degree-five Bernstein controls \(D_i\). All controls below are divided by \(D_i\) at index \(i\). Thus the averaging weights are \(B_i^5(u) D_i/D(u)\), nonnegative with sum one. Here \(B_i^n(u)={n\choose i}u^i(1-u)^{n-i}\).

* For \(d\le2\), the polynomials \(Df(1-u),Dfu\) have degree at most five. Their normalized controls are computed exactly, checked nonnegative and checked to sum to at most one at each index. Every test uses only these degrees, so multiplying by the interpolated dual is exact in this representation.
* For \(d>2\), which occurs only in the score, write \(Df=P/R\), \(R=(1+z^2)^{d-2}\). The code finds a polynomial \(H\) of degree at most five matching the quotient through second derivatives at both endpoints. In degree \(2(d-2)+5\), compare the absolute Bernstein coefficients of \(P-RH\) to those of \(R(B_2^5+B_3^5)\). Zero majorant coefficients must have zero error. Taking the maximum ratio over the others gives a rational \(\varepsilon\) satisfying
\[
 |P-RH|\le \varepsilon R(B_2^5+B_3^5).
\]
Thus at every point \(f\) belongs to the weighted sum of intervals centered at \(H_i/D_i\) with radii \(\varepsilon/D_i\) at indices 2 and 3 and zero elsewhere. The interval choices may vary with the point. This does not require the rational function itself to be polynomial.

[univariate.py](univariate.py) implements the comparisons. Multiplying the four weighted sums and using interval products encloses each matrix entry in a convex combination of \(6^4=1296\) control intervals with the same weights. For symmetric errors bounded entrywise by \(e_{ij}\), the diagonal with entries \(\sum_j e_{ij}\) dominates the error in either sign. This follows from \(2|x_i x_j|\le x_i^2+x_j^2\). Subtract these diagonal penalties from the central matrix and prove strict positivity for every control. This yields strict positivity throughout the box.

## Fast integer arithmetic

[verify.py](verify.py) builds rational tables and compiles [check.cc](check.cc). The backend uses signed 64-bit entries with signed 128-bit intermediates, checked narrowing, enabled assertions and signed-overflow traps. Right shifts of signed integers in C++20 give floors. No floating-point decisions occur.

Set \(K=2^{52}, H=2^{40}\) for this paragraph. Input polynomial coefficients are floored in units \(1/K\). The stored matrix uses units \(1/H\).

1. Group terms of a test by the matrix entry and four univariate factors. At a corner, the contraction with stored multiplier integers \(z_j\) is divided by \(D_0=10^9 K/H\) with truncation. An error bound in output units is \(1+\lceil\sum_j|z_j|/D_0\rceil\). Interpolate one coordinate at a time using the nonnegative normalized affine controls, floored at scale \(K\). Both the true and rounded maps have row norm at most one. Each step adds at most \(1+\lceil 2M/K\rceil\) error units, where \(M\) is the largest absolute rounded corner value in the group. The computed values remain bounded by \(M\).
2. For the score store central univariate controls with floor at scale \(K\) and radii with ceiling plus one. For factors \(a\pm e,b\pm d\) in scaled integers, the product centered at the floored \(ab/K\) has error at most \(2+\lfloor(|a|d+e(|b|+d))/K\rfloor\) in that scale. The two units allow both the fractional error bound and the central floor. For the final multiplication by a floored coefficient \(c\), the output error is at most \(2+\lfloor(|c|e+|a|+e)/(K^2/H)\rfloor\).
3. After the diagonal penalty, positivity uses successive lower bounds on Schur complements. The pivot must be positive. Truncating a pivot-row ratio to 50 binary places followed by rounding the product to the nearest integer incurs error at most \(M/2^{50}+1/2\), where \(M\) is now the largest absolute remaining off-diagonal entry in the pivot row. Use a one-unit bound if \(M\le2^{49}\) and \(1+\lceil M/2^{50}\rceil\) otherwise. Very large ratios use direct integer division with a one-unit bound. Subtract the remaining dimension times the error bound from each new diagonal. Induction proves strict positivity of the original matrix.

An early exploratory implementation used too small an allowance for the product of two intervals. The complete [replay](exact-all.log) uses the corrected bound above. The pilot was also rerun with the corrected allowance. The earlier preliminary screen is excluded from the proof.

## Independent checks

[audit.py](audit.py) checks every multiplier by a separate arbitrary-precision realification and integer Schur test. It checks all backend dimensions and the upper triangular order. On ten deterministically sampled leaves per region it evaluates the exact rational residual at four corners and two interior points. It independently builds the Bernstein denominator weights, contracts the backend controls, and verifies positive definiteness of the difference from the direct formula by fraction-free elimination. It rejects a negative multiplier and a zero dual field in the sample. See [audit output](audit.log). This is an audit of implementation details, separate from the complete box calculation.

[standalone.py](standalone.py) provides an alternative exhaustive calculation. It uses no compiler, numerical libraries or native backend. It shares the polynomial definitions, univariate interval construction and tree parser. It forms the dual contractions exactly in integer arithmetic before their initial scaling to \(K=2^{62}\). It rounds the two nonnegative controls down at that scale and computes all four products without any intermediate rounding. Each group with largest absolute scaled initial value \(M\) therefore needs a penalty of only \(1+\lceil8M/K\rceil\) scaled units before the extra factor \(K^4\). For score controls \(m_i\pm e_i\) in scaled units, the exact product radius used is \(\prod_i(|m_i|+e_i)-|\prod_i m_i|\). Multiplication by a floored integer coefficient adds at most the product of the four absolute upper bounds. After subtracting row errors, divide the \(K^5\)-scaled matrices by \(K^4\), floor and subtract 19 diagonal units. The final integer Schur test rounds each quotient up and subtracts the dimension of the new complement on its diagonal. The standard-library command with no positional arguments requires the entire domain.

## Numerical discovery and failures

The [initial run](all.log) and [local optimization](single.log) concern the uncorrected 435 coefficients. A negative relaxation value alone would not have disproved that inequality. The [rational tuple](obstruction.py) has all eleven plane, binary and ternary matrices strictly above \(2\cdot10^{-6}I\) and baseline score below \(-7/10000\). It is a counterexample to the proposed local inequality only. The original multipliers remain usable away from the corrected region. The [kernel probe](localize.log) showed why penalizing the anchor price alone was costly when the two rays nearly coincided. The [angular search](sharpen.log) motivated a localized correction on the other diagonal of the plane costs.

An exploratory split attempted to bisect an interval one grid unit wide. The revised heuristic selects a longer interval in that case. The [outer continuation](outer.log) retained the earlier accepted outer cells. The initial packager expected a split of an unaffected outer interval. After restoring the original outer grid, [packaging](outer-archive.log) and mandatory full coverage checks succeeded. See also the [low](low.log), [mixed](mixed.log) and [high](high.log) runs. The exact proof depends only on the final archives, not on how the trees were selected.

Optional regeneration uses NumPy, SciPy and Clarabel. From a scratch copy of this folder, run the following. The numerical search can give different trees or require additional refinement on other systems.

~~~sh
export PYTHONPATH=../qutrit-pure-anchor-trace-witness:../qutrit-pure-anchor-free-pair:../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
export N22DIR=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python compare.py
python single.py
python localize.py
python sharpen.py
for b in outer low mixed high
do
  N22PATCH=$b python tiles.py
done
~~~

For this clean regeneration the outer files are under "$N22DIR/outer" and the others under "$N22DIR/$b/$b". The numerical database and checkpoints are excluded from the replay.
