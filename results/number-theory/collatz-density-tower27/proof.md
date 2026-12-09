# Written proof: windowed B3 constant and tower-27 composition

These are sections 317–320 of `research/lau-density-constants.md` in [1337isnot1337/collatz](https://github.com/1337isnot1337/collatz) at commit `cafac98` with the patch in [`replay/windowed-b3-7932.zip`](replay/windowed-b3-7932.zip) applied. Section numbers (§194, §274, §277, §314, …) refer to that file; the earlier sections are upstream's, credited there. Equation references to Lau are to [Lau v2](https://hexagonmath.org/pdf/2610.00249v2).

## 317. Bound the paid rows by the windowed one-sided discrepancy

This section proves the windowed paid-mass bound used by `scripts/lau_density_b3_window_ladder.py` and records its tables. It changes only B3.6, the discrepancy term of §194's paid mass.

**Rows.** In the paid continuation of a black point with gap \(\omega\ge\mathrm{lo}\ge680\) and height \(H\), the pair \((c,o)\), \(2\le c\le H\), \(1\le o\le c\), contributes \(q(c)\sum_{r\ge1}R_{l}(r)\,v_{c,o}(r+a)\) with \(l=l_{c,o}=\omega+o-c\). Here \(R_l(r)=\binom{l-1}{2r-3}2^{-l}\) for \(r\ge2\), \(R_l(1)=0\), and \(v_{c,o}(k)\) is §194's rounded sequence \(\min(1,\mathrm{xc}_{c,o}(9^ks\bmod2^H)+2^{-38})\) of period \(L=2^{H-3}\) [Lau v2, Lemmas 13.11–13.13; §194 B3.3, B3.6]. The shift \(a\) is common to all pairs, and the row depends on \((c,o)\) only through \(d=c-o\in[0,H-1]\), since \(l=\omega-d\). Lau's Lemma 13.11 gives \(\sum_rR_l(r)=1/4\). The binomial coefficients are unimodal, so every level set \(I(\lambda)=\{r:R_l(r)\ge\lambda\}\), \(\lambda>0\), is an interval of integers. Lemma 10.11 gives \(\max_rR_l(r)\le(2(3l-1))^{-1/2}\). For every row in the band, \(l\ge\omega-H+1\ge\mathrm{lo}-H+1\). Hence \(\max R_l\le M=1/\lfloor\sqrt{2(3(\mathrm{lo}-H+1)-1)}\rfloor\).

**Grouped sequences.** Put \(V_d=\sum_{c-o=d}q(c)v_{c,o}\), \(\bar V_d\) its mean over a period, and \(Q_d(k)=\sum_{j<k}(V_d(j)-\bar V_d)\), extended \(L\)-periodically. Define
\[
 D^+_d(t)=\max_u\max_{0\le t'\le t}\bigl(Q_d(u+t')-Q_d(u)\bigr),\qquad D^+(t)=\sum_dD^+_d(t).
\]
Each \(D^+_d\) is nondecreasing, and \(D^+_d(t)=D^+_d(L)\) for \(t\ge L\), because \(Q_d\) has period \(L\).

**Lemma.** For every row \(R_l\) of the band and every \(a\),
\[
 \sum_{c-o=d}q(c)\sum_rR_l(r)v_{c,o}(r+a)\le\frac{\bar V_d}4+\int_0^MD^+_d\bigl(\lfloor1/(4\lambda)\rfloor\bigr)\,d\lambda .
\]
*Proof.* The left side is \(\sum_rR_l(r)V_d(r+a)=\bar V_d/4+\sum_rR_l(r)(V_d(r+a)-\bar V_d)\). Write \(R_l(r)=\int_0^{\max R_l}\mathbf 1[r\in I(\lambda)]\,d\lambda\). Then
\[
 \sum_rR_l(r)(V_d(r+a)-\bar V_d)=\int_0^{\max R_l}\sum_{r\in I(\lambda)}(V_d(r+a)-\bar V_d)\,d\lambda .
\]
The inner sum is a window increment of \(Q_d\), of length \(|I(\lambda)|\). By Markov's inequality, \(\lambda|I(\lambda)|\le\sum_rR_l(r)=1/4\), so \(|I(\lambda)|\le\lfloor1/(4\lambda)\rfloor\). As \(D^+_d\) is nondecreasing, the inner sum is at most \(D^+_d(\lfloor1/(4\lambda)\rfloor)\). Finally \(\max R_l\le M\) and \(D^+_d\ge0\). \(\square\)

