# Can a structure in the sea be invisible to waves?

Vlad-Andrei Pomirleanu, 23 December 2026. [Paper (PDF)](paper.pdf) · [Proofs](PROOF.md) · [Problem and sources](problem.md)

**Status:** partial answer to the open question. It is settled for waves from all directions and structures with an ordinary outer edge. Invisibility from one single direction in three dimensions stays open. The statements below have complete written proofs, numerical checks and three AI reviews. No human expert has read them.

A post or a rock in the sea scatters waves. Engineers have tried to surround it with other bodies, or with a shaped seabed, so that no scattered wave remains. Computer optimisation made the scattering very small. Porter and Newman (2014) and Newman (2014) took this as evidence that zero is possible. McIver (2014) proved that zero is not possible for one class of structures and left the general question open.

![Left: phase shift of a submerged circle. Right: scattering of an optimised ring cloak.](invisible.png)

## Result

The model is the standard linear theory of water waves of one frequency, with rigid, fixed structures that have volume.

1. **No perfect cloak.** No structure is invisible to waves from all directions if its outer edge has at least one ordinary part: a place where the edge only raises the bed, only digs it, or is a body over a flat bed. All shapes and combinations inside are allowed. A ring-shaped (axisymmetric) cloak of this type is not invisible from any direction. So the published ring-shaped designs scatter very little, but not zero, from every direction. A ring of separate cylinders cannot be invisible from all directions; for one single direction this is open.
2. **Invisible to a few waves only.** A structure that only removes water (bodies, raised bed), or only adds water (dug bed), is invisible to at most a finite number of independent waves. There are bounds for this number. For a submerged structure that only removes water, it is at most the number of slow-wave states over the structure.
3. **Small pits are always visible.** Draw the outline around a dug bed and count the area inside it, holes included. If this area is below 0.46 square wavelengths, the bed is not invisible to any wave, for all depths. The holes are important: a narrow ring moat with a dug area of 0.35 square wavelengths around an intact island can be invisible to the waves of one angular mode.
4. **Exact invisibility exists in special cases.** A circular pit is exactly invisible to the cylindrical waves of one angular mode for an infinite sequence of radii. In two dimensions, a long horizontal circular cylinder below the surface of deep water is exactly invisible to waves that come at a right angle. For each frequency with $`Ks>1/8`$ there is an infinite sequence of radii with this property ($`s`$ is the depth of the centre, $`K=\omega^2/g`$). Example: radius/depth = 0.98649 for $`Ks=2`$. Exact invisibility in two dimensions was known before for some small seabed shapes (Bonnet-Ben Dhia, Nazarov, Taskinen 2015), and it was known that the circle does not reflect.

## Why

Compare the wave with the structure and the wave without it. If the structure is invisible, the difference $`w`$ stays near the structure, and an exact energy balance gives

```math
\int|\nabla w|^2-K\int_{\rm surface}|w|^2=\int_{\rm dug\ part}|\nabla U|^2-\int_{\rm removed\ part}|\nabla U|^2
```

for a submerged structure in the incident wave $`U`$. The left side can be negative only for a finite number of independent fields $`w`$. But incident waves can be combined such that they are strong at one point of the outer edge and weak at the other parts of the structure. If the bed is raised there, the right side is negative for an infinite number of independent combinations. This is a contradiction. The case of a dug edge needs one more step.

In two dimensions there are only two incident waves (from the left, from the right), so there is no contradiction. For the circle and $`Ks>1/8`$, the phase shift grows without limit when the gap to the surface becomes small. Each time it passes 360°, the circle is invisible.

## Limits

- It stays open if a three-dimensional structure can be exactly invisible from *one* direction.
- Not excluded: an outer edge that adds and removes water at each point, or that is only a tunnel below an intact bed, and hulls that are tangent to the water surface at the waterline.
- The result does not say how small the scattering can become. The very good designs in the literature do not contradict it.
- Real water has viscosity and breaks. The computed invisible circles have a gap of 0.2% to 2% of the depth, and the gap goes to zero along the sequence. There, linear theory is a poor model.

## Files

| File | Content |
|---|---|
| `PROOF.md` | theorems, proofs, limits, references |
| `rings.py`, `fem.py` | two independent simulators for ring-shaped beds |
| `circle.py` | two independent methods for the submerged circle |
| `check_*.py`, `verify.sh` | checks; `./verify.sh` runs all in about 30 seconds |
| `verification.txt` | output of the last run |
| `paper.tex`, `paper.pdf` | the paper: introduction and the same proofs |
| `notes/research-record.md` | record of the work |
