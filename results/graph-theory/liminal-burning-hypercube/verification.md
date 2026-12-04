# Verification log

The earlier marker proof gave \(n\ge10k+30\). The refined proof replaces long private-marker bands by equal-weight tags in the middle and two small-rank blocks at the ends. It gives \(n\ge\max(7,2k+2\lceil\log_2 k\rceil)\) under the source's current-menu rule.

Run from this directory:

    python3 -B verify.py

Recorded output:

    PASS: 69 constructions, k=2..24, three dimensions per k, and nested-menu control

For each \(k\) the code verifies the threshold dimension and the dimensions one and three higher. It checks every pair of menus and every possible first source, rather than sampling complete games. It also checks the terminal menu, first-round freshness and a deliberately nested menu that must fail. The symbolic proof covers the remaining integers.
