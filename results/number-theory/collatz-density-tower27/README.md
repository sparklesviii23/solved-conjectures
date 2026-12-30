# Explicit positive density for Collatz, tower 27

**Status: partial.** The Collatz conjecture remains open. This entry lowers an explicit constant in a known positive-density theorem.

**Source:** Kenny Lau, [Explicit positive lower density for the Collatz conjecture, v2](https://hexagonmath.org/pdf/2610.00249v2), with the accompanying repository [AxiomMath/CollatzPositiveDensity](https://github.com/AxiomMath/CollatzPositiveDensity). Lau's density denominator is $D_A=2^{2^{2^{163}}}$. The community repository [1337isnot1337/collatz](https://github.com/1337isnot1337/collatz) has lowered it in steps; its latest checkpoint (`cafac98`) has tower 30 (not independently audited) and an audited tower 32.

**Result.** Let $C(n)=n/2$ for even $n$ and $C(n)=3n+1$ for odd $n$, and let $S(n)=(3n+1)/2^{v_2(3n+1)}$ on odd $n$. Put $L=77000000$, $k=5610998570$, $D_0=8707000000$, $E=4D_0+5+(k-1)(2\cdot3^L+2)$ and $b=E-8893222325$, where $8893222325=\lfloor k\log_2 3\rfloor$.

For all positive integers $N$ and $t$ with $3\nmid t$, at least $\lfloor N/(t^2\,2^{261+2b})\rfloor$ distinct positive odd $n<N$ reach $t$ under $C$, and reach the odd part of $t$ under $S$. With $u=\log(n/t)$, they do so within $\lfloor3u/\log(4/3)+439\sqrt{u\log u}\rfloor$ and $\lfloor u/\log(4/3)+170\sqrt{u\log u}\rfloor$ steps respectively.

The exponent satisfies $261+2b<(4k+1)3^L$, and $35+24727L/15601<2^{27}$ with $3^{15601}<2^{24727}$. So the density denominator is $D_A<2^{2^{2^{27}}}$: tower 27, with $\log_2\log_2\log_2 D_A<26.8629$.

**What is new.**
1. A written proof that the paid rows of Lau's Lemma 13.11(4) can be charged by a windowed one-sided discrepancy, using the length of each level set of the row. Together with two-program exact tables for heights $H\le26$, this gives a smaller paid mass.
2. That paid mass, combined with upstream's one-passage band (§274) and split raw/closing tails (§277), gives exact Fourier constants $7933$ at $A=173/100$ and $5773$ at $A=153/100$. The previous constant at $173/100$ was $261490$. A mutation audit checked that every binding margin is tight.
3. Composing $7933$ into upstream's centered nested-offset count, with the balanced-prefix cover lowered to $2^{30}$ and three other bookkeeping floors moved, closes the count at period $8707000000$ and width $77000000$. Upstream's latest are $206875000000$ and $629215000$.

**What is not claimed.** No proof or disproof of Collatz. No independent review yet of three ingredients: the windowed lemma, upstream's §277 split-tail argument, and the four moved floors. No Lean formalization. No priority claim. Tower 26 is not reached. On this route it is blocked by the seed's degree geometry and by the finite recurrence below a period of $3.6\cdot10^9$; [proof](proof.md) §319 records the measured obstructions. §320 explains, from float experiments that certify nothing, why raising the table height alone does not reach tower 20.

- [Written proof (§§317–320)](proof.md)
- [Replay script](verify.sh) and [output with hashes](verification.txt). It clones upstream at `cafac98`, applies [the patch](replay/windowed-b3-7932.zip), checks the patched tree hash, and reruns six byte-for-byte `cmp` replays (standard-library Python, exact `int`/`Fraction` arithmetic).
- The table programs `orbit25w.c` and `orbaudw.c` are inside the patch. Rebuilding them needs MPFR and OpenMP; regenerating sample raw outputs matched byte for byte (see the proof, §317).

Credits: Kenny Lau for the original theorem and constants, and Lech Mazur, as credited upstream; the contributors to 1337isnot1337/collatz (the Collatz dot 1 and dot 2 lanes and the B3, census and clock teams) for the machinery reused here; the b3-window lane for the windowed tables and programs.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
