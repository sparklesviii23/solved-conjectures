# Verification log

Run from this directory:

    python3 -B verify.py

Recorded output:

    PASS: 3,465 rulesets (2,151 linear, 1,314 quadratic), 3,583,346 residues; phase and swap controls rejected

The range is \(1\le a\le45\) and \(a<b\le100\). The script independently computes both conventions by integer mex, checks the initial length-\(a+b\) recurrence window against its translate by the proposed period, and verifies the equality on a complete residue system. Agreement of the two recurrence windows proves periodicity for all heaps of each tested ruleset. Separate controls on \((a,b)=(2,5)\) reject an off-by-one reflection phase and a missing \(0\leftrightarrow2\) swap. The [symbolic proof](proof.md) treats all parameters without enumerating them.
