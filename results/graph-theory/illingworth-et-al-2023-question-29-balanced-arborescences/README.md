# 329 · Illingworth et al., Question 29 - Balanced red and blue outdegrees with spanning arborescences

**Status: Proved**

Four arc-disjoint spanning out-arborescences with the same root suffice for an outdegree difference of at most five at every vertex. Eight suffice for a difference of at most three. Each colour contains a spanning out-arborescence with the given root. The digraph can also contain extra arcs.

The proof divides the given arborescences into two groups. A degree bound of [Bansal, Khandekar and Nagarajan](https://doi.org/10.1137/080734340) gives one arborescence from each group. Each remaining arc affects the outdegree balance only at its tail, so the final choices can be made separately.

The question appears in Freddie Illingworth, Emil Powierski, Alex Scott and Youri Tamitegama, [Balancing connected colourings of graphs](https://doi.org/10.37236/11256), page 25.

## Files and checks

- [Problem](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The program checks 65,536 ordered inputs with four vertices and all local degree cases through 100 for the two bounds. The written proof applies to all finite orders.