This is the proof of Lau's Lemma 13.11(4) with the length of each level set kept. Lau bounds every window increment by the full range \(D\) and obtains \(D\max R_l\). Summing over \(d\) and adding §194's exact tail \((H^2+3H+4)/2^{H+2}\), the Lemma 13.11(1) horizontal truncation \(4e^{-2\mathrm{lo}/289}\) and the perturbation (unchanged), the band's paid mass is
\[
 q_i=\max_{s\in\{1,3,5,7\}}\bigl(q_{H,s}+E_{H,s}(M)\bigr)+4e^{-2\mathrm{lo}/289},\qquad
 E_{H,s}(M)=\int_0^MD^+_{H,s}\bigl(\lfloor1/(4\lambda)\rfloor\bigr)\,d\lambda .
\]
The checker bounds \(E\) from above on the grid \(t_g=\lfloor2^{g/4}\rfloor\), \(0\le g\le4(H-3)\): on \(\lambda\in(1/(4t_g),1/(4t_{g-1})]\) the window length is below \(t_g\), so it uses \(D^+(t_g)\) there, and \(D^+(L)\) for \(\lambda\le1/(4L)\). Since \(D^+(t)\le\sum_{c,o}q(c)\mathrm{rg}_{c,o}=D_{H,s}\), the checker also asserts \(E_{H,s}(M)\le D_{H,s}M\): the new bound is never worse than §194. All other side conditions of §194 are unchanged, including \(\mathrm{lo}\ge680\) from Lemma 13.11(1).

**Tables.** `scripts/b3_tables/orbit25w.c` and `orbaudw.c` extend the two audited §194 table programs. They compute \(D^+_{d}(t)\) on the grid for each \((H,s)\), \(H\in\{10,19,21,\dots,26\}\), \(s\in\{1,3,5,7\}\). `orbit25w.c` keeps `orbit25.c`'s MPFR enclosures on the \(2^{-38}\) grid and takes window maxima with a monotone deque. `orbaudw.c` keeps `orbaud.c`'s `trigbase.py` enclosures on the \(2^{-40}\) grid and uses van Herk/Gil-Werman blocks. `combine_window.py` builds `results/lau-density-b3-window-tables.json` from the 64 raw outputs. It checks for every entry that the \((q,D)\) inside each raw output equal the committed §194 values, that both programs use the same grid, that each \(D^+\) is nondecreasing with \(D^+(L)\le D_{H,s}\), and it keeps the larger of the two values at each grid point. The largest disagreement between the programs is recorded per entry. For this checkpoint both programs were rebuilt from the committed sources (Apple clang, Homebrew libomp, MPFR, GMP), and the raw outputs for \(H\in\{10,19,21\}\), \(s\in\{1,3\}\) were regenerated byte for byte. A float re-implementation of the definitions reproduces every committed \(q_{H,s}\) and \(D^+\) entry for \(H\in\{10,19\}\) to within \(3\cdot10^{-11}\). It decides nothing.

**Window rows.** With §194's checks otherwise unchanged, the windowed paid mass gives `W26` (heights 26, 10, 0), \(D_F^{\rm eff}\le85095\) at \(A=173/100\), and two higher-exponent rows, \((94269,37/20)\) and \((121501,19/10)\). `scripts/lau_density_b3_ceiling.py` proves that no ladder of the §194 form with the committed \(H\le26\) tables has \(A\ge201/100\). The reason is that the top band has \(\mathrm{rem}<127/612\) and \(q_0\ge\min_H\max_sq_{H,s}>0.04238\). It also proves that every §194-form ladder with \(1/2<A<201/100\) has \(S_{\rm eff}>33\). That bound is for §194's contraction only; §318 uses §277's.

~~~sh
python3 -I scripts/b3_tables/combine_window.py results/b3-window-raw | cmp - results/lau-density-b3-window-tables.json
python3 scripts/lau_density_b3_window_ladder.py | cmp - results/lau-density-b3-window-ladder.json
python3 scripts/lau_density_b3_ceiling.py | cmp - results/lau-density-b3-ceiling.json
~~~

Table regeneration from source, for one entry, on macOS with Homebrew `libomp`, `mpfr` and `gmp` (elsewhere, `gcc -fopenmp` as in §194). The build writes `trigbase.txt` and two binaries into `scripts/b3_tables`; do not commit them.

