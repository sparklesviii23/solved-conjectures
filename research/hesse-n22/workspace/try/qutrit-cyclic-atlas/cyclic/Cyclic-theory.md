# Cyclic-sacrifice tilt for four rays

All numbers are floating point. Nothing here is certified.

## The family

Four unit vectors `ψ_0..ψ_3` in `C³`, every triple independent. For `d = 0..3` let `T_d` be the triple omitting `d`, `Pol_d = X(X†X)^{-1/2}` its polar basis with columns `p_i` (`i ∈ T_d`), and `s` a derangement of the labels (`s(d) ∈ T_d`).

**Tilt.** `U_d = Pol_d · exp(K_d)`, `K_d = |v⟩⟨p_s| − |p_s⟩⟨v|`, with `v` in the span of the other two polar columns.
Explicitly, with `θ = ‖v‖` and `m = v/θ`:

- sacrificed column: `cos θ · p_s + sin θ · m`;
- the direction `m` in the other two columns becomes `−sin θ · p_s + cos θ · m`;
- the direction orthogonal to `m` in their span is unchanged.

So each triple has four real parameters (`v ∈ C²`): an angle, a point of the projective line of directions, and a phase.

**Mixture.** The four tilted bases with weights `w_d` and intended labels. With uniform weights `t_i = 3/4` and the lock value is `v = 1 − (3/2) max_i (s_i + |b_i|)`.

Implementation: `cyclic_tilt.py` (NumPy, uniform weights), and `../modal/cyclic_tilt_gpu.py` (PyTorch, weights free).

## Where the form comes from

`gen_structure.py` takes the SDP-optimal bases on a line-free Hesse four-subset and computes `K = log(Pol†U)` in the polar basis. In every triple `K` has exactly four non-zero entries, those coupling the sacrificed column to the other two, all of modulus 0.0926; the entry between the two unsacrificed columns is zero. That is the Givens form above with `θ = 0.0926·√2 = 0.1309`.

The sacrifice map found there is `0↔3, 1↔2`: a product of two transpositions, not a four-cycle. The name "cyclic" is kept from the brief, but the code optimises over all nine derangements.

## Hesse `{0, 3, 5, 8}`

| Quantity | Value |
|---|---:|
| Four-label SDP | 0.78148486 |
| Polar bases, no tilt | 0.71472 |
| Tilt family, optimised (`verify_cyclic.py`) | 0.78148164 |
| Tilt family, zero-bias equal-`s` solution (`hesse_polish.py`) | 0.7814848558 |
| Largest `|b_i|` at that solution | 1.4e-15 |
| `s_i` (all four) | 0.1456767628 |
| Tilt angle (all four triples) | 0.13090028 |
| Fidelities | 0.79960 (sacrificed), 0.88168 (other two) |
| Best derangement | `(3, 2, 1, 0)` |

The family reproduces the SDP optimum on Hesse: solving `b_i = 0` and equal `s_i` by least squares gives residual 1.3e-15 and value 0.7814848558, matching the SDP to its accuracy. The other derangements reach at most 0.77091.

The tilt angle 0.13090028 is close to `π/24 = 0.13089969` but differs by 6e-7, well above the solver residual, so it is not `π/24`.

## Other sets

| Set | Four-label SDP | Polar | Tilt family, uniform weights | Gap to SDP |
|---|---:|---:|---:|---:|
| Hostile-phase set | 0.71212 | 0.58841 | 0.61068 | 0.101 |
| Dodging-cone subset (2,3,4,8) | 0.82343 | 0.70530 | 0.78243 | 0.041 |

- On the dodging-cone subset the family still passes 3/4, but is 0.041 below the SDP.
- On the hostile-phase set it is 0.10 below the SDP. Both the SDP and the family fail 3/4 there.
- So the uniform-weight family is exact at Hesse and not optimal in general. Two things it lacks: unequal weights on the four triples, and blocks other than one basis per triple. The GPU script frees the weights; it does not add other blocks.

## What is not established

- No closed form for `v` in terms of the Gram matrix. The entries of `K` are not a fixed-phase multiple of the fourth ray's polar coordinates.
- No passing region. The family's value on general sets is only known through optimisation.
