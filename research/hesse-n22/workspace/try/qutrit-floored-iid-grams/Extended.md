# Extended stress sample at the stopping point

**Floating only.** See the [original experiment](Result.md) for definitions. The larger training set adds the 42 lowest-scoring geometries from each of four earlier fresh samples, with duplicates removed. The independent stress test uses seed 34830 and two additional starts per geometry. The [score replay](audit-extended.log) checks the stored records against their own fitted model.

| Label bound | Floor | Defect floor | Fresh scores below −1e−7 | Minimum score |
|---|---:|---:|---:|---:|
| 6 | .225 | 0 | 47/1779 | −.00192497 |
| 6 | .250 | 0 | 11/1773 | −.01282058 |
| 6 | .275 | 0 | 2/1762 | −.00121065 |
| 9 | .490 | .030 | 40/1582 | −.00071104 |

The fits for nine labels at (.475,.01) and (.49,.001) collapsed. The first run encountered a disk space error. The repeat was stopped at the requested pause. The records for six labels at .30 and nine at (.48,.03) and (.49,.003) are partial training snapshots. They have no extended fresh-test outcome. The initial .30 result of 0/511 remains a finite test. There is no proved overlap with the anchor interval. Local adverse triples need not be jointly realizable in a frame.

Re-evaluate saved scores with the following commands. The last line is an optional full search restart after reproducing the initial sweep.

~~~sh
export PYTHONPATH=../qutrit-iid-global-mean:../qutrit-iid-cost-grams:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 audit.py hard
python3 hard.py 3
~~~