~~~sh
cd scripts/b3_tables && python3 trigbase.py
clang -O2 -std=gnu11 -Xpreprocessor -fopenmp -I$(brew --prefix libomp)/include -I$(brew --prefix)/include orbit25w.c -o orbit25w -L$(brew --prefix libomp)/lib -L$(brew --prefix)/lib -lmpfr -lgmp -lm -lomp && ./orbit25w 21 1 | cmp - ../../results/b3-window-raw/o_H21_s1.json
clang -O2 -std=gnu11 -Xpreprocessor -fopenmp -I$(brew --prefix libomp)/include orbaudw.c -o orbaudw -L$(brew --prefix libomp)/lib -lm -lomp && ./orbaudw 21 1 | cmp - ../../results/b3-window-raw/w_H21_s1.json
~~~

Prepared by the b3-window lane (tables, programs, W26 rows and ceiling) and Claude's windowed-b3-7932 lane (written proof, rebuild and replay). Credit Kenny Lau for Lemmas 10.11 and 13.11, and the §194 table and audit lanes. Independent review of the written lemma is pending.

## 318. Combine the windowed paid mass with the one-passage band and split tails

Three certified steps had not been used together:
- §317's windowed paid mass;
- §274's one-passage bound \(S(v)\le77/100\) at every black gap \(\omega\ge17\), with \(\Delta=0\) and Lemma 12.10's \(96338641/10^8\) kept on \([0,17)\);
- §277's split raw/closing contraction.

They act on different parts of the induction: the paid mass \(q_i\), the bottom bands, and the horizontal tail. So they compose without change.

For each band the contraction test is §277's. It uses
\[
 \mathrm{rem}=1-\frac w4-\alpha-\beta-\frac{\Delta+14}{4m_c},\qquad c_1=\frac{8(\alpha-1/m_c)^2}{w+\Delta/m_c},\qquad c_2=\beta\log\frac{16}{11},
\]
with \(w=\mathrm{hi}/m_c\) (lower band) or \(485/153\) (top). Its requirements are:
- \(q_i\,\mathrm{rem}^{-A}<1-2^{-b_i}\);
- \(m^Ae^{-c_1m}<2^{-b_i-1}\) and \((16/11)m^Ae^{-c_2m}<2^{-b_i-1}\) at \(m=m_c\);
- \(c_jm_c\ge A\) and \(\alpha m_c>1\);
- the generalised Lemma 14.5 at \(J_0=\lfloor\mathrm{rem}\,m_c\rfloor\).

§194's geometric lift, multi-threshold base tests \(q_i((m_{c,i}-1)/L_B)^A<1\) and white test are unchanged. The Fourier constant is §249's final step \(D_F^{\rm eff}=2L_B+8\), with Lemma 14.5 at \(J_{\min}=(\lfloor D_F^{\rm eff}\rfloor+1)/2\). §194's own final step \(r_{\rm hi}(2D_*+C)\) with \(C=40\) and \(D_*=5(\lfloor L_B\rfloor+1)+1\) also passes, and gives a value below the same integer.

| Row | \(A\) | \(L_B\) | \(D_F^{\rm eff}\) | `DF_b` | Bands (height, gaps) |
|---|---|---|---|---|---|
| WC173 | 173/100 | 39621/10 | 7932.2 | **7933** | 26 \([68439,\infty)\); 26 \([64506,68439)\); 26 \([27906,64506)\); 23 \([768,27906)\); 77/100 \([17,768)\); L12.10 \([0,17)\) |
| WC153 | 153/100 | 28821/10 | 5772.2 | **5773** | 26 \([40880,\infty)\); 26 \([2006,40880)\); 10 \([680,2006)\); 77/100 \([17,680)\); L12.10 \([0,17)\) |

Hence
\[
 |\widehat\mu_x(\xi)|\le(7933/x)^{173/100}\quad\text{and}\quad|\widehat\mu_x(\xi)|\le(5773/x)^{153/100}\qquad(x\ge1,\ \xi\in G_x,\ 3\nmid\xi),
\]
against §249's \(261490\) at the first exponent and §315's \(30220\) at the second. The cutoffs \(\alpha,\beta\) are rationals on the \(10^{-10}\) grid, and the exception budgets are \(2^{-b_i}\) with \(7\le b_i\le10\); all are in the script.

**Binding margins.** In WC173 the top band is binding:
- its raw and closing tail margins are \(5.00\cdot10^{-6}\) and \(3.90\cdot10^{-6}\);
- its good slack is \(9.54\cdot10^{-7}\);
- the base log-margins of the other bands are \(9.71\cdot10^{-5}\) and larger.

