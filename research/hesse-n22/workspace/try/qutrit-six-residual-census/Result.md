# Tests of cost independence on small subsets

**Numerical diagnostics.** A subset works at a visibility if every choice of positive complementary costs on it admits a labeled orthonormal basis with shifted loss at most zero. The choice of basis can depend on the costs. The subset need not carry its own resolution of identity. The [exact Hesse classification](../qutrit-hesse-six-labels/Result.md) concerns this definition.

At 0.79313, 17 archived six-label resolutions and 64 generated resolutions were examined. Half the generated frames were real. The other half were complex. The sampling conditions on the weights are in census.py. Across the 1,620 triples, [the initial exchange](census.log) found 203 negative cut values and 306 unresolved rows. A triple in 45 of 81 frames gave a negative cut value. This experiment used the [redistribution test](../qutrit-adaptive-filter-triples/Result.md). It was not designed to optimize the common slack in the assignment inequalities.

[The direct common-slack search](local.log) then maximized the least shifted loss over normalized costs for every triple, using both repeated-label assignments and ternary slacks. It gave a negative maximum on precisely the 306 unresolved triples of the initial calculation, including at least one triple in every frame. All 1,620 runs returned Solved or AlmostSolved. The largest of the 81 frame minima was about −0.007402. None of these numerical maxima is an exact decision.

[Symmetric tests](subsets.log) give a limitation. At the same visibility, the least three-label maximum on the icosahedral real six rays was +0.00052909. On a tetrahedral qubit with its flag split into two labels, even the least four-label maximum was about +0.000451. For Two-Trine the least three-label maximum was about +0.04492, while four labels gave −0.005737. These results motivated testing all subsets of the Hesse configuration at its exact visibility.

The optimization introduces a traceless Hermitian matrix and two scalar variables for each distinct three-label set, as justified by the [unit-trace dual](../qutrit-pure-anchor-envelope/Result.md). The common lower bound enters each ternary matrix with factor \(1/3\), and each binary matrix with factor one. The reported objective omits a separate lower bound for constant assignments. For strict positivity this omission can be repaired whenever all the optimized prices are positive. Negative maxima give the same obstruction with the extra assignments.

Replay with NumPy, SciPy and Clarabel. The data are in the adjacent qutrit-interpolation-stress directory.

~~~sh
export PYTHONPATH=../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python census.py 64 4931
python local.py
python subsets.py
~~~
