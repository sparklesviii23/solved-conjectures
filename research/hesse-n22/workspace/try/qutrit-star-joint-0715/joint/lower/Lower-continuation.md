# Lower-band continuation at \(v=143/200\)

The exact all-case continuation covers \([3887/12500,801/2500]\).
The lower endpoint lies inside the inherited low band. The new upper
endpoint is \(0.3204\). [Rational table](143-200_3887-12500_801-2500_all.json)

The continuation retains the signed STAR contributions, the conditional
pair multiplier and the unconditional pair multiplier from the inherited
profile structure. The planted multipliers are zero. The checker verifies
the row polynomials and the full overlap intervals with rational Bernstein
arithmetic. The final \(10\times10\) table passed 100 weight–trace cells and
79,416 pair vertices in the standard mode. [Acceptance transcript](warm-denser-3204.log)

A warm fit to \(0.3201\) from the inherited \(0.32\) profile supplied the
starting point. Increasing the staggered overlap order to 500 then produced
exactly accepted proposals at \(0.32025\) and \(0.3204\). The final pair
floor in the numerical proposal was \(45/10^6\), and the row floor was
\(3/10^6\). Zero affine padding was used in the exact check.
[Proposal driver](fit.py)

A further warm proposal at \(0.3206\) failed exact pair checks with zero
padding and exact row checks with positive padding. The cold fit on
\([0.319,0.325]\) produced a negative numerical margin. These outcomes
leave the interval above \(801/2500\) open at this end.
