# Source and license

[Peter Graham, *Every periodic orbit of period at most 70 for the classical Hénon map is a saddle*](https://github.com/6/clank-lab/tree/233c8c8ae6df1b40a460333009954329bbd64cde/results/henon-periodic-orbits), version 3, 2026, [DOI 10.5281/zenodo.25262751](https://doi.org/10.5281/zenodo.25262751). The upstream repository distributes its source under the [Apache License 2.0](LICENSE).

- [extrema.cpp](extrema.cpp) adapts [checks/p1.cpp](https://github.com/6/clank-lab/blob/233c8c8ae6df1b40a460333009954329bbd64cde/results/henon-periodic-orbits/checks/p1.cpp). The changes add an extremum filter, counters for strict and undecided comparisons, exception checks and compile-time selection of maxima or minima.
- [p1-selftest.py](p1-selftest.py) reproduces the [upstream rational arithmetic tests](https://github.com/6/clank-lab/blob/233c8c8ae6df1b40a460333009954329bbd64cde/results/henon-periodic-orbits/checks/p1-selftest.py) unchanged.
- [dyadic.cpp](dyadic.cpp) is a separate implementation using integer interval Newton elimination. It uses the orbit recurrence and the general strategy of exhaustive interval subdivision.
- [verify.py](verify.py) checks the computations and the prime-period controls. The control data are from [Graham’s whole-plane enumerations](https://github.com/6/clank-lab/blob/233c8c8ae6df1b40a460333009954329bbd64cde/results/henon-periodic-orbits/data/whole-plane.txt).

The numerical count of period 37 cycles was previously reported by Galias and Tucker in [Table 1](https://researchmgt.monash.edu/ws/portalfiles/portal/314454024/314452279_oa.pdf#page=2) and in [*Is the Hénon attractor chaotic?*](https://doi.org/10.1063/1.4913945). The claim here concerns completeness of the count over the plane.