In WC153 the binding margins are:
- the top tails, \(4.29\cdot10^{-6}\) and \(2.79\cdot10^{-6}\);
- the top Lemma 14.5 log-margin, \(0.344\);
- the Lemma 12.10 band's good slack, \(3.17\cdot10^{-5}\).

A mutation audit outside the repository perturbed each input in the unfavourable direction and reran the exact checker:
- \(\alpha\) or \(\beta\) times \(1-10^{-4}\), or one more exception bit, in each band;
- \(\mu\) plus 1;
- \(L_B-1/10\);
- every \(q_{H,s}\) of a used height plus \(10^{-6}\);
- every \(D^+\) of the top height times \(1+10^{-3}\).

The certificate fails under each perturbation of the top band, under \(q_{26}+10^{-6}\) (WC173) and under \(D^+_{26}(1+10^{-3})\) (both rows). The other perturbations pass, so those bands have slack.

These constants do not depend on the downstream composition. A float model of the same ladder family, calibrated against §194's M26, §317's W26 and §277's rows to within 0.6%, places the optimum of this family near \(A=173/100\) with the committed tables. The family cannot reach \(A\ge201/100\) without higher tables (§320).

~~~sh
python3 scripts/lau_density_b3_window_closing_ladder.py | cmp - results/lau-density-b3-window-closing-ladder.json
~~~

Prepared by Claude's windowed-b3-7932 lane. Credit the b3-window lane for §317's tables, Collatz dot 2 for §§274 and 277, the §194 lanes, Kenny Lau and Lech Mazur. Exact replay matched byte for byte; independent review of §277's split and of §317's lemma is pending.

## 319. Compose the windowed constant 7933 to tower 27

Keep §314's centered nested-offset transfer, the signed geometric degree debit, the delayed-tent depth-36 selector, taper \(27022/100000\), growth \(112340/100000\), entrance decrement \(200/100000\) and the original infinite phase. In the finite pointwise Fourier minimum, replace §249's \((261490,173/100)\) by §318's \((7933,173/100)\); keep \((61620,789/500)\), \((44542,77/50)\) and \((30342,153/100)\). The smaller envelope lets the finite mixing chain close at a period 23.7 times shorter than §314's. Four bookkeeping floors must move with it. Each change is checked by an exact source-count assertion in the replay.

1. **Gaussian-moment cover from \(2^{30}\).** Recompute §283's cover with the same function, 128 bins per octave, the same \((c_q,c_r,\epsilon)\) and the same blend, on \([2^{30},2^{44}]\) (1792 bins). At \(n_0=2^{30}\), with \(M\ge(3/2)n_0-1\), the left-endpoint guards satisfy \(22/\sqrt M<1/1823\) and \((64\log n+1)/\sqrt{M\log n}<1/136\). Both decrease in \(n\), as in §273. Since \((57/100+1/1823)/(1-1/136)<23/40\), the interpolation coefficient \(23/40/\sqrt{\log n}\) is unchanged. The largest blended height is \(1950567/10^6<2\). The unblended rank tables reach \(2.38\) below \(2^{31}\), so their sanity bound is raised from 2 to 3; the proof uses only the certified heights. The finite chain's floor \(N_0\) becomes \(2^{30}\), so \(\delta_1\ge2^{30}\) admits \(D_0\ge\lceil10^5\,2^{30}/12332\rceil=8706958600\).
2. **Atom guard \(d\ge2^{30}\).** §74's signed atom bound uses Robbins' upper and Stirling's lower factorial bounds, which hold for every positive integer, and outward ratios that are monotone for every \(d\). Its stated range \(d\ge2^{36}\) (§283: \(2^{34}\)) only fixes bookkeeping; the elementary guards \(128\le x\le d/64\) are kept.
3. **Conductor floor in the layer-cake step.** The step asked for \(s-d\ge2^{30}\). Each of the four envelopes in the minimum holds at every conductor \(x\ge1\) (§§271, 274, 292, 318). So only a positive lower bound for \(s-d\) is needed; the replay asks for \(s-d\ge2^{20}\).
4. **Seed search cap.** The inner §43 seed searches for its unit crossing up to \(d_0+16d\) instead of \(d_0+d\). The cap bounds only the search; the crossing found is checked exactly as before.

