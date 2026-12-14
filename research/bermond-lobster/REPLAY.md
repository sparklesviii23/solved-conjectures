# Evidence and replay index

This research folder contains written arguments, exact checks and regression tests for restricted results. A regression test does not prove a statement for all sizes. Read the corresponding note for its assumptions, dependencies and the scope of its check. Run Python with assertions enabled. Some scripts use SymPy or other packages from their import lists. Use current Node.js for the JavaScript scripts.

## Written arguments and check notes

- [Pairing arbitrarily many owners across two long label intervals](evidence/bermond_full_02_chambers.md)
- [One bare vertex between nonempty runs: a local contact theorem](evidence/bermond_full_02_contacts.md)
- [Stretching one prescribed edge of any tree with arbitrary direct demands](evidence/bermond_full_02_cut.md)
- [Unrestricted two-level attachments once the head count is linear](evidence/bermond_full_02_dark.md)
- [Singleton arms distributed on arbitrary trees: a linear sufficient count](evidence/bermond_full_02_freearms.md)
- [Long total spine with only a bounded number of marked sites](evidence/bermond_full_02_marked.md)
- [Mixed α block with a five-head interior](evidence/bermond_full_02_mix.md)
- [Exact odd-width interface for three isolated sites](evidence/bermond_full_02_oddports.md)
- [A moving difference reserve for arbitrary singleton-arm multiplicities](evidence/bermond_full_02_relay.md)
- [Two-sided width-independent insertion at a bare terminal](evidence/bermond_full_02_runpump.md)
- [Every pattern of adjacent heads, when every true width is at least three and bare sites are isolated](evidence/bermond_full_02_runs.md)
- [Contiguous F ranks starting at −3](evidence/bermond_full_02_three.md)
- [An explicit alternating-site construction with arbitrary positive head widths](evidence/bermond_full_04_apron.md)
- [Isolated positive heads and arbitrary runs of direct leaves](evidence/bermond_full_04_directrun.md)
- [Residue transport through a junction of arbitrary width](evidence/bermond_full_04_exclusion.md)
- [Two junctions facing one another](evidence/bermond_full_04_faces.md)
- [A linear threshold with one wide owner and a positive wide fraction](evidence/bermond_full_04_hall.md)
- [Isolated heads with arbitrary gaps and arbitrary positive widths](evidence/bermond_full_04_isolated.md)
- [Arbitrarily many isolated vacancies between unrestricted positive runs](evidence/bermond_full_04_mortar.md)
- [Nonadjacent decorated sites, without a degree or spacing cap](evidence/bermond_full_04_nonnegative.md)
- [A bare internal site removes the singleton-head condition](evidence/bermond_full_04_onehole.md)
- [Three odd runs with a singleton middle run and at least one longer outer run](evidence/bermond_full_04_outer.md)
- [A stronger junction criterion, including a prime-modulus class with no width congruence](evidence/bermond_full_04_prime.md)
- [One bare site between runs of stars: a sufficient parity language](evidence/bermond_full_04_runs.md)
- [Three isolated heads with independent direct leaves at their supports](evidence/bermond_full_04_triple.md)
- [Two sites supplied only with widths at least two](evidence/bermond_full_04_two2.md)
- [An explicit cutoff for a fixed number of chains, and a v1.6 audit](evidence/bermond_full_04_v16.md)
- [An α bridge for two long outer runs and a single middle star](evidence/bermond_full_04_virtual.md)

- [bermond_full_02_macro.md](evidence/bermond_full_02_macro.md)

- [bermond_full_02_gaps.md](evidence/bermond_full_02_gaps.md)

## Code

Change to the `evidence` folder before running a command. Some exact replays can take several minutes.

- [bermond_full_02_chambers.py](evidence/bermond_full_02_chambers.py): `python3 bermond_full_02_chambers.py`.
- [bermond_full_02_contacts.py](evidence/bermond_full_02_contacts.py): `python3 bermond_full_02_contacts.py`.
- [bermond_full_02_cut.py](evidence/bermond_full_02_cut.py): `python3 bermond_full_02_cut.py`.
- [bermond_full_02_dark.py](evidence/bermond_full_02_dark.py): `python3 bermond_full_02_dark.py`.
- [bermond_full_02_freearms.py](evidence/bermond_full_02_freearms.py): `python3 bermond_full_02_freearms.py`.
- [bermond_full_02_marked.py](evidence/bermond_full_02_marked.py): `python3 bermond_full_02_marked.py`.
- [bermond_full_02_mix.py](evidence/bermond_full_02_mix.py): `python3 bermond_full_02_mix.py`.
- [bermond_full_02_oddports.py](evidence/bermond_full_02_oddports.py): `python3 bermond_full_02_oddports.py`.
- [bermond_full_02_relay.py](evidence/bermond_full_02_relay.py): `python3 bermond_full_02_relay.py`.
- [bermond_full_02_runpump.js](evidence/bermond_full_02_runpump.js): `node bermond_full_02_runpump.js`.
- [bermond_full_02_runs.js](evidence/bermond_full_02_runs.js): `node bermond_full_02_runs.js`.
- [bermond_full_02_three.py](evidence/bermond_full_02_three.py): `python3 bermond_full_02_three.py`.
- [bermond_full_04_apron.py](evidence/bermond_full_04_apron.py): `python3 bermond_full_04_apron.py`.
- [bermond_full_04_directrun.js](evidence/bermond_full_04_directrun.js): `node bermond_full_04_directrun.js`.
- [bermond_full_04_exclusion.py](evidence/bermond_full_04_exclusion.py): `python3 bermond_full_04_exclusion.py`.
- [bermond_full_04_faces.py](evidence/bermond_full_04_faces.py): `python3 bermond_full_04_faces.py`.
- [bermond_full_04_hall.py](evidence/bermond_full_04_hall.py): `python3 bermond_full_04_hall.py`.
- [bermond_full_04_isolated.js](evidence/bermond_full_04_isolated.js): `node bermond_full_04_isolated.js`.
- [bermond_full_04_mortar.py](evidence/bermond_full_04_mortar.py): `python3 bermond_full_04_mortar.py`.
- [bermond_full_04_nonnegative.js](evidence/bermond_full_04_nonnegative.js): `node bermond_full_04_nonnegative.js`.
- [bermond_full_04_onehole.py](evidence/bermond_full_04_onehole.py): `python3 bermond_full_04_onehole.py`.
- [bermond_full_04_outer.py](evidence/bermond_full_04_outer.py): `python3 bermond_full_04_outer.py`.
- [bermond_full_04_runs.py](evidence/bermond_full_04_runs.py): `python3 bermond_full_04_runs.py`.
- [bermond_full_04_triple.py](evidence/bermond_full_04_triple.py): `python3 bermond_full_04_triple.py`.
- [bermond_full_04_two2.py](evidence/bermond_full_04_two2.py): `python3 bermond_full_04_two2.py`.
- [bermond_full_04_v16.py](evidence/bermond_full_04_v16.py): `python3 bermond_full_04_v16.py`.
- [bermond_full_04_virtual.py](evidence/bermond_full_04_virtual.py): `python3 bermond_full_04_virtual.py`.
- [bermond_full_02_macro.py](evidence/bermond_full_02_macro.py): `python3 bermond_full_02_macro.py`.

[macro.py](evidence/macro.py) is the local helper for the free-arm and relay scripts.
- [bermond_full_02_gaps.js](evidence/bermond_full_02_gaps.js): `node bermond_full_02_gaps.js`.
