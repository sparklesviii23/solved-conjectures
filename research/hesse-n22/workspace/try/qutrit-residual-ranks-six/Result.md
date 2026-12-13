# Ordered prices for the three absent labels

**Exact necessary conditions. Floating fits at 0.79313.** See the [residual unitary argument](../qutrit-residual-price-six/Result.md). Give all six labels distinct price ranks, breaking ties by label. The three observed ranks and their positions determine the ranks of the three absent prices $h_1\le h_2\le h_3$. In the local problem use $h_1,h_3$ as variables and recover $h_2=\operatorname{tr}B-h_1-h_3$. On a complete frame the eigenvalues of $B$ are exactly $h_1,h_2,h_3$. [ranks.py](ranks.py) uses the necessary convex restrictions
$$
 h_1 I\preceq B\preceq h_3 I
$$
and imposes the full six-price order, nonnegativity and the global maximum-to-minimum price inequality. The initial local costs are sorted together with the eigenvalues of the previously fitted $B$.

Under uniform sampling the rank of the completion is uniform among the four remaining ranks. The centered rank and squared rank can multiply pair functions and a selected cost. The centered geometric terms can use the two fixed ranks as multipliers. Finally the centered indicators of rank inclusion multiply any of the six sorted prices. Their means vanish since each rank occurs with probability $1/2$. This gives 110 new free terms in the tested configuration. The program allows the six sorted prices to vary locally subject to these moment constraints. A full measurement would have one price list for all triples.

## Results

[Finite LP checks](assess.log) recompute the scores and dual averages and test the extra terms on five complete frames. The normalized price sum is two. For a genuine measure on uniform distinct triples the last two columns must agree as explained in the residual argument.

| Fit | Finite margin | Mean sum of selected squared prices | Mean trace of $B^2$ |
| --- | ---: | ---: | ---: |
| [Residual](../qutrit-residual-price-six/brief.log) | near zero | 0.521924 | 0.786784 |
| [Higher degree](../qutrit-residual-price-six/rich.log) | below $3\cdot10^{-8}$ | 0.474720 | 0.679795 |
| [With sorted prices](rough.log) | about 0.00001687 | 0.407885 | 0.411143 |

The last comparison uses lower weight degree and more rank terms. It is not a controlled comparison of a single added condition. Reports and recomputations can differ slightly from floating matrix operations. The signed coefficient penalty affects the finite dual box bound.

The [independent probe](probe.log) at seed 22341 found 69 negative scores in 3,402 retained local solves out of 3,966 sampled. The smallest was about −0.007106. Of the 69, 62 pass the elementary lower bounds on individual weights and pair sums. Status and residual filters skip unresolved cases as well as infeasible ones. These misses concern the score on local data, without verification of an extension to six jointly failing labels.

## Replay

Run here with NumPy, SciPy and Clarabel. First inspect the stored arrays.

~~~sh
export PYTHONPATH=../qutrit-residual-price-six:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python ../qutrit-residual-price-six/validate.py
python ranks.py
python assess.py
~~~

For the longer searches use a separate checkout with the adjacent [matrix game inputs](../qutrit-matrix-price-order/Result.md). These commands overwrite generated arrays and logs.

~~~sh
export PYTHONPATH=../qutrit-residual-price-six:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
cd ../qutrit-residual-price-six
python fitres.py ../qutrit-matrix-distinct-six/deepen brief 3 2 2 2 1 1 8 52 4413 >brief.log 2>&1;tail -4 brief.log
python fitres.py brief rich 3 3 2 2 1 1 8 80 7717 .0000002 >rich.log 2>&1;tail -4 rich.log
cd ../qutrit-residual-ranks-six
python trainrank.py ../qutrit-residual-price-six/rich rough 3 2 2 2 0 1 1 8 80 8896 .0000001 >rough.log 2>&1;tail -3 rough.log
python probe.py rough 12 22341 >probe.log
~~~
