# Can a structure in the sea be invisible to waves?

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs](PROOF.md) · [Problem and sources](problem.md)

**Status:** the question has two answers. *From one direction: yes*, exact invisibility exists in water of finite depth. *From all directions: no*, for each structure with an ordinary outer edge. One special type of outer edge stays open (see Limits). The statements below have complete written proofs and numerical checks. They have not been peer reviewed.

A post or a rock in the sea scatters waves. Engineers have tried to surround it with other bodies, or with a shaped seabed, so that no scattered wave remains. Computer optimisation made the scattering very small. Porter and Newman (2014) and Newman (2014) took this as evidence that zero is possible. McIver (2014) proved that zero is not possible for one class of structures and left the general question open.

![Left: a seabed that hides a post from one wave direction. Right: scattering of the post with this seabed against the wave direction.](onedir.png)

*Left: a seabed that hides the post in its centre from a wave in the x-direction. Right: the scattering is zero for 0° and 180°, but large for most other directions.*

## Result

The model is the standard linear theory of water waves of one frequency, with rigid, fixed structures that have volume.

1. **A cloak for one direction exists.** In water of finite depth there is an uneven seabed, with heights as small as we want, that is exactly invisible to a wave from one direction and from the opposite direction. Such a seabed can also hide a thin post or another thin body: with the seabed, the body causes no scattered wave at all in the far field. The example in the figure has a post with a radius of 0.1 water depths and bed heights up to 11% of the depth. The proof shows that such a bed exists for each frequency; it does not give a formula for it.
2. **No perfect cloak for all directions.** No structure is invisible to waves from all directions if its outer edge has at least one ordinary part: a place where the edge only raises the bed, only digs it, is a body over a flat bed, or is a body above a trench that is less deep than the body is thick. All shapes and combinations inside are allowed. A ring-shaped (axisymmetric) cloak of this type is not invisible from any direction. So the published ring-shaped designs scatter very little, but not zero, from every direction.
3. **Invisible to a few waves only.** A structure that only removes water (bodies, raised bed), or only adds water (dug bed), is invisible to at most a finite number of independent waves. There are bounds for this number. For a submerged structure that only removes water, it is at most the number of slow-wave states over the structure.
4. **Small pits are always visible.** Draw the outline around a dug bed and count the area inside it, holes included. If this area is below 0.46 square wavelengths, the bed is not invisible to any wave, for all depths. The holes are important: a narrow ring moat with a dug area of 0.35 square wavelengths around an intact island can be invisible to the waves of one angular mode.
5. **Other exact cases.** A circular pit is exactly invisible to the cylindrical waves of one angular mode for an infinite sequence of radii. In two dimensions, a long horizontal circular cylinder below the surface of deep water is exactly invisible to waves that come at a right angle. For each frequency with $`Ks>1/8`$ there is an infinite sequence of radii with this property ($`s`$ is the depth of the centre, $`K=\omega^2/g`$). Example: radius/depth = 0.98649 for $`Ks=2`$. Exact invisibility in two dimensions was known before for some small seabed shapes (Bonnet-Ben Dhia, Nazarov, Taskinen 2015), and it was known that the circle does not reflect.

## Why

**All directions.** Compare the wave with the structure and the wave without it. If the structure is invisible, the difference $`w`$ stays near the structure, and an exact energy balance gives

```math
\int|\nabla w|^2-K\int_{\rm surface}|w|^2=\int_{\rm dug\ part}|\nabla U|^2-\int_{\rm removed\ part}|\nabla U|^2
```

for a submerged structure in the incident wave $`U`$. The left side can be negative only for a finite number of independent fields $`w`$. But incident waves can be combined such that they are strong at one point of the outer edge and weak at the other parts of the structure. If the bed is raised there, the right side is negative for an infinite number of independent combinations. This is a contradiction. The case of a dug edge needs one more step.

In two dimensions there are only two incident waves (from the left, from the right), so there is no contradiction. For the circle and $`Ks>1/8`$, the phase shift grows without limit when the gap to the surface becomes small. Each time it passes 360°, the circle is invisible.

**One direction.** For one wave there are many bed shapes for which the scattering is zero at first order in the bed height, in all outgoing directions. The rest is of second order. A small correction of the bed can remove it for all outgoing directions together, with one exception: the wave that leaves at 90° to the incident wave. This last number is positive for one bed shape and negative for another one, so it is zero for a shape between them. A fixed-point theorem makes this argument exact.

## Limits

- The one-direction cloak needs a seabed, so it is for water of finite depth. In infinitely deep water this question stays open in three dimensions. It is for one frequency, and it hides *thin* bodies. It is not proved that each large body can be hidden.
- For most other wave directions, the seabed in the figure scatters more than the post alone.
- Not excluded for all directions: an outer edge that adds and removes water at each point such that the removed water does not dominate (for example a body above a deeper trench along the whole edge), or that is only a tunnel below an intact bed, and hulls that are tangent to the water surface at the waterline.
- The result does not say how small the scattering can become. The very good designs in the literature do not contradict it.
- Real water has viscosity and breaks. The computed invisible circles have a gap of 0.2% to 2% of the depth, and the gap goes to zero along the sequence. There, linear theory is a poor model.

## Later results

[OPEN_CASES.md](OPEN_CASES.md) treats a part of the cases that the list above leaves open (not peer reviewed). In short, these structures are not invisible from all directions:

- dug parts and tunnels that open into the water outside the outline of the bodies;
- a body with a vertical or round edge above a trench of any depth;
- a body above a trench whose edges close smoothly or as wedges, unless trench and body are in one special balance at the edge;
- a flat plate on the surface, and most hulls that are tangent to the surface at the waterline, with no trench below that edge.

Two more results: the beds constructed in the proof that hide a thin post of radius $`a`$ scatter an amplitude of order at least $`a`$ from the worst direction (the post alone: $`a^2`$), and a structure that absorbs energy is not exactly invisible to any wave. Still open: one direction in infinitely deep water, large bodies, the balanced edges, some other edge shapes, and a general lower bound for the scattering.

## Files

| File | Content |
|---|---|
| `PROOF.md` | theorems, proofs, limits, references |
| `rings.py`, `fem.py` | two independent simulators for ring-shaped beds |
| `circle.py` | two independent methods for the submerged circle |
| `bed3d.py`, `volume3d.py` | two independent simulators for beds without symmetry, with or without a post |
| `design_bed.py`, `beds.npz` | search for a bed that is invisible from one direction, and the two final beds |
| `check_*.py`, `verify.sh` | checks; `./verify.sh` runs all in about one minute |
| `figure.py`, `figure_onedir.py` | the figures |
| `verification.txt` | output of the last run |
| `paper.tex`, `paper.pdf` | the paper: introduction and the same proofs |
| `OPEN_CASES.md` | later results A to H with proofs, and what is still open |
| `check_trench.py`, `check_steep.py`, `check_wedge.py` | tests for the later results (about 15 s, 3 s and 20 s; not part of `verify.sh`) |
| `notes/research-record.md` | record of the work |

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
