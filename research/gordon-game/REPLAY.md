# Evidence and replay index

This research folder contains written arguments, exact checks and regression tests for restricted results. A regression test does not prove a statement for all sizes. Read the corresponding note for its assumptions, dependencies and the scope of its check. Run Python with assertions enabled. Some scripts use SymPy or other packages from their import lists. Use current Node.js for the JavaScript scripts.

## Written arguments and check notes

- [Gordon: simultaneous linear separation from every affine color–vertex identification](evidence/dec14-gordon-aff03.md)
- [Gordon: late separation and persistence with sparse but sufficiently large menus](evidence/dec14-gordon-afflate03.md)
- [dec14-gordon-attack01-replay.md](evidence/dec14-gordon-attack01-replay.md)
- [Gordon game: a direct terminal strategy against a diffuse opponent](evidence/dec14-gordon-attack01.md)
- [Gordon: avoiding the sparse centers](evidence/dec14-gordon-avoid.md)
- [Gordon: retrospective caps and low-weight visits](evidence/dec14-gordon-cap03.md)
- [Gordon game: forcing a color out of two](evidence/dec14-gordon-cone03.md)
- [Gordon's game: a linear number of White increments must receive varying replies](evidence/dec14-gordon-dictionary.md)
- [Gordon game: a deterministic strategy to prevent early termination](evidence/dec14-gordon-duration.md)
- [Gordon: moving weighted menus and retrospective L² occupancy](evidence/dec14-gordon-dyn03.md)
- [Gordon game: an exact endpoint correction by a two-wing pressure count](evidence/dec14-gordon-edge01.md)
- [Gordon: perforated monotone return certificate and the forcing hurdle](evidence/dec14-gordon-erosion03.md)
- [Gordon: a common two-landing terminal attack](evidence/dec14-gordon-fan01.md)
- [Gordon game: arbitrary fixed color–destination reserves fail by the second round](evidence/dec14-gordon-fibonacci.md)
- [Gordon game: any prescribed pair of colors from a bounded prefix](evidence/dec14-gordon-forcetwo03.md)
- [Gordon game: antipodal control throughout the dense-choice phase](evidence/dec14-gordon-half03.md)
- [Gordon game: an unrestricted chooser of boundedly many full proposals in the terminal phase](evidence/dec14-gordon-kpost01.md)
- [Gordon game: lagged cancellation, its true half-board horizon, and the interval-hitting issue](evidence/dec14-gordon-lag03.md)
- [Gordon game: a late target against adaptive local bias](evidence/dec14-gordon-lateatt03.md)
- [Gordon's game: linear escape from every bounded reply menu](evidence/dec14-gordon-menu.md)
- [Gordon game: a middle-start win after a prescribed two-fifths prefix](evidence/dec14-gordon-middle01.md)
- [Gordon: directed exit pressure after a mixing prefix](evidence/dec14-gordon-orientation03.md)
- [Targeting colors in the Gordon game](evidence/dec14-gordon-pair03.md)
- [Gordon: hitting one of two specified vertices beyond the square-root scale](evidence/dec14-gordon-pair59.md)
- [A reachable obstruction to thin joint deletion in Gordon's game](evidence/dec14-gordon-phantom-obstruction.md)
- [Gordon game: one virtual opening at an arbitrary legal prefix](evidence/dec14-gordon-phantom.md)
- [Gordon game: the local limit of uniform supplied endgames](evidence/dec14-gordon-poisson.md)
- [Gordon game: even remembering a bounded opening does not suffice](evidence/dec14-gordon-prefix.md)
- [Gordon: a quartic exit bound after a mixing prefix](evidence/dec14-gordon-quartic01.md)
- [Gordon: a linear number of ratio menu violations at distinct ratios on one path](evidence/dec14-gordon-ratio-count.md)
- [Gordon game: shadow continuation from every bounded odd prefix](evidence/dec14-gordon-ratio01.md)
- [Gordon game: forcing an escape from a two-choice ratio rule](evidence/dec14-gordon-ratio03.md)
- [Gordon: arbitrary bounded tables on a positive density of ratios fail](evidence/dec14-gordon-ratioall.md)
- [Gordon game: forcing an escape from a two-choice ratio rule](evidence/dec14-gordon-ratiobrief03.md)
- [Gordon game: simultaneous separation of the residual boards](evidence/dec14-gordon-separation.md)
- [Gordon: simultaneous shelter and attack after a mixing prefix](evidence/dec14-gordon-shelter03.md)
- [Gordon: terminal signatures and the sharp p=17 activation requirement](evidence/dec14-gordon-sinks.md)
- [Gordon: the terminal-depth constraints of early winning strategies](evidence/dec14-gordon-spectrum03.md)
- [Isbell's Gordon game: short traps against every static reply rule](evidence/dec14-gordon-static.md)
- [Gordon game: simultaneous sign control and crossing half the board](evidence/dec14-gordon-strong03.md)
- [Gordon: any short legal trace is compatible with a winning tail shadow](evidence/dec14-gordon-tail03.md)
- [Gordon game: forcing a prescribed set of vertices except one](evidence/dec14-gordon-targets03.md)
- [Gordon game: terminal forcing by permanent threat and color certificates](evidence/dec14-gordon-terminal.md)
- [Gordon: broad early thinning with sublinear broken signs](evidence/dec14-gordon-thinning.md)
- [Gordon game: against a chooser of two full proposals from the opening](evidence/dec14-gordon-two01.md)
- [Gordon game: two independent candidate moves, one-round balancing lemma](evidence/dec14-gordon-twolp01.md)
- [Gordon positions: a reachability theorem and two Geography embeddings](evidence/dec14-gordon-universal.md)
- [Gordon game: a sweep after an explicit cooperative prefix shorter than the half-prefix](evidence/dec14-gordon-walecki01.md)

## Code

Change to the `evidence` folder before running a command. Some exact replays can take several minutes.

- [dec14-gordon-attack01.py](evidence/dec14-gordon-attack01.py): `python3 dec14-gordon-attack01.py`.
- [dec14-gordon-dictionary.py](evidence/dec14-gordon-dictionary.py): `python3 dec14-gordon-dictionary.py`.
- [dec14-gordon-duration.py](evidence/dec14-gordon-duration.py): `python3 dec14-gordon-duration.py`.
- [dec14-gordon-edge01.py](evidence/dec14-gordon-edge01.py): `python3 dec14-gordon-edge01.py`.
- [dec14-gordon-erosion03.py](evidence/dec14-gordon-erosion03.py): `python3 dec14-gordon-erosion03.py`.
- [dec14-gordon-fan01.py](evidence/dec14-gordon-fan01.py): `python3 dec14-gordon-fan01.py`.
- [dec14-gordon-fibonacci.py](evidence/dec14-gordon-fibonacci.py): `python3 dec14-gordon-fibonacci.py`.
- [dec14-gordon-lag03.py](evidence/dec14-gordon-lag03.py): `python3 dec14-gordon-lag03.py`.
- [dec14-gordon-middle01.py](evidence/dec14-gordon-middle01.py): `python3 dec14-gordon-middle01.py`.
- [dec14-gordon-pair03.py](evidence/dec14-gordon-pair03.py): `python3 dec14-gordon-pair03.py`.
- [dec14-gordon-phantom-obstruction.py](evidence/dec14-gordon-phantom-obstruction.py): `python3 dec14-gordon-phantom-obstruction.py`.
- [dec14-gordon-phantom.py](evidence/dec14-gordon-phantom.py): `python3 dec14-gordon-phantom.py`.
- [dec14-gordon-sinks.js](evidence/dec14-gordon-sinks.js): `node dec14-gordon-sinks.js`.
- [dec14-gordon-sinks.py](evidence/dec14-gordon-sinks.py): `python3 dec14-gordon-sinks.py`.
- [dec14-gordon-spectrum03.py](evidence/dec14-gordon-spectrum03.py): `python3 dec14-gordon-spectrum03.py`.
- [dec14-gordon-static.py](evidence/dec14-gordon-static.py): `python3 dec14-gordon-static.py`.
- [dec14-gordon-tail03.py](evidence/dec14-gordon-tail03.py): `python3 dec14-gordon-tail03.py`.
- [dec14-gordon-terminal.py](evidence/dec14-gordon-terminal.py): `python3 dec14-gordon-terminal.py`.
- [dec14-gordon-universal.py](evidence/dec14-gordon-universal.py): `python3 dec14-gordon-universal.py`.
- [dec14-gordon-walecki01.py](evidence/dec14-gordon-walecki01.py): `python3 dec14-gordon-walecki01.py`.