**Propagation.** Take \(D_0=8707000000\), \(\delta_1=1073747240\ge2^{30}\), \(d=9780747240\), \(J_c=1431\), \(B<2^{135}\). The directed mass bounds are \(Z\ge1.77544\cdot10^{-5}\) and \(T\le2.866\cdot10^{-24}\). The initial packing bound is \(H_0\le1.00915\), just above the guard \(H_0\ge1\). The clocks are unchanged: \(C_{\rm acc}=170\) and \(C_{\rm ord}=439\). At \(D_0=6000000000\) and \(4400000000\) (cover from \(2^{29}\), coefficient \(577/1000\)) and at \(2200000000\) (from \(2^{28}\), coefficient \(29/50\)), the cover passes. The initial packing bound then falls below the guard \(H_0\ge1\) before the finite recurrence starts (see the last paragraph).

**Seed.** At \(L=77000000\) the exact §246 grid gives \(k=5610998570\), \(J=57749956\), \(G=49188393\), and a charge-71 margin \(>32.06\). The exact unfloored margin is \(46880201843620665003073/151115727451828646838272\). At \(L=76500000\), same period, no candidate depth crosses the exact floored gate: the directed excess at the crossing is \(-33276720491669685064981753899993/302231454903657293676544\). This bracket is grid-specific. The same profile also passes at \(L=77000000\) with \(D_0=8750000000\) and at \(L=78000000\) with \(D_0=8710000000\) or \(8750000000\).

**Count and tower.** The replay's terminal bound \(Z-T>10^{-16}\) gives the §40 census with addend 261. For all positive integers \(N,t\) with \(3\nmid t\), at least
\[
 \left\lfloor\frac{N}{t^2\,2^{261+2b}}\right\rfloor,\qquad b=E-8893222325,\quad E=4D_0+5+(k-1)(2\cdot3^L+2),
\]
distinct positive odd \(n<N\) reach \(t\) under \(C(n)=n/2\) on evens and \(3n+1\) on odds, and its odd part under \(S(n)=(3n+1)/2^{v_2(3n+1)}\). Here \(8893222325=\lfloor k\log_23\rfloor\). With \(u=\log(n/t)\) they do so within the floors of \(3u/\log(4/3)+439\sqrt{u\log u}\) ordinary and \(u/\log(4/3)+170\sqrt{u\log u}\) accelerated steps, and the original linear floors. The exponent satisfies \(261+2b<(4k+1)3^L\). Since \(4k+1<2^{35}\), \(3^{15601}<2^{24727}\) and
\[
 35+\frac{24727L}{15601}<122042148<2^{27},
\]
we get \(D_A<2^{2^{2^{27}}}\) and \(\log_2^{\circ3}D_A<26.8629\). This is the first tower-27 bound; §316 has tower 30.

Compared with §316 (\(L_o=629215000,\ k_o=162633773188\)), the old exponent exceeds \(3(k_o-2)3^{L_o}\). The new one is below \((4k+1)3^L<3(k_o-2)3^L\). So the ratio is below \(3^{L-L_o}<2^{-874340404}\), by \(3^{12}>2^{19}\). The weighted endpoint census and relative overlap of §§313–316 are not redone at this period. They would sharpen the constant, not the tower.

**What tower 26 needs.** Tower 26 requires \(35+24727L/15601<2^{26}\), that is \(L\le42340956\). The checked grids show three obstructions below this period.

- **Gate width.** The width that passes the exact gate scales roughly like \(d^{2/3}\): §314 has \(629215000\) at \(d=2.32\cdot10^{11}\), and this section \(77000000\) at \(d=9.78\cdot10^9\).
- **VMVT degree geometry.** The degree range \(1\le j_0\le j_1<v\) in the seed's prefix saving caps the width at roughly \(0.008\,d\). At \(D_0=8750000000\) the widths \(84,92,110\) million fail it, while \(77\) and \(78\) million pass.
- **Initial packing guard.** Below \(D_0\approx8.7\cdot10^9\) the packing bound falls under 1. Its values are \(H_0\le0.838\) at \(6\cdot10^9\) and \(0.718\) at \(4.4\cdot10^9\). Since \(H_0\) is used only as an upper bound (through \(\lceil2H_0\rceil\)), the replay's option `--gate 29` or lower replaces it by \(\max(H_0,1)\). With that change the propagation closes at \(D_0=4400000000\): cover from \(2^{29}\), \(Z\ge2.84897\cdot10^{-6}\), \(B<2^{134}\).

At that period the window is empty: \(L=38000000\) fails the seed, \(L=40000000\) fails the exact floored gate (also at \(D_0=4360000000\)), and \(L=42,44,46,49,52\) million fail the degree geometry. With the cover from \(2^{28}\) the finite recurrence fails at \(D_0=2.2,3.0,3.3,3.5,3.55\cdot10^9\), at steps \(r=5,11,16,24,31\). So tower 26 needs a seed prefix saving that covers low conductor degree, or a retuned finite recurrence below \(3.6\cdot10^9\). A better Fourier constant alone does not suffice.

