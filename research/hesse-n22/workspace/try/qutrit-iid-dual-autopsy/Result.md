# Can the nearly zero iid dual come from one resolving frame?

**Floating diagnostic with an analytic consistency identity.** The [stored LP](../qutrit-iid-cost-grams/a1.npz) at 0.79313 has gap \(1.26542\cdot10^{-8}\) and 203 positive rows among 921, with total dual weight 1 to numerical precision. The [full dump](support.csv) includes every positive row, weight, spectrum, Gram geometry and price. See [autopsy.log](autopsy.log).

## Spectrum and determinants

Use the LP weights \(\mu\), with the three slots symmetrized. Let \(\delta_i=\lambda_{\min}(A_i|_{q_i^\perp})/\operatorname{tr}A_i\). The individual mean is .197765. The mean minimum over the three slots is .132984. Plane eigenvalues down to \(-6.3\cdot10^{-8}\) are numerical residuals.

| cutoff | individual CDF | CDF of triple minimum |
| ---: | ---: | ---: |
| .001 | .05435 | .09402 |
| .006 | .05546 | .09550 |
| .05 | .11298 | .20577 |
| .10 | .17999 | .29194 |
| .15 | .35436 | .55718 |
| .20 | .66837 | .91545 |
| .25 | .75531 | .98002 |
| .30 | .81451 | .98494 |
| .35 | .87490 | .98494 |

The Gram determinant D has mass .55619 at numerical zero (threshold \(10^{-7}\)), including .11390 on three distinct labels, .41565 on a single repeated pair and .02664 on a triple repetition. Its mean is .210800 and the upper tail reaches .67603. The largest dual row has mass .09969 with \(D=.65714\) and ratios near (.19715,.19713,.49857).

## Removing the normalization bias

A genuine distribution of independent draws with masses \(p_i\) would give LP weights proportional to
\[
  p_i p_j p_k (s_i+s_j+s_k)^2,
\]
because the LP normalizes the three price traces to sum to one and its score is quadratic. Thus raw LP moments need not be the frame moments. Mark i uniformly, multiply by the square of its **normalized** trace and renormalize. This removes the nuisance factor, leaving probabilities proportional to \(p_i s_i^2 p_j p_k\). The opposite pair is iid and independent of the marked slot. In particular its collision rate H and second-overlap excess \(\nu\) are the physical ones if the measure is realizable.

| distribution | mean \(x_{jk}\) | mean \(x_{jk}^2-1/6\) | H | mean D | mean \(D^2\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| raw | .344755 | .056558 | .165190 | .210800 | .117664 |
| marked price squared | .333333 | .069800 | .189812 | .222222 | .125641 |

Neither last column directly identifies the unweighted iid \(D^2\) moment of a physical frame. D still depends on the marked slot.

For any resolving frame, conditional on i, the expectation of D over j,k equals \(2/9\). Conditional on i,j it is \((1-x_{ij})/3\), by projecting the third vector onto the normal and taking its mean. Hence for **every** bounded function b of the marked label,
\[
   \mathbb E_{\rm marked} b_i(D-2/9)=0,\qquad
   \mathbb E_{\rm marked} b_i(\mathbf 1_{j=k}-H)=0.
\]
At \(b_i=\mathbf1_{\delta_i\le.20}\), the observed differences are +.025283 and −.035260. On this event the observed conditional means of D and H are .256451 and .142075. This is inconsistent with any single resolving frame of any cardinality. The first test function has range of length one, so its error alone gives a total variation obstruction of about .02528 for the marked law. This diagnosis concerns this particular numerical dual.

## Fits on genuine frames

A different question is whether the *eight aggregate moments* in the table excluding the two automatic marked first moments can be matched. [frames.py](frames.py) fitted them by least squares over complex isometries and positive prices, using three starts per size. Each fitted frame was then put through both the unrestricted all-assignment contact game at \(v_H\) and the [determinant-squared sum game](../qutrit-volume-transport/Result.md), optimizing the complementary costs again. The latter uses unnormalized prices within a triple. The all-assignment game normalizes the sum of the prices to the number of labels.

| n | largest moment error | maximum minimum loss | determinant game visibility |
| ---: | ---: | ---: | ---: |
| 6 | 4.7e−9 | −.047804 | .822566 |
| 7 | 5.1e−7 | −.048214 | .809282 |
| 8 | 2.5e−7 | −.054208 | .823261 |
| 9 | 5.5e−7 | −.057623 | .836880 |

[Fit and solver log](frames.log). Each file frame6.npz through frame9.npz records the rays, weights, fitting traces and numerical results. These fits show that coarse moments alone can be misleading. None of the four provides numerical evidence of separation. Finite searches cannot exclude another obstruction.

## Replay

From this directory use Python 3.11+ with NumPy, SciPy and Clarabel. The second command refits the frames, so the final digits can vary.

~~~sh
export PYTHONPATH=../qutrit-volume-transport:../qutrit-iid-cost-grams:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 autopsy.py
python3 frames.py
~~~
