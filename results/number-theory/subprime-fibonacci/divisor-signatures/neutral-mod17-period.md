# mod-17 E-token clock in the neutral E/B/C sector

Consider positive primitive neutral E=A², B, C phase itineraries with D absent, in the same large-odd-sum central checkpoint sector as the earlier 89-update lower. If a genuine E-containing cycle has 17 not dividing its common-height coordinate H=2x+5y at any checkpoint, then its total number e of parsed E tokens is a positive multiple of eight. In particular any such cycle has at least 131 ordinary updates. If 17 divides H, a different character gives at least 99 ordinary updates. Thus 99 is unconditional within this E-containing neutral sector without D. These are necessary restrictions, not cycle existence or Conway closure.

Write Z=3x−y. From the exact equations H_after=(100H+36Z)/100, Z_after=Z/100 for E, and Z=(17x−H)/5, substitution gives
    H_after=(464H+612x)/500,   x_after=(27H+41x)/500.
Since 612≡0 mod17 and 464/500≡8 mod17, each E multiplies H by eight modulo 17, while B and C preserve H even as integers. Divisibility by seventeen is therefore invariant in this sector. The multiplier 8 has order eight, since 8²≡13 and 8⁴≡−1 mod17. Periodicity of H and its invertibility modulo 17 force e≡0 mod8.

Let b,c count maximal E runs immediately following B or C, respectively, in a cycle. The exact height charge gives b≥1 and c>7b, so c≥8. Every such run contains at least one E; therefore e≥b+c≥9 and the new congruence forces e≥16. Distinct preceding B and C tokens cost at least 3b+4c ordinary updates, and every E token costs six, giving 6e+3b+4c≥131. This bound applies to the actual return period in the deterministically parsed sector, not to an arbitrary enlarged symbolic period.

**The complementary height-zero branch.** If H=0 mod17, the primitive pair has x≠0 mod17 (otherwise H=2x+5y gives y=0 mod17). On this invariant line, B,C,E multiply x respectively by 5,14,1 mod17, using x'_B=(3H−x)/10, x'_C=(H+x)/28 and the E formula above. The element 14 has order sixteen, and 5=14^13. If B_tot,C_tot count all such tokens, a cycle thus needs C_tot≡3 B_tot mod16. The earlier inequalities already give e≥9, B_tot≥1, C_tot≥8. If an ordinary period were below 99, the extra cost 3(B_tot−1)+4(C_tot−8) could be at most nine, so 1≤B_tot≤4 and 8≤C_tot≤10. Only (3,9) can satisfy that congruence in this rectangle, and it costs ten extra, contradiction. No assertion is made that any itinerary meets the lower bound.

**Additional exact projective structure.** In the coprime-to-17 sector set u=x/H mod17. Then B acts by (3-u)/10, C by (1+u)/28 and E by 2-2u, all in F17. The last two share fixed point 12 and therefore commute projectively in this modulus, though their real height effects differ. The B fixed point is 8. This yields a finite phase clock with external height factor 8^e, rather than a fixed-H sieve only. It also shows why the modulus alone may permit C/E spacers: if they enter at 12 their residue never moves. No density conclusion follows.

[Exact arithmetic replay](verify_neutral_mod17_period.js).