~~~sh
cd scripts && python3 lau_density_w7933_signed_nested.py 0 0 --gate 30 --cover | cmp - ../results/lau-density-balanced-prefix-floor30.json
cd scripts && python3 lau_density_w7933_signed_nested.py 77000000 8707000000 --gate 30 | cmp - ../results/lau-density-w7933-signed-nested-8707-77000000.json
~~~

The composition replay takes about two minutes. It does not invoke Lean, tests or a full generator. Prepared by Claude's windowed-b3-7932 lane. Credit Collatz dot 1 and dot 2 for the §§283–316 propagation, census and clock machinery, the b3-window lane, Kenny Lau and Lech Mazur. Exact replay matched byte for byte; independent review of the four bookkeeping floors is pending.

## 320. Why this route stops short of tower 20

This note records float experiments with the §194 definitions; it certifies nothing. It explains why raising the B3 height alone does not lead to \(S_{\rm eff}\le20\).

**No pointwise contraction of the continuation factor.** Over odd \(X\bmod2^B\), the maximum \(\rho_B=\max_X\mathrm{cf}_0^{(B)}(X)\) is attained at \(X=\pm1\). Its values are \(0.69893\), \(0.64039\), \(0.60651\) and \(0.58723\) at \(B=12,16,20,24\). Moreover \(\mathrm{cf}_0^{(H)}(1)\to0.546\) as \(H\) grows (\(0.54598\) at \(H=62\)), and \(\mathrm{cf}_h^{(2h)}(1)=1-O(4^{-h})\) (for example \(1-5\cdot10^{-14}\) at \(h=24\)). The reason is that \(9^kX/2^h\) shrinks along the renewal path when \(X\) is 2-adically close to \(0\), so every \(\Phi\) factor tends to 1. Hence no bound \(\sup_X\mathrm{cf}_0^{(mB)}\le C\rho^m\) with \(\rho<1\) exists, weighted or not. The pointwise cap \(v^{(H)}\le v^{(B)}\) also returns exactly the height-\(B\) paid mass, because each row has total mass \(1/4\). The mean \(q_{H}\) does fall at about \(0.882\) per unit of height: \(0.0424\) at 26, \(0.00733\) at 40 and \(0.00047\) at 62 (Monte Carlo, class \(s=1\)).

**A floor for the windowed discrepancy.** The windows that attain §317's \(D^+_{26}(t)\) start at \(k\equiv-4,-5\pmod{2^{23}}\), just before the orbit point \(X=s\). The same 2-adic neighbourhood exists at every height. Windows starting at \(k\in[-16,0]\) reproduce the exact \(D^+_{26}(t)\) for \(t\le512\), and give
\[
 D^+_H(t)\gtrsim6.14\ (H=40),\quad6.30\ (H=52),\quad6.33\ (H=62)\qquad(t\ge32,\ s=1).
\]
So the windowed paid mass is at least about \(6.3/r\) at every height, while the top band needs \(q_0<0.999(127/612)^A\).

**Consequences for the score.** A float designer for §318's ladder family was calibrated within 0.6% against §194's M26, §317's W26 and §277's row. Its best \(S_{\rm eff}=(A\log_2D_F+64/5)/(A-1/2)\) is:
- 28.62 at \(A=1.73\) with the committed \(H\le26\) tables (§318 certifies this row);
- 26.55 with tables through \(H=30\);
- 25.31 through \(H=34\);
- 22.72 through \(H=62\), at \(A=2.75\) and \(D_F\approx15700\).

The last two need \(D^+\) tables that would require enumerating orbits of \(2^{H-3}\) points. With \(D^+\equiv0\), which is impossible, the score would still be at least 20.31, because of the bottom bands and the generalised Lemma 14.5. Lemma 14.5 alone forces \(S_{\rm eff}\ge20.50\) at \(A=3\). Improving Lemma 12.10's \(96338641/10^8\) on the six exceptional gaps does not change the \(A=173/100\) optimum with these tables.

The float experiments reimplement §194's definitions with NumPy; they agree with every committed \(q_{H,s}\) and \(D^+\) entry checked (\(H\in\{10,19\}\), to \(3\cdot10^{-11}\)) and are not committed. Prepared by Claude's windowed-b3-7932 lane.
