# Searching for a quantitative simultaneous fidelity bound

**Numerical search only.** Given a resolving qutrit frame, draw distinct triples with probability proportional to the product of the three weights times the square of the Gram determinant. For each triple minimize the sum of singular values of the matrix of the three weighted vectors over simplex weights. Denote the square of this minimum by $g_*$. The visibility score is $(3\mathbb E_{\rm tilted} g_*-1)/2$. The [exact theorem](../qutrit-uniform-volume-certificate/Result.md) proves a different quantitative lower bound from the exploratory objective here.

[uniform.py](uniform.py) compares independent SLSQP fits on the simplex with a fast batched search. The [first run](strided.log) returned inconsistent values when passing the strided real gradient view. The [rerun](s.log) explicitly copies the gradient. The fast search includes extrapolation and a simple redistribution of negative weights, so it remains approximate. For example, on flagged tetrahedron the SLSQP estimate was 0.86237244 and the fast estimate was 0.86270057. This is a minimum-fidelity objective. The game for arbitrary matrix costs on the same frame has a different value.

[joint.py](joint.py) optimizes both frame and triple weights using unconstrained variables, a polar normalization of the frame and normalized squares for the three column weights. The objective subtracts $\nu/2$ and adds the sum of squared deficits of the frame weights below 0.1295, in the convention that these weights sum to three. Nine [directional derivative checks](joint.log) passed. There were 18 starts per size.

| Contacts | Lowest penalized objective |
|---|---:|
| [6](eq6.log) | 0.80352919 |
| [7](eq7.log) | 0.79983670 |
| [8](eq8.log) | 0.79772861 |
| [9](eq9.log) | 0.79312841 |

These finite searches support the stronger candidate score $v_H+\nu/2$. They do not prove that inequality. Near zero determinant, numerical truncation and the conditioning of singular vectors can affect the search.

With NumPy, SciPy, the [frame corpus](../qutrit-interpolation-stress/corpus.npz) and the sibling search modules, run

~~~sh
export PYTHONPATH=../qutrit-volume-transport:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python uniform.py >s.log
python joint.py >joint.log
for n in 6 7 8 9;do python joint.py eq$n $n 2 .5 18 815 >eq$n.log 2>&1;tail -2 eq$n.log;done
~~~
