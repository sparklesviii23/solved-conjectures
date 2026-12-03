# Attempt to disprove qutrit Hesse extremality

**No counterexample found.** Sixteen adversarial searches over general qutrit measurements, each minimising the exact unrestricted projective threshold, all ended at or above `t_3 = (1 + 4cos(π/9))/6 ≈ 0.7931284`. Everything here is floating point; nothing is certified, and a failed search is not a proof.

## Method

`full_sdp.py` computes the unrestricted threshold `v*(E)` of an `n`-outcome qutrit measurement as one SDP. A qutrit measurement is projective-simulable exactly when it is a mixture of unit-trace three-outcome blocks on label triples, (trace 1, trace 2) two-outcome blocks on ordered label pairs, and trivial one-label blocks (Oszmaniec, Guerini, Wittek, Acín 2017). All bases and all relabellings are covered; no library is fixed.

Validation:

| Measurement | SDP value | Reference |
|---|---:|---:|
| Hesse SIC | 0.7931287 | `t_3` = 0.7931284 |
| Flagged qubit tetrahedron (5 outcomes) | 0.79845220473 | archive landmark 0.79845220447136 |

Solver accuracy near Hesse is about 3e-7, so only a gap above 1e-5 would count.

`hunt.py` runs CMA-ES (3,500 evaluations per run, 16 runs) over the rows of an isometry, so weights and directions are both free.

## Results

| Family | Outcomes | Start | Minimum `v*` | Minus `t_3` |
|---|---:|---|---:|---:|
| rank one | 9 | random | 0.7931644 | +3.6e-05 |
| rank one | 9 | reweighted Hesse | 0.7931650 | +3.7e-05 |
| rank one | 10 | Hesse plus one outcome | 0.7931690 | +4.1e-05 |
| rank one | 9 | perturbed Hesse | 0.7932234 | +9.5e-05 |
| rank one | 11 | random | 0.7932324 | +1.0e-04 |
| rank one | 12 | random | 0.7936042 | +4.8e-04 |
| rank one | 6 | random | 0.7984536 | +5.3e-03 |
| rank one | 5 | random | 0.7984557 | +5.3e-03 |
| rank one | 7 | random | 0.7984625 | +5.3e-03 |
| rank one | 9 | clustered | 0.7984769 | +5.4e-03 |
| rank one | 9 | real | 0.7985437 | +5.4e-03 |
| rank one | 10 | random | 0.7985805 | +5.5e-03 |
| rank at most two | 7 | random | 0.7992546 | +6.1e-03 |
| rank at most two | 6 | random | 0.7995753 | +6.5e-03 |
| rank one | 8 | random | 0.8033193 | +1.0e-02 |
| rank at most two | 9 | random | 0.8040928 | +1.1e-02 |

Two attractors appear:

- **Hesse.** Random nine-outcome starts, and starts with 10 to 12 outcomes, descend to equal traces near 1/3 and a value just above `t_3`; surplus outcomes shrink toward zero trace.
- **Flagged tetrahedron.** Starts with 5 to 7 outcomes, and several nine- and ten-outcome starts, settle at 0.79845, with traces near 1/2 (and one near 1 for five outcomes).

No run went below `t_3`, so none went below 3/4. The searches that reach Hesse from random starts are evidence for the conjecture, not against it.

## Limits

- 16 runs of 3,500 evaluations; most had not fully converged (the Hesse-type runs are still 4e-5 to 5e-4 above `t_3`).
- Effects of rank three, more than 12 outcomes, and structured families outside these starts were not searched.
- Dimension four was not attacked here.

Files: `full_sdp.py`, `hunt.py`, `hunt.log`, `hunt_results.json` (final parameter vectors).
