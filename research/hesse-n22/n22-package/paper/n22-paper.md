---
abstract: |
  For a finite measurement $`E`$ on $`\mathbb{C}^d`$ with effects of any
  rank, let $`v^{*}(E)`$ be the largest visibility $`v`$ such that the
  depolarized effects $`vE_a+(1-v)\mathop{\mathrm{tr}}(E_a)I/d`$ are a
  convex mixture of projective measurements followed by classical
  post-processing. Let $`v_d`$ be the infimum of $`v^{*}(E)`$ over all
  finite measurements. This paper gives complete proofs of three
  universal lower bounds: $`v_3\ge141/200`$, $`v_4\ge3/5`$ and
  $`v_3\ge19/25`$. The first two bounds were submitted in issue #89 of
  the Open Quantum Problems catalogue (entry N22). Part I gives their
  proofs in one contiguous block, with every inequality behind the
  $`26`$ rational profiles stated explicitly. Part II proves
  $`v_3\ge19/25`$, which settles the catalogue’s sub-target
  $`v_3\ge0.75`$, by an independent argument based on positive Gram
  blocks and exact error charges. All three proofs reduce a failure of
  simulation to a system of at most $`d^2`$ rank-one contacts by convex
  duality. Finite exact certificates then exclude every such system. The
  paper also proves several restricted bounds and records the exact
  threshold of the flagged Hesse measurement in $`d=4`$. Part III
  reports work in progress on the Hesse configuration: a sharp polar
  bound with equality exactly at Hesse configurations, and local and
  stability results at the Hesse visibility $`(1+4\cos(\pi/9))/6`$.
  These Hesse results are not universal bounds. The conjectured optimal
  values $`v_3=(1+4\cos(\pi/9))/6`$ and $`v_4\approx0.7823`$ remain
  open. A Lean 4 project formalizes the definitions, the contact
  reduction, the trace-one ternary lemma and the elementary tests,
  without placeholder proofs; it does not yet formalize the three
  bounds. Section <a href="#sec:lean" data-reference-type="ref"
  data-reference="sec:lean">[sec:lean]</a> lists its exact coverage.
author:
- sparklesviii23[^1]
bibliography:
- refs.bib
date: 12 December 2026
title: |
  Universal projective simulation of qutrit and ququart measurements:\
  complete proofs of $`v_3\ge 141/200`$, $`v_4\ge 3/5`$ and
  $`v_3\ge 19/25`$
---

### Introduction

#### The problem

Entry N22 of the Open Quantum Problems catalogue asks for the most
non-projective measurements in dimensions three and four. The question
comes from Cobucci, Brinster, Khandelwal, Kampermann, Bruß, Wyderka and
Tavakoli (Cobucci et al. 2026). The framework of projective simulation
is due to Oszmaniec, Guerini, Wittek and Acín (Oszmaniec et al. 2017)
and Guerini, Bavaresco, Terra Cunha and Acín (Guerini et al. 2017).
Section <a href="#sec:definitions" data-reference-type="ref"
data-reference="sec:definitions">2</a> gives all definitions. In short,
$`v^{*}(E)`$ is the largest visibility $`v`$ at which the depolarized
measurement $`D_v(E)`$ is projectively simulable, and
$`v_d=\inf_Ev^{*}(E)`$ over all finite measurements on $`\mathbb{C}^d`$.

The conjecture of (Cobucci et al. 2026) states
``` math
v_3=v_{\mathrm{H}}:=\frac{1+4\cos(\pi/9)}{6}\approx0.79313,
 \qquad
 v_4=t_4\approx0.78233,
```
where $`v_{\mathrm{H}}`$ is attained by the Hesse SIC measurement and
$`t_4`$ by the flagged Hesse measurement. Both equalities are open.

#### Results

Remark <a href="#rem:kinds" data-reference-type="ref"
data-reference="rem:kinds">11</a> distinguishes universal bounds,
restricted bounds, fixed-measurement thresholds and conjectured optima.
Table <a href="#tab:results" data-reference-type="ref"
data-reference="tab:results">1</a> uses these four kinds.

| Statement | Kind | Proof type | Location |
|:---|:---|:---|:---|
| $`v_3\ge141/200`$ | universal | computer-assisted, exact | Part I, Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> |
| $`v_3\ge7/10`$ (used inside the ququart proof) | universal | computer-assisted, exact | Part I, Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a> |
| $`v_4\ge3/5`$ | universal | computer-assisted, exact | Part I, Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a> |
| $`v_3\ge19/25`$ | universal | computer-assisted, exact | Part II, Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> |
| $`v_3\ge3/4`$, $`v_3\ge151/200`$ (separate certificates) | universal | computer-assisted, exact | Part II, Theorems <a href="#thm:qutrit-34" data-reference-type="ref"
data-reference="thm:qutrit-34">83</a>, <a href="#thm:qutrit-151" data-reference-type="ref"
data-reference="thm:qutrit-151">84</a> |
| Sharp polar bound, equality only at Hesse configurations | polar objective (not $`v_3`$); work in progress | see Part III | Part III, Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a> |
| Local theorems and stability at $`v_{\mathrm{H}}`$ | restricted (neighbourhoods of Hesse); work in progress | see Part III | Part III, Theorems <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>, <a href="#thm:polar-stability" data-reference-type="ref"
data-reference="thm:polar-stability">120</a> |
| Bounds for few outcomes, jointly real inputs, contact-level conditions | restricted | computer-assisted, exact | Part IV, Section <a href="#sec:restricted" data-reference-type="ref"
data-reference="sec:restricted">11</a> |
| $`v^{*}(\text{flagged Hesse})=t_4`$, root of an irreducible sextic | fixed measurement | computer-assisted, exact | Part IV, Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> |
| $`v_3=v_{\mathrm{H}}`$, $`v_4=t_4`$ | conjecture | open |  |

Results of this paper. “Computer-assisted, exact” means that a written
reduction leads to a finite set of inequalities between rational
numbers, and a stand-alone program checks all of them in exact rational
or integer arithmetic. No result in the table depends on a
floating-point computation. Part III records work in progress on the
Hesse configuration. Its results are not among the claims of this
paper’s N22 submission. {#tab:results}

The best proved bounds after this paper are
``` math
\tfrac{19}{25}\le v_3\le v_{\mathrm{H}},\qquad \tfrac35\le v_4\le t_4.
```
In particular, $`v_3\ge19/25>3/4`$ settles sub-target 2 of the catalogue
entry, which asks to improve the explicit lower bound on $`v_3`$, for
instance to $`v_3\ge0.75`$. Sub-target 1 (the Hesse value for all
rank-one qutrit measurements with nine outcomes) and both optimality
conjectures remain open.

The upper bound $`v_3\le v_{\mathrm{H}}`$ is a fixed-measurement result
for the Hesse SIC. The catalogue records a rigorous proof by Wang (Wang
2026a). The upper bound $`v_4\le t_4`$ is the flagged Hesse threshold.
It was first derived exactly by
0xVora (<span class="nocase">0xVora</span> 2026).
Section <a href="#sec:flagged-hesse" data-reference-type="ref"
data-reference="sec:flagged-hesse">12</a> gives an independent
derivation with the same sextic.

#### Relation to earlier work

For qubits, $`v_2=\sqrt{2/3}`$, attained by the SIC measurement; the
catalogue credits this result to Hirsch, Quintino, Vértesi, Navascués
and Brunner (Hirsch et al. 2017). Kotowski and Oszmaniec proved
$`v_d\ge0.02`$ in every dimension (Kotowski and Oszmaniec 2025). Wang
improved the dimension-independent constant to $`1/15`$ (Wang 2026b).
0xVora proved $`v_d\ge 2/d-(2-\sqrt2)/(2(d-1))`$, which gives
$`v_3\ge0.5202`$ and
$`v_4\ge0.4024`$ (<span class="nocase">0xVora</span> 2026). Wang proved
$`v^{*}(E)\ge v_{\mathrm{H}}`$ for all Weyl–Heisenberg covariant qutrit
measurements (Wang 2026a), and 0xVora proved the analogous statement for
flagged Weyl–Heisenberg covariant measurements in
$`d=4`$ (<span class="nocase">0xVora</span> 2026). These covariant
results are restricted bounds by prior authors. This paper does not
claim them.

The bounds $`v_3\ge141/200`$ and $`v_4\ge3/5`$ were submitted in
issue #89 on 6 December 2026. The catalogue maintainer recorded them as
partial progress. The maintainer replayed the two verifiers and asked
for one self-contained account. Part I is that account. The bound
$`v_3\ge19/25`$ and the results of Part III date from 12 December 2026.
Section <a href="#sec:ledger" data-reference-type="ref"
data-reference="sec:ledger">17</a> gives the dated history of every
bound, including superseded values.

#### Method in one paragraph

Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> turns a failure of
simulation at visibility $`v`$ into a *contact system*: at most $`d^2`$
rank-one projectors $`P_i`$ with weights $`p_i`$ resolving $`I/d`$, and
positive semidefinite costs $`A_i`$ with $`A_iP_i=0`$, such that every
labelled orthonormal basis has negative surplus. Each proof then
exhibits random labelled bases, or random trace-one ternary effects
(Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a>), whose expected surplus is
nonnegative on every contact system. The expected surplus is a
polynomial in the overlaps and cost entries. Exact certificates prove
the needed polynomial inequalities on finitely many boxes (Part I) or by
positive semidefinite Gram blocks with exact error charges (Part II).

#### Proof dependencies

Figure <a href="#fig:deps" data-reference-type="ref"
data-reference="fig:deps">1</a> shows the dependencies between the main
statements. An arrow $`X\to Y`$ means that the proof of $`Y`$ uses
$`X`$.

<figure id="fig:deps" data-latex-placement="ht">

<figcaption>Dependencies of the universal bounds. Part I uses the left
branch. Part II uses the right branch and does not use Part I.
Monotonicity (Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>) gives the weaker universal values from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>19</mn><mi>/</mi><mn>25</mn></mrow><annotation encoding="application/x-tex">19/25</annotation></semantics></math>,
but Part I proves
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>141</mn><mi>/</mi><mn>200</mn></mrow><annotation encoding="application/x-tex">141/200</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>7</mn><mi>/</mi><mn>10</mn></mrow><annotation encoding="application/x-tex">7/10</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3</mn><mi>/</mi><mn>5</mn></mrow><annotation encoding="application/x-tex">3/5</annotation></semantics></math>
directly.</figcaption>
</figure>

#### How to check this paper

A referee can check every proof from this document and the finite data
listed in Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a>. The data files are frozen at commit
of the repository;
Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a> gives their SHA-256 digests. Each
certificate has a stand-alone verifier that uses only the Python
standard library, runs from an empty directory, and exits with a nonzero
status on any failed check. Deliberately corrupted certificates are
rejected. Historical working notes are not needed. Where this paper
cites a working note, the citation records provenance only.

# Common foundations

### Definitions and elementary facts

This section fixes the objects of the problem. All later results use
these definitions without change.

#### Measurements, depolarization and projective simulation

Fix an integer $`d\ge 2`$. Let $`\mathrm{Herm}_d`$ denote the real
vector space of Hermitian $`d\times d`$ complex matrices with the inner
product $`\langle X,Y\rangle=\mathop{\mathrm{tr}}(XY)`$. Write
$`X\succeq0`$ when $`X`$ is positive semidefinite.

<div id="def:measurement" class="definition">

**Definition 1** (Measurement). Let $`\Omega`$ be a nonempty finite set.
A *measurement* on $`\mathbb{C}^d`$ with outcome set $`\Omega`$ is a
tuple $`E=(E_a)_{a\in\Omega}`$ of matrices $`E_a\succeq0`$ with
$`\sum_{a\in\Omega}E_a=I`$.

</div>

The definition puts no restriction on the ranks of the effects $`E_a`$
or on the size of $`\Omega`$. An effect may be zero. A zero effect is an
*unused label*.

<div id="def:depolarization" class="definition">

**Definition 2** (Depolarization). For $`v\in[0,1]`$ and
$`X\in\mathrm{Herm}_d`$ put
``` math
D_{v}\!\left(X\right)=vX+(1-v)\mathop{\mathrm{tr}}(X)\,I/d .
```
For a measurement $`E`$ write
$`D_v(E)=(D_{v}\!\left(E_a\right))_{a\in\Omega}`$. The number $`v`$ is
the *visibility*. The number $`\alpha=(1-v)/d`$ is the *offset*.

</div>

<div id="lem:depol-algebra" class="lemma">

**Lemma 3** (Algebra of depolarization). *Let $`v,w\in[0,1]`$ and
$`X,Y\in\mathrm{Herm}_d`$.*

1.  *$`D_v`$ is real-linear and
    $`\mathop{\mathrm{tr}}D_{v}\!\left(X\right)=\mathop{\mathrm{tr}}X`$.*

2.  *$`\mathop{\mathrm{tr}}(Y\,D_{v}\!\left(X\right))=\mathop{\mathrm{tr}}(D_{v}\!\left(Y\right)\,X)`$.*

3.  *$`D_w\circ D_v=D_{wv}`$.*

4.  *If $`v>0`$, then $`D_v`$ is invertible and
    $`D_v^{-1}(Y)=\big(Y-(1-v)\mathop{\mathrm{tr}}(Y)I/d\big)/v`$.*

5.  *If $`E`$ is a measurement, then $`D_v(E)`$ is a measurement with
    the same outcome set.*

</div>

<div class="proof">

*Proof.* Item 1 is immediate. For item 2, both sides equal
$`v\mathop{\mathrm{tr}}(XY)+(1-v)\mathop{\mathrm{tr}}(X)\mathop{\mathrm{tr}}(Y)/d`$.
For item 3,
$`D_w(D_v(X))=wvX+\big(w(1-v)+(1-w)\big)\mathop{\mathrm{tr}}(X)I/d`$ and
$`w(1-v)+1-w=1-wv`$. For item 4, apply $`D_v`$ to the right-hand side
and use item 1. For item 5, $`D_{v}\!\left(E_a\right)`$ is a nonnegative
combination of $`E_a\succeq0`$ and
$`\mathop{\mathrm{tr}}(E_a)I\succeq0`$, and
$`\sum_aD_{v}\!\left(E_a\right)=vI+(1-v)\mathop{\mathrm{tr}}(I)I/d=I`$. ◻

</div>

<div id="def:labelled-basis" class="definition">

**Definition 4** (Labelled basis). A *labelled basis* $`(x,\ell)`$
consists of an orthonormal basis $`x=(x_1,\dots,x_d)`$ of
$`\mathbb{C}^d`$ and a map $`\ell:\{1,\dots,d\}\to\Omega`$. Its
*labelled-basis measurement* is
``` math
\Pi^{x,\ell}_a=\sum_{j:\,\ell(j)=a}x_jx_j^{*}\qquad(a\in\Omega).
```

</div>

The map $`\ell`$ need not be injective. Two columns with the same label
form a *repeated label*. A label outside the image of $`\ell`$ has the
zero effect.

<div id="def:simulation" class="definition">

**Definition 5** (Projective simulation). The *projective-simulable set*
$`\mathrm{Sim}_d(\Omega)`$ is the convex hull of all labelled-basis
measurements with outcome set $`\Omega`$. A measurement $`F`$ with
outcome set $`\Omega`$ is *projectively simulable* if
$`F\in\mathrm{Sim}_d(\Omega)`$.

</div>

The usual definition uses projective measurements of arbitrary rank and
classical post-processing.
Lemma <a href="#lem:sim-equivalent" data-reference-type="ref"
data-reference="lem:sim-equivalent">7</a> shows that the two definitions
agree.

<div id="def:postprocessing" class="definition">

**Definition 6** (Refinement and post-processing). A *projective
measurement* is a measurement $`Q=(Q_k)_{k\in K}`$ whose effects are
orthogonal projectors. A *refinement* of $`Q`$ is a projective
measurement $`Q'=(Q'_{k'})_{k'\in K'}`$ together with a map
$`\rho:K'\to K`$ such that $`Q_k=\sum_{\rho(k')=k}Q'_{k'}`$. A
*classical post-processing* from $`K`$ to $`\Omega`$ is a stochastic
matrix $`q(a\mid k)\ge0`$ with $`\sum_a q(a\mid k)=1`$. It maps $`Q`$ to
the measurement $`\big(\sum_k q(a\mid k)Q_k\big)_{a\in\Omega}`$.

</div>

<div id="lem:sim-equivalent" class="lemma">

**Lemma 7** (Equivalent descriptions of $`\mathrm{Sim}_d(\Omega)`$). *A
measurement $`F`$ with outcome set $`\Omega`$ lies in
$`\mathrm{Sim}_d(\Omega)`$ if and only if $`F`$ is a finite convex
combination of measurements obtained from projective measurements by
classical post-processing.*

</div>

<div class="proof">

*Proof.* A labelled-basis measurement is the projective measurement
$`(x_jx_j^*)_j`$ followed by the deterministic post-processing
$`q(a\mid j)=[\ell(j)=a]`$. This proves one inclusion. For the other
inclusion it suffices, by convexity, to treat one projective measurement
$`Q=(Q_k)_{k\in K}`$ with one post-processing $`q`$. Choose an
orthonormal basis of the range of each $`Q_k`$. The ranges are mutually
orthogonal and span $`\mathbb{C}^d`$, so the union is an orthonormal
basis $`x`$ with a map $`\kappa:\{1,\dots,d\}\to K`$ that records the
range of each vector. For a map $`f:K\to\Omega`$ put
$`\mu(f)=\prod_{k\in K}q(f(k)\mid k)`$. This is a probability
distribution on the finite set $`\Omega^K`$ with marginals
$`\sum_{f:\,f(k)=a}\mu(f)=q(a\mid k)`$. Then
``` math
\sum_k q(a\mid k)Q_k=\sum_k\sum_{f:\,f(k)=a}\mu(f)\sum_{j:\,\kappa(j)=k}x_jx_j^*
 =\sum_f\mu(f)\,\Pi^{x,f\circ\kappa}_a .
```
The right-hand side is a convex combination of labelled-basis
measurements. ◻

</div>

<div id="lem:compact" class="lemma">

**Lemma 8** (Compactness). *$`\mathrm{Sim}_d(\Omega)`$ is a compact
convex subset of $`\mathrm{Herm}_d^{\Omega}`$, and every element is a
measurement.*

</div>

<div class="proof">

*Proof.* The set of labelled-basis measurements is the image of the
compact set $`U(d)\times\Omega^{\{1,\dots,d\}}`$ under a continuous map.
It is therefore compact. In a finite-dimensional real vector space the
convex hull of a compact set is compact, by Carathéodory’s theorem. Each
labelled-basis measurement is a measurement, and the set of measurements
is convex. ◻

</div>

<div id="lem:mono" class="lemma">

**Lemma 9** (Downward closure and monotonicity). *Let
$`F\in\mathrm{Sim}_d(\Omega)`$ and $`t\in[0,1]`$. Then
$`D_t(F)\in\mathrm{Sim}_d(\Omega)`$. Consequently, if
$`D_v(E)\in\mathrm{Sim}_d(\Omega)`$ and $`0\le v'\le v`$, then
$`D_{v'}(E)\in\mathrm{Sim}_d(\Omega)`$.*

</div>

<div class="proof">

*Proof.* By linearity it suffices to treat $`F=\Pi^{x,\ell}`$. Let $`c`$
be the cyclic shift $`j\mapsto j+1`$ modulo $`d`$ on $`\{1,\dots,d\}`$,
and let $`n_a=\left\lvert \ell^{-1}(a)\right\rvert`$. For each $`j`$ the
map $`k\mapsto \ell(c^k(j))`$, $`k=0,\dots,d-1`$, takes the value $`a`$
exactly $`n_a`$ times. Hence
``` math
\frac1d\sum_{k=0}^{d-1}\Pi^{x,\ell\circ c^k}_a=\frac1d\sum_j n_a\,x_jx_j^*=\frac{n_a}{d}I=\frac{\mathop{\mathrm{tr}}\Pi^{x,\ell}_a}{d}I.
```
Therefore
$`D_t(\Pi^{x,\ell})=t\,\Pi^{x,\ell}+(1-t)\,d^{-1}\sum_k\Pi^{x,\ell\circ c^k}`$,
a convex combination of labelled-basis measurements. For the second
statement, the case $`v'=0`$ follows from the first statement with
$`t=0`$ applied to $`D_v(E)`$, because $`D_0\circ D_v=D_0`$. For
$`v'>0`$ use $`D_{v'}=D_{v'/v}\circ D_v`$
(Lemma <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a>). ◻

</div>

<div id="def:universal-visibility" class="definition">

**Definition 10** (Threshold and universal visibility). For a
measurement $`E`$ put
$`v^{*}(E)=\max\{v\in[0,1]:D_v(E)\in\mathrm{Sim}_d(\Omega)\}`$. Put
``` math
v_d=\inf\{v^{*}(E): E\text{ a measurement on }\mathbb{C}^d\text{ with a finite outcome set}\}.
```

</div>

The maximum exists: $`D_0(E)\in\mathrm{Sim}_d(\Omega)`$, because
$`D_0(E)_a=\mathop{\mathrm{tr}}(E_a)I/d=\sum_b(\mathop{\mathrm{tr}}E_b/d)\,\Pi^{x,\ell\equiv b}_a`$
is a convex combination of labelled-basis measurements with constant
labels, and the set of admissible $`v`$ is closed by
Lemma <a href="#lem:compact" data-reference-type="ref"
data-reference="lem:compact">8</a> and continuity of
$`v\mapsto D_v(E)`$. By
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> the admissible set is the interval
$`[0,v^{*}(E)]`$. Hence $`v_d\ge v`$ holds if and only if
$`D_v(E)\in\mathrm{Sim}_d(\Omega)`$ for every finite measurement $`E`$.
All lower bounds in this paper are proved in this second form.

<div id="rem:kinds" class="remark">

*Remark 11* (Four kinds of statements). This paper keeps four kinds of
statements apart.

1.  A *universal bound* is a statement $`v_d\ge v`$. It covers every
    finite measurement on $`\mathbb{C}^d`$.

2.  A *restricted bound* is a statement $`v^{*}(E)\ge v`$ for every
    $`E`$ in a stated class, for example measurements with at most five
    outcomes.

3.  A *fixed-measurement threshold* is the exact value of $`v^{*}(E_0)`$
    for one measurement $`E_0`$. It gives the upper bound
    $`v_d\le v^{*}(E_0)`$.

4.  A *conjectured optimum* is a conjectured equality
    $`v_d=v^{*}(E_0)`$.

</div>

### Reduction to contact systems

This section proves that a failure of projective simulation produces a
finite system of at most $`d^2`$ rank-one contacts with positive
semidefinite costs. Every universal bound in this paper is proved by
excluding such systems.

<div id="def:contact-system" class="definition">

**Definition 12** (Contact system). Fix $`d`$ and $`v\in(0,1]`$, and put
$`\alpha=(1-v)/d`$. A *contact system* of size $`n`$ consists of

1.  unit vectors $`\psi_1,\dots,\psi_n\in\mathbb{C}^d`$ with *contact
    rays* $`P_i=\psi_i\psi_i^*`$,

2.  *contact weights* $`p_i>0`$ with $`\sum_ip_iP_i=I/d`$ (hence
    $`\sum_ip_i=1`$ and $`p_i\le1/d`$),

3.  *costs* $`A_i\succeq0`$ with $`A_iP_i=0`$; write
    $`s_i=\mathop{\mathrm{tr}}A_i`$.

The costs are *normalized* if $`\sum_ip_is_i=1`$. Then $`m=\min_is_i`$
is the *normalized minimum trace*.

</div>

<div id="def:surplus" class="definition">

**Definition 13** (Surplus and strict failure).
<span id="def:strict-failure"
data-label="def:strict-failure"></span><span id="def:normalized-minimum"
data-label="def:normalized-minimum"></span> For a labelled basis
$`(x,\ell)`$ with $`\ell:\{1,\dots,d\}\to\{1,\dots,n\}`$ the *surplus*
is
``` math
\sigma(x,\ell)=\sum_{j=1}^d\Big[\alpha\, s_{\ell(j)}-x_j^*A_{\ell(j)}x_j\Big].
```
The contact system is in *strict failure* at visibility $`v`$ if
$`\sigma(x,\ell)<0`$ for every labelled basis.

</div>

The 3/4 and 19/25 arguments in
Section <a href="#sec:qutrit-1925" data-reference-type="ref"
data-reference="sec:qutrit-1925">9</a> use the *loss*
$`-\sigma(x,\ell)`$ and the weights $`u_i=d^2p_i`$. In $`d=3`$ these
satisfy $`\sum_iu_iP_i=3I`$, $`\sum_iu_i=9`$ and $`u_i\le3`$.

#### Optimal measurements for a fixed score

<div id="lem:helstrom" class="lemma">

**Lemma 14** (Optimality conditions). *Let $`B=(B_a)_{a\in\Omega}`$ be a
tuple in $`\mathrm{Herm}_d^\Omega`$. The function
$`F\mapsto\sum_a\mathop{\mathrm{tr}}(B_aF_a)`$ attains its maximum
$`\beta`$ on the set of measurements with outcome set $`\Omega`$. Let
$`F^\star`$ be a maximizer and let $`H`$ be the Hermitian part of
$`\sum_aB_aF^\star_a`$. Then
``` math
H\succeq B_a\ \text{for all }a,\qquad \mathop{\mathrm{tr}}H=\beta,\qquad (H-B_a)F^\star_a=0\ \text{for all }a .
```*

</div>

<div class="proof">

*Proof.* The set of measurements is closed and bounded, because
$`0\preceq F_a\preceq I`$. The function is continuous, so the maximum
exists. Put $`Y=\sum_aB_aF^\star_a`$ and $`H=(Y+Y^*)/2`$. Then
$`\mathop{\mathrm{tr}}H=\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}Y=\beta`$,
because $`\mathop{\mathrm{tr}}(B_aF^\star_a)`$ is real.

Fix $`b\in\Omega`$ and a unit vector $`\psi`$, and put
$`\Pi=\psi\psi^*`$. For $`c\in(0,1]`$ let $`S=I-c\,\Pi`$ and
$`t=2c-c^2\in(0,1]`$. Define $`F_a=SF^\star_aS+t\,[a=b]\,\Pi`$. Each
$`F_a`$ is positive semidefinite. Since $`S^2=I-t\Pi`$, the sum is
$`\sum_aF_a=S^2+t\Pi=I`$. So $`F`$ is a measurement and
$`\sum_a\mathop{\mathrm{tr}}(B_aF_a)\le\beta`$. Expand with
$`\mathop{\mathrm{tr}}(B_a\Pi F^\star_a)+\mathop{\mathrm{tr}}(B_aF^\star_a\Pi)=2\mathop{\mathrm{Re}}(\psi^*B_aF^\star_a\psi)`$
and
$`\mathop{\mathrm{tr}}(B_a\Pi F^\star_a\Pi)=(\psi^*B_a\psi)(\psi^*F^\star_a\psi)`$:
``` math
\sum_a\mathop{\mathrm{tr}}(B_aF_a)-\beta=t\,\psi^*B_b\psi-2c\,\psi^*H\psi+c^2\kappa
 =2c\,(\psi^*B_b\psi-\psi^*H\psi)+c^2(\kappa-\psi^*B_b\psi),
```
where $`\kappa=\sum_a(\psi^*B_a\psi)(\psi^*F^\star_a\psi)`$. The
left-hand side is at most zero. Divide by $`2c`$ and let $`c\to0`$. This
gives $`\psi^*B_b\psi\le\psi^*H\psi`$. Hence $`H\succeq B_b`$.

Finally
$`\sum_a\mathop{\mathrm{tr}}\big((H-B_a)F^\star_a\big)=\mathop{\mathrm{tr}}H-\beta=0`$.
Each term is the trace of a product of two positive semidefinite
matrices. Such a trace is nonnegative, and it vanishes only if the
product is zero. Hence $`(H-B_a)F^\star_a=0`$. ◻

</div>

Lemma <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> is the complementary-slackness half
of semidefinite duality for the state-discrimination problem. The proof
above uses only a first-order perturbation, so the paper does not depend
on a general duality theorem.

#### The reduction theorem

<div id="thm:contact-reduction" class="theorem">

**Theorem 15** (Contact reduction). *Let $`d\ge2`$ and $`v\in(0,1]`$.
Suppose that $`D_v(E)\notin\mathrm{Sim}_d(\Omega)`$ for some measurement
$`E`$ with a finite outcome set $`\Omega`$. Then there is a contact
system of size $`n\le d^2`$ in strict failure at visibility $`v`$. Its
contact rays are linearly independent in $`\mathrm{Herm}_d`$, its traces
satisfy $`s_i>0`$, and its costs can be normalized.*

</div>

<div class="proof">

*Proof.* *Step 1: separation.* By
Lemma <a href="#lem:compact" data-reference-type="ref"
data-reference="lem:compact">8</a>, $`\mathrm{Sim}_d(\Omega)`$ is
compact and convex in the Euclidean space $`\mathrm{Herm}_d^\Omega`$
with inner product $`\sum_a\mathop{\mathrm{tr}}(X_aY_a)`$. A point
outside a compact convex set is strictly separated from it by a
hyperplane. Hence there are $`W\in\mathrm{Herm}_d^\Omega`$ and
$`c\in\mathbb{R}`$ with
``` math
\sum_a\mathop{\mathrm{tr}}\big(W_aD_{v}\!\left(E_a\right)\big)>c\ge\sum_a\mathop{\mathrm{tr}}(W_aF_a)\qquad\text{for all }F\in\mathrm{Sim}_d(\Omega).
```

*Step 2: optimal measurement.* Put $`B_a=D_{v}\!\left(W_a\right)`$.
Apply Lemma <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> to $`B`$. It gives a maximizer
$`F^\star`$ and $`H\in\mathrm{Herm}_d`$ with $`A_a:=H-B_a\succeq0`$ and
$`A_aF^\star_a=0`$.

*Step 3: shift of the witness.* Put $`W'_a=W_a-D_v^{-1}(H)`$
(Lemma <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a>). For every measurement $`F`$,
$`\sum_a\mathop{\mathrm{tr}}(D_v^{-1}(H)F_a)=\mathop{\mathrm{tr}}D_v^{-1}(H)=\mathop{\mathrm{tr}}H`$.
The separation therefore holds for $`W'`$ with
$`c'=c-\mathop{\mathrm{tr}}H`$. Also
$`D_{v}\!\left(W'_a\right)=B_a-H=-A_a`$. By
Lemma <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a>,
``` math
\sum_a\mathop{\mathrm{tr}}\big(W'_aD_{v}\!\left(E_a\right)\big)=-\sum_a\mathop{\mathrm{tr}}(A_aE_a)\le0 .
```
Hence $`c'<0`$, and $`\sum_a\mathop{\mathrm{tr}}(W'_a\Pi^{x,\ell}_a)<0`$
for every labelled basis $`(x,\ell)`$ with labels in $`\Omega`$.
Lemma <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a> gives
$`W'_a=-\big(A_a-(1-v)\mathop{\mathrm{tr}}(A_a)I/d\big)/v`$. Therefore
``` math
\sum_a\mathop{\mathrm{tr}}(W'_a\Pi^{x,\ell}_a)=\frac1v\sum_{j=1}^d\Big[\alpha\mathop{\mathrm{tr}}A_{\ell(j)}-x_j^*A_{\ell(j)}x_j\Big]<0 .
 \tag{R1}
```

*Step 4: spectral splitting.* Write the spectral decomposition
$`F^\star_a=\sum_k\lambda_{a,k}\varphi_{a,k}\varphi_{a,k}^*`$ with
$`\lambda_{a,k}>0`$ and unit vectors $`\varphi_{a,k}`$. From
$`A_aF^\star_a=0`$ follows $`A_a\varphi_{a,k}=0`$. Index the pairs
$`r=(a,k)`$ by a finite set $`\mathcal R`$. Put
$`Q_r=\varphi_{a,k}\varphi_{a,k}^*`$ and $`\lambda_r=\lambda_{a,k}`$,
and let $`a(r)=a`$. Then $`\sum_r\lambda_rQ_r=I`$ and
$`\sum_r\lambda_r=d`$. So $`I/d`$ is a convex combination of the points
$`Q_r`$.

*Step 5: vertex selection.* By Carathéodory’s theorem, $`I/d`$ is a
convex combination with positive coefficients $`p_1,\dots,p_n`$ of an
affinely independent subfamily $`Q_{r_1},\dots,Q_{r_n}`$. All $`Q_r`$
lie in the affine hyperplane
$`\{X\in\mathrm{Herm}_d:\mathop{\mathrm{tr}}X=1\}`$, which does not
contain $`0`$. In this hyperplane affine independence is equivalent to
linear independence in $`\mathrm{Herm}_d`$. Since
$`\dim_\mathbb{R}\mathrm{Herm}_d=d^2`$, $`n\le d^2`$.

*Step 6: the contact system.* Put $`P_i=Q_{r_i}`$ and $`A_i=A_{a(r_i)}`$
for $`i=1,\dots,n`$. Several indices $`i`$ may carry copies of the same
cost. Then $`\sum_ip_iP_i=I/d`$, $`A_i\succeq0`$ and $`A_iP_i=0`$. Let
$`\ell:\{1,\dots,d\}\to\{1,\dots,n\}`$ and put
$`\ell'=a\circ r\circ\ell:\{1,\dots,d\}\to\Omega`$. Then the surplus of
$`(x,\ell)`$ for the contact system equals $`v`$ times the left-hand
side of (R1) for $`(x,\ell')`$. Hence it is negative. This is strict
failure.

*Step 7: positive traces and normalization.* If $`s_i=0`$, then
$`A_i=0`$. The labelled basis with every column labelled $`i`$ then has
surplus $`0`$, which contradicts strict failure. Hence every $`s_i>0`$.
Multiplication of all costs by one positive number multiplies every
surplus by the same number. Multiplication by $`1/\sum_ip_is_i`$
normalizes the costs. ◻

</div>

<div id="cor:sufficient" class="corollary">

**Corollary 16** (Sufficient condition for a universal bound). *Let
$`d\ge2`$ and $`v\in(0,1]`$. Suppose that every contact system of size
at most $`d^2`$ with linearly independent rays and normalized costs has
a labelled basis with nonnegative surplus. Then
$`D_v(E)\in\mathrm{Sim}_d(\Omega)`$ for every finite measurement $`E`$,
that is, $`v_d\ge v`$.*

</div>

<div class="proof">

*Proof.* This is the contrapositive of
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>. ◻

</div>

The theorem is not constructive. A proof by
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a> shows that $`D_v(E)`$ lies in the
convex hull $`\mathrm{Sim}_d(\Omega)`$, which by
Definition <a href="#def:simulation" data-reference-type="ref"
data-reference="def:simulation">5</a> and
Lemma <a href="#lem:sim-equivalent" data-reference-type="ref"
data-reference="lem:sim-equivalent">7</a> is a projective simulation. It
does not output the mixture. For a given $`E`$ the mixture can be
computed by a finite-dimensional convex feasibility problem.

#### Elementary tests

The following tests are used in every later argument. Throughout, a
contact system in strict failure at visibility $`v`$ is fixed.

<div id="lem:zero-cost" class="lemma">

**Lemma 17** (Zero cost). *Every $`s_i`$ is positive.*

</div>

<div class="proof">

*Proof.* This is Step 7 of the proof of
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>. ◻

</div>

<div id="lem:binary-cap" class="lemma">

**Lemma 18** (Binary caps). *For all indices $`i\ne j`$,
``` math
\big(1-(d-1)\alpha\big)s_i-\alpha s_j-\mathop{\mathrm{tr}}(A_iP_j)>0 .
```
Consequently, if $`v<1`$, $`s_j<R\,s_i`$ with $`R=1/\alpha-(d-1)`$ and
$`\mathop{\mathrm{tr}}(A_iP_j)<(1-(d-1)\alpha)s_i-\alpha s_j`$. In
$`d=3`$, $`R=3/(1-v)-2`$.*

</div>

<div class="proof">

*Proof.* Complete $`x_1=\psi_j`$ to an orthonormal basis
$`x_1,\dots,x_d`$. Put $`\ell(1)=j`$ and $`\ell(k)=i`$ for $`k\ge2`$.
Then $`x_1^*A_jx_1=0`$ and
$`\sum_{k\ge2}x_k^*A_ix_k=\mathop{\mathrm{tr}}\big(A_i(I-P_j)\big)=s_i-\mathop{\mathrm{tr}}(A_iP_j)`$.
Hence
``` math
\sigma(x,\ell)=\alpha s_j+(d-1)\alpha s_i-s_i+\mathop{\mathrm{tr}}(A_iP_j)<0 .
```
This is the first inequality. The second follows from
$`\mathop{\mathrm{tr}}(A_iP_j)\ge0`$. ◻

</div>

<div id="lem:trace-one" class="lemma">

**Lemma 19** (Trace-one ternary effects). *Let $`d=3`$ and let
$`G_1,G_2,G_3\succeq0`$ satisfy
$`\mathop{\mathrm{tr}}G_1=\mathop{\mathrm{tr}}G_2=\mathop{\mathrm{tr}}G_3=t`$
and $`G_1+G_2+G_3=tI`$. Then $`(G_1,G_2,G_3)`$ is a nonnegative
combination, with total weight $`t`$, of ordered triples
$`(x_1x_1^*,x_2x_2^*,x_3x_3^*)`$ of orthonormal bases.*

</div>

<div class="proof">

*Proof.* If $`t=0`$ there is nothing to prove. Otherwise divide by
$`t`$, so that $`t=1`$. The set $`\mathcal T`$ of such triples is
compact and convex in $`\mathrm{Herm}_3^3`$. By Minkowski’s theorem it
is the convex hull of its extreme points. Let $`(G_1,G_2,G_3)`$ be
extreme, and let $`r_k=\mathop{\mathrm{rank}}G_k`$.

Suppose that $`r_k\ge2`$ for every $`k`$. Let $`V_k`$ be the real space
of traceless Hermitian matrices supported on the range of $`G_k`$. Then
$`\dim V_k=r_k^2-1\ge3`$, so $`\dim(V_1\oplus V_2\oplus V_3)\ge9`$. The
sum map from this space to the traceless Hermitian $`3\times3`$ matrices
has a target of dimension $`8`$. Hence it has a nonzero kernel element
$`(X_1,X_2,X_3)`$. Each $`G_k`$ is positive definite on its range, so
$`G_k\pm\varepsilon X_k\succeq0`$ for small $`\varepsilon>0`$. Both
$`(G_k\pm\varepsilon X_k)_k`$ lie in $`\mathcal T`$, and $`(G_k)`$ is
their midpoint. This contradicts extremality.

Hence some $`G_k`$ has rank one. With trace one it is $`G_k=x x^*`$ for
a unit vector $`x`$. The other two effects $`G_a,G_b`$ satisfy
$`G_a+G_b=I-xx^*=:Q`$ and $`0\preceq G_a,G_b\preceq Q`$. So both act on
the two-dimensional range of $`Q`$, where they sum to the identity. They
commute and have a common orthonormal eigenbasis $`y,z`$ of that range.
With $`\mathop{\mathrm{tr}}G_a=1`$ the eigenvalues are $`\tau,1-\tau`$
for some $`\tau\in[0,1]`$. Hence
``` math
(G_k,G_a,G_b)=\tau\,(xx^*,yy^*,zz^*)+(1-\tau)\,(xx^*,zz^*,yy^*),
```
in the positions $`(k,a,b)`$. Both triples come from ordered orthonormal
bases. Thus every extreme point, and hence every point of
$`\mathcal T`$, is a convex combination of basis triples. ◻

</div>

<div id="lem:sampling" class="lemma">

**Lemma 20** (Sampling). *Let $`\mu`$ be a probability measure on
labelled bases with $`\int\sigma\,d\mu\ge0`$. Then some labelled basis
has $`\sigma\ge0`$. In $`d=3`$ the same holds for a probability measure
on *ternary strategies* $`(G_1,G_2,G_3;\ell_1,\ell_2,\ell_3)`$ with
$`G_k`$ as in Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> with $`t=1`$ and labels
$`\ell_k\in\{1,\dots,n\}`$, whose surplus is
$`\sum_k[\alpha s_{\ell_k}-\mathop{\mathrm{tr}}(A_{\ell_k}G_k)]`$.*

</div>

<div class="proof">

*Proof.* The first claim holds because an average of negative numbers is
negative. For the second claim,
Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> writes $`(G_k)`$ as a convex
combination of basis triples. The surplus of a ternary strategy is
affine in $`(G_k)`$ and equals the surplus of the labelled basis
$`(x,\ell)`$ when $`(G_k)=(x_kx_k^*)`$. Hence each ternary strategy has
surplus equal to an average of labelled-basis surpluses. ◻

</div>

All strategies in this paper are probability measures on labelled bases
or on ternary strategies. By
Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a> and
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a>, a proof that such a strategy has
nonnegative expected surplus on every contact system proves the
universal bound at that visibility. Different strategies may be
combined: if strict failure holds, every strategy has negative expected
surplus, so any nonnegative combination of the expected surpluses with
at least one positive coefficient is negative. A certificate checked at
a stored visibility $`v'\ge v`$ also serves at $`v`$, because strict
failure at $`v`$ implies strict failure at every $`v'\ge v`$: the offset
$`\alpha`$ decreases in $`v`$, so every surplus decreases. A certificate
shows that one such combination is nonnegative.

# Part I. The issue \#89 argument: $`v_3\ge 141/200`$ and $`v_4\ge 3/5`$

<span id="part:I" data-label="part:I"></span>

### Start of Part I

<span id="sec:part1-start" data-label="sec:part1-start"></span>

Part I is the complete argument of issue #89. It proves
``` math
v_3\ge\tfrac{141}{200}\qquad\text{and}\qquad v_4\ge\tfrac35 .
```
It uses only
Sections <a href="#sec:definitions" data-reference-type="ref"
data-reference="sec:definitions">2</a>
and <a href="#sec:reduction" data-reference-type="ref"
data-reference="sec:reduction">3</a>. It does not use Part II, and it
does not derive these bounds from $`v_3\ge19/25`$.

Part I consists of the following sections.

1.  The qutrit bound $`141/200`$
    (Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
    data-reference="thm:qutrit-141">21</a>): notation, pointwise
    inequalities, the polar pair strategy and the small-minimum tail
    $`m\le7/20`$; then, after the STAR section, the seven middle
    profiles, the three upper profiles and the assembly.

2.  The STAR ternary simulator used by both dimensions
    (Lemma <a href="#lem:star" data-reference-type="ref"
    data-reference="lem:star">34</a>).

3.  The qutrit bound $`7/10`$
    (Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
    data-reference="thm:qutrit-70">52</a>). The ququart proof applies
    this qutrit bound on a three-dimensional complement. It has its own
    certificate, separate from the $`141/200`$ certificate.

4.  The ququart bound $`3/5`$
    (Theorem <a href="#thm:ququart-35" data-reference-type="ref"
    data-reference="thm:ququart-35">61</a>): the transfer lemma, the
    two-column strategy for $`m\le43/100`$, and the sixteen ququart
    profiles.

###### Sources and provenance.

The data and verifiers are the files submitted with issue #89 at commit
. The directory is byte-identical at that commit and at the frozen
snapshot . The working notes in that directory carry historical titles.
Some titles state superseded numbers, for example “0.59” and “0.702”.
This paper replaces those notes;
Appendix <a href="#sec:stale-titles" data-reference-type="ref"
data-reference="sec:stale-titles">18</a> lists the stale titles with the
statements that the notes actually prove.

###### Verifiers.

The qutrit certificate is checked by . The $`7/10`$ and ququart
certificates are checked by , which contains the $`7/10`$ checker as a
nested archive. Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a> gives the commands, the digests and
the replay logs.

### The qutrit bound $`v_3\ge 141/200`$

This part proves the qutrit bound of issue #89.
Sections <a href="#sec:qutrit-141" data-reference-type="ref"
data-reference="sec:qutrit-141">4</a>,
<a href="#sec:qutrit-141-star" data-reference-type="ref"
data-reference="sec:qutrit-141-star">5</a>
and <a href="#sec:qutrit-141-profiles" data-reference-type="ref"
data-reference="sec:qutrit-141-profiles">6</a> form one argument.

<div id="thm:qutrit-141" class="theorem">

**Theorem 21** (Qutrit bound). *Let $`v=141/200`$. For every finite
outcome set $`\Omega`$ and every measurement $`E=(E_a)_{a\in\Omega}`$ on
$`\mathbb{C}^3`$, the depolarized measurement
$`(D_{v}\!\left(E_a\right))_{a\in\Omega}`$ lies in
$`\mathrm{Sim}_3(\Omega)`$. Hence $`v^{*}(E)\ge 141/200`$ for every
finite measurement $`E`$ on $`\mathbb{C}^3`$, and $`v_3\ge 141/200`$.*

</div>

###### Status.

The proof of Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> is a written proof that uses
exact computer-assisted certificates at the following places.

1.  Positivity of the STAR slot effects
    (Lemma <a href="#lem:q141-star-cert" data-reference-type="ref"
    data-reference="lem:q141-star-cert">37</a>): **computer-assisted
    (exact)**, Bernstein certificate in .

2.  Identity between the matrix of a STAR slot effect and the
    polynomials that the certificate (C1) tests
    (Lemma <a href="#lem:q141-chart" data-reference-type="ref"
    data-reference="lem:q141-chart">35</a>): **computer-assisted
    (exact)**, symbolic computation in . The archive does not contain
    this check; it was added for this paper.

3.  The ten profile certificates
    (Propositions <a href="#prop:q141-middle" data-reference-type="ref"
    data-reference="prop:q141-middle">48</a>
    and <a href="#prop:q141-upper" data-reference-type="ref"
    data-reference="prop:q141-upper">49</a>,
    Table <a href="#tab:qutrit141-profiles" data-reference-type="ref"
    data-reference="tab:qutrit141-profiles">2</a>): **computer-assisted
    (exact)**, and .

All other steps, including the rational arithmetic of the small-minimum
tail (Lemma <a href="#lem:q141-tail" data-reference-type="ref"
data-reference="lem:q141-tail">30</a>), are **written proofs**. No step
uses floating-point arithmetic.

###### Certificate archive.

All certificates are in the archive (SHA-256 prefix , git blob ,
identical at commits and ). Its entry point is the member (SHA-256 ).
The members are ( , identical to ), ( , identical to ), ( , identical to
the member of ), ( , identical to ), seven middle profiles , three upper
profiles , and three notes. The replay command is

<div class="center">

</div>

run from an empty directory with assertions enabled.
Section <a href="#sec:q141-replay" data-reference-type="ref"
data-reference="sec:q141-replay">6.7</a> records the replay and the
corruption tests.

#### Plan of the proof

Throughout Part I.B the visibility is fixed:
``` math
v=\tfrac{141}{200},\qquad \alpha=\tfrac{1-v}{3}=\tfrac{59}{600},\qquad
\kappa=\tfrac12-\alpha=\tfrac{1+2v}{6}=\tfrac{241}{600},\qquad
R=\tfrac{1}{\alpha}-2=\tfrac{3}{1-v}-2=\tfrac{482}{59}.
```
Assume that Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> fails for some finite measurement
$`E`$. Then $`D_{v}\!\left(E\right)`$ is not simulable, and
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a contact system
with strict failure at $`v`$. Let $`m`$ be its normalized minimum trace
(Definition <a href="#def:normalized-minimum" data-reference-type="ref"
data-reference="def:normalized-minimum">[def:normalized-minimum]</a>).
Then $`0<m\le 1`$, because every $`s_i>0`$ and $`\sum_ip_is_i=1`$. The
proof derives a contradiction for every value of $`m`$. It uses three
strategies.

1.  The *polar pair strategy*
    (Section <a href="#sec:q141-polar" data-reference-type="ref"
    data-reference="sec:q141-polar">4.3</a>). It samples an ordered pair
    of contact rays, takes the polar orthonormal basis of their plane,
    and gives the normal line to a label of least trace. Its expected
    surplus is $`L`$
    (Proposition <a href="#prop:q141-pivot" data-reference-type="ref"
    data-reference="prop:q141-pivot">27</a>).

2.  The same strategy conditioned on its first label $`i`$, the *pivot*.
    Its conditional expected surplus is at least $`L_i`$
    (Proposition <a href="#prop:q141-pivot" data-reference-type="ref"
    data-reference="prop:q141-pivot">27</a>).

3.  The *all-distinct STAR mixture*
    (Section <a href="#sec:qutrit-141-star" data-reference-type="ref"
    data-reference="sec:qutrit-141-star">5</a>). It draws three contact
    labels independently, keeps only draws with three distinct labels,
    and realizes the STAR ternary slot effects as a mixture of labelled
    bases. Its total surplus is $`\Sigma_{\mathrm{AD}}`$
    (Lemma <a href="#lem:q141-alldistinct" data-reference-type="ref"
    data-reference="lem:q141-alldistinct">40</a>).

Under strict failure $`L<0`$, $`L_i<0`$ for every label $`i`$, and
$`\Sigma_{\mathrm{AD}}<0`$. The interval $`0<m\le 1`$ is covered in
three ranges.

- $`m\le 7/20`$: the inequality $`L<0`$ alone is impossible
  (Lemma <a href="#lem:q141-tail" data-reference-type="ref"
  data-reference="lem:q141-tail">30</a>).

- $`7/20\le m\le 11/20`$: seven middle profiles show that
  $`\Sigma_{\mathrm{AD}}+\eta L+\sum_ip_i\lambda_iL_i>0`$ for suitable
  multipliers $`\eta\ge0`$ and $`\lambda_i\ge0`$
  (Proposition <a href="#prop:q141-middle" data-reference-type="ref"
  data-reference="prop:q141-middle">48</a>).

- $`11/20\le m\le 1`$: three upper profiles show that
  $`\Sigma_{\mathrm{AD}}>0`$
  (Proposition <a href="#prop:q141-upper" data-reference-type="ref"
  data-reference="prop:q141-upper">49</a>).

Section <a href="#sec:q141-assembly" data-reference-type="ref"
data-reference="sec:q141-assembly">6.6</a> checks that these ranges
cover $`(0,1]`$ and completes the proof.

#### Notation and pointwise inequalities

Fix a contact system $`(P_i,p_i,A_i)_{i\in[n]}`$ in dimension $`d=3`$
(Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>): $`P_i=\psi_i\psi_i^*`$ are
linearly independent rank-one projectors, $`n\le 9`$, $`p_i>0`$,
$`\sum_ip_iP_i=I/3`$, $`A_i\succeq 0`$, $`A_iP_i=0`$,
$`s_i=\mathop{\mathrm{tr}}A_i>0`$ and $`\sum_ip_is_i=1`$. Write
$`m=\min_is_i`$. For labels $`i,j`$ put
``` math
x_{ij}=\mathop{\mathrm{tr}}(P_iP_j)=\left\lvert \langle \psi_i,\psi_j\rangle\right\rvert^2,\qquad a_{ij}=\mathop{\mathrm{tr}}(A_iP_j),\qquad
B_i=A_i-\alpha s_iI .
```
Thus $`x_{ii}=1`$ and $`a_{ii}=0`$. Linear independence gives
$`x_{ij}<1`$ for $`i\ne j`$. For a labelled basis $`(x,l)`$ the surplus
(Definition <a href="#def:surplus" data-reference-type="ref"
data-reference="def:surplus">13</a>) is
``` math
\begin{equation}
\label{eq:q141-surplus-B}
\sigma(x,l)=\sum_{k=1}^3\bigl[\alpha s_{l(k)}-x_k^*A_{l(k)}x_k\bigr]
=-\sum_{k=1}^3x_k^*B_{l(k)}x_k .
\end{equation}
```
For an ordered pair $`(i,j)`$ with $`i\ne j`$ the normalized directional
costs are $`y=a_{ij}/s_i`$ and $`z=a_{ji}/s_j`$. Write
$`u=\sqrt{1-x_{ij}}`$ and
``` math
\ell(x)=\frac{1-\sqrt{1-x}}{2}\qquad(0\le x\le 1).
```

<div id="lem:q141-tight" class="lemma">

**Lemma 22** (Tightness identities). ***Written proof.** For every label
$`i`$:*

1.  *$`\sum_jp_jx_{ij}=1/3`$ and $`\sum_{j\ne i}p_jx_{ij}=1/3-p_i`$;*

2.  *$`\sum_jp_ja_{ij}=\sum_{j\ne i}p_ja_{ij}=s_i/3`$;*

3.  *$`\sum_{i,j}p_ip_jx_{ij}=1/3`$ and
    $`\sum_jp_jP_iP_j=\sum_jp_jP_jP_i=P_i/3`$;*

4.  *$`p_i\le 1/3`$, and $`9p_ip_jx_{ij}\le(1-3p_i)(1-3p_j)`$ for
    $`i\ne j`$;*

5.  *$`n\ge 3`$.*

</div>

<div class="proof">

*Proof.* (a)
$`\sum_jp_jx_{ij}=\mathop{\mathrm{tr}}(P_i\sum_jp_jP_j)=\mathop{\mathrm{tr}}(P_i)/3=1/3`$,
and the term $`j=i`$ equals $`p_i`$. (b)
$`\sum_jp_ja_{ij}=\mathop{\mathrm{tr}}(A_iI/3)=s_i/3`$, and
$`a_{ii}=0`$. (c)
$`\sum_{i,j}p_ip_jx_{ij}=\mathop{\mathrm{tr}}\bigl((I/3)^2\bigr)=1/3`$,
and $`\sum_jp_jP_iP_j=P_i(I/3)`$. (d) The operator $`M=p_iP_i+p_jP_j`$
satisfies $`M\preceq\sum_kp_kP_k=I/3`$. Write $`V=[\psi_i\ \psi_j]`$ and
$`D=\mathrm{diag}(p_i,p_j)`$. The nonzero eigenvalues of $`M=VDV^*`$ are
those of $`D^{1/2}V^*VD^{1/2}`$. This $`2\times2`$ matrix has trace
$`p_i+p_j`$ and determinant $`p_ip_j(1-x_{ij})`$. Its eigenvalues lie in
$`[0,1/3]`$. Hence $`p_i\le\lambda_{\max}(M)\le1/3`$ and
$`(1/3-\lambda_+)(1/3-\lambda_-)\ge0`$, that is,
$`1/9-(p_i+p_j)/3+p_ip_j(1-x_{ij})\ge0`$. Multiplication by $`9`$ gives
$`(1-3p_i)(1-3p_j)\ge 9p_ip_jx_{ij}`$. (e) The operator
$`\sum_ip_iP_i=I/3`$ has rank $`3`$, and each $`P_i`$ has rank one. ◻

</div>

<div id="lem:pair-caps" class="lemma">

**Lemma 23** (Pointwise pair caps). ***Written proof.** Assume strict
failure
(Definition <a href="#def:strict-failure" data-reference-type="ref"
data-reference="def:strict-failure">[def:strict-failure]</a>). Let
$`i\ne j`$, $`x=x_{ij}`$, $`u=\sqrt{1-x}`$, $`y=a_{ij}/s_i`$,
$`z=a_{ji}/s_j`$ and
``` math
K_{ij}=(1-2\alpha)s_i-\alpha s_j .
```*

1.  *(Binary cap.) $`\varphi^*(A_i-A_j)\varphi<K_{ij}`$ for every unit
    vector $`\varphi\in\mathbb{C}^3`$. In particular
    $`0\le a_{ij}<K_{ij}`$, so $`K_{ij}>0`$ and $`s_j<Rs_i`$.
    Consequently $`m\le s_k\le Rm`$ for every label $`k`$.*

2.  *(Positivity cap.) $`0\le y\le 1-x`$ and $`0\le z\le 1-x`$.*

3.  *(Binary trace norm.)
    $`\left\lVert B_i-B_j\right\rVert_1<v(s_i+s_j)`$, and
    $`s_iy+s_jz=a_{ij}+a_{ji}<v(s_i+s_j)u`$.*

4.  *(Sum bound.) Let $`0<r\le\min(s_i/s_j,\,s_j/s_i)`$. Then
    $`y+z\le(1+r)vu+(1-r)u^2`$. For every $`\tau>0`$,
    ``` math
    y+z\le T_\tau(x):=(1+r)v\,\frac{\tau^2+1-x}{2\tau}+(1-r)(1-x).
    ```*

5.  *(Span eigenvalue constraint.)
    $`a_{ij}<K_{ij}-x\,K_{ij}^2/(K_{ij}+a_{ji})`$.*

6.  *(Monotone form of (e).) Let $`c\ge K_{ij}/s_i`$ and
    $`\bar\omega\ge a_{ji}/s_i`$. Then $`y<c-x\,c^2/(c+\bar\omega)`$.*

7.  *(Row bounds.)
    $`\dfrac{1-v}{v(2-3p_i)}<s_i<\dfrac{1+2v}{1-v+3vp_i}`$,
    $`p_is_i+(1-p_i)m\le1`$, and $`p_is_i+p_js_j+(1-p_i-p_j)m\le1`$.*

</div>

<div class="proof">

*Proof.* (a) Let $`\varphi`$ be a unit vector and complete it to an
orthonormal basis $`(\varphi,\varphi_2,\varphi_3)`$. Give $`\varphi`$
the label $`j`$ and $`\varphi_2,\varphi_3`$ the label $`i`$.
By <a href="#eq:q141-surplus-B" data-reference-type="eqref"
data-reference="eq:q141-surplus-B">[eq:q141-surplus-B]</a> the surplus
is
$`\alpha s_j-\varphi^*A_j\varphi+2\alpha s_i-\mathop{\mathrm{tr}}(A_i(I-\varphi\varphi^*))
=-\bigl[K_{ij}-\varphi^*(A_i-A_j)\varphi\bigr]`$. Strict failure makes
it negative. This is the argument of
Lemma <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a> with $`\varphi`$ in place of
$`\psi_j`$. For $`\varphi=\psi_j`$ the term $`\psi_j^*A_j\psi_j`$
vanishes, so $`a_{ij}<K_{ij}`$. Since $`a_{ij}\ge0`$, $`K_{ij}>0`$, that
is $`s_j<\frac{1-2\alpha}{\alpha}s_i=Rs_i`$. Apply this with $`i`$ a
label of least trace: every $`s_k`$ with $`k\ne i`$ satisfies
$`s_k<Rm`$. Also $`R>1`$.

\(b\) $`A_i\succeq 0`$ and $`A_i\psi_i=0`$, so
$`A_i\preceq\lambda_{\max}(A_i)(I-P_i)\preceq
s_i(I-P_i)`$. Hence
$`a_{ij}\le s_i\mathop{\mathrm{tr}}((I-P_i)P_j)=s_i(1-x)`$.

\(c\) Let $`Q`$ be a spectral projector of $`B_j-B_i`$, the sum of the
eigenprojectors of its negative eigenvalues. Choose an eigenbasis of
$`B_j-B_i`$. Give the columns in the range of $`Q`$ the label $`j`$ and
the others the label $`i`$.
By <a href="#eq:q141-surplus-B" data-reference-type="eqref"
data-reference="eq:q141-surplus-B">[eq:q141-surplus-B]</a> the surplus
is
$`-\mathop{\mathrm{tr}}(B_jQ)-\mathop{\mathrm{tr}}(B_i(I-Q))=-[\mathop{\mathrm{tr}}B_i+\mathop{\mathrm{tr}}((B_j-B_i)Q)]`$.
Here $`\mathop{\mathrm{tr}}B_i=(1-3\alpha)s_i=vs_i`$ and
$`\mathop{\mathrm{tr}}((B_j-B_i)Q)=-\left\lVert (B_j-B_i)_-\right\rVert_1`$,
where $`X_-`$ denotes the negative part. Strict failure gives
$`\left\lVert (B_i-B_j)_+\right\rVert_1=\left\lVert (B_j-B_i)_-\right\rVert_1<vs_i`$.
Exchange $`i`$ and $`j`$:
$`\left\lVert (B_i-B_j)_-\right\rVert_1<vs_j`$. Add the two
inequalities. For the second claim compute
``` math
\mathop{\mathrm{tr}}\bigl((B_i-B_j)(P_j-P_i)\bigr)=(a_{ij}-\alpha s_i)+\alpha s_i+\alpha s_j+(a_{ji}-\alpha s_j)
=a_{ij}+a_{ji}.
```
The Hermitian matrix $`P_j-P_i`$ has trace $`0`$, rank at most $`2`$ and
$`\mathop{\mathrm{tr}}((P_j-P_i)^2)=2-2x`$. Its eigenvalues are
$`\pm u`$ and $`0`$, so $`\left\lVert P_j-P_i\right\rVert_\infty=u`$.
Hence
$`a_{ij}+a_{ji}\le\left\lVert B_i-B_j\right\rVert_1\,u<v(s_i+s_j)u`$.

\(d\) Both sides are symmetric under the exchange of $`(i,y)`$ and
$`(j,z)`$. Assume $`s_i\le s_j`$ and put $`\rho=s_i/s_j\in[r,1]`$.
Divide (c) by $`s_j`$: $`\rho y+z<v(1+\rho)u`$. With $`y\le u^2`$
from (b),
``` math
y+z=(\rho y+z)+(1-\rho)y< v(1+\rho)u+(1-\rho)u^2=:\phi(\rho).
```
The function $`\phi`$ is affine with slope $`vu-u^2`$. If $`vu\le u^2`$
then $`\phi(\rho)\le\phi(r)`$. If $`vu>u^2`$, then (b) gives
$`y+z\le2u^2`$, and $`2u^2=\phi(r)-(1+r)(vu-u^2)<\phi(r)`$. In both
cases $`y+z\le(1+r)vu+(1-r)u^2`$. Finally $`u\le(\tau^2+u^2)/(2\tau)`$
for $`\tau>0`$, and $`(1+r)v>0`$.

\(e\) Let $`\Pi=\mathrm{span}(\psi_i,\psi_j)`$, a plane because $`x<1`$.
Let $`e_i\in\Pi`$ be a unit vector orthogonal to $`\psi_i`$ and
$`e_j\in\Pi`$ a unit vector orthogonal to $`\psi_j`$. Every
$`\varphi\in\Pi`$ equals
$`\langle \psi_i,\varphi\rangle\psi_i+\langle e_i,\varphi\rangle e_i`$,
and $`A_i\psi_i=0`$. Hence
$`\varphi^*A_i\varphi=\left\lvert \langle e_i,\varphi\rangle\right\rvert^2e_i^*A_ie_i`$.
For $`\varphi=\psi_j`$ this gives $`a_{ij}=(1-x)e_i^*A_ie_i`$, because
$`\left\lvert \langle e_i,\psi_j\rangle\right\rvert^2=1-x`$. So the
compression of $`A_i`$ to $`\Pi`$ is $`\beta_1e_ie_i^*`$ with
$`\beta_1=a_{ij}/(1-x)`$. In the same way the compression of $`A_j`$ is
$`\beta_2e_je_j^*`$ with $`\beta_2=a_{ji}/(1-x)`$. In the orthonormal
basis $`(e_i,\psi_i)`$ of $`\Pi`$ write $`e_j=\gamma e_i+\delta\psi_i`$.
Since $`(\psi_j,e_j)`$ is also an orthonormal basis of $`\Pi`$,
$`\left\lvert \gamma\right\rvert^2=\left\lvert \langle e_i,e_j\rangle\right\rvert^2=1-\left\lvert \langle e_i,\psi_j\rangle\right\rvert^2=x`$
and $`\left\lvert \delta\right\rvert^2=1-x`$. The compression $`M`$ of
$`A_i-A_j`$ to $`\Pi`$ has the matrix
``` math
M=\begin{pmatrix}\beta_1-\beta_2\left\lvert \gamma\right\rvert^2&-\beta_2\gamma\bar\delta\\
-\beta_2\bar\gamma\delta&-\beta_2\left\lvert \delta\right\rvert^2\end{pmatrix},\qquad
\mathop{\mathrm{tr}}M=\frac{a_{ij}-a_{ji}}{1-x},\qquad \det M=-\beta_1\beta_2(1-x)=-\frac{a_{ij}a_{ji}}{1-x}.
```
By (a), $`\varphi^*M\varphi<K:=K_{ij}`$ for every unit
$`\varphi\in\Pi`$. So $`KI_\Pi-M`$ is positive definite and
$`\det(KI_\Pi-M)=K^2-K\mathop{\mathrm{tr}}M+\det M>0`$, that is
$`K^2-K(\beta_1-\beta_2)-\beta_1\beta_2(1-x)>0`$. Rearrange:
$`\beta_1\bigl(K+\beta_2(1-x)\bigr)<K(K+\beta_2)`$. Multiply by
$`1-x>0`$ and insert $`\beta_1,\beta_2`$:
$`a_{ij}(K+a_{ji})<K\bigl(K(1-x)+a_{ji}\bigr)`$. Since $`K+a_{ji}>0`$,
``` math
a_{ij}<K\,\frac{K(1-x)+a_{ji}}{K+a_{ji}}=K-\frac{xK^2}{K+a_{ji}} .
```

\(f\) Put $`g(\kappa',\omega')=\kappa'-x\kappa'^2/(\kappa'+\omega')`$
for $`\kappa'>0`$, $`\omega'\ge0`$. Then
$`\partial_{\kappa'}g=1-x\kappa'(\kappa'+2\omega')/(\kappa'+\omega')^2\ge1-x\ge0`$
and $`\partial_{\omega'}g=x\kappa'^2/(\kappa'+\omega')^2\ge0`$.
Divide (e) by $`s_i`$:
$`y<g(K_{ij}/s_i,\,a_{ji}/s_i)\le g(c,\bar\omega)`$, since
$`0<K_{ij}/s_i\le c`$.

\(g\) Multiply $`a_{ij}<(1-2\alpha)s_i-\alpha s_j`$ by $`p_j`$ and sum
over $`j\ne i`$. By
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(b),
$`s_i/3<(1-2\alpha)(1-p_i)s_i-\alpha(1-p_is_i)`$. With
$`1-2\alpha=(1+2v)/3`$ and $`\alpha=(1-v)/3`$ this reads
$`\alpha<s_iv(2-3p_i)/3`$, the lower bound. For the upper bound use (a)
for the ordered pair $`(j,i)`$:
$`\alpha s_i<(1-2\alpha)s_j-a_{ji}\le(1-2\alpha)s_j`$. Multiply by
$`p_j`$ and sum over $`j\ne i`$:
$`\alpha s_i(1-p_i)<(1-2\alpha)(1-p_is_i)`$. This reads
$`s_i(1-v+3vp_i)<1+2v`$. The last two claims follow from
$`\sum_kp_ks_k=1`$, $`s_k\ge m`$ and $`p_i+p_j\le 2/3<1`$. ◻

</div>

#### The polar pair strategy

<div id="def:q141-polar-basis" class="definition">

**Definition 24** (Polar basis of a pair). Let $`i\ne j`$ and
$`x=x_{ij}<1`$. Rephase $`\psi_j`$ so that
$`\langle \psi_i,\psi_j\rangle=\sqrt x\ge0`$. Let
$`G=\begin{pmatrix}1&\sqrt x\\ \sqrt x&1\end{pmatrix}`$ be the Gram
matrix and define the *polar columns*
$`[\chi_i\ \chi_j]=[\psi_i\ \psi_j]\,G^{-1/2}`$. Let $`n_{ij}`$ be a
unit vector orthogonal to $`\Pi=\mathrm{span}(\psi_i,\psi_j)`$ and
$`N_{ij}=n_{ij}n_{ij}^*`$. The *polar basis* of $`(i,j)`$ is
$`(\chi_i,\chi_j,n_{ij})`$.

</div>

<div id="lem:polar-pair" class="lemma">

**Lemma 25** (Polar pair sampler). ***Written proof.***

1.  *$`(\chi_i,\chi_j,n_{ij})`$ is an orthonormal basis. The projectors
    $`\chi_i\chi_i^*`$, $`\chi_j\chi_j^*`$ and $`N_{ij}`$ depend only on
    $`P_i`$ and $`P_j`$.*

2.  *$`\left\lvert \langle \psi_i,\chi_i\rangle\right\rvert^2=\left\lvert \langle \psi_j,\chi_j\rangle\right\rvert^2=(1+\sqrt{1-x})/2`$.
    Hence $`\chi_i`$ has population $`\ell(x)`$ on the unit vector of
    $`\Pi`$ orthogonal to $`\psi_i`$, and
    ``` math
    \chi_i^*A_i\chi_i=\ell(x)\frac{a_{ij}}{1-x},\qquad
      \chi_j^*A_j\chi_j=\ell(x)\frac{a_{ji}}{1-x}.
    ```*

3.  *(Normal-line identity.) For all labels $`i,j`$, including $`i=j`$,
    ``` math
    \widehat N_{ij}:=(1-x_{ij})I-P_i-P_j+P_iP_j+P_jP_i
    ```
    satisfies $`\widehat N_{ij}=(1-x_{ij})N_{ij}`$ when $`i\ne j`$, and
    $`\widehat N_{ii}=0`$.*

4.  *(Sampler.) The weights $`\Pr(i,j)=\tfrac32p_ip_j(1-x_{ij})`$ on
    ordered pairs $`(i,j)\in[n]^2`$ define a probability distribution.
    It vanishes on $`i=j`$. Both marginals equal $`(p_i)_i`$. The
    conditional distribution of the second label given the first label
    $`i`$ is $`\tfrac32p_j(1-x_{ij})`$.*

</div>

<div class="proof">

*Proof.* (a)
$`(G^{-1/2})^*[\psi_i\ \psi_j]^*[\psi_i\ \psi_j]G^{-1/2}=G^{-1/2}GG^{-1/2}=I_2`$,
so $`\chi_i,\chi_j`$ are orthonormal and span $`\Pi`$. Given $`P_i`$ and
$`P_j`$, the normalisation $`\langle \psi_i,\psi_j\rangle\ge0`$ fixes
the pair $`(\psi_i,\psi_j)`$ up to one common phase
$`e^{\mathrm i\phi}`$ (and up to an arbitrary phase of $`\psi_j`$ when
$`x=0`$, in which case $`G=I_2`$ and $`\chi_j=\psi_j`$). A common phase
multiplies $`\chi_i`$ and $`\chi_j`$ by $`e^{\mathrm i\phi}`$. The
column projectors do not change. $`N_{ij}=I-Q_\Pi`$ depends only on
$`\Pi`$.

\(b\) $`\langle \psi_i,\chi_i\rangle`$ is the $`(1,1)`$ entry of
$`G\,G^{-1/2}=G^{1/2}`$. The matrix $`G`$ has eigenvectors
$`(1,\pm1)/\sqrt2`$ with eigenvalues $`1\pm\sqrt x`$. Hence
$`(G^{1/2})_{11}=(G^{1/2})_{22}=\bigl(\sqrt{1+\sqrt x}+\sqrt{1-\sqrt x}\bigr)/2`$,
and its square is $`\bigl(2+2\sqrt{1-x}\bigr)/4`$. Let $`e_i\in\Pi`$ be
the unit vector orthogonal to $`\psi_i`$. Then
$`\left\lvert \langle e_i,\chi_i\rangle\right\rvert^2=1-(1+\sqrt{1-x})/2=\ell(x)`$.
The proof of Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(e) gives
$`\varphi^*A_i\varphi=\left\lvert \langle e_i,\varphi\rangle\right\rvert^2a_{ij}/(1-x)`$
for $`\varphi\in\Pi`$. Put $`\varphi=\chi_i`$. The same argument applies
to $`j`$.

\(c\) Let $`g=\langle \psi_i,\psi_j\rangle`$ and
$`\widetilde G=\begin{pmatrix}1&g\\ \bar g&1\end{pmatrix}`$. The
orthogonal projector onto $`\Pi`$ is $`Q_\Pi=V\widetilde G^{-1}V^*`$
with $`V=[\psi_i\ \psi_j]`$, and
$`\widetilde G^{-1}=(1-x)^{-1}\begin{pmatrix}1&-g\\-\bar g&1\end{pmatrix}`$.
Hence
$`(1-x)Q_\Pi=P_i+P_j-g\psi_i\psi_j^*-\bar g\psi_j\psi_i^*=P_i+P_j-P_iP_j-P_jP_i`$,
because $`P_iP_j=\psi_i(\psi_i^*\psi_j)\psi_j^*=g\psi_i\psi_j^*`$.
Multiply $`N_{ij}=I-Q_\Pi`$ by $`1-x`$. For $`i=j`$:
$`\widehat N_{ii}=0-2P_i+2P_i=0`$.

\(d\) By Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(c),
$`\sum_{i,j}\tfrac32p_ip_j(1-x_{ij})=\tfrac32(1-\tfrac13)=1`$. By
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(a),
$`\sum_j\tfrac32p_ip_j(1-x_{ij})=\tfrac32p_i\cdot\tfrac23=p_i`$. The
weights are symmetric in $`(i,j)`$ and vanish for $`i=j`$ since
$`x_{ii}=1`$. ◻

</div>

<div id="lem:normal-mean" class="lemma">

**Lemma 26** (Conditional mean normal projector). ***Written proof.**
Draw $`(i,j)`$ from the sampler of
Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a>(d). Then
``` math
\mathbb E\bigl[N_{ij}\bigm| \text{first label } i\bigr]=\tfrac12(I-P_i),
\qquad \mathbb E[N_{ij}]=\tfrac13 I .
```*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a>(c),(d) and
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(a),(c),
``` math
\mathbb E[N_{ij}\mid i]=\sum_j\tfrac32p_j(1-x_{ij})N_{ij}=\tfrac32\sum_jp_j\widehat N_{ij}
=\tfrac32\Bigl[\tfrac23I-P_i-\tfrac13I+\tfrac13P_i+\tfrac13P_i\Bigr]=\tfrac12(I-P_i).
```
Average over $`i`$ with weights $`p_i`$:
$`\sum_ip_i(I-P_i)/2=(I-I/3)/2=I/3`$. ◻

</div>

<div id="prop:q141-pivot" class="proposition">

**Proposition 27** (Pivot inequalities). ***Written proof.** Fix a label
$`b`$ with $`s_b=m`$. Consider the strategy that draws $`(i,j)`$ from
the sampler of Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a>(d) and uses the polar basis
$`(\chi_i,\chi_j,n_{ij})`$ with labels $`(i,j,b)`$. Define
``` math
\begin{align*}
L_i&=\alpha s_i-\kappa m+\tfrac32\sum_jp_j\bigl[\alpha(1-x_{ij})s_j-\ell(x_{ij})(a_{ij}+a_{ji})\bigr],\\
L&=2\alpha-\tfrac{v}{3}m-3\sum_{i<j}p_ip_j\,\ell(x_{ij})(a_{ij}+a_{ji}).
\end{align*}
```
Then $`\mathbb E[\sigma\mid\text{first label }i]=L_i+a_{bi}/2\ge L_i`$
and $`\mathbb E[\sigma]=L`$. Under strict failure $`L<0`$ and $`L_i<0`$
for every label $`i`$.*

</div>

<div class="proof">

*Proof.* For a drawn pair $`(i,j)`$, $`i\ne j`$,
Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a>(b) gives the surplus
``` math
\sigma_{ij}=\alpha(s_i+s_j+m)-\ell(x_{ij})\frac{a_{ij}+a_{ji}}{1-x_{ij}}-\mathop{\mathrm{tr}}(A_bN_{ij}).
```
Condition on the first label $`i`$.
Lemma <a href="#lem:normal-mean" data-reference-type="ref"
data-reference="lem:normal-mean">26</a> gives
$`\mathbb E[\mathop{\mathrm{tr}}(A_bN_{ij})\mid i]=\mathop{\mathrm{tr}}(A_b(I-P_i))/2=(m-a_{bi})/2`$.
With the conditional weights $`\tfrac32p_j(1-x_{ij})`$,
``` math
\mathbb E[\sigma\mid i]=\alpha s_i+\tfrac32\sum_jp_j\bigl[\alpha(1-x_{ij})s_j-\ell(x_{ij})(a_{ij}+a_{ji})\bigr]
+\alpha m-\tfrac12(m-a_{bi})=L_i+\tfrac12a_{bi}.
```
The term $`j=i`$ of the sum vanishes because $`x_{ii}=1`$ and
$`a_{ii}=0`$. Average over $`i`$ with weights $`p_i`$. By
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(a),(b),
$`\sum_ip_i\alpha s_i=\alpha`$,
$`\tfrac32\sum_{i,j}p_ip_j\alpha(1-x_{ij})s_j=\alpha`$ and
$`\sum_ip_ia_{bi}=s_b/3=m/3`$. Each unordered pair $`\{i,j\}`$ occurs
twice in the double sum. Hence
$`\mathbb E[\sigma]=2\alpha-\kappa m+m/6-3\sum_{i<j}p_ip_j\ell(x_{ij})(a_{ij}+a_{ji})=L`$,
because $`\kappa-1/6=1/3-\alpha=v/3`$. The strategy is a finite mixture
of labelled bases. Under strict failure every one of them has negative
surplus, so every conditional and unconditional expectation is negative
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). ◻

</div>

<div class="remark">

*Remark 28*. The identity $`\mathbb E[N_{ij}]=I/3`$ alone gives the
default cost $`m/3`$, which is the term $`-vm/3`$ in $`L`$. The pivot
identity of Lemma <a href="#lem:normal-mean" data-reference-type="ref"
data-reference="lem:normal-mean">26</a> refines it to the default cost
$`(m-a_{bi})/2\le m/2`$ conditional on each pivot.

</div>

#### The small-minimum tail

<div id="lem:q141-majorant" class="lemma">

**Lemma 29** (Polar majorant at 141/200). ***Written proof.** Let
$`B_\star=33/250`$ and $`C_\star=801/50000`$. If $`0\le x\le1`$ and
$`0\le y\le\min\bigl(1-x,\,v\sqrt{1-x}\bigr)`$, then
$`\ell(x)y\le B_\star x+C_\star y`$.*

</div>

<div class="proof">

*Proof.* The difference $`B_\star x+C_\star y-\ell(x)y`$ is affine in
$`y`$. At $`y=0`$ it equals $`B_\star x\ge0`$. Put
$`u=\sqrt{1-x}\in[0,1]`$, so $`x=1-u^2`$ and $`\ell=(1-u)/2`$. The upper
endpoint is $`y=u^2`$ for $`u\le v`$ and $`y=vu`$ for $`u\ge v`$. For
$`u\in[0,v]`$ the difference at $`y=u^2`$ is
``` math
q_1(u)=B_\star-\bigl(B_\star+\tfrac12-C_\star\bigr)u^2+\tfrac12u^3
=\tfrac{33}{250}-\tfrac{30799}{50000}u^2+\tfrac12u^3 .
```
Its derivative $`u\bigl(\tfrac32u-\tfrac{30799}{25000}\bigr)`$ is
negative on $`(0,v]`$, because $`v=0.705<\tfrac{30799}{37500}`$. So
$`q_1`$ decreases on $`[0,v]`$ and $`q_1\ge q_1(v)=1043853/10^9>0`$. For
$`u\in[v,1]`$ the difference at $`y=vu`$ is
``` math
q_2(u)=B_\star+v\bigl(C_\star-\tfrac12\bigr)u+\bigl(\tfrac v2-B_\star\bigr)u^2
=\tfrac{33}{250}-\tfrac{3412059}{10^7}u+\tfrac{441}{2000}u^2 ,
```
a convex quadratic with minimum value
$`q_2(u_*)=574559/(2\cdot10^{11})>0`$ at $`u_*=162479/210000`$. The
values are exact;
Section <a href="#sec:q141-examples" data-reference-type="ref"
data-reference="sec:q141-examples">6.5</a> reproduces them with . The
archive checks the same two polynomials with the exact cubic test in
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(f)). ◻

</div>

<div id="lem:q141-tail" class="lemma">

**Lemma 30** (Small-minimum tail). ***Written proof.** A contact system
with strict failure at $`v=141/200`$ has $`m>7/20`$.*

</div>

<div class="proof">

*Proof.* Let $`\Sigma_2=\sum_ip_i^2s_i`$,
$`a_\star=B_\star+C_\star=7401/50000`$ and $`b_\star=3B_\star=99/250`$.

*Step 1: the plane cost.* For $`i\ne j`$ put
$`\bar y_{ij}=(a_{ij}+a_{ji})/(s_i+s_j)`$.
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(b),(c) give
$`0\le\bar y_{ij}\le\min(1-x_{ij},v\sqrt{1-x_{ij}})`$.
Lemma <a href="#lem:q141-majorant" data-reference-type="ref"
data-reference="lem:q141-majorant">29</a> gives
$`\ell(x_{ij})(a_{ij}+a_{ji})\le B_\star(s_i+s_j)x_{ij}+C_\star(a_{ij}+a_{ji})`$.
Hence, by Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(a),(b),
``` math
3\sum_{i<j}p_ip_j\ell(x_{ij})(a_{ij}+a_{ji})
\le 3B_\star\sum_{i\ne j}p_ip_js_ix_{ij}+3C_\star\sum_{i\ne j}p_ip_ja_{ij}
=B_\star(1-3\Sigma_2)+C_\star .
```
Proposition <a href="#prop:q141-pivot" data-reference-type="ref"
data-reference="prop:q141-pivot">27</a> then gives
$`0>L\ge\tfrac{2(1-v)-vm}{3}-a_\star+b_\star\Sigma_2`$.

*Step 2: a lower bound on $`\Sigma_2`$.* Put $`r=\sqrt R`$; then
$`r>1`$. By Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(a), $`s_k\in[m,r^2m]`$ for every
$`k`$. The function $`s\mapsto(s+mr)^2/s`$ is convex on $`(0,\infty)`$
and takes the value $`m(1+r)^2`$ at both $`s=m`$ and $`s=r^2m`$.
Cauchy–Schwarz and $`n\le9`$ give
``` math
(1+mr)^2=\Bigl(\sum_kp_k\sqrt{s_k}\cdot\frac{s_k+mr}{\sqrt{s_k}}\Bigr)^2
\le\Sigma_2\sum_k\frac{(s_k+mr)^2}{s_k}\le 9\,\Sigma_2\,m(1+r)^2 .
```
With $`(1+mr)^2\ge4mr`$ this yields
$`\Sigma_2\ge\varphi(r):=4r/(9(1+r)^2)`$. The function $`\varphi`$
decreases on $`[1,\infty)`$.

*Step 3: rational enclosure.* Let
$`\bar r=(1+\lfloor\sqrt{\lfloor10^{16}R\rfloor}\rfloor)/10^8
=35727903/\allowbreak 12500000`$. Then $`\bar r^2>R`$, so $`\bar r>r>1`$
and
$`\Sigma_2\ge\underline S:=\varphi(\bar r)=198488350000000/\allowbreak 2325930627777409`$.

*Step 4: conclusion.* The function
$`m\mapsto\tfrac{2(1-v)-vm}{3}-a_\star+b_\star\underline S`$ decreases
in $`m`$. At $`m=7/20`$ its value is
``` math
\frac{132709321375939871}{697779188333222700000}\approx1.9019\times10^{-4}>0 .
```
So $`m\le7/20`$ contradicts $`L<0`$. ◻

</div>

The driver of the archive performs Steps 3 and 4 with the same rational
numbers (lines to ); it obtains $`a_\star,b_\star`$ from , which returns
$`(B_\star+C_\star,3B_\star)`$ after checking $`q_1\ge0`$ on $`[0,v]`$
and $`q_2\ge0`$ on $`[v,1]`$.

### The STAR ternary simulator

This section defines the STAR ternary simulator of , proves its
properties, and derives the surplus $`\Sigma_{\mathrm{AD}}`$ of its
all-distinct part (). The STAR coefficients are written in sans-serif
type to separate them from other symbols.

#### Definition

<div id="def:q141-star-coeff" class="definition">

**Definition 31** (STAR coefficients). The archived integer row is
``` math
\begin{align*}
&(-39484007,\ 65411504,\ 191165285,\ 104584802,\ -71461703,\ -33399296,\ 1844476,\\
&\ \ 15505843,\ 7471360,\ 50764902,\ 1272884,\ 7811038,\ 662748,\ 4296423).
\end{align*}
```
The function of maps it to
``` math
\begin{align*}
(\mathsf a,\mathsf b,\mathsf c,\mathsf e,\mathsf f,\mathsf g,\mathsf L,\mathsf H,\mathsf J,\mathsf K)
&=\tfrac{4999}{5000}\cdot10^{-8}\cdot(\text{first ten entries}),\\
(m_\star,j_\star,u_\star,T_\star)&=10^{-8}\cdot(\text{last four entries}).
\end{align*}
```
The exact reduced fractions are listed in
Section <a href="#sec:q141-examples" data-reference-type="ref"
data-reference="sec:q141-examples">6.5</a>. Only the ten coefficients
$`\mathsf a,\dots,\mathsf K`$ enter Part I.B. The four auxiliary
parameters enter only the separate bound $`v_3\ge2703/4000`$ of
(Remark <a href="#rem:q141-check-extra" data-reference-type="ref"
data-reference="rem:q141-check-extra">38</a>).

</div>

For Hermitian $`B`$ on $`\mathbb{C}^3`$ write
$`[B]_0=B-\tfrac13\mathop{\mathrm{tr}}(B)I`$. For rank-one projectors
$`U,V`$ write $`x_{UV}=\mathop{\mathrm{tr}}(UV)`$.

<div id="def:q141-star" class="definition">

**Definition 32** (STAR slot effects). Let $`(X,Y,Z)`$ be an ordered
triple of rank-one projectors on $`\mathbb{C}^3`$. Define
``` math
\begin{align*}
h_0&=\tfrac13+\mathsf a\,(x_{XY}+x_{YZ}+x_{ZX}-1)+\mathsf b\,\bigl(\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(XYZ)-\tfrac19\bigr),\\
f_X&=(x_{XY}-\tfrac13)(x_{XZ}-\tfrac13),\quad
f_Y=(x_{YZ}-\tfrac13)(x_{YX}-\tfrac13),\quad
f_Z=(x_{ZX}-\tfrac13)(x_{ZY}-\tfrac13),\\
h&=h_0+\mathsf H\,(f_X+f_Y+f_Z),\\
\mathcal E_X&=\mathsf cX+\mathsf e(YZ+ZY)+\mathsf f\,x_{YZ}X+\mathsf g(YXZ+ZXY),\\
\mathcal L_X&=(x_{XY}+x_{XZ})X-x_{YZ}(Y+Z),
\end{align*}
```
and let $`\mathcal E_Y,\mathcal E_Z`$ be obtained from $`\mathcal E_X`$
by the cyclic substitutions $`(X,Y,Z)\mapsto(Y,Z,X)`$ and
$`(X,Y,Z)\mapsto(Z,X,Y)`$. The *slot effect* of the first slot is
``` math
F_X=hI+\Bigl[\mathcal E_X-\tfrac13(\mathcal E_X+\mathcal E_Y+\mathcal E_Z)+\mathsf L\,\mathcal L_X
+\mathsf J\bigl(f_XX-\tfrac12(f_YY+f_ZZ)\bigr)+\mathsf K\bigl((f_Y+f_Z)X-f_X(Y+Z)\bigr)\Bigr]_0 .
```
The slot effects of the other slots are $`F_Y(X,Y,Z)=F_X(Y,Z,X)`$ and
$`F_Z(X,Y,Z)=F_X(Z,X,Y)`$.

</div>

This is the definition of , Section “The ternary simulator”: there
$`F_X=F_X^0+(h-h_0)I+\mathsf J[\cdots]_0+\mathsf K[\cdots]_0`$ with
$`F_X^0=h_0I+[\mathrm{cent}\{\cdots\}+\mathsf L(\cdots)]_0`$, which
equals the displayed formula because $`[\cdot]_0`$ is linear. The scalar
$`h`$ is symmetric in the three proposals, so all three slots carry the
same $`h`$.

<div id="def:q141-star-strategy" class="definition">

**Definition 33** (STAR strategy). Given a contact system, draw labels
$`(i,j,k)\in[n]^3`$ independently with probabilities $`p_i,p_j,p_k`$,
and put $`(X,Y,Z)=(P_i,P_j,P_k)`$. Give the draw the nonnegative mass
$`3h\,p_ip_jp_k`$. Report the normalized slot effects
$`(F_X,F_Y,F_Z)/(3h)`$ with the labels $`(i,j,k)`$. The *all-distinct
STAR mixture* keeps only the draws with $`i,j,k`$ pairwise distinct.

</div>

#### Properties of the slot effects

<div id="lem:star" class="lemma">

**Lemma 34** (STAR ternary simulator). *Let $`X,Y,Z`$ be rank-one
projectors on $`\mathbb{C}^3`$.*

1.  *$`F_X\succ0`$, hence $`h>0`$. **Computer-assisted (exact)**:
    Lemmas <a href="#lem:q141-chart" data-reference-type="ref"
    data-reference="lem:q141-chart">35</a>
    and <a href="#lem:q141-star-cert" data-reference-type="ref"
    data-reference="lem:q141-star-cert">37</a>.*

2.  *$`\mathop{\mathrm{tr}}F_X=\mathop{\mathrm{tr}}F_Y=\mathop{\mathrm{tr}}F_Z=3h`$
    and $`F_X+F_Y+F_Z=3hI`$. **Written proof.***

3.  *For every unitary $`W`$, $`F_X(WXW^*,WYW^*,WZW^*)=WF_X(X,Y,Z)W^*`$.
    **Written proof.***

4.  *Let $`Y,Z`$ be independent random rank-one projectors, independent
    of $`X`$, with $`\mathbb E[Y]=\mathbb E[Z]=I/3`$. Then
    $`\mathbb E[h\mid X]=1/3`$ and
    ``` math
    \mathbb E[F_X\mid X]=wX+\tfrac{1-w}{3}I,\qquad
      w=\tfrac23\mathsf c-\tfrac49\mathsf e+\tfrac29\mathsf f+\tfrac23\mathsf L
      =\tfrac{62153811751}{93750000000}\approx0.662974 .
    ```
    **Written proof.***

5.  *For a contact system, the STAR strategy is a finite nonnegative
    combination of labelled bases with total mass $`\mathbb E[3h]=1`$.
    Its expected surplus is $`(w-v)\sum_ip_is_i=w-v`$. **Written proof**
    given (a).*

</div>

<div class="proof">

*Proof.* (b) The bracket is traceless, so
$`\mathop{\mathrm{tr}}F_X=\mathop{\mathrm{tr}}(hI)=3h`$. For the sum,
the cyclic substitution maps the bracket of $`F_X`$ to those of
$`F_Y,F_Z`$. The centred terms sum to zero. For the $`\mathsf L`$ terms
the coefficient of $`X`$ in $`\mathcal L_X+\mathcal L_Y+\mathcal L_Z`$
is $`(x_{XY}+x_{XZ})-x_{ZX}-x_{XY}=0`$, and the same holds for $`Y`$ and
$`Z`$. For the $`\mathsf J`$ terms the coefficient of $`X`$ is
$`f_X-\tfrac12f_X-\tfrac12f_X=0`$. For the $`\mathsf K`$ terms it is
$`(f_Y+f_Z)-f_Y-f_Z=0`$. The map $`[\cdot]_0`$ is linear. Hence
$`F_X+F_Y+F_Z=3hI`$.

\(c\) Every term of
Definition <a href="#def:q141-star" data-reference-type="ref"
data-reference="def:q141-star">32</a> is a product of the matrices
$`X,Y,Z`$ with real scalar coefficients that are polynomials in traces
of products. Traces are unitarily invariant and products are covariant.

\(d\) Condition on $`X`$. Independence and
$`\mathbb E[Y]=\mathbb E[Z]=I/3`$ give
$`\mathbb E[x_{XY}]=\mathbb E[x_{XZ}]=\mathbb E[x_{YZ}]=1/3`$ and
$`\mathbb E[\mathop{\mathrm{tr}}(XYZ)]=\mathop{\mathrm{tr}}(X)/9=1/9`$,
so $`\mathbb E[h_0\mid X]=1/3`$. In $`f_X`$ the two factors depend on
$`Y`$ and on $`Z`$ separately, and each has mean zero. In $`f_Y`$ the
factor $`x_{YZ}-1/3`$ has mean zero over $`Z`$ for every fixed $`Y`$,
because $`\mathop{\mathrm{tr}}Y=1`$; the same holds for $`f_Z`$ over
$`Y`$. So $`\mathbb E[h\mid X]=1/3`$. Next,
``` math
\begin{align*}
\mathbb E[\mathcal E_X\mid X]&=\bigl(\mathsf c+\tfrac13\mathsf f+\tfrac29\mathsf g\bigr)X+\tfrac29\mathsf e\,I,\\
\mathbb E[\mathcal E_Y\mid X]=\mathbb E[\mathcal E_Z\mid X]&=\bigl(\tfrac23\mathsf e+\tfrac29\mathsf g\bigr)X+\bigl(\tfrac13\mathsf c+\tfrac19\mathsf f\bigr)I,
\end{align*}
```
since for instance $`\mathbb E[ZX+XZ]=\tfrac23X`$,
$`\mathbb E[x_{ZX}Y]=\tfrac19I`$ and $`\mathbb E[ZYX+XYZ]=\tfrac29X`$.
Hence the centred term has conditional mean
$`\tfrac23(\mathsf c-\tfrac23\mathsf e+\tfrac13\mathsf f)X`$ plus a
multiple of $`I`$. Further
$`\mathbb E[\mathcal L_X\mid X]=\tfrac23X-2\,\mathbb E[x_{YZ}Y]=\tfrac23X-\tfrac29I`$,
because
$`\mathbb E[x_{YZ}Y]=\mathbb E[Y\mathop{\mathrm{tr}}(Y\,\mathbb E Z)]=\tfrac19I`$.
Every product $`f_CU`$ in the $`\mathsf J`$ and $`\mathsf K`$ terms has
a factor $`x_{UV}-\tfrac13`$ in which one projector, $`Y`$ or $`Z`$,
appears in no other factor of the product. Integrating that projector
first gives zero. For example
$`\mathbb E[f_XY\mid X]=\mathbb E[(x_{XY}-\tfrac13)Y]\cdot\mathbb E[x_{XZ}-\tfrac13]=0`$
and
$`\mathbb E[f_YY\mid X]=\mathbb E\bigl[(x_{YX}-\tfrac13)Y\,\mathbb E_Z[x_{YZ}-\tfrac13]\bigr]=0`$.
Since $`[\cdot]_0`$ is linear and kills multiples of $`I`$,
$`\mathbb E[F_X\mid X]=\tfrac13I+w[X]_0=wX+\tfrac{1-w}3I`$.

\(e\) The draws form a finite set. By (a),(b) the normalized slot
effects are three positive semidefinite trace-one matrices with sum
$`I`$. By Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> each such triple is a convex
combination of labelled-basis measurements, the $`k`$-th column carrying
the label of the $`k`$-th slot. Define the surplus of a draw as
$`\sum_{\text{slots}}[\alpha s_l\mathop{\mathrm{tr}}F-\mathop{\mathrm{tr}}(A_lF)]`$,
the mass $`3h`$ times the surplus of the normalized triple. Summing with
weights $`p_ip_jp_k`$ gives
$`\sum_l[\alpha s_l\mathop{\mathrm{tr}}\bar E_l-\mathop{\mathrm{tr}}(A_l\bar E_l)]`$,
where $`\bar E_l`$ is the sum over draws of the weighted slot effects
reported to $`l`$. By the definition of $`F_Y,F_Z`$ and the
exchangeability of independent draws,
$`\bar E_l=3\sum_{j,k}p_lp_jp_kF_X(P_l,P_j,P_k)
=3p_l\,\mathbb E[F_X\mid X=P_l]`$. Part (d) applies with
$`\mathbb E[Y]=\sum_jp_jP_j=I/3`$, so
$`\bar E_l=3p_l(wP_l+\tfrac{1-w}3I)`$. Then
$`\mathop{\mathrm{tr}}\bar E_l=3p_l`$ and
$`\mathop{\mathrm{tr}}(A_l\bar E_l)=(1-w)p_ls_l`$, because $`A_lP_l=0`$.
The expected surplus is $`\sum_lp_ls_l(3\alpha-1+w)=w-v`$. The total
mass is $`\mathbb E[3h]=1`$ by (d). ◻

</div>

#### The chart and the positivity certificate

<div id="lem:q141-chart" class="lemma">

**Lemma 35** (Chart). *For $`t\in[0,1]`$, $`(r,s)\in[0,1]^2`$ and
$`\theta\in\mathbb R`$ put $`p=(p_0,p_1,p_2)=(r,(1-r)s,(1-r)(1-s))`$,
$`\alpha_t=\sqrt{(1+t)/2}`$, $`\beta_t=\sqrt{(1-t)/2}`$, and
``` math
y=(\alpha_t,\beta_t,0),\qquad z=(\alpha_t,-\beta_t,0),\qquad
\xi=(\sqrt{p_0},\ \sqrt{p_1}\,e^{\mathrm i\theta},\ \sqrt{p_2}) .
```*

1.  ***Written proof.** Every ordered triple $`(X,Y,Z)`$ of rank-one
    projectors on $`\mathbb{C}^3`$ is unitarily equivalent to
    $`(\xi\xi^*,yy^*,zz^*)`$ for some $`(t,r,s,\theta)`$.*

2.  ***Computer-assisted (exact).** For $`n=1,2,3`$ let
    $`\Delta_n(t,r,s,\omega)`$ be the $`n`$-th output of in (the values
    , , ), with the STAR parameters. Then $`\Delta_n`$ is a polynomial
    with rational coefficients. Its separate degrees in
    $`(t,r,s,\omega)`$ are $`(4,3,2,1)`$, $`(8,5,5,2)`$ and
    $`(11,7,7,3)`$ for $`n=1,2,3`$, within the bounds $`(4n,3n,3n,n)`$
    that the certificate assumes. The leading principal minor of order
    $`n`$ of the matrix of $`F_X(\xi\xi^*,yy^*,zz^*)`$ in the standard
    basis equals $`\Delta_n(t,r,s,\cos^2\theta)`$.*

</div>

<div class="proof">

*Proof.* (a) Write $`Y=\hat y\hat y^*`$, $`Z=\hat z\hat z^*`$ and
$`X=\hat\xi\hat\xi^*`$ with unit vectors. Rephase $`\hat z`$ so that
$`t:=\langle \hat y,\hat z\rangle\ge0`$; then $`t\in[0,1]`$. If $`t<1`$
put $`e_0=(\hat y+\hat z)/\sqrt{2+2t}`$ and
$`e_1=(\hat y-\hat z)/\sqrt{2-2t}`$. These are orthonormal, and
$`\hat y=\alpha_te_0+\beta_te_1`$, $`\hat z=\alpha_te_0-\beta_te_1`$. If
$`t=1`$ then $`\hat y=\hat z`$; put $`e_0=\hat y`$ and let $`e_1`$ be
any unit vector orthogonal to $`e_0`$. Complete to an orthonormal basis
$`(e_0,e_1,e_2)`$. Write $`\hat\xi=\sum_k\xi_ke_k`$. Multiply
$`\hat\xi`$ by a phase so that $`\xi_0\ge0`$, and multiply $`e_2`$ by a
phase so that $`\xi_2\ge0`$; neither change alters $`X,Y,Z`$. Then
$`\xi_1=\sqrt{p_1}e^{\mathrm i\theta}`$ with
$`p_k=\left\lvert \xi_k\right\rvert^2`$. Put $`r=p_0`$ and
$`s=p_1/(1-p_0)`$ if $`p_0<1`$, $`s=0`$ otherwise. The unitary that maps
$`e_k`$ to the standard basis vector $`k`$ maps $`(X,Y,Z)`$ to the chart
triple.

\(b\) The script (standard library only) performs an exact symbolic
computation. It introduces the symbols
$`t,a_0,a_1,a_2,c,q,\mathrm{sn},\mathrm i`$ for $`t`$, $`\sqrt{p_k}`$,
$`\cos\theta`$, $`2\alpha_t\beta_t=\sqrt{1-t^2}`$, $`\sin\theta`$ and
the imaginary unit, with the rewriting rules $`q^2\to1-t^2`$,
$`\mathrm{sn}^2\to1-c^2`$, $`\mathrm i^2\to-1`$. These rules hold at
every chart point. The entries of $`yy^*`$, $`zz^*`$ are $`(1\pm t)/2`$
and $`\pm q/2`$. The script builds $`F_X`$ directly from
Definition <a href="#def:q141-star" data-reference-type="ref"
data-reference="def:q141-star">32</a>, independently of , and computes
its three leading principal minors. It checks that every monomial of
each minor has even degree in $`a_0,a_1,a_2,c`$, and degree zero in
$`q`$, $`\mathrm{sn}`$ and $`\mathrm i`$. It then substitutes
$`a_0^2=r`$, $`a_1^2=(1-r)s`$, $`a_2^2=(1-r)(1-s)`$, $`c^2=\omega`$.
Finally it executes the archived function on formal polynomials in
$`(t,r,s,\omega)`$ and checks that the two polynomials coincide,
coefficient by coefficient. At a chart point the substituted values are
the true values of $`a_k^2`$ and $`c^2`$. Hence the identity holds at
every chart point. The degrees are read off the polynomials. ◻

</div>

The same script also checks, in exact arithmetic, that $`F_X`$ is
Hermitian with trace $`3h`$; the conditional mean of
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(d) on a tight frame of nine complex
rays with weights $`1/9`$ (the three standard basis vectors and
$`(e_j\pm\mathrm ie_k)/\sqrt2`$ for $`j<k`$); and the repeated-draw
formula of Lemma <a href="#lem:q141-repeated" data-reference-type="ref"
data-reference="lem:q141-repeated">39</a> against . The replay log is in
.

<div id="lem:bernstein" class="lemma">

**Lemma 36** (Bernstein enclosures). ***Written proof.** Let $`q`$ be a
real polynomial of degree at most $`N`$ and $`a<b`$. Write
$`q(a+(b-a)\tau)=\sum_{k=0}^N\beta_k\binom Nk\tau^k(1-\tau)^{N-k}`$.*

1.  *If every $`\beta_k\ge0`$ then $`q\ge0`$ on $`[a,b]`$. If every
    $`\beta_k>0`$ then $`q>0`$ on $`[a,b]`$. Also $`\beta_0=q(a)`$ and
    $`\beta_N=q(b)`$.*

2.  *(Subdivision.) The coefficients on $`[a,(a+b)/2]`$ are
    $`\beta^{\mathrm L}_j=2^{-j}\sum_{k\le j}\binom jk\beta_k`$; those
    on $`[(a+b)/2,b]`$ are
    $`\beta^{\mathrm R}_j=2^{-(N-j)}\sum_k\binom{N-j}k\beta_{j+k}`$.
    Both are obtained by repeated averaging of neighbouring entries (de
    Casteljau), and both are nondecreasing functions of
    $`(\beta_k)_k`$.*

3.  *(Tensor form.) For a polynomial on a box of separate degrees
    $`(N_1,\dots,N_d)`$, the tensor Bernstein coefficients have the
    properties (a) and (b), the subdivision acting on one axis at a
    time.*

4.  *(Interpolation.) If $`q`$ has separate degrees at most
    $`(N_1,\dots,N_d)`$, its tensor Bernstein coefficients on
    $`[0,1]^d`$ are obtained exactly from its values on the grid
    $`\prod_l\{0,1/N_l,\dots,1\}`$ by applying the inverse of the
    univariate collocation matrix
    $`\bigl(\binom{N}{k}(i/N)^k(1-i/N)^{N-k}\bigr)_{i,k}`$ along each
    axis.*

5.  *(Downward rounding.) Let integers $`\gamma_k\le M\beta_k`$ for some
    $`M>0`$. Replace the averages in (b) by
    $`\lfloor(\gamma_k+\gamma_{k+1})/2\rfloor`$. The resulting integers
    are at most $`M`$ times the exact subdivided coefficients. If they
    are all positive on every leaf of a subdivision of $`[a,b]`$, then
    $`q>0`$ on $`[a,b]`$.*

6.  *(Cubic test.) If $`N=3`$ then $`\beta_1=q(a)+\tfrac{b-a}3q'(a)`$
    and $`\beta_2=q(b)-\tfrac{b-a}3q'(b)`$.*

7.  *(Square-root substitution.) Let $`\mathcal P`$ be a cubic and
    $`\mathcal D`$ an affine polynomial, and $`0\le x_-\le x_+\le1`$. If
    $`\hat q(u)=\mathcal P(1-u^2)-\tfrac{1-u}2\mathcal D(1-u^2)`$ is
    nonnegative on an interval containing
    $`[\sqrt{1-x_+},\sqrt{1-x_-}]`$, then
    $`\mathcal P(x)-\ell(x)\mathcal D(x)\ge0`$ on $`[x_-,x_+]`$.*

</div>

<div class="proof">

*Proof.* (a) The Bernstein basis polynomials are nonnegative on
$`[0,1]`$ and sum to $`1`$, so $`q`$ is a convex combination of the
$`\beta_k`$; the endpoint values are immediate. (b) This is the de
Casteljau algorithm at $`\tau=1/2`$; each output is a convex combination
of inputs with nonnegative weights. (c) Apply (a),(b) to the tensor
product basis. (d) The univariate collocation matrix at distinct nodes
is invertible, and the tensor product of univariate interpolations
reproduces every polynomial of the stated separate degrees. (e) By
induction over the averaging steps: if $`\gamma\le M\beta`$ entrywise
then
$`\lfloor(\gamma_k+\gamma_{k+1})/2\rfloor\le M(\beta_k+\beta_{k+1})/2`$.
On a leaf all exact coefficients are then positive, and (a) applies. (f)
Differentiate the Bernstein form at $`\tau=0`$ and $`\tau=1`$. (g) For
$`x\in[x_-,x_+]`$ put $`u=\sqrt{1-x}`$; then $`\ell(x)=(1-u)/2`$ and
$`\mathcal P(x)-\ell(x)\mathcal D(x)=\hat q(u)`$. ◻

</div>

The checkers use these facts as follows. and use (a)–(e). (identical in
) tests a cubic $`q`$ with integer coefficients on $`[x,y]`$: it
computes $`k^3q(n/k)`$ and $`k^2q'(n/k)`$ at both rational endpoints,
rejects a negative endpoint value, accepts if $`3\beta_1`$ and
$`3\beta_2`$ of (f) (scaled by positive integers) are nonnegative, and
otherwise bisects, at most $`24`$ times. implements (g): it encloses
$`[\sqrt{1-x_+},\sqrt{1-x_-}]`$ in $`[\underline u,\overline u]`$ with
$`\underline u=\lfloor10^9\sqrt{1-x_+}\rfloor/10^9`$ and
$`\overline u\ge\sqrt{1-x_-}`$ the next multiple of $`10^{-9}`$ (equal
to it when it is a multiple), computed with integer square roots. After
scales $`\hat q`$ by a positive integer, the function returns the
integer matrix that maps its power coefficients to $`60\cdot10^{54}`$
times its Bernstein coefficients on $`[\underline u,\overline u]`$ (the
factor $`60/\binom6j`$ is an integer for every $`j`$, and
$`10^{54}=(10^9)^6`$). accepts nonnegative coefficients, rejects a
negative endpoint coefficient, and otherwise subdivides by (b) with
power-of-two scaling, at most $`20`$ times.

<div id="lem:q141-star-cert" class="lemma">

**Lemma 37** (STAR positivity certificate). ***Computer-assisted
(exact).** For $`n=1,2,3`$, $`\Delta_n>0`$ on $`[0,1]^4`$. Consequently
$`F_X\succ0`$ for every ordered triple of rank-one projectors, which is
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(a).*

</div>

<div class="proof">

*Proof.* The function of (SHA-256 prefix ) evaluates $`\Delta_n`$
exactly on the grid with $`(4n+1)(3n+1)^2(n+1)`$ points and converts the
values to the tensor Bernstein coefficients of separate degrees
$`(4n,3n,3n,n)`$ by
Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(d). These degrees bound the true
degrees by Lemma <a href="#lem:q141-chart" data-reference-type="ref"
data-reference="lem:q141-chart">35</a>(b), so the coefficients are
exact. The function also compares the Bernstein form with $`\Delta_n`$
at the point $`(3/11,4/17,5/19,2/7)`$. It multiplies every coefficient
by $`10^{42}`$, rounds down, and subdivides by
Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(e), cycling through the four axes,
until every leaf has positive integer controls; it fails if some leaf
has no positive control or the depth reaches $`63`$. The accepted leaves
number $`17`$, $`42`$ and $`75`$ for $`n=1,2,3`$. Hence $`\Delta_n>0`$
on $`[0,1]^4`$. By
Lemma <a href="#lem:q141-chart" data-reference-type="ref"
data-reference="lem:q141-chart">35</a>, the three leading principal
minors of $`F_X`$ in the chart basis are positive for every triple. By
Sylvester’s criterion $`F_X\succ0`$. Unitary covariance
(Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(c)) transfers this to every triple. ◻

</div>

<div id="rem:q141-check-extra" class="remark">

*Remark 38* (Further checks run by ). The archive driver calls . Besides
the three calls of , this function verifies
$`\min(m_\star,m_\star+j_\star,u_\star)\ge0`$, two cubic trace
inequalities at $`s\in\{1,R'\}`$ with $`R'=3/(1-2703/4000)-2`$, and six
univariate degree-six positivity checks for the residual binary
measurement of a repeated draw. These checks prove the separate bound
$`v_3\ge2703/4000`$ of . Part I.B does not use them: it discards every
repeated draw and accounts for it exactly
(Lemma <a href="#lem:q141-alldistinct" data-reference-type="ref"
data-reference="lem:q141-alldistinct">40</a>). The printed line

    Unrestricted visibility in dimension 3 >= 2703/4000 raw 62153811751/93750000000
    Bernstein leaves [17, 42, 75]

(one line in the output) reports that separate bound, the value of
$`w`$, and the leaf counts of
Lemma <a href="#lem:q141-star-cert" data-reference-type="ref"
data-reference="lem:q141-star-cert">37</a>.

</div>

#### The all-distinct mixture

<div id="lem:q141-repeated" class="lemma">

**Lemma 39** (Repeated draws). ***Written proof** (also checked
symbolically by ). Let $`Q,P`$ be rank-one projectors and
$`x=\mathop{\mathrm{tr}}(PQ)`$. Then
``` math
\begin{gather*}
F_X(Q,P,P)=d(x)I+b_X(x)Q+b_Y(x)P+b_Z(PQ+QP),\\
F_Y(Q,P,P)+F_Z(Q,P,P)=3h(x)I-F_X(Q,P,P),
\end{gather*}
```
where, with $`f_x=(x-\tfrac13)^2`$ and $`f_y=\tfrac23(x-\tfrac13)`$,
``` math
\begin{align*}
h(x)&=\tfrac13-\tfrac19\mathsf b+(2\mathsf a+\mathsf b)x+\mathsf H(f_x+2f_y),\\
b_X(x)&=\tfrac23(\mathsf c+\mathsf f)+2\mathsf Lx+\mathsf Jf_x+2\mathsf Kf_y,\\
b_Y(x)&=\tfrac23(2\mathsf e-\mathsf c)+\tfrac23(2\mathsf g-\mathsf f)x-2\mathsf L-2\mathsf Kf_x-\mathsf Jf_y,\\
b_Z&=-\tfrac23(\mathsf e+\mathsf g),\qquad
d(x)=h(x)-\tfrac13\bigl(b_X(x)+b_Y(x)+2b_Zx\bigr).
\end{align*}
```
For $`Q=P`$ all three slot effects equal $`h_*I`$ with
$`h_*=\tfrac13+2\mathsf a+\tfrac89\mathsf b+\tfrac43\mathsf H=\tfrac{746625729989}{2250000000000}`$.*

</div>

<div class="proof">

*Proof.* Put $`X=Q`$, $`Y=Z=P`$. Then $`x_{XY}=x_{XZ}=x`$, $`x_{YZ}=1`$,
$`PQP=xP`$ and $`\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(QPP)=x`$. So
$`h_0=\tfrac13+2\mathsf ax+\mathsf b(x-\tfrac19)`$, $`f_X=f_x`$ and
$`f_Y=f_Z=f_y`$. Next
$`\mathcal E_X=(\mathsf c+\mathsf f)Q+2(\mathsf e+\mathsf gx)P`$ and
$`\mathcal E_Y=\mathcal E_Z=(\mathsf c+\mathsf fx)P+(\mathsf e+\mathsf g)(PQ+QP)`$.
The centred term is $`\tfrac23(\mathcal E_X-\mathcal E_Y)`$. Further
$`\mathcal L_X=2xQ-2P`$, $`f_XX-\tfrac12(f_YY+f_ZZ)=f_xQ-f_yP`$ and
$`(f_Y+f_Z)X-f_X(Y+Z)=2f_yQ-2f_xP`$. Collect the coefficients of $`Q`$,
$`P`$ and $`PQ+QP`$. The bracket in
Definition <a href="#def:q141-star" data-reference-type="ref"
data-reference="def:q141-star">32</a> has trace $`b_X+b_Y+2b_Zx`$ before
the subtraction $`[\cdot]_0`$; this gives $`d`$. The second identity is
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(b). For $`Q=P`$, all proposals
coincide, every bracket term vanishes by symmetry, and $`x=1`$ gives
$`h_*`$. ◻

</div>

The exact rational coefficients of $`h,b_X,b_Y,b_Z,d`$ and of
``` math
U(x)=d(x)-(1-v)h(x),\qquad V(x)=(1+2v)h(x)-d(x)
```
are listed in
Section <a href="#sec:q141-examples" data-reference-type="ref"
data-reference="sec:q141-examples">6.5</a>. The function of returns
$`(w,h_*,b_X,b_Y,U,V)`$ as coefficient vectors in powers of $`x`$.

<div id="lem:q141-alldistinct" class="lemma">

**Lemma 40** (All-distinct surplus). ***Written proof** given
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(a). For a contact system put
``` math
H_{ij}=s_iU(x_{ij})+s_jV(x_{ij})+b_Y(x_{ij})\,a_{ij}-b_X(x_{ij})\,a_{ji}\qquad(i\ne j).
```
The total surplus of the all-distinct STAR mixture is
``` math
\Sigma_{\mathrm{AD}}=(w-v)+3vh_*\sum_is_ip_i^3+3\sum_{i<j}p_ip_j\bigl[p_jH_{ij}+p_iH_{ji}\bigr].
```
Under strict failure $`\Sigma_{\mathrm{AD}}<0`$.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>(e) the full STAR strategy has total
surplus $`w-v`$. Split the draws into three classes.

*Three equal labels $`i`$.* Probability $`p_i^3`$. Each slot is $`h_*I`$
with trace $`3h_*`$
(Lemma <a href="#lem:q141-repeated" data-reference-type="ref"
data-reference="lem:q141-repeated">39</a>). The surplus is
$`3[\alpha s_i\cdot3h_*-h_*s_i]=-3vh_*s_i`$.

*Two equal labels.* Let $`i`$ be the singleton label and $`j\ne i`$ the
repeated label. The singleton occupies one of three positions. By the
cyclic definition of $`F_Y,F_Z`$, the singleton slot effect is
$`F:=F_X(P_i,P_j,P_j)`$ in each position, and the two other slots sum to
$`3hI-F`$. The total probability is $`3p_ip_j^2`$. By
Lemma <a href="#lem:q141-repeated" data-reference-type="ref"
data-reference="lem:q141-repeated">39</a>, $`A_iP_i=0`$ and
$`P_iA_i=0`$,
``` math
\mathop{\mathrm{tr}}(A_iF)=d\,s_i+b_Ya_{ij},\qquad \mathop{\mathrm{tr}}(A_jF)=d\,s_j+b_Xa_{ji},
```
since for example
$`\mathop{\mathrm{tr}}(A_iP_iP_j)=\mathop{\mathrm{tr}}(A_iP_jP_i)=0`$.
The surplus of the draw is
``` math
\begin{align*}
&[\alpha s_i\cdot3h-\mathop{\mathrm{tr}}(A_iF)]+[\alpha s_j\cdot6h-\mathop{\mathrm{tr}}(A_j(3hI-F))]\\
&\quad=s_i\bigl((1-v)h-d\bigr)+s_j\bigl(d-(1+2v)h\bigr)-b_Ya_{ij}+b_Xa_{ji}=-H_{ij},
\end{align*}
```
using $`3\alpha=1-v`$.

*Three distinct labels.* These draws form the all-distinct mixture.

Hence
$`\Sigma_{\mathrm{AD}}=(w-v)+3vh_*\sum_ip_i^3s_i+\sum_{i\ne j}3p_ip_j^2H_{ij}`$,
and grouping the ordered pairs $`(i,j)`$ and $`(j,i)`$ gives the
formula. Under strict failure: $`n\ge3`$
(Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(e)) and $`h>0`$, so the
all-distinct mixture has positive total mass. After normalization it is
a probability measure on finitely many trace-one slot triples. Each
triple is a convex combination of labelled bases
(Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a>), each with negative surplus. So
$`\Sigma_{\mathrm{AD}}<0`$
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). ◻

</div>

<div class="remark">

*Remark 41*. The sum $`p_jH_{ij}+p_iH_{ji}`$ is symmetric in $`i,j`$.
With $`y=a_{ij}/s_i`$ and $`z=a_{ji}/s_j`$ it equals
``` math
\begin{equation}
\label{eq:q141-pair-H}
(s_ip_j+s_jp_i)U(x)+(s_ip_i+s_jp_j)V(x)+y\,s_i\bigl(p_jb_Y(x)-p_ib_X(x)\bigr)
+z\,s_j\bigl(p_ib_Y(x)-p_jb_X(x)\bigr),
\end{equation}
```
which is the expression assembled by and (variables , , ).

</div>

### Rational profiles and assembly of the $`141/200`$ proof

This section states exactly what the ten profile certificates check,
proves that the checks exclude every normalized minimum trace in
$`[7/20,1]`$, and assembles the proof of
Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>. The notation of
Section <a href="#sec:qutrit-141" data-reference-type="ref"
data-reference="sec:qutrit-141">4</a> remains in force; in particular
$`v=141/200`$, $`\alpha=59/600`$, $`\kappa=241/600`$, $`R=482/59`$, and
$`w`$, $`h_*`$, $`U`$, $`V`$, $`b_X`$, $`b_Y`$ are the STAR quantities
of Section <a href="#sec:qutrit-141-star" data-reference-type="ref"
data-reference="sec:qutrit-141-star">5</a>.

#### Profile data

<div id="def:q141-profile" class="definition">

**Definition 42** (Profile). A *profile* is a JSON file with the
following keys.

- , , : rationals $`v`$, $`m_\ell`$, $`m_h`$ (strings ).

- , : strictly increasing rational grids $`0=P_0<\dots<P_{N}=1/3`$ and
  $`0<S_0<\dots<S_{M}`$.

- : a list of index pairs $`(a,b)`$; the node $`(a,b)`$ has coordinates
  $`(P_a,S_b)`$.

- $`=10^{10}`$; every stored node number is an integer divided by the
  scale.

- Middle profiles: , five integers per node, read as
  $`(\Phi_0,\Phi_x,\Phi_y,\Phi_s,\lambda)\cdot10^{-10}`$, and , three
  rational strings read as $`(\mu,\nu,\eta)`$. (In the five values are
  called and $`\eta`$ is called .)

- Upper profiles: , four integers per node in node order, read as
  $`(\Phi_0,\Phi_x,\Phi_y,\Phi_s)\cdot10^{-10}`$, followed by $`\mu`$,
  $`\nu`$ and one further integer that the checker does not read; , a
  rational; , an integer $`\pi\cdot10^{10}`$. The checker replaces
  $`\Phi_0`$ by $`\Phi_0-\mathrm{pad}`$ at every node.

The quantities $`\Phi_0,\Phi_x,\Phi_y,\Phi_s`$ are *potentials*:
constant term, coefficient of the overlap $`x`$, coefficient of the own
normalized directional cost $`y`$, and coefficient of the partner’s
trace.

</div>

<div id="def:q141-cells" class="definition">

**Definition 43** (Cells and interpolation). The *cell* $`(i_p,j_s)`$ is
$`[P_{i_p},P_{i_p+1}]\times[S_{j_s},S_{j_s+1}]`$ with local coordinates
$`(\theta,\varphi)\in[0,1]^2`$,
$`p=(1-\theta)P_{i_p}+\theta P_{i_p+1}`$,
$`s=(1-\varphi)S_{j_s}+\varphi S_{j_s+1}`$. A node quantity $`g`$ is
interpolated bilinearly:
$`g(\theta,\varphi)=(1-\theta)(1-\varphi)g_{00}+(1-\theta)\varphi g_{01}+\theta(1-\varphi)g_{10}+\theta\varphi g_{11}`$,
where $`g_{ab}`$ is its value at node $`(i_p+a,j_s+b)`$. With
``` math
U_0(p)=\frac{1+2v}{1-v+3vp},\quad
U_1(p)=\begin{cases}\min\bigl(U_0(p),\,m_\ell+(1-m_\ell)/p\bigr)&p>0,\\ U_0(0)&p=0,\end{cases}\quad
\ell_0(p)=\frac{1-v}{v(2-3p)},
```
the cell is *required* if $`S_{j_s}\le U_1(P_{i_p})`$ and
$`S_{j_s+1}\ge\ell_0(P_{i_p})`$ (function ). A node is *active* if it is
a corner of a required cell. The *neighbourhood bounds* of the node
$`\mathbf n=(a,b)`$ are $`p_\ell(\mathbf n)=P_{\max(0,a-1)}`$,
$`s_\ell(\mathbf n)=S_{\max(0,b-1)}`$ and
$`s_h(\mathbf n)=S_{\min(M,b+1)}`$.

</div>

<div id="lem:q141-cells" class="lemma">

**Lemma 44** (Labels lie in required cells). ***Written proof.** Assume
strict failure, $`m\in[m_\ell,m_h]`$, $`P_0=0`$, $`P_N=1/3`$,
$`S_0\le m_\ell`$ and $`S_M\ge Rm_h`$. Then every label $`i`$ has
$`(p_i,s_i)`$ in some required cell. If $`\mathbf n`$ is a corner of a
cell that contains $`(p_i,s_i)`$, then $`p_i\ge p_\ell(\mathbf n)`$ and
$`s_\ell(\mathbf n)\le s_i\le s_h(\mathbf n)`$.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(d), $`0<p_i\le1/3`$. By
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(a),
$`S_0\le m_\ell\le m\le s_i\le Rm\le Rm_h\le S_M`$. Choose $`i_p`$ with
$`P_{i_p}\le p_i\le P_{i_p+1}`$ and $`j_s`$ with
$`S_{j_s}\le s_i\le S_{j_s+1}`$. The functions $`U_0`$ and
$`p\mapsto m_\ell+(1-m_\ell)/p`$ decrease, and $`\ell_0`$ increases. By
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(g), $`s_i<U_0(p_i)`$ and
$`s_i\le m+(1-m)/p_i\le
m_\ell+(1-m_\ell)/p_i`$ (the middle expression decreases in $`m`$
because $`p_i\le1`$), and $`s_i>\ell_0(p_i)`$. Hence
$`S_{j_s}\le s_i\le U_1(P_{i_p})`$ and
$`S_{j_s+1}\ge s_i\ge\ell_0(P_{i_p})`$. The corner
$`\mathbf n=(i_p+a,j_s+b)`$, $`a,b\in\{0,1\}`$, has
$`p_\ell(\mathbf n)\le P_{i_p}\le p_i`$ and
$`[S_{j_s},S_{j_s+1}]\subseteq[s_\ell(\mathbf n),s_h(\mathbf n)]`$. ◻

</div>

<div id="def:q141-region" class="definition">

**Definition 45** (Node-pair region). For active nodes
$`\mathbf n,\mathbf n'`$ write $`p_\ell,s_\ell,s_h`$ and
$`p'_\ell,s'_\ell,s'_h`$ for their neighbourhood bounds and put
``` math
\begin{gather*}
c_1=1-2\alpha-\alpha\frac{s'_\ell}{s_h},\qquad c_2=1-2\alpha-\alpha\frac{s_\ell}{s'_h},\\
r_1=\frac{s_\ell}{s'_h},\qquad r_2=\frac{s'_\ell}{s_h},\qquad r=\min(1,r_1,r_2),\\
x_{\max}=\begin{cases}\min\bigl(1,\frac{(1-3p_\ell)(1-3p'_\ell)}{9p_\ell p'_\ell}\bigr)&p_\ell p'_\ell>0,\\1&\text{otherwise.}\end{cases}
\end{gather*}
```
The pair $`\{\mathbf n,\mathbf n'\}`$ is *excluded* if
$`\min(c_1,c_2)<0`$ or
$`p_\ell s_\ell+p'_\ell s'_\ell+(1-p_\ell-p'_\ell)m_\ell>1`$. For
$`x\in[0,x_{\max}]`$ let $`\Gamma(x)`$ be the set of $`(y,z)`$ with
``` math
\begin{gather*}
y\ge0,\quad z\ge0,\quad y\le1-x,\quad z\le1-x,\\
y\le Y_1(x):=c_1-x\frac{c_1^2}{c_1+c_2/r_1},\qquad z\le Z_1(x):=c_2-x\frac{c_2^2}{c_2+c_1/r_2},\\
y+z\le T_\tau(x)\quad(\tau\in\{\tfrac12,\tfrac{13}{20},\tfrac45,\tfrac{19}{20}\}),
\end{gather*}
```
with $`T_\tau`$ from
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(d) for this $`r`$ (and $`Y_1=0`$
if $`c_1=0`$, $`Z_1=0`$ if $`c_2=0`$). Let
$`\Gamma^{\mathrm{box}}(x)=[0,\min(c_1,1-x)]\times[0,\min(c_2,1-x)]`$.

</div>

<div id="lem:q141-region" class="lemma">

**Lemma 46** (Physical pairs lie in the region). ***Written proof.**
Under the hypotheses of
Lemma <a href="#lem:q141-cells" data-reference-type="ref"
data-reference="lem:q141-cells">44</a>, let $`i\ne j`$ be labels,
$`\mathbf n`$ a corner of the cell of $`i`$ and $`\mathbf n'`$ a corner
of the cell of $`j`$. Then $`\{\mathbf n,\mathbf n'\}`$ is not excluded,
$`x=x_{ij}\in[0,x_{\max}]`$, and
$`(y,z)=(a_{ij}/s_i,a_{ji}/s_j)\in\Gamma(x)\cap\Gamma^{\mathrm{box}}(x)`$.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:q141-cells" data-reference-type="ref"
data-reference="lem:q141-cells">44</a>, $`s_j/s_i\ge s'_\ell/s_h`$,
$`s_i/s_j\ge s_\ell/s'_h=r_1`$ and $`s_j/s_i\ge r_2`$. Hence
$`K_{ij}/s_i=1-2\alpha-\alpha s_j/s_i\le c_1`$ and
$`K_{ji}/s_j\le c_2`$.
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(a) gives $`0<K_{ij}/s_i`$, so
$`c_1>0`$, and likewise $`c_2>0`$. The left side of the second exclusion
test is increasing in $`p_i`$ (coefficient $`s_i-m\ge0`$), in $`s_i`$,
in $`p_j`$, $`s_j`$ and in $`m`$ (coefficient $`1-p_i-p_j\ge1/3`$).
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(g) gives the value at the true
data at most $`1`$, so the test value is at most $`1`$.
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(d) gives
$`x\le(1-3p_i)(1-3p_j)/(9p_ip_j)`$, and the right side decreases in
$`p_i`$ and $`p_j`$; also $`x\le1`$. So $`x\le x_{\max}`$.
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(b) gives $`0\le y,z\le1-x`$, and
(a) gives $`y<K_{ij}/s_i\le c_1`$, $`z\le c_2`$. For (f) take $`c=c_1`$
and $`\bar\omega=c_2/r_1`$: indeed
$`a_{ji}/s_i=z\,s_j/s_i<(K_{ji}/s_j)(s_j/s_i)\le c_2/r_1`$. So
$`y<Y_1(x)`$, and symmetrically $`z<Z_1(x)`$. Since
$`r\le\min(s_i/s_j,s_j/s_i)`$,
Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>(d) gives $`y+z\le T_\tau(x)`$ for
every $`\tau>0`$. ◻

</div>

<div id="lem:q141-polygon" class="lemma">

**Lemma 47** (Polygon vertices). ***Written proof.** Fix a non-excluded
node pair. Let $`\mathcal Y=\{0,Y_1,1-x\}`$,
$`\mathcal Z=\{0,Z_1,1-x\}`$ and $`\mathcal T=\{T_\tau\}`$, all affine
functions of $`x`$. Every extreme point of $`\Gamma(x)`$ is one of the
*candidates* $`(y_c,z_c)`$, $`(y_c,t-y_c)`$, $`(t-z_c,z_c)`$ with
$`y_c\in\mathcal Y`$, $`z_c\in\mathcal Z`$, $`t\in\mathcal T`$,
evaluated at $`x`$. Each candidate lies in $`\Gamma(x)`$ exactly for
$`x`$ in a closed interval $`[x_-,x_+]\subseteq[0,x_{\max}]`$, possibly
empty. Consequently, if a function $`\Psi(x,y,z)`$ is affine in
$`(y,z)`$ for fixed $`x`$, and $`\Psi(x,y_c(x),z_c(x))\ge0`$ on the
interval of every candidate, then $`\Psi(x,y,z)\ge0`$ for all
$`x\in[0,x_{\max}]`$ and $`(y,z)\in\Gamma(x)`$.*

</div>

<div class="proof">

*Proof.* $`\Gamma(x)`$ is a compact convex polygon, since
$`0\le y,z\le1-x`$. A point of a polyhedron in $`\mathbb R^2`$ is
extreme exactly when two linearly independent defining constraints are
active there. The boundary lines fall into three parallel classes:
$`y=`$ const, $`z=`$ const and $`y+z=`$ const. Two non-parallel lines
meet at a candidate. A candidate is in $`\Gamma(x)`$ iff finitely many
affine functions of $`x`$ are nonnegative, which defines a closed
interval. An affine function on a nonempty compact polygon attains its
minimum at an extreme point. ◻

</div>

The function enumerates exactly these candidates, with $`Y_1`$ and
$`1-x`$ in , $`Z_1`$ and $`1-x`$ in , and the four $`T_\tau`$ in , and
returns each candidate with its interval when the interval is nonempty.
The script reimplements this enumeration independently and compares the
two outputs on the worked example of
Section <a href="#sec:q141-examples" data-reference-type="ref"
data-reference="sec:q141-examples">6.5</a>.

#### Middle profiles

For a middle profile define the *row polynomial* of a cell $`c`$,
``` math
\begin{multline*}
\rho_c(\theta,\varphi)=p\Bigl[(w-v)s+3vh_*sp^2+3\bigl(\Phi_0(1-p)+\Phi_x(\tfrac13-p)+\tfrac13\Phi_y+\Phi_s(1-ps)\bigr)\\
+\lambda(\alpha s-\kappa m_h)+\eta(2\alpha-\tfrac v3m_h)-\nu(s-1)-10^{-12}\Bigr]-\mu(1-9p),
\end{multline*}
```
where $`p,s`$ and the interpolated $`\Phi_\bullet,\lambda`$ are
functions of $`(\theta,\varphi)`$ on $`c`$. For active nodes
$`\mathbf n,\mathbf n'`$ with coordinates $`(p,s)`$, $`(p',s')`$ and
node values $`(\Phi,\lambda)`$, $`(\Phi',\lambda')`$ define the *pair
function*
``` math
\begin{align*}
\Psi_{\mathbf n\mathbf n'}(x,y,z)={}&(sp'+s'p)U(x)+(sp+s'p')V(x)\\
&+y\,s\bigl(p'b_Y(x)-pb_X(x)\bigr)+z\,s'\bigl(pb_Y(x)-p'b_X(x)\bigr)\\
&-\bigl[\Phi_0+\Phi'_0+(\Phi_x+\Phi'_x)x+\Phi_yy+\Phi'_yz+\Phi_ss'+\Phi'_ss\bigr]\\
&+\tfrac\alpha2(\lambda s'+\lambda's)(1-x)-\bigl(\eta+\tfrac12(\lambda+\lambda')\bigr)\ell(x)(sy+s'z).
\end{align*}
```
For a candidate $`(y_c(x),z_c(x))=(y_0+y_1x,\,z_0+z_1x)`$ this is
$`\mathcal P(x)-\ell(x)\mathcal D(x)`$ with $`\mathcal P`$ a polynomial
of degree at most $`3`$ and
$`\mathcal D(x)=(\eta+\tfrac12(\lambda+\lambda'))\bigl(s\,y_c(x)+s'z_c(x)\bigr)`$
affine.

<div id="prop:q141-middle" class="proposition">

**Proposition 48** (Middle-profile certificate). ***Written proof.**
Suppose a middle profile with $`v=141/200`$ satisfies:*

1.  *$`0<m_\ell\le m_h\le1`$, $`P_0=0`$, $`P_N=1/3`$,
    $`0<S_0\le m_\ell`$, $`S_M\ge Rm_h`$, both grids strictly
    increasing, every node has $`\lambda\ge0`$, $`\mu\le0`$,
    $`\eta\ge0`$;*

2.  *in every required cell, $`\lambda_{01}\ge\lambda_{00}`$ and
    $`\lambda_{11}\ge\lambda_{10}`$ ($`\lambda`$ is nondecreasing in
    $`s`$ at both $`p`$-ends);*

3.  *in every required cell, the twelve tensor Bernstein coefficients of
    $`\rho_c`$ of bidegree $`(3,2)`$ are nonnegative;*

4.  *for every unordered pair $`\{\mathbf n,\mathbf n'\}`$ of active
    nodes (including $`\mathbf n=\mathbf n'`$) that is not excluded, and
    every candidate of
    Lemma <a href="#lem:q141-polygon" data-reference-type="ref"
    data-reference="lem:q141-polygon">47</a> with nonempty interval
    $`[x_-,x_+]`$, $`\mathcal P-\ell\mathcal D\ge0`$ on $`[x_-,x_+]`$.*

*Then no contact system with strict failure at $`v`$ has
$`m\in[m_\ell,m_h]`$.*

</div>

<div class="proof">

*Proof.* Assume strict failure and $`m\in[m_\ell,m_h]`$.

*Step 0 (labels and potentials).* By (M0) and
Lemma <a href="#lem:q141-cells" data-reference-type="ref"
data-reference="lem:q141-cells">44</a>, choose for every label $`i`$ a
required cell $`c(i)`$ containing $`(p_i,s_i)`$ and local coordinates
$`(\theta_i,\varphi_i)`$. Let $`\Phi_{\bullet,i}`$ and $`\lambda_i`$ be
the interpolated values there. By (M0), $`\lambda_i\ge0`$.

*Step 1 (sign of the combination).* Put
$`\mathcal T=\Sigma_{\mathrm{AD}}+\eta L+\sum_ip_i\lambda_iL_i`$. By
Lemma <a href="#lem:q141-alldistinct" data-reference-type="ref"
data-reference="lem:q141-alldistinct">40</a>,
Proposition <a href="#prop:q141-pivot" data-reference-type="ref"
data-reference="prop:q141-pivot">27</a>, $`\eta\ge0`$ and
$`\lambda_i\ge0`$, $`\mathcal T<0`$.

*Step 2 (rearrangement).* Insert the definitions of $`L`$ and $`L_i`$.
The terms with $`i=j`$ in $`L_i`$ vanish. Grouping the ordered pairs
$`(i,j)`$ and $`(j,i)`$ gives
``` math
\mathcal T=\sum_ip_i\bigl[(w-v)s_i+3vh_*s_ip_i^2+\eta(2\alpha-\tfrac v3m)+\lambda_i(\alpha s_i-\kappa m)\bigr]
+3\sum_{i<j}p_ip_j\,\Xi_{ij},
```
with
$`\Xi_{ij}=p_jH_{ij}+p_iH_{ji}+\tfrac\alpha2(1-x_{ij})(\lambda_is_j+\lambda_js_i)
-(\eta+\tfrac12(\lambda_i+\lambda_j))\ell(x_{ij})(a_{ij}+a_{ji})`$. Here
$`\sum_ip_i(w-v)s_i=w-v`$ and $`\sum_ip_i=1`$ were used.

*Step 3 (pair inequality).* Fix $`i\ne j`$ and the true values
$`(x,y,z)=(x_{ij},a_{ij}/s_i,a_{ji}/s_j)`$. For
$`\vartheta=(\theta_i,\varphi_i,\theta_j,\varphi_j)\in[0,1]^4`$ let
$`G(\vartheta)`$ be $`\Psi`$ at $`(x,y,z)`$ with the node data of
$`\mathbf n,\mathbf n'`$ replaced by the data interpolated at
$`(\theta_i,\varphi_i)`$ in $`c(i)`$ and at $`(\theta_j,\varphi_j)`$ in
$`c(j)`$. At the true local coordinates,
<a href="#eq:q141-pair-H" data-reference-type="eqref"
data-reference="eq:q141-pair-H">[eq:q141-pair-H]</a> gives
``` math
G=\Xi_{ij}-\bigl[\Phi_{0,i}+\Phi_{0,j}+(\Phi_{x,i}+\Phi_{x,j})x+\Phi_{y,i}y+\Phi_{y,j}z+\Phi_{s,i}s_j+\Phi_{s,j}s_i\bigr].
```
Every term of $`G`$ is affine in each of the four coordinates
separately, except the two own-trace products $`s_i\lambda_i`$ and
$`s_j\lambda_j`$, which carry the coefficients $`-\tfrac12\ell(x)y\le0`$
and $`-\tfrac12\ell(x)z\le0`$. (The products $`s_ip_i`$, $`s_ip_j`$,
$`\Phi_{\bullet,i}s_j`$ and $`\lambda_is_j`$ are multilinear.) On
$`c(i)`$ write
$`\lambda(\theta,\varphi)=\lambda(\theta,0)+\varphi\,\delta(\theta)`$
with
$`\delta(\theta)=(1-\theta)(\lambda_{01}-\lambda_{00})+\theta(\lambda_{11}-\lambda_{10})\ge0`$
by (M1). With $`s=S_{j_s}+\varphi\Delta`$,
$`\Delta=S_{j_s+1}-S_{j_s}>0`$,
``` math
(1-\varphi)S_{j_s}\lambda(\theta,0)+\varphi S_{j_s+1}\lambda(\theta,1)-s\lambda(\theta,\varphi)
=\Delta\,\delta(\theta)\,\varphi(1-\varphi)\ge0 .
```
The left bracket is the bilinear interpolant $`I_i`$ of the corner
values of $`s\lambda`$. Let $`\widetilde G`$ be $`G`$ with
$`s_i\lambda_i`$ and $`s_j\lambda_j`$ replaced by $`I_i`$ and $`I_j`$.
Then $`G\ge\widetilde G`$, $`\widetilde G`$ is multilinear, and
$`\widetilde G=G`$ at the sixteen vertices of $`[0,1]^4`$. A multilinear
function on a box attains its minimum at a vertex. At the vertex that
selects corner $`\mathbf n`$ of $`c(i)`$ and corner $`\mathbf n'`$ of
$`c(j)`$, $`G=\Psi_{\mathbf n\mathbf n'}(x,y,z)`$. By
Lemma <a href="#lem:q141-region" data-reference-type="ref"
data-reference="lem:q141-region">46</a>, $`\{\mathbf n,\mathbf n'\}`$ is
not excluded and $`(y,z)\in\Gamma(x)`$ with $`x\in[0,x_{\max}]`$. The
function $`\Psi_{\mathbf n\mathbf n'}(x,\cdot,\cdot)`$ is affine. By
(M3) and Lemma <a href="#lem:q141-polygon" data-reference-type="ref"
data-reference="lem:q141-polygon">47</a>,
$`\Psi_{\mathbf n\mathbf n'}(x,y,z)\ge0`$. If the checker lists the pair
in the order $`(\mathbf n',\mathbf n)`$, then
$`\Psi_{\mathbf n'\mathbf n}(x,z,y)=\Psi_{\mathbf n\mathbf n'}(x,y,z)`$
and the region of $`(\mathbf n',\mathbf n)`$ is the mirror image of
$`\Gamma(x)`$ under $`y\leftrightarrow z`$, so the same conclusion
holds. Hence, at the true coordinates,
$`G\ge\widetilde G\ge\min\Psi_{\mathbf n\mathbf n'}(x,y,z)\ge0`$, the
minimum taken over the sixteen corner pairs:
``` math
\Xi_{ij}\ge\Phi_{0,i}+\Phi_{0,j}+(\Phi_{x,i}+\Phi_{x,j})x_{ij}+\Phi_{y,i}\frac{a_{ij}}{s_i}+\Phi_{y,j}\frac{a_{ji}}{s_j}+\Phi_{s,i}s_j+\Phi_{s,j}s_i .
```

*Step 4 (summation).* Multiply by $`3p_ip_j`$ and sum over $`i<j`$. By
Lemma <a href="#lem:q141-tight" data-reference-type="ref"
data-reference="lem:q141-tight">22</a>(a),(b),
$`\sum_{j\ne i}p_j=1-p_i`$, $`\sum_{j\ne i}p_jx_{ij}=\tfrac13-p_i`$,
$`\sum_{j\ne i}p_ja_{ij}/s_i=\tfrac13`$ and
$`\sum_{j\ne i}p_js_j=1-p_is_i`$. So
$`3\sum_{i<j}p_ip_j\Xi_{ij}\ge3\sum_ip_i\bigl[\Phi_{0,i}(1-p_i)+\Phi_{x,i}(\tfrac13-p_i)+\tfrac13\Phi_{y,i}+\Phi_{s,i}(1-p_is_i)\bigr]`$.
Replace $`m`$ by $`m_h\ge m`$; the coefficients $`-\eta v/3`$ and
$`-\lambda_i\kappa`$ are nonpositive. Then
``` math
\mathcal T\ge\sum_i\Bigl[\rho_{c(i)}(\theta_i,\varphi_i)+\nu p_i(s_i-1)+10^{-12}p_i+\mu(1-9p_i)\Bigr]
=\sum_i\rho_{c(i)}(\theta_i,\varphi_i)+10^{-12}+\mu(n-9),
```
using $`\sum_ip_is_i=\sum_ip_i=1`$. By (M2) and
Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(a),(c), every $`\rho_{c(i)}\ge0`$;
note $`\rho_c`$ has bidegree at most $`(3,2)`$ in $`(\theta,\varphi)`$,
because $`p`$ and the potentials are affine in $`\theta`$ and
$`s,\lambda`$ and the potentials are affine in $`\varphi`$. Also
$`\mu\le0`$ and $`n\le9`$. So $`\mathcal T\ge10^{-12}>0`$, a
contradiction with Step 1. ◻

</div>

###### Correspondence with .

The function of (SHA-256 prefix ) performs exactly these checks: (M0) in
its first assertions; (M1) by the assertion that the last entry
($`\lambda`$) of is at least that of , and that of at least that of ;
(M2) by evaluating $`\rho_c`$ on the grid
$`\theta\in\{0,\tfrac13,\tfrac23,1\}`$, $`\varphi\in\{0,\tfrac12,1\}`$
and applying the inverse collocation matrices ,
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(d)); (M3) by the loop over , the
exclusion test, the call and . In , $`\mathcal D\equiv0`$ is tested with
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(f)), and otherwise the
substitution $`u=\sqrt{1-x}`$
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>(g)) produces the degree-six
polynomial $`\hat q`$ with power coefficients
``` math
\bigl(\mathcal P_0+\mathcal P_1+\mathcal P_2+\mathcal P_3-\tfrac{\mathcal D_0+\mathcal D_1}2,\
\tfrac{\mathcal D_0+\mathcal D_1}2,\ -\mathcal P_1-2\mathcal P_2-3\mathcal P_3+\tfrac{\mathcal D_1}2,\
-\tfrac{\mathcal D_1}2,\ \mathcal P_2+3\mathcal P_3,\ 0,\ -\mathcal P_3\bigr),
```
where $`\mathcal P=\sum_k\mathcal P_kx^k`$ and
$`\mathcal D=\mathcal D_0+\mathcal D_1x`$. This expansion follows from
$`x=1-u^2`$ and $`\ell=(1-u)/2`$.

#### Upper profiles

For an upper profile let $`\hat\Phi_0=\Phi_0-\mathrm{pad}`$,
$`a_\star=7401/50000`$ and $`b_\star=99/250`$
(Lemma <a href="#lem:q141-tail" data-reference-type="ref"
data-reference="lem:q141-tail">30</a>), and define
``` math
\begin{multline*}
\rho^{\mathrm U}_c(\theta,\varphi)=p\Bigl[(w-v)s+3vh_*sp^2+3\bigl(\hat\Phi_0(1-p)+\Phi_x(\tfrac13-p)+\tfrac13\Phi_y+\Phi_s(1-ps)\bigr)-\nu(s-1)-10^{-12}\Bigr]\\
-\mu(1-9p)-\pi p\bigl(s(a_\star-b_\star p)-2\alpha+\tfrac v3m_h\bigr),
\end{multline*}
```
and let $`\Psi^{\mathrm U}_{\mathbf n\mathbf n'}`$ be
$`\Psi_{\mathbf n\mathbf n'}`$ with $`\lambda=\lambda'=\eta=0`$ and
$`\hat\Phi_0`$ in place of $`\Phi_0`$; it is a cubic polynomial in $`x`$
for fixed affine $`y(x),z(x)`$.

<div id="prop:q141-upper" class="proposition">

**Proposition 49** (Upper-profile certificate). ***Written proof.**
Suppose an upper profile with $`v=141/200`$ satisfies:*

1.  *$`P_0=0`$, $`P_N=1/3`$, $`S_0\le m_\ell`$, $`S_M\ge Rm_h`$, both
    grids strictly increasing, $`\mu\le0`$, $`\pi\ge0`$, and has
    $`4\cdot\#\text{nodes}+3`$ entries;*

2.  *in every required cell the twelve tensor Bernstein coefficients of
    $`\rho^{\mathrm U}_c`$ are nonnegative;*

3.  *for every non-excluded unordered pair of active nodes, with cut
    points $`\{0,x_{\max},\min(x_{\max},1-c_1),\min(x_{\max},1-c_2)\}`$,
    on every resulting closed subinterval $`[x_-,x_+]`$ (or $`[0,0]`$ if
    $`x_{\max}=0`$), and for every
    $`(\epsilon_1,\epsilon_2)\in\{0,1\}^2`$, the cubic
    $`\Psi^{\mathrm U}_{\mathbf n\mathbf n'}(x,\epsilon_1\bar y(x),\epsilon_2\bar z(x))`$
    is nonnegative on $`[x_-,x_+]`$, where $`\bar y=c_1`$ if
    $`x_+\le1-c_1`$ and $`\bar y=1-x`$ if $`x_-\ge1-c_1`$, and likewise
    $`\bar z`$ with $`c_2`$.*

*Then no contact system with strict failure at $`v`$ has
$`m\in[m_\ell,m_h]`$.*

</div>

<div class="proof">

*Proof.* Follow the proof of
Proposition <a href="#prop:q141-middle" data-reference-type="ref"
data-reference="prop:q141-middle">48</a> with
$`\mathcal T^{\mathrm U}=\Sigma_{\mathrm{AD}}`$ and with $`\hat\Phi_0`$
in place of $`\Phi_0`$ (a common downward shift of one potential changes
nothing in the argument). Here $`\Xi_{ij}=p_jH_{ij}+p_iH_{ji}`$ is
multilinear, so no convexity step is needed. The cut points split
$`[0,x_{\max}]`$ into intervals on which $`\min(c_1,1-x)`$ and
$`\min(c_2,1-x)`$ are single affine functions $`\bar y,\bar z`$. By
Lemma <a href="#lem:q141-region" data-reference-type="ref"
data-reference="lem:q141-region">46</a>,
$`(y,z)\in\Gamma^{\mathrm{box}}(x)=[0,\bar y(x)]\times[0,\bar z(x)]`$,
whose extreme points are the four corners of (U2). Let
$`X_h=\sum_ip_i[s_i(a_\star-b_\star p_i)-2\alpha+\tfrac v3m_h]`$. Step 1
of the proof of Lemma <a href="#lem:q141-tail" data-reference-type="ref"
data-reference="lem:q141-tail">30</a> reads
$`X_m:=\sum_ip_i[s_i(a_\star-b_\star p_i)-2\alpha+\tfrac v3m]=-\bigl(\tfrac{2(1-v)-vm}3-a_\star+b_\star\Sigma_2\bigr)\ge-L>0`$,
and $`X_h\ge X_m`$. Step 4 now gives
$`\Sigma_{\mathrm{AD}}\ge\sum_i\rho^{\mathrm U}_{c(i)}(\theta_i,\varphi_i)+\pi X_h+10^{-12}+\mu(n-9)\ge10^{-12}`$,
which contradicts $`\Sigma_{\mathrm{AD}}<0`$. (All three upper profiles
have $`\pi=0`$, so the term $`\pi X_h`$ vanishes for them.) ◻

</div>

###### Correspondence with .

The function of (SHA-256 prefix ) performs (U0) in and , (U1) in with
the same interpolation grid as above, and (U2) in with . It prints “row
Bernstein min” (the least row coefficient, as a float, for information
only) and “A padding” (the value of pad, $`1/16000=6.25\cdot10^{-5}`$).
The count “pair polynomials” is the number of cubics tested in (U2).

#### The ten profiles

<div id="lem:q141-profiles" class="lemma">

**Lemma 50** (Profile certificates). ***Computer-assisted (exact).** The
seven middle profiles Q1–Q7 of
Table <a href="#tab:qutrit141-profiles" data-reference-type="ref"
data-reference="tab:qutrit141-profiles">2</a> satisfy (M0)–(M3), and the
three upper profiles Q8–Q10 satisfy (U0)–(U2). Certificate: the members
and of (SHA-256 prefix ); verifier: the archive entry point , which
calls on each middle profile and on each upper profile.*

</div>

Table <a href="#tab:qutrit141-profiles" data-reference-type="ref"
data-reference="tab:qutrit141-profiles">2</a> lists the profiles;
Table <a href="#tab:qutrit141-grids" data-reference-type="ref"
data-reference="tab:qutrit141-grids">3</a> gives their exact grids and
multipliers. Both tables are generated from the JSON files by , which
also recomputes the numbers of required cells and of pair checks
independently of the checkers’ printed output; they agree with the
replay transcript.

| Id  | file | SHA-256 (16 hex) |    $`[m_\ell,m_h]`$    | nodes | cells | node pairs | checks |
|:---:|:-----|:----------------:|:----------------------:|------:|------:|-----------:|-------:|
| Q1  |      |                  |   $`[7/20,73/200]`$    |    88 |    70 |       3854 |  43933 |
| Q2  |      |                  |  $`[91/250,191/500]`$  |    96 |    77 |       4545 |  51328 |
| Q3  |      |                  |  $`[19/50,399/1000]`$  |    96 |    77 |       4499 |  50996 |
| Q4  |      |                  |   $`[79/200,17/40]`$   |    87 |    69 |       3712 |  42765 |
| Q5  |      |                  | $`[423/1000,56/125]`$  |    86 |    68 |       3620 |  41956 |
| Q6  |      |                  | $`[111/250,469/1000]`$ |    86 |    68 |       3562 |  41439 |
| Q7  |      |                  |   $`[93/200,11/20]`$   |    83 |    65 |       3326 |  39195 |
| Q8  |      |                  |    $`[11/20,3/5]`$     |    70 |    53 |       2360 |  24884 |
| Q9  |      |                  |    $`[3/5,69/100]`$    |    67 |    50 |       2138 |  22676 |
| Q10 |      |                  |    $`[137/200,1]`$     |    54 |    38 |       1395 |  14972 |

The ten profiles of the qutrit bound $`v_3\ge 141/200`$, all at
$`v=141/200`$, in the archive . Members Q1–Q7 are , Q8–Q10 are . SHA-256
prefixes are those of the archive members. “Checks” counts polygon
vertices (middle) or corner cubics (upper) over all non-excluded node
pairs. {#tab:qutrit141-profiles}

<table id="tab:qutrit141-grids">
<caption>Exact grids and multipliers of the profiles of Table <a
href="#tab:qutrit141-profiles" data-reference-type="ref"
data-reference="tab:qutrit141-profiles">2</a>. Node values are integers
over the scale
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msup><mn>10</mn><mn>10</mn></msup><annotation encoding="application/x-tex">10^{10}</annotation></semantics></math>
under the listed JSON keys. The hash is the SHA-256 prefix of (middle)
or (upper) with separators .</caption>
<thead>
<tr>
<th style="text-align: center;">Id</th>
<th style="text-align: left;">grids, multipliers and array keys</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">Id</td>
<td style="text-align: left;">grids, multipliers and array keys
(continued)</td>
</tr>
<tr>
<td style="text-align: center;">Q1</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>7</mn><mi>/</mi><mn>20</mn></mrow><annotation encoding="application/x-tex">7/20</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>4753189897</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">4753189897/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>6455089769</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">6455089769/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1753272427</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">1753272427/2000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>744074713</mn><mi>/</mi><mn>625000000</mn></mrow><annotation encoding="application/x-tex">744074713/625000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3233580259</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">3233580259/2000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10978443583</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">10978443583/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>17593</mn><mi>/</mi><mn>5900</mn></mrow><annotation encoding="application/x-tex">17593/5900</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>39574497</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">\mu=-39574497/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>2816610167</mn><mi>/</mi><mn>1250000000</mn></mrow><annotation encoding="application/x-tex">\nu=-2816610167/1250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>20413324139</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\eta=20413324139/10000000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
all
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\lambda=0</annotation></semantics></math>.
Keys , (88 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q2</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>33</mn></mrow><annotation encoding="application/x-tex">j/33</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>11</mn></mrow><annotation encoding="application/x-tex">0\le j\le 11</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>91</mn><mi>/</mi><mn>250</mn></mrow><annotation encoding="application/x-tex">91/250</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>4947770277</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">4947770277/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3362696527</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">3362696527/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1828335157</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">1828335157/2000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>12426074653</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">12426074653/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3378096859</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">3378096859/2000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>22958856089</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">22958856089/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>46031</mn><mi>/</mi><mn>14750</mn></mrow><annotation encoding="application/x-tex">46031/14750</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>49699561</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-49699561/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>2550828793</mn><mi>/</mi><mn>1250000000</mn></mrow><annotation encoding="application/x-tex">\nu=-2550828793/1250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>907468617</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">\eta=907468617/1000000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
all
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\lambda=0</annotation></semantics></math>.
Keys , (96 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q3</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>33</mn></mrow><annotation encoding="application/x-tex">j/33</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>11</mn></mrow><annotation encoding="application/x-tex">0\le j\le 11</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>19</mn><mi>/</mi><mn>50</mn></mrow><annotation encoding="application/x-tex">19/50</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>516564093</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">516564093/1000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1404412959</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">1404412959/2000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>74575381</mn><mi>/</mi><mn>78125000</mn></mrow><annotation encoding="application/x-tex">74575381/78125000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>12976156311</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">12976156311/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>4409879221</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">4409879221/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>5994698053</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">5994698053/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>96159</mn><mi>/</mi><mn>29500</mn></mrow><annotation encoding="application/x-tex">96159/29500</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>8352451</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-8352451/1000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>59850039</mn><mi>/</mi><mn>31250000</mn></mrow><annotation encoding="application/x-tex">\nu=-59850039/31250000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>1291006917</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">\eta=1291006917/2500000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
all
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\lambda=0</annotation></semantics></math>.
Keys , (96 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q4</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>79</mn><mi>/</mi><mn>200</mn></mrow><annotation encoding="application/x-tex">79/200</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>5388307369</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">5388307369/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>7350343367</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">7350343367/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10026812487</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">10026812487/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>6838930077</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">6838930077/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>932917907</mn><mi>/</mi><mn>500000000</mn></mrow><annotation encoding="application/x-tex">932917907/500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>12726198563</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">12726198563/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>4097</mn><mi>/</mi><mn>1180</mn></mrow><annotation encoding="application/x-tex">4097/1180</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>64204171</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-64204171/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>17775517579</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\nu=-17775517579/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>202556537</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">\eta=202556537/1000000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>211387219</mn><mi>/</mi><mn>625000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(0,7)}=211387219/625000000</annotation></semantics></math>.
Keys , (87 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q5</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>423</mn><mi>/</mi><mn>1000</mn></mrow><annotation encoding="application/x-tex">423/1000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>5757268229</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">5757268229/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>7835966303</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">7835966303/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10665191451</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">10665191451/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>14515926217</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">14515926217/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>19756993103</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">19756993103/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>13445190153</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">13445190153/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>26992</mn><mi>/</mi><mn>7375</mn></mrow><annotation encoding="application/x-tex">26992/7375</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>15488329</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">\mu=-15488329/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>8416638373</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\nu=-8416638373/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>1408677949</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\eta=1408677949/10000000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>3653116209</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(0,7)}=3653116209/10000000000</annotation></semantics></math>;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>18044073</mn><mi>/</mi><mn>500000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(1,7)}=18044073/500000000</annotation></semantics></math>.
Keys , (86 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q6</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>111</mn><mi>/</mi><mn>250</mn></mrow><annotation encoding="application/x-tex">111/250</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>151020223</mn><mi>/</mi><mn>250000000</mn></mrow><annotation encoding="application/x-tex">151020223/250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>821877757</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">821877757/1000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1118199659</mn><mi>/</mi><mn>1000000000</mn></mrow><annotation encoding="application/x-tex">1118199659/1000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>304271643</mn><mi>/</mi><mn>200000000</mn></mrow><annotation encoding="application/x-tex">304271643/200000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2587340731</mn><mi>/</mi><mn>1250000000</mn></mrow><annotation encoding="application/x-tex">2587340731/1250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>28161497239</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">28161497239/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>113029</mn><mi>/</mi><mn>29500</mn></mrow><annotation encoding="application/x-tex">113029/29500</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>65281547</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-65281547/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>4019072321</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">\nu=-4019072321/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>459217717</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\eta=459217717/5000000000</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>3618681511</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(0,7)}=3618681511/10000000000</annotation></semantics></math>;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>62505509</mn><mi>/</mi><mn>400000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(1,7)}=62505509/400000000</annotation></semantics></math>.
Keys , (86 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q7</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>93</mn><mi>/</mi><mn>200</mn></mrow><annotation encoding="application/x-tex">93/200</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1607393521</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">1607393521/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>8890198473</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">8890198473/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>6146256957</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">6146256957/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>8498454719</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">8498454719/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>5875424109</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">5875424109/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>16247946057</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">16247946057/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2651</mn><mi>/</mi><mn>590</mn></mrow><annotation encoding="application/x-tex">2651/590</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>29377489</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-29377489/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>6831098371</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\nu=-6831098371/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\eta=0</annotation></semantics></math>.
Positive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>6</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>319583391</mn><mi>/</mi><mn>2000000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(1,6)}=319583391/2000000000</annotation></semantics></math>;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>6639310371</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(0,7)}=6639310371/10000000000</annotation></semantics></math>;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>λ</mi><mrow><mo stretchy="false" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>7</mn><mo stretchy="false" form="postfix">)</mo></mrow></msub><mo>=</mo><mn>2114076191</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\lambda_{(1,7)}=2114076191/10000000000</annotation></semantics></math>.
Keys , (83 rows of 5); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q8</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>11</mn><mi>/</mi><mn>20</mn></mrow><annotation encoding="application/x-tex">11/20</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>494963649</mn><mi>/</mi><mn>625000000</mn></mrow><annotation encoding="application/x-tex">494963649/625000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>11403125007</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">11403125007/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>16419294149</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">16419294149/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1182102363</mn><mi>/</mi><mn>500000000</mn></mrow><annotation encoding="application/x-tex">1182102363/500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>34042047947</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">34042047947/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1446</mn><mi>/</mi><mn>295</mn></mrow><annotation encoding="application/x-tex">1446/295</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>32507537</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-32507537/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>3102072933</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">\nu=-3102072933/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mi mathvariant="normal">p</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">d</mi></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mn>16000</mn></mrow><annotation encoding="application/x-tex">\mathrm{pad}=1/16000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>π</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\pi=0</annotation></semantics></math>;
last (unread) entry of :
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">1/2000</annotation></semantics></math>.
Keys , (283 integers); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q9</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>30</mn></mrow><annotation encoding="application/x-tex">j/30</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">0\le j\le 10</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3</mn><mi>/</mi><mn>5</mn></mrow><annotation encoding="application/x-tex">3/5</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>136182119</mn><mi>/</mi><mn>156250000</mn></mrow><annotation encoding="application/x-tex">136182119/156250000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>12660442137</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">12660442137/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>18390675603</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">18390675603/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>6678616463</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">6678616463/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>9701420181</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">9701420181/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>16629</mn><mi>/</mi><mn>2950</mn></mrow><annotation encoding="application/x-tex">16629/2950</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>59559703</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\mu=-59559703/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>1379564413</mn><mi>/</mi><mn>1250000000</mn></mrow><annotation encoding="application/x-tex">\nu=-1379564413/1250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mi mathvariant="normal">p</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">d</mi></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mn>16000</mn></mrow><annotation encoding="application/x-tex">\mathrm{pad}=1/16000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>π</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\pi=0</annotation></semantics></math>;
last (unread) entry of :
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">1/2000</annotation></semantics></math>.
Keys , (271 integers); hash .</td>
</tr>
<tr>
<td style="text-align: center;">Q10</td>
<td
style="text-align: left;"><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">j/27</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>j</mi><mo>≤</mo><mn>9</mn></mrow><annotation encoding="application/x-tex">0\le j\le 9</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>137</mn><mi>/</mi><mn>200</mn></mrow><annotation encoding="application/x-tex">137/200</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10353995709</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">10353995709/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3912599531</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">3912599531/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>11828040513</mn><mi>/</mi><mn>5000000000</mn></mrow><annotation encoding="application/x-tex">11828040513/5000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>35756928677</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">35756928677/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>13511937449</mn><mi>/</mi><mn>2500000000</mn></mrow><annotation encoding="application/x-tex">13511937449/2500000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>482</mn><mi>/</mi><mn>59</mn></mrow><annotation encoding="application/x-tex">482/59</annotation></semantics></math>.<br />
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>μ</mi><mo>=</mo><mi>−</mi><mn>1663387</mn><mi>/</mi><mn>250000000</mn></mrow><annotation encoding="application/x-tex">\mu=-1663387/250000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ν</mi><mo>=</mo><mi>−</mi><mn>7905563601</mn><mi>/</mi><mn>10000000000</mn></mrow><annotation encoding="application/x-tex">\nu=-7905563601/10000000000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mi mathvariant="normal">p</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">d</mi></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mn>16000</mn></mrow><annotation encoding="application/x-tex">\mathrm{pad}=1/16000</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>π</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\pi=0</annotation></semantics></math>;
last (unread) entry of :
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">1/2000</annotation></semantics></math>.
Keys , (219 integers); hash .</td>
</tr>
</tbody>
</table>

*Conventions for
Tables <a href="#tab:qutrit141-profiles" data-reference-type="ref"
data-reference="tab:qutrit141-profiles">2</a>
and <a href="#tab:qutrit141-grids" data-reference-type="ref"
data-reference="tab:qutrit141-grids">3</a>.* All profiles have
$`v=141/200`$ and node scale $`10^{10}`$. A node $`(i,j)`$ has
coordinates $`(P_i,S_j)`$. A cell $`(i_p,j_s)`$ is
$`[P_{i_p},P_{i_p+1}]\times[S_{j_s},S_{j_s+1}]`$, parametrised by
$`p=(1-\theta)P_{i_p}+\theta P_{i_p+1}`$,
$`s=(1-\varphi)S_{j_s}+\varphi S_{j_s+1}`$,
$`(\theta,\varphi)\in[0,1]^2`$. Middle profiles (Q1–Q7) store five
values $`(\Phi_0,\Phi_x,\Phi_y,\Phi_s,\lambda)`$ per node and the
multipliers $`(\mu,\nu,\eta)`$ in this order; signs: $`\mu\le0`$,
$`\eta\ge0`$, $`\lambda\ge0`$, $`\nu`$ free. Upper profiles (Q8–Q10)
store four values $`(\Phi_0,\Phi_x,\Phi_y,\Phi_s)`$ per node in ,
followed by $`\mu`$, $`\nu`$ and one further number that the checker
does not read; the checker uses $`\Phi_0-\mathrm{pad}`$ in place of
$`\Phi_0`$; signs: $`\mu\le0`$, $`\pi\ge0`$, $`\nu`$ free. The pair
checks of middle profiles substitute $`u=\sqrt{1-x}`$ on an outward
rational enclosure with grid $`10^{-9}`$; those of upper profiles work
in $`x`$ directly. Loose copies in exist for Q1–Q7 and are
byte-identical to the archive members; Q8–Q10 are byte-identical to the
members of .

#### Worked examples

The script recomputes, with its own code, the exact STAR constants, the
tail constants of
Lemmas <a href="#lem:q141-majorant" data-reference-type="ref"
data-reference="lem:q141-majorant">29</a>
and <a href="#lem:q141-tail" data-reference-type="ref"
data-reference="lem:q141-tail">30</a>, one row cell and one node pair of
the middle profile Q6 (), and one row cell and one node pair of the
upper profile Q8 (). It compares each result with the archived checker
functions. Its own Bernstein conversion expands the power basis directly
(not through ), and its own polygon enumeration is independent of . The
middle row cell $`(0,6)`$ is one of the two cells of Q6 where
$`\lambda`$ is positive at a corner; it exercises the own-trace term
$`\lambda(\alpha s-\kappa m_h)`$ and the monotonicity test (M1). The
middle node pair $`\bigl((0,7),(6,0)\bigr)`$ has a positive charge
$`\eta+\tfrac12(\lambda+\lambda')`$, so its candidates with
$`\mathcal D\ne0`$ use the substitution $`u=\sqrt{1-x}`$. All numbers
below are exact; integers with more than twelve digits are printed in
groups of five digits (counted from the right), and decimal values
marked $`\approx`$ are for orientation only.

###### Exact STAR constants.

The ten STAR coefficients and the four auxiliary parameters are,
exactly,

<div class="center">

| $`\mathsf{a}`$ | $`-\tfrac{197380550993}{500000000000}`$ |
|:--------------:|:----------------------------------------|
| $`\mathsf{b}`$ | $`\tfrac{20437006781}{31250000000}`$    |
| $`\mathsf{c}`$ | $`\tfrac{191127051943}{100000000000}`$  |
| $`\mathsf{e}`$ | $`\tfrac{261409712599}{250000000000}`$  |
| $`\mathsf{f}`$ | $`-\tfrac{357237053297}{500000000000}`$ |
| $`\mathsf{g}`$ | $`-\tfrac{326099767}{976562500}`$       |
| $`\mathsf{L}`$ | $`\tfrac{2305133881}{125000000000}`$    |
| $`\mathsf{H}`$ | $`\tfrac{77513709157}{500000000000}`$   |
| $`\mathsf{J}`$ | $`\tfrac{29179163}{390625000}`$         |
| $`\mathsf{K}`$ | $`\tfrac{126886872549}{250000000000}`$  |
|  $`m_\star`$   | $`\tfrac{318221}{25000000}`$            |
|  $`j_\star`$   | $`\tfrac{3905519}{50000000}`$           |
|  $`u_\star`$   | $`\tfrac{165687}{25000000}`$            |
|  $`T_\star`$   | $`\tfrac{4296423}{100000000}`$          |

</div>

Hence $`w=\tfrac{62153811751}{93750000000}\approx 0.66297399201`$ and
$`h_*=746625729989/\allowbreak{}225\,\allowbreak{}00000\,\allowbreak{}00000\approx 0.33183365777`$.
With $`x=\mathop{\mathrm{tr}}(P_iP_j)`$ the repeated-draw polynomials
are

- $`h(x)=940466764033/\allowbreak{}450\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-12069890539/\allowbreak{}375000000000\,x \allowbreak{}+ 77513709157/\allowbreak{}500000000000\,x^{2}`$;

- $`b_X(x)=653160896689/\allowbreak{}112\,\allowbreak{}50000\,\allowbreak{}00000 \allowbreak{}+ 7779058877/\allowbreak{}11718750000\,x \allowbreak{}+ 29179163/\allowbreak{}390625000\,x^{2}`$;

- $`b_Y(x)=-29398464131/\allowbreak{}225\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}+ 32900603563/\allowbreak{}50000000000\,x \allowbreak{}-126886872549/\allowbreak{}125000000000\,x^{2}`$;

- $`b_Z=-59309390749/\allowbreak{}125000000000`$;

- $`d(x)=17836908907/\allowbreak{}900000000000 \allowbreak{}-352075475819/\allowbreak{}225\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 702739289027/\allowbreak{}150\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$;

- $`U(x)=-3765\,\allowbreak{}06301\,\allowbreak{}70947/\allowbreak{}90000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-3307\,\allowbreak{}11769\,\allowbreak{}56497/\allowbreak{}22500\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 12682\,\allowbreak{}79312\,\allowbreak{}84611/\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$;

- $`V(x)=21773\,\allowbreak{}40356\,\allowbreak{}78453/\allowbreak{}45000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}+ 887\,\allowbreak{}72429\,\allowbreak{}31253/\allowbreak{}11250\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-1423\,\allowbreak{}15171\,\allowbreak{}82189/\allowbreak{}15000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$.

###### Tail constants.

$`B_\star=\tfrac{33}{250}`$, $`C_\star=\tfrac{801}{50000}`$,
$`a_\star=B_\star+C_\star=\tfrac{7401}{50000}`$,
$`b_\star=3B_\star=\tfrac{99}{250}`$. The first majorant polynomial
$`33/\allowbreak{}250 \allowbreak{}-30799/\allowbreak{}50000\,u^{2} \allowbreak{}+ 1/\allowbreak{}2\,u^{3}`$
is nonnegative on $`[0,v]`$: its Bernstein coefficients on $`[0,v]`$ are
all nonnegative (1 interval(s), least coefficient
$`\tfrac{1043853}{1000000000}`$), and its value at $`u=v`$ is
$`\tfrac{1043853}{1000000000}`$. The second polynomial
$`33/\allowbreak{}250 \allowbreak{}-3412059/\allowbreak{}10000000\,u \allowbreak{}+ 441/\allowbreak{}2000\,u^{2}`$
is a convex quadratic with minimum
$`\tfrac{574559}{200000000000}\approx 2.873e-06`$ at
$`u_*=\tfrac{162479}{210000}\in[v,1]`$. $`R=\tfrac{482}{59}`$,
$`\lfloor 10^{16}R\rfloor=81\,\allowbreak{}69491\,\allowbreak{}52542\,\allowbreak{}37288`$,
$`\bar r=\tfrac{35727903}{12500000}`$,
$`\bar r^2-R=113867131/\allowbreak{}9\,\allowbreak{}21875\,\allowbreak{}00000\,\allowbreak{}00000>0`$,
$`\underline{S}=4\bar r/(9(1+\bar r)^2)=19848\,\allowbreak{}83500\,\allowbreak{}00000/\allowbreak{}2\,\allowbreak{}32593\,\allowbreak{}06277\,\allowbreak{}77409\approx 0.0853371754`$,
and the margin at $`m=7/20`$ is
``` math
\tfrac{2(1-v)-\tfrac{7}{20}v}{3}-a_\star+b_\star\underline{S}=132\,\allowbreak{}70932\,\allowbreak{}13759\,\allowbreak{}39871/\allowbreak{}6\,\allowbreak{}97779\,\allowbreak{}18833\,\allowbreak{}32227\,\allowbreak{}00000\approx 1.901881e-04>0.
```

###### Middle example: row cell.

Profile , cell $`(i_p,j_s)=(0,6)`$, so $`p\in[0,\tfrac{1}{30}]`$,
$`s\in[\tfrac{28161497239}{10000000000},\tfrac{113029}{29500}]`$;
$`\mu=-\tfrac{65281547}{10000000000}`$,
$`\nu=-\tfrac{4019072321}{2500000000}`$,
$`\eta=\tfrac{459217717}{5000000000}`$, $`m_h=\tfrac{469}{1000}`$.
Corner values $`(\Phi_0,\Phi_x,\Phi_y,\Phi_s,\lambda)`$ (integers over
$`10^{10}`$):

<div class="center">

| $`(0,6)`$ | $`-16754357754`$, $`2040322796`$, $`1299033277`$, $`5219094690`$, $`0`$ |
|:--:|:---|
| $`(0,7)`$ | $`-20001250000`$, $`-647974367`$, $`-72511904`$, $`3991756411`$, $`3618681511`$ |
| $`(1,6)`$ | $`-14771608739`$, $`27059747`$, $`-530974732`$, $`5280720929`$, $`0`$ |
| $`(1,7)`$ | $`-20001250000`$, $`-375001773`$, $`-802262643`$, $`5247558913`$, $`1562637725`$ |

</div>

Row values $`\rho(\theta_a,\varphi_b)`$ at $`\theta_a=a/3`$,
$`\varphi_b=b/2`$ and Bernstein coefficients $`\beta_{ab}`$:

| $`a`$ | $`b`$ | $`\rho(\theta_a,\varphi_b)`$ | $`\beta_{ab}`$ |
|:--:|:--:|:---|:---|
| 0 | 0 | $`65281547/\allowbreak{}10000000000`$ | $`65281547/\allowbreak{}10000000000`$ |
| 0 | 1 | $`65281547/\allowbreak{}10000000000`$ | $`65281547/\allowbreak{}10000000000`$ |
| 0 | 2 | $`65281547/\allowbreak{}10000000000`$ | $`65281547/\allowbreak{}10000000000`$ |
| 1 | 0 | $`116\,\allowbreak{}59480\,\allowbreak{}01474\,\allowbreak{}87667\,\allowbreak{}50085\,\allowbreak{}47437/\allowbreak{}36450\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`1\,\allowbreak{}32137\,\allowbreak{}84365\,\allowbreak{}62718\,\allowbreak{}38301/\allowbreak{}562\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 1 | 1 | $`12013\,\allowbreak{}82528\,\allowbreak{}05167\,\allowbreak{}74627\,\allowbreak{}26276\,\allowbreak{}45033/\allowbreak{}43\,\allowbreak{}01100\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`10487\,\allowbreak{}23241\,\allowbreak{}63719\,\allowbreak{}57404\,\allowbreak{}73913/\allowbreak{}63\,\allowbreak{}72000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 1 | 2 | $`27\,\allowbreak{}59085\,\allowbreak{}45704\,\allowbreak{}95447\,\allowbreak{}77757/\allowbreak{}10752\,\allowbreak{}75000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`42\,\allowbreak{}81933\,\allowbreak{}48591\,\allowbreak{}39059/\allowbreak{}31860\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 0 | $`7\,\allowbreak{}16439\,\allowbreak{}30774\,\allowbreak{}34286\,\allowbreak{}94799\,\allowbreak{}37437/\allowbreak{}4556\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`1\,\allowbreak{}61138\,\allowbreak{}68994\,\allowbreak{}38883\,\allowbreak{}04133/\allowbreak{}2250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 1 | $`1130\,\allowbreak{}05972\,\allowbreak{}53364\,\allowbreak{}40740\,\allowbreak{}64065\,\allowbreak{}86941/\allowbreak{}10\,\allowbreak{}75275\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`77437\,\allowbreak{}16492\,\allowbreak{}94480\,\allowbreak{}29933/\allowbreak{}2\,\allowbreak{}65500\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 2 | $`2\,\allowbreak{}18087\,\allowbreak{}48530\,\allowbreak{}90886\,\allowbreak{}11139/\allowbreak{}2688\,\allowbreak{}18750\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`129\,\allowbreak{}06188\,\allowbreak{}50111/\allowbreak{}442\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 0 | $`2\,\allowbreak{}23403\,\allowbreak{}75765\,\allowbreak{}01399\,\allowbreak{}12137\,\allowbreak{}87437/\allowbreak{}1350\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`2\,\allowbreak{}23403\,\allowbreak{}75765\,\allowbreak{}01399\,\allowbreak{}12137\,\allowbreak{}87437/\allowbreak{}1350\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 1 | $`183\,\allowbreak{}10683\,\allowbreak{}39220\,\allowbreak{}10209\,\allowbreak{}81855\,\allowbreak{}90033/\allowbreak{}1\,\allowbreak{}59300\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`2\,\allowbreak{}74489\,\allowbreak{}19610\,\allowbreak{}78643\,\allowbreak{}49087\,\allowbreak{}74937/\allowbreak{}2700\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 2 | $`36228\,\allowbreak{}41256\,\allowbreak{}33989\,\allowbreak{}52757/\allowbreak{}398\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`36228\,\allowbreak{}41256\,\allowbreak{}33989\,\allowbreak{}52757/\allowbreak{}398\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |

All twelve coefficients are positive; the least is
$`129\,\allowbreak{}06188\,\allowbreak{}50111/\allowbreak{}442\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000\approx 2.9167e-06`$.
The $`\lambda`$-monotonicity test reads
$`3618681511/\allowbreak{}10000000000\ge 0`$ and
$`62505509/\allowbreak{}400000000\ge 0`$.

###### Middle example: node pair.

Nodes $`\mathbf n=(0, 7)`$ and $`\mathbf n'=(6, 0)`$ of the same
profile. Neighbourhood data: $`p_\ell=0`$,
$`s_\ell=\tfrac{28161497239}{10000000000}`$,
$`s_h=\tfrac{113029}{29500}`$ for $`\mathbf n`$;
$`p_\ell'=\tfrac{1}{6}`$, $`s_\ell'=\tfrac{111}{250}`$,
$`s_h'=\tfrac{151020223}{250000000}`$ for $`\mathbf n'`$. Caps
$`c_1=\tfrac{13426799}{16954350}`$,
$`c_2=416713854113/\allowbreak{}120\,\allowbreak{}81617\,\allowbreak{}84000`$;
ratio bounds $`r_1=\tfrac{28161497239}{6040808920}`$,
$`r_2=\tfrac{13098}{113029}`$; $`x_{\max}=1`$; normalisation test value
$`\tfrac{111}{250}\le1`$. Node values:
$`\lambda_{\mathbf n}=3618681511/\allowbreak{}10000000000`$,
$`\lambda_{\mathbf n'}=0`$, charge
$`\eta+(\lambda_{\mathbf n}+\lambda_{\mathbf n'})/2=5455552379/\allowbreak{}20000000000`$.
The polygon has 8 vertices $`(y(x),z(x))`$ (affine in $`x`$) with
feasibility intervals:

| \# | $`y(x)`$ | $`z(x)`$ | $`x`$-interval |
|:--:|:---|:---|:---|
| 1 | $`0`$ | $`0`$ | $`[0,1]`$ |
| 2 | $`0`$ | $`416713854113/\allowbreak{}120\,\allowbreak{}81617\,\allowbreak{}84000 \allowbreak{}-341\,\allowbreak{}17101\,\allowbreak{}20212\,\allowbreak{}18508\,\allowbreak{}19384\,\allowbreak{}60543/\allowbreak{}20587\,\allowbreak{}63635\,\allowbreak{}03387\,\allowbreak{}08459\,\allowbreak{}74114\,\allowbreak{}64000\,x`$ | $`[0,13486\,\allowbreak{}63927\,\allowbreak{}83881\,\allowbreak{}68832\,\allowbreak{}98085\,\allowbreak{}23377/\allowbreak{}20246\,\allowbreak{}46533\,\allowbreak{}83174\,\allowbreak{}89951\,\allowbreak{}54730\,\allowbreak{}03457]`$ |
| 3 | $`0`$ | $`1 \allowbreak{}-x`$ | $`[13486\,\allowbreak{}63927\,\allowbreak{}83881\,\allowbreak{}68832\,\allowbreak{}98085\,\allowbreak{}23377/\allowbreak{}20246\,\allowbreak{}46533\,\allowbreak{}83174\,\allowbreak{}89951\,\allowbreak{}54730\,\allowbreak{}03457,1]`$ |
| 4 | $`13426799/\allowbreak{}16954350 \allowbreak{}-1\,\allowbreak{}01538\,\allowbreak{}49256\,\allowbreak{}97600\,\allowbreak{}44072\,\allowbreak{}93678/\allowbreak{}1\,\allowbreak{}40193\,\allowbreak{}59604\,\allowbreak{}47342\,\allowbreak{}23221\,\allowbreak{}43125\,x`$ | $`0`$ | $`[0,58337\,\allowbreak{}83777\,\allowbreak{}27483\,\allowbreak{}80664\,\allowbreak{}42925/\allowbreak{}77310\,\allowbreak{}20694\,\allowbreak{}99483\,\allowbreak{}58296\,\allowbreak{}98894]`$ |
| 5 | $`13426799/\allowbreak{}16954350 \allowbreak{}-1\,\allowbreak{}01538\,\allowbreak{}49256\,\allowbreak{}97600\,\allowbreak{}44072\,\allowbreak{}93678/\allowbreak{}1\,\allowbreak{}40193\,\allowbreak{}59604\,\allowbreak{}47342\,\allowbreak{}23221\,\allowbreak{}43125\,x`$ | $`416713854113/\allowbreak{}120\,\allowbreak{}81617\,\allowbreak{}84000 \allowbreak{}-341\,\allowbreak{}17101\,\allowbreak{}20212\,\allowbreak{}18508\,\allowbreak{}19384\,\allowbreak{}60543/\allowbreak{}20587\,\allowbreak{}63635\,\allowbreak{}03387\,\allowbreak{}08459\,\allowbreak{}74114\,\allowbreak{}64000\,x`$ | $`[0,13486\,\allowbreak{}63927\,\allowbreak{}83881\,\allowbreak{}68832\,\allowbreak{}98085\,\allowbreak{}23377/\allowbreak{}20246\,\allowbreak{}46533\,\allowbreak{}83174\,\allowbreak{}89951\,\allowbreak{}54730\,\allowbreak{}03457]`$ |
| 6 | $`13426799/\allowbreak{}16954350 \allowbreak{}-1\,\allowbreak{}01538\,\allowbreak{}49256\,\allowbreak{}97600\,\allowbreak{}44072\,\allowbreak{}93678/\allowbreak{}1\,\allowbreak{}40193\,\allowbreak{}59604\,\allowbreak{}47342\,\allowbreak{}23221\,\allowbreak{}43125\,x`$ | $`1 \allowbreak{}-x`$ | $`[13486\,\allowbreak{}63927\,\allowbreak{}83881\,\allowbreak{}68832\,\allowbreak{}98085\,\allowbreak{}23377/\allowbreak{}20246\,\allowbreak{}46533\,\allowbreak{}83174\,\allowbreak{}89951\,\allowbreak{}54730\,\allowbreak{}03457,58337\,\allowbreak{}83777\,\allowbreak{}27483\,\allowbreak{}80664\,\allowbreak{}42925/\allowbreak{}77310\,\allowbreak{}20694\,\allowbreak{}99483\,\allowbreak{}58296\,\allowbreak{}98894]`$ |
| 7 | $`1 \allowbreak{}-x`$ | $`0`$ | $`[58337\,\allowbreak{}83777\,\allowbreak{}27483\,\allowbreak{}80664\,\allowbreak{}42925/\allowbreak{}77310\,\allowbreak{}20694\,\allowbreak{}99483\,\allowbreak{}58296\,\allowbreak{}98894,1]`$ |
| 8 | $`1 \allowbreak{}-x`$ | $`1 \allowbreak{}-x`$ | $`[58337\,\allowbreak{}83777\,\allowbreak{}27483\,\allowbreak{}80664\,\allowbreak{}42925/\allowbreak{}77310\,\allowbreak{}20694\,\allowbreak{}99483\,\allowbreak{}58296\,\allowbreak{}98894,1]`$ |

For vertex $`y(x)=0`$,
$`z(x)=416713854113/\allowbreak{}120\,\allowbreak{}81617\,\allowbreak{}84000 \allowbreak{}-341\,\allowbreak{}17101\,\allowbreak{}20212\,\allowbreak{}18508\,\allowbreak{}19384\,\allowbreak{}60543/\allowbreak{}20587\,\allowbreak{}63635\,\allowbreak{}03387\,\allowbreak{}08459\,\allowbreak{}74114\,\allowbreak{}64000\,x`$
on
$`[0,13486\,\allowbreak{}63927\,\allowbreak{}83881\,\allowbreak{}68832\,\allowbreak{}98085\,\allowbreak{}23377/\allowbreak{}20246\,\allowbreak{}46533\,\allowbreak{}83174\,\allowbreak{}89951\,\allowbreak{}54730\,\allowbreak{}03457]`$:
$`\mathcal P(x)=14\,\allowbreak{}41913\,\allowbreak{}62444\,\allowbreak{}66733\,\allowbreak{}91542\,\allowbreak{}19191/\allowbreak{}5011\,\allowbreak{}98365\,\allowbreak{}08125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-79643\,\allowbreak{}00289\,\allowbreak{}58347\,\allowbreak{}28022\,\allowbreak{}85208\,\allowbreak{}37424\,\allowbreak{}57110\,\allowbreak{}50905\,\allowbreak{}86461/\allowbreak{}17\,\allowbreak{}08130\,\allowbreak{}45344\,\allowbreak{}21647\,\allowbreak{}17519\,\allowbreak{}14824\,\allowbreak{}03750\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 1\,\allowbreak{}78911\,\allowbreak{}84503\,\allowbreak{}48576\,\allowbreak{}32932\,\allowbreak{}41555\,\allowbreak{}93143\,\allowbreak{}72745\,\allowbreak{}74136\,\allowbreak{}40263/\allowbreak{}5\,\allowbreak{}69376\,\allowbreak{}81781\,\allowbreak{}40549\,\allowbreak{}05839\,\allowbreak{}71608\,\allowbreak{}01250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 110\,\allowbreak{}50143\,\allowbreak{}87341\,\allowbreak{}27246\,\allowbreak{}83217\,\allowbreak{}62727\,\allowbreak{}30124\,\allowbreak{}71499/\allowbreak{}10\,\allowbreak{}05255\,\allowbreak{}68116\,\allowbreak{}88822\,\allowbreak{}49010\,\allowbreak{}79816\,\allowbreak{}40625\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$,
and
$`\mathcal D(x)=2523\,\allowbreak{}47872\,\allowbreak{}65669\,\allowbreak{}64054\,\allowbreak{}15797/\allowbreak{}60408\,\allowbreak{}08920\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-20660\,\allowbreak{}16722\,\allowbreak{}16879\,\allowbreak{}78162\,\allowbreak{}49902\,\allowbreak{}29651\,\allowbreak{}27022\,\allowbreak{}79467/\allowbreak{}102\,\allowbreak{}93818\,\allowbreak{}17516\,\allowbreak{}93542\,\allowbreak{}29870\,\allowbreak{}57320\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x`$;
and
$`\mathcal P(1-u^2)-\tfrac{1-u}{2}\mathcal D(1-u^2)=1\,\allowbreak{}57532\,\allowbreak{}62661\,\allowbreak{}27197\,\allowbreak{}35666\,\allowbreak{}79207\,\allowbreak{}96364\,\allowbreak{}85937/\allowbreak{}6\,\allowbreak{}28367\,\allowbreak{}07837\,\allowbreak{}69302\,\allowbreak{}49312\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}+ 3\,\allowbreak{}38822\,\allowbreak{}41642\,\allowbreak{}39058\,\allowbreak{}63954\,\allowbreak{}04177\,\allowbreak{}43803/\allowbreak{}170\,\allowbreak{}40463\,\allowbreak{}14242\,\allowbreak{}52271\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,u \allowbreak{}-79\,\allowbreak{}68844\,\allowbreak{}06157\,\allowbreak{}26126\,\allowbreak{}48506\,\allowbreak{}10251\,\allowbreak{}77862\,\allowbreak{}90642\,\allowbreak{}87003\,\allowbreak{}04981/\allowbreak{}136\,\allowbreak{}65043\,\allowbreak{}62753\,\allowbreak{}73177\,\allowbreak{}40153\,\allowbreak{}18592\,\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,u^{2} \allowbreak{}+ 20660\,\allowbreak{}16722\,\allowbreak{}16879\,\allowbreak{}78162\,\allowbreak{}49902\,\allowbreak{}29651\,\allowbreak{}27022\,\allowbreak{}79467/\allowbreak{}205\,\allowbreak{}87636\,\allowbreak{}35033\,\allowbreak{}87084\,\allowbreak{}59741\,\allowbreak{}14640\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,u^{3} \allowbreak{}+ 1\,\allowbreak{}79099\,\allowbreak{}60907\,\allowbreak{}95546\,\allowbreak{}61950\,\allowbreak{}23279\,\allowbreak{}32369\,\allowbreak{}95773\,\allowbreak{}65707\,\allowbreak{}50343/\allowbreak{}5\,\allowbreak{}69376\,\allowbreak{}81781\,\allowbreak{}40549\,\allowbreak{}05839\,\allowbreak{}71608\,\allowbreak{}01250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,u^{4} \allowbreak{}-110\,\allowbreak{}50143\,\allowbreak{}87341\,\allowbreak{}27246\,\allowbreak{}83217\,\allowbreak{}62727\,\allowbreak{}30124\,\allowbreak{}71499/\allowbreak{}10\,\allowbreak{}05255\,\allowbreak{}68116\,\allowbreak{}88822\,\allowbreak{}49010\,\allowbreak{}79816\,\allowbreak{}40625\,\allowbreak{}00000\,\allowbreak{}00000\,u^{6}`$.
The outward enclosure of $`u=\sqrt{1-x}`$ is
$`[72227597/\allowbreak{}125000000,1]`$; the own Bernstein test used 7
interval(s), with least coefficient on the accepted leaves
$`1\,\allowbreak{}01294\,\allowbreak{}97423\,\allowbreak{}61214\,\allowbreak{}46631\,\allowbreak{}10398\,\allowbreak{}75592\,\allowbreak{}27436\,\allowbreak{}39233\,\allowbreak{}13171\,\allowbreak{}73669\,\allowbreak{}65804\,\allowbreak{}71264\,\allowbreak{}36143\,\allowbreak{}85839\,\allowbreak{}44765\,\allowbreak{}31101\,\allowbreak{}23467/\allowbreak{}5337\,\allowbreak{}90766\,\allowbreak{}70067\,\allowbreak{}64742\,\allowbreak{}24733\,\allowbreak{}82511\,\allowbreak{}71875\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx 1.8977e-04`$.

###### Upper example: row cell.

Profile , cell $`(3,1)`$, $`p\in[\tfrac{1}{10},\tfrac{2}{15}]`$,
$`s\in[\tfrac{494963649}{625000000},\tfrac{11403125007}{10000000000}]`$,
$`\mu=-\tfrac{32507537}{5000000000}`$,
$`\nu=-\tfrac{3102072933}{2500000000}`$, pad $`=\tfrac{1}{16000}`$,
polar multiplier $`0`$. Corner potentials
$`(\Phi_0-\mathrm{pad},\Phi_x,\Phi_y,\Phi_s)`$:

<div class="center">

| $`(3,1)`$ | $`-1460315297/\allowbreak{}5000000000`$, $`-1766971/\allowbreak{}1250000000`$, $`-53957691/\allowbreak{}1000000000`$, $`4079300579/\allowbreak{}10000000000`$ |
|:--:|:---|
| $`(3,2)`$ | $`-2114784279/\allowbreak{}5000000000`$, $`97330809/\allowbreak{}10000000000`$, $`-52696417/\allowbreak{}625000000`$, $`2036258983/\allowbreak{}5000000000`$ |
| $`(4,1)`$ | $`-1394568193/\allowbreak{}5000000000`$, $`-462089/\allowbreak{}125000000`$, $`-395480841/\allowbreak{}5000000000`$, $`511913997/\allowbreak{}1250000000`$ |
| $`(4,2)`$ | $`-2020611013/\allowbreak{}5000000000`$, $`90799229/\allowbreak{}10000000000`$, $`-247239691/\allowbreak{}2000000000`$, $`4084748377/\allowbreak{}10000000000`$ |

</div>

| $`a`$ | $`b`$ | $`\rho(\theta_a,\varphi_b)`$ | $`\beta_{ab}`$ |
|:--:|:--:|:---|:---|
| 0 | 0 | $`124\,\allowbreak{}01382\,\allowbreak{}30690\,\allowbreak{}84956\,\allowbreak{}13467/\allowbreak{}3\,\allowbreak{}12500\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`124\,\allowbreak{}01382\,\allowbreak{}30690\,\allowbreak{}84956\,\allowbreak{}13467/\allowbreak{}3\,\allowbreak{}12500\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 0 | 1 | $`3785\,\allowbreak{}53874\,\allowbreak{}34099\,\allowbreak{}42716\,\allowbreak{}71853/\allowbreak{}100\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`3767\,\allowbreak{}81726\,\allowbreak{}80379\,\allowbreak{}33292\,\allowbreak{}46853/\allowbreak{}100\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 0 | 2 | $`1819\,\allowbreak{}03904\,\allowbreak{}96765\,\allowbreak{}92842\,\allowbreak{}81381/\allowbreak{}50\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`1819\,\allowbreak{}03904\,\allowbreak{}96765\,\allowbreak{}92842\,\allowbreak{}81381/\allowbreak{}50\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 1 | 0 | $`1\,\allowbreak{}91853\,\allowbreak{}73976\,\allowbreak{}98087\,\allowbreak{}81121/\allowbreak{}8437\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`42\,\allowbreak{}91864\,\allowbreak{}58827\,\allowbreak{}22623\,\allowbreak{}83467/\allowbreak{}2\,\allowbreak{}34375\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 1 | 1 | $`522\,\allowbreak{}56753\,\allowbreak{}02816\,\allowbreak{}97383\,\allowbreak{}11851/\allowbreak{}24\,\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`3828\,\allowbreak{}44907\,\allowbreak{}81476\,\allowbreak{}75880\,\allowbreak{}30559/\allowbreak{}225\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 1 | 2 | $`252\,\allowbreak{}60247\,\allowbreak{}60725\,\allowbreak{}00836\,\allowbreak{}42927/\allowbreak{}12\,\allowbreak{}15000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`1880\,\allowbreak{}64051\,\allowbreak{}70389\,\allowbreak{}20832\,\allowbreak{}36643/\allowbreak{}112\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 0 | $`1210\,\allowbreak{}80611\,\allowbreak{}17521\,\allowbreak{}48264\,\allowbreak{}41651/\allowbreak{}84\,\allowbreak{}37500\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`18\,\allowbreak{}34976\,\allowbreak{}11023\,\allowbreak{}98236\,\allowbreak{}38467/\allowbreak{}1\,\allowbreak{}75781\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 1 | $`3\,\allowbreak{}21287\,\allowbreak{}22783\,\allowbreak{}42104\,\allowbreak{}07470\,\allowbreak{}28781/\allowbreak{}24300\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`58\,\allowbreak{}45831\,\allowbreak{}25844\,\allowbreak{}14921\,\allowbreak{}91317/\allowbreak{}6\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 2 | 2 | $`1\,\allowbreak{}55754\,\allowbreak{}73334\,\allowbreak{}54356\,\allowbreak{}33854\,\allowbreak{}06037/\allowbreak{}12150\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`271\,\allowbreak{}94331\,\allowbreak{}23852\,\allowbreak{}97597\,\allowbreak{}31381/\allowbreak{}28\,\allowbreak{}12500\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 0 | $`2\,\allowbreak{}06239\,\allowbreak{}19029\,\allowbreak{}49921\,\allowbreak{}53163/\allowbreak{}14648\,\allowbreak{}43750\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`2\,\allowbreak{}06239\,\allowbreak{}19029\,\allowbreak{}49921\,\allowbreak{}53163/\allowbreak{}14648\,\allowbreak{}43750\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 1 | $`174\,\allowbreak{}19412\,\allowbreak{}27688\,\allowbreak{}02301\,\allowbreak{}12701/\allowbreak{}14\,\allowbreak{}06250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`167\,\allowbreak{}29403\,\allowbreak{}28064\,\allowbreak{}86767\,\allowbreak{}93951/\allowbreak{}14\,\allowbreak{}06250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |
| 3 | 2 | $`82\,\allowbreak{}09940\,\allowbreak{}13895\,\allowbreak{}21600\,\allowbreak{}79627/\allowbreak{}7\,\allowbreak{}03125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ | $`82\,\allowbreak{}09940\,\allowbreak{}13895\,\allowbreak{}21600\,\allowbreak{}79627/\allowbreak{}7\,\allowbreak{}03125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000`$ |

The least coefficient is
$`58\,\allowbreak{}45831\,\allowbreak{}25844\,\allowbreak{}14921\,\allowbreak{}91317/\allowbreak{}6\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx9.3533e-05`$.

###### Upper example: node pair.

Nodes $`(3, 1)`$ and $`(4, 2)`$:
$`c_1=838176761453/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700`$,
$`c_2=379\,\allowbreak{}47998\,\allowbreak{}89909/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700`$,
$`x_{\max}=1`$. The cut points are
$`0, 113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700, 302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700, 1`$.
The four corner polynomials on each interval and their least own
Bernstein coefficients are:

| interval | $`(\epsilon_1,\epsilon_2)`$ | polynomial in $`x`$ | least coeff. |
|:---|:--:|:---|:---|
| $`[0,113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700]`$ | $`(0,0)`$ | $`9203\,\allowbreak{}15018\,\allowbreak{}64742\,\allowbreak{}31372\,\allowbreak{}99867/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-4882\,\allowbreak{}66170\,\allowbreak{}53506\,\allowbreak{}08161\,\allowbreak{}14583/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 21272\,\allowbreak{}71959\,\allowbreak{}45394\,\allowbreak{}37309\,\allowbreak{}59429/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`5932\,\allowbreak{}44507\,\allowbreak{}43847\,\allowbreak{}15342\,\allowbreak{}52891\,\allowbreak{}94566\,\allowbreak{}74984\,\allowbreak{}15941\,\allowbreak{}33141\,\allowbreak{}00183/\allowbreak{}7\,\allowbreak{}27901\,\allowbreak{}69494\,\allowbreak{}87412\,\allowbreak{}12342\,\allowbreak{}70000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx8.150e-03`$ |
| $`[0,113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700]`$ | $`(0,1)`$ | $`1\,\allowbreak{}60963\,\allowbreak{}30583\,\allowbreak{}32155\,\allowbreak{}00257\,\allowbreak{}75689\,\allowbreak{}11756\,\allowbreak{}76529/\allowbreak{}44\,\allowbreak{}33209\,\allowbreak{}42023\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-3846\,\allowbreak{}61941\,\allowbreak{}31031\,\allowbreak{}27278\,\allowbreak{}28825\,\allowbreak{}48123\,\allowbreak{}08571/\allowbreak{}92358\,\allowbreak{}52958\,\allowbreak{}81250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-2661\,\allowbreak{}46868\,\allowbreak{}87368\,\allowbreak{}99471\,\allowbreak{}59767\,\allowbreak{}37501\,\allowbreak{}70579/\allowbreak{}98515\,\allowbreak{}76489\,\allowbreak{}40000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`6052\,\allowbreak{}66663\,\allowbreak{}98838\,\allowbreak{}68165\,\allowbreak{}89410\,\allowbreak{}56936\,\allowbreak{}05476\,\allowbreak{}22405\,\allowbreak{}56174\,\allowbreak{}22585\,\allowbreak{}24801\,\allowbreak{}70221/\allowbreak{}2\,\allowbreak{}39032\,\allowbreak{}64081\,\allowbreak{}83809\,\allowbreak{}88854\,\allowbreak{}67321\,\allowbreak{}38572\,\allowbreak{}46000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx2.532e-02`$ |
| $`[0,113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700]`$ | $`(1,0)`$ | $`5157\,\allowbreak{}46260\,\allowbreak{}39727\,\allowbreak{}41674\,\allowbreak{}81534\,\allowbreak{}42225\,\allowbreak{}10727/\allowbreak{}3\,\allowbreak{}42093\,\allowbreak{}75021\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-792\,\allowbreak{}84949\,\allowbreak{}84115\,\allowbreak{}16978\,\allowbreak{}92801\,\allowbreak{}59768\,\allowbreak{}45363/\allowbreak{}85523\,\allowbreak{}43755\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-1394\,\allowbreak{}08547\,\allowbreak{}79410\,\allowbreak{}81970\,\allowbreak{}05936\,\allowbreak{}99425\,\allowbreak{}30471/\allowbreak{}1\,\allowbreak{}14031\,\allowbreak{}25007\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`3403\,\allowbreak{}99897\,\allowbreak{}75936\,\allowbreak{}33755\,\allowbreak{}24613\,\allowbreak{}28170\,\allowbreak{}52856\,\allowbreak{}39496\,\allowbreak{}46940\,\allowbreak{}80860\,\allowbreak{}08158\,\allowbreak{}69449/\allowbreak{}2\,\allowbreak{}76678\,\allowbreak{}46734\,\allowbreak{}35892\,\allowbreak{}16721\,\allowbreak{}21798\,\allowbreak{}07966\,\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx1.230e-02`$ |
| $`[0,113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700]`$ | $`(1,1)`$ | $`69356\,\allowbreak{}21753\,\allowbreak{}72751\,\allowbreak{}53567\,\allowbreak{}19297\,\allowbreak{}75769\,\allowbreak{}65191\,\allowbreak{}04938\,\allowbreak{}73589/\allowbreak{}16\,\allowbreak{}85081\,\allowbreak{}37336\,\allowbreak{}97561\,\allowbreak{}56387\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-205\,\allowbreak{}14887\,\allowbreak{}22396\,\allowbreak{}09357\,\allowbreak{}58766\,\allowbreak{}97695\,\allowbreak{}88086\,\allowbreak{}06385\,\allowbreak{}91403/\allowbreak{}7021\,\allowbreak{}17238\,\allowbreak{}90406\,\allowbreak{}50651\,\allowbreak{}61250\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-20623\,\allowbreak{}56055\,\allowbreak{}37177\,\allowbreak{}55828\,\allowbreak{}05886\,\allowbreak{}48975\,\allowbreak{}81117\,\allowbreak{}24056\,\allowbreak{}93083/\allowbreak{}1\,\allowbreak{}87231\,\allowbreak{}26370\,\allowbreak{}77506\,\allowbreak{}84043\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`13012\,\allowbreak{}23828\,\allowbreak{}05633\,\allowbreak{}31915\,\allowbreak{}37979\,\allowbreak{}47350\,\allowbreak{}46665\,\allowbreak{}40234\,\allowbreak{}55539\,\allowbreak{}31368\,\allowbreak{}16542\,\allowbreak{}52884\,\allowbreak{}97482\,\allowbreak{}85477/\allowbreak{}4\,\allowbreak{}54286\,\allowbreak{}51400\,\allowbreak{}08881\,\allowbreak{}99877\,\allowbreak{}01873\,\allowbreak{}56247\,\allowbreak{}70131\,\allowbreak{}79178\,\allowbreak{}70000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx2.864e-02`$ |
| $`[113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700,302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700]`$ | $`(0,0)`$ | $`9203\,\allowbreak{}15018\,\allowbreak{}64742\,\allowbreak{}31372\,\allowbreak{}99867/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-4882\,\allowbreak{}66170\,\allowbreak{}53506\,\allowbreak{}08161\,\allowbreak{}14583/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 21272\,\allowbreak{}71959\,\allowbreak{}45394\,\allowbreak{}37309\,\allowbreak{}59429/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`6537\,\allowbreak{}54091\,\allowbreak{}32337\,\allowbreak{}33778\,\allowbreak{}31967\,\allowbreak{}32626\,\allowbreak{}18361\,\allowbreak{}83615\,\allowbreak{}86813\,\allowbreak{}99349/\allowbreak{}7\,\allowbreak{}27901\,\allowbreak{}69494\,\allowbreak{}87412\,\allowbreak{}12342\,\allowbreak{}70000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx8.981e-03`$ |
| $`[113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700,302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700]`$ | $`(0,1)`$ | $`39673\,\allowbreak{}93657\,\allowbreak{}44344\,\allowbreak{}56591\,\allowbreak{}21867/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-18326\,\allowbreak{}35070\,\allowbreak{}44604\,\allowbreak{}00975\,\allowbreak{}93983/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-9092\,\allowbreak{}24790\,\allowbreak{}94077\,\allowbreak{}12668\,\allowbreak{}82571/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 15\,\allowbreak{}88873\,\allowbreak{}22389\,\allowbreak{}33388\,\allowbreak{}33003/\allowbreak{}125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$ | $`886\,\allowbreak{}98846\,\allowbreak{}28302\,\allowbreak{}19786\,\allowbreak{}57989\,\allowbreak{}19646\,\allowbreak{}20969\,\allowbreak{}57629\,\allowbreak{}81750\,\allowbreak{}90269/\allowbreak{}39009\,\allowbreak{}37797\,\allowbreak{}75806\,\allowbreak{}25014\,\allowbreak{}70000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx2.274e-02`$ |
| $`[113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700,302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700]`$ | $`(1,0)`$ | $`5157\,\allowbreak{}46260\,\allowbreak{}39727\,\allowbreak{}41674\,\allowbreak{}81534\,\allowbreak{}42225\,\allowbreak{}10727/\allowbreak{}3\,\allowbreak{}42093\,\allowbreak{}75021\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-792\,\allowbreak{}84949\,\allowbreak{}84115\,\allowbreak{}16978\,\allowbreak{}92801\,\allowbreak{}59768\,\allowbreak{}45363/\allowbreak{}85523\,\allowbreak{}43755\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-1394\,\allowbreak{}08547\,\allowbreak{}79410\,\allowbreak{}81970\,\allowbreak{}05936\,\allowbreak{}99425\,\allowbreak{}30471/\allowbreak{}1\,\allowbreak{}14031\,\allowbreak{}25007\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`6\,\allowbreak{}45912\,\allowbreak{}72033\,\allowbreak{}67170\,\allowbreak{}02110\,\allowbreak{}66926\,\allowbreak{}64080\,\allowbreak{}80836\,\allowbreak{}18214\,\allowbreak{}65189\,\allowbreak{}74924\,\allowbreak{}42043/\allowbreak{}549\,\allowbreak{}17137\,\allowbreak{}47205\,\allowbreak{}73716\,\allowbreak{}62199\,\allowbreak{}42130\,\allowbreak{}90000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx1.176e-02`$ |
| $`[113\,\allowbreak{}09883\,\allowbreak{}54791/\allowbreak{}492\,\allowbreak{}57882\,\allowbreak{}44700,302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700]`$ | $`(1,1)`$ | $`16739\,\allowbreak{}53547\,\allowbreak{}87562\,\allowbreak{}23271\,\allowbreak{}72322\,\allowbreak{}80234\,\allowbreak{}28727/\allowbreak{}3\,\allowbreak{}42093\,\allowbreak{}75021\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-5902\,\allowbreak{}85170\,\allowbreak{}54808\,\allowbreak{}39618\,\allowbreak{}42689\,\allowbreak{}53419\,\allowbreak{}63963/\allowbreak{}85523\,\allowbreak{}43755\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-12935\,\allowbreak{}93615\,\allowbreak{}39744\,\allowbreak{}85874\,\allowbreak{}23605\,\allowbreak{}70208\,\allowbreak{}28471/\allowbreak{}1\,\allowbreak{}14031\,\allowbreak{}25007\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 15\,\allowbreak{}88873\,\allowbreak{}22389\,\allowbreak{}33388\,\allowbreak{}33003/\allowbreak{}125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$ | $`371\,\allowbreak{}36456\,\allowbreak{}82225\,\allowbreak{}61689\,\allowbreak{}47087\,\allowbreak{}78723\,\allowbreak{}99102\,\allowbreak{}98526\,\allowbreak{}87152\,\allowbreak{}59940\,\allowbreak{}05959\,\allowbreak{}38513/\allowbreak{}14827\,\allowbreak{}62711\,\allowbreak{}74554\,\allowbreak{}90348\,\allowbreak{}79384\,\allowbreak{}37534\,\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx2.505e-02`$ |
| $`[302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700,1]`$ | $`(0,0)`$ | $`9203\,\allowbreak{}15018\,\allowbreak{}64742\,\allowbreak{}31372\,\allowbreak{}99867/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-4882\,\allowbreak{}66170\,\allowbreak{}53506\,\allowbreak{}08161\,\allowbreak{}14583/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}+ 21272\,\allowbreak{}71959\,\allowbreak{}45394\,\allowbreak{}37309\,\allowbreak{}59429/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2}`$ | $`40\,\allowbreak{}97703\,\allowbreak{}53583\,\allowbreak{}75426\,\allowbreak{}31756\,\allowbreak{}94001\,\allowbreak{}33279\,\allowbreak{}55137\,\allowbreak{}72587\,\allowbreak{}40029/\allowbreak{}4334\,\allowbreak{}37533\,\allowbreak{}08422\,\allowbreak{}91668\,\allowbreak{}30000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx9.454e-03`$ |
| $`[302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700,1]`$ | $`(0,1)`$ | $`39673\,\allowbreak{}93657\,\allowbreak{}44344\,\allowbreak{}56591\,\allowbreak{}21867/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-18326\,\allowbreak{}35070\,\allowbreak{}44604\,\allowbreak{}00975\,\allowbreak{}93983/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-9092\,\allowbreak{}24790\,\allowbreak{}94077\,\allowbreak{}12668\,\allowbreak{}82571/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 15\,\allowbreak{}88873\,\allowbreak{}22389\,\allowbreak{}33388\,\allowbreak{}33003/\allowbreak{}125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$ | $`1\,\allowbreak{}24856\,\allowbreak{}71433\,\allowbreak{}16968\,\allowbreak{}72337\,\allowbreak{}33590\,\allowbreak{}40973\,\allowbreak{}17487/\allowbreak{}1539\,\allowbreak{}42187\,\allowbreak{}59450\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx8.111e-04`$ |
| $`[302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700,1]`$ | $`(1,0)`$ | $`15142\,\allowbreak{}13685\,\allowbreak{}06150\,\allowbreak{}68812\,\allowbreak{}10267/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-2562\,\allowbreak{}46909\,\allowbreak{}03953\,\allowbreak{}12784\,\allowbreak{}85783/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-17731\,\allowbreak{}08993\,\allowbreak{}61747\,\allowbreak{}08617\,\allowbreak{}82971/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 22090\,\allowbreak{}20648\,\allowbreak{}18099\,\allowbreak{}86727/\allowbreak{}1\,\allowbreak{}95312\,\allowbreak{}50000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$ | $`834\,\allowbreak{}83756\,\allowbreak{}07845\,\allowbreak{}93556\,\allowbreak{}67832\,\allowbreak{}70295\,\allowbreak{}37003\,\allowbreak{}46724\,\allowbreak{}41469\,\allowbreak{}33661/\allowbreak{}1\,\allowbreak{}17028\,\allowbreak{}13393\,\allowbreak{}27418\,\allowbreak{}75044\,\allowbreak{}10000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx7.134e-03`$ |
| $`[302135739247/\allowbreak{}114\,\allowbreak{}03125\,\allowbreak{}00700,1]`$ | $`(1,1)`$ | $`45612\,\allowbreak{}92323\,\allowbreak{}85752\,\allowbreak{}94030\,\allowbreak{}32267/\allowbreak{}9\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000 \allowbreak{}-16006\,\allowbreak{}15808\,\allowbreak{}95051\,\allowbreak{}05599\,\allowbreak{}65183/\allowbreak{}2\,\allowbreak{}25000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x \allowbreak{}-48096\,\allowbreak{}05744\,\allowbreak{}01218\,\allowbreak{}58596\,\allowbreak{}24971/\allowbreak{}3\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{2} \allowbreak{}+ 30\,\allowbreak{}02646\,\allowbreak{}43872\,\allowbreak{}91779\,\allowbreak{}83531/\allowbreak{}125\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,x^{3}`$ | $`34\,\allowbreak{}04694\,\allowbreak{}82646\,\allowbreak{}83243\,\allowbreak{}44677\,\allowbreak{}94133\,\allowbreak{}49135\,\allowbreak{}53626\,\allowbreak{}83475\,\allowbreak{}68031\,\allowbreak{}69838\,\allowbreak{}93519/\allowbreak{}59310\,\allowbreak{}50846\,\allowbreak{}98219\,\allowbreak{}61395\,\allowbreak{}17537\,\allowbreak{}50137\,\allowbreak{}20000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\,\allowbreak{}00000\approx5.740e-04`$ |

#### Assembly

<div id="lem:q141-coverage" class="lemma">

**Lemma 51** (Coverage). ***Written proof.**
$`(0,7/20]\cup\bigcup_{k=1}^{10}[m_\ell^{(k)},m_h^{(k)}]=(0,1]`$, where
the intervals are those of
Table <a href="#tab:qutrit141-profiles" data-reference-type="ref"
data-reference="tab:qutrit141-profiles">2</a>.*

</div>

<div class="proof">

*Proof.* The intervals, in increasing order of their left ends, are
$`[7/20,73/200]`$, $`[91/250,191/500]`$, $`[19/50,399/1000]`$,
$`[79/200,17/40]`$, $`[423/1000,56/125]`$, $`[111/250,469/1000]`$,
$`[93/200,11/20]`$, $`[11/20,3/5]`$, $`[3/5,69/100]`$ and
$`[137/200,1]`$. Each left end is at most the largest right end before
it, starting from $`7/20`$: $`7/20\le7/20`$, $`91/250=0.364\le0.365`$,
$`19/50=0.38\le0.382`$, $`79/200=0.395\le0.399`$, $`423/1000\le0.425`$,
$`111/250=0.444\le0.448`$, $`93/200=0.465\le0.469`$, $`11/20\le11/20`$,
$`3/5\le3/5`$, $`137/200=0.685\le0.69`$. The last right end is $`1`$.
All intervals are closed, so every endpoint is covered. ◻

</div>

The archive driver performs the same test: it starts from , sorts the
intervals, asserts for each, updates , and asserts . It also asserts
that every profile has visibility at least $`141/200`$ and
$`0\le m_\ell\le m_h\le1`$.

<div class="proof">

*Proof of Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>.* Let $`E`$ be a finite
measurement on $`\mathbb{C}^3`$ and suppose
$`D_{v}\!\left(E\right)\notin\mathrm{Sim}_3(\Omega)`$ for $`v=141/200`$.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a contact system
with strict failure at $`v`$. Its normalized minimum trace satisfies
$`0<m\le1`$. If $`m\le7/20`$,
Lemma <a href="#lem:q141-tail" data-reference-type="ref"
data-reference="lem:q141-tail">30</a> gives a contradiction. Otherwise,
by Lemma <a href="#lem:q141-coverage" data-reference-type="ref"
data-reference="lem:q141-coverage">51</a>, $`m\in[m_\ell,m_h]`$ for one
of the ten profiles, and
Lemma <a href="#lem:q141-profiles" data-reference-type="ref"
data-reference="lem:q141-profiles">50</a> with
Proposition <a href="#prop:q141-middle" data-reference-type="ref"
data-reference="prop:q141-middle">48</a> or
Proposition <a href="#prop:q141-upper" data-reference-type="ref"
data-reference="prop:q141-upper">49</a> gives a contradiction. Hence
$`D_{v}\!\left(E\right)`$ is simulable for every finite $`E`$, so
$`v^{*}(E)\ge141/200`$ and $`v_3=\inf_Ev^{*}(E)\ge141/200`$. By
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>, $`D_{v'}\!\left(E\right)`$ is simulable
for every $`v'\in[0,141/200]`$. ◻

</div>

#### Replay

All runs used the system (CPython 3.15.2 on macOS), the standard library
only, flags , assertions enabled, and an empty working directory. Logs
with the exact commands, exit codes, wall times and peak resident set
sizes are in ; the driver script is in the same directory.

###### Main certificate.

The command exits with code $`0`$ and prints:

    minor 1 leaves 17
    minor 2 leaves 42
    minor 3 leaves 75
    Unrestricted visibility in dimension 3 >= 2703/4000 raw 62153811751/93750000000
      Bernstein leaves [17, 42, 75]
    Certified qutrit small-trace tail at 141/200 through 7/20
    Verified conditional-polar qutrit band 141/200 111/250 469/1000 cells 68 pair vertices 41439
    Verified conditional-polar qutrit band 141/200 19/50 399/1000 cells 77 pair vertices 50996
    Verified conditional-polar qutrit band 141/200 423/1000 56/125 cells 68 pair vertices 41956
    Verified conditional-polar qutrit band 141/200 7/20 73/200 cells 70 pair vertices 43933
    Verified conditional-polar qutrit band 141/200 79/200 17/40 cells 69 pair vertices 42765
    Verified conditional-polar qutrit band 141/200 91/250 191/500 cells 77 pair vertices 51328
    Verified conditional-polar qutrit band 141/200 93/200 11/20 cells 65 pair vertices 39195
    Exact normalized trace-minimum band 141/200 11/20 3/5 cells 53 pair polynomials 24884
      row Bernstein min 7.013869759826782e-06 A padding 6.25e-05
    Exact normalized trace-minimum band 141/200 137/200 1 cells 38 pair polynomials 14972
      row Bernstein min 3.858065302852759e-06 A padding 6.25e-05
    Exact normalized trace-minimum band 141/200 3/5 69/100 cells 50 pair polynomials 22676
      row Bernstein min 7.013877675555556e-06 A padding 6.25e-05
    Unrestricted qutrit projective simulability certified at 141/200

(Two long lines are wrapped here.) The output is identical to the
archived transcript . In four runs on the same machine the wall time was
$`27`$–$`48`$ s and the maximum resident set size $`52`$–$`59`$ MB
(macOS ; “peak memory footprint” about $`50`$ MB). With the driver
refuses to run ( ) and exits with code $`1`$.

###### Auxiliary scripts.

(Lemma <a href="#lem:q141-chart" data-reference-type="ref"
data-reference="lem:q141-chart">35</a>) exits with code $`0`$ in under
one second; and exit with code $`0`$ and regenerate and . The table
script asserts that the seven loose files in are byte-identical to the
members ; the provenance log also records that the three members are
byte-identical to the corresponding members of .

###### Corruption tests.

The script rebuilds the archive with one change, runs it with from an
empty directory, and asserts a nonzero exit code. Results:

<div class="center">

| change | exit | first failing check |
|:---|:--:|:---|
| none (baseline) | 0 | — |
| Q1: $`\Phi_0`$ at node $`(3,2)`$ raised by $`1/100`$ | 1 | , pair check of node pair $`(1,6),(3,2)`$ in |
| Q7: multiplier $`\mu`$ made positive | 1 | , $`\mu\le0`$ in |
| Q8: $`\Phi_0`$ at node $`(3,1)`$ raised by $`1/100`$ | 1 | , pair check of node pair $`(0,0),(3,1)`$ in |
| STAR: $`\mathsf a`$ numerator $`-39484007\to-38484007`$ | 1 | in , minor of order 1 (depth $`63`$) |
| STAR: $`\mathsf L`$ numerator $`1844476\to1744476`$ | 1 | in within , a part used only for $`2703/4000`$ (Remark <a href="#rem:q141-check-extra" data-reference-type="ref"
data-reference="rem:q141-check-extra">38</a>); with this change still accepts all three minors (log ) |
| same $`\mathsf L`$ change, and the call of removed from the driver | 1 | , negative row coefficient in cell $`(0,0)`$ of Q6 |
| tail endpoint $`7/20\to9/25`$ in the driver | 1 | , tail margin |
| member of band Q3 deleted | 1 |  |

</div>

### The qutrit bound $`v_3\ge 7/10`$ used by the ququart transfer

This section proves
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>.
Section <a href="#sec:ququart-35" data-reference-type="ref"
data-reference="sec:ququart-35">8</a> applies it on the
three-dimensional complement of one contact ray
(Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>). The proof is **computer-assisted
(exact)**. Its certificate is the archive , which is a member of . The
member is byte-identical to (SHA-256 prefix ). The outer verifier
extracts it and runs it with assertions enabled before any ququart
check. All paths are relative to at commit ; the tree is identical at
the original \#89 commit .

Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> and
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> also imply
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>, because $`141/200>7/10`$. The
proof below does not use that implication. It is the separate dependency
that ships with the original ququart verifier, and it gives an
independent second route to the hypothesis of
Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>.

<div id="thm:qutrit-70" class="theorem">

**Theorem 52** (Qutrit visibility $`7/10`$). *Let $`\Omega`$ be a finite
set and let $`E`$ be a measurement on $`\mathbb{C}^3`$ with outcome set
$`\Omega`$. Then $`D_{7/10}(E)\in\mathrm{Sim}_3(\Omega)`$. Equivalently,
$`v_3\ge 7/10`$.*

</div>

*Status:* computer-assisted (exact). *Data:* the nine band files of
Table <a href="#tab:qutrit70-bands" data-reference-type="ref"
data-reference="tab:qutrit70-bands">4</a> (members of ) and the fourteen
integers in (SHA-256 prefix , byte-identical to ). *Verifier:* , entry
point of the member; the band checks are the functions and of in the
member. The replay is recorded in
Section <a href="#sec:ququart-replay" data-reference-type="ref"
data-reference="sec:ququart-replay">8.12</a>.

#### Setting and elementary facts

Throughout this section $`d=3`$, $`v=7/10`$, $`\alpha=(1-v)/3=1/10`$ and
$`R=1/\alpha-2=8`$. Fix a contact system $`(P_i,p_i,A_i)_{i\in[n]}`$
(Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>) with linearly independent
rays and normalized costs, in strict failure at $`v`$.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives $`n\le 9`$. Write
$`\psi_i`$ for a unit vector with $`P_i=\psi_i\psi_i^*`$ and put
``` math
x_{ij}=\mathop{\mathrm{tr}}(P_iP_j),\qquad a_{ij}=\mathop{\mathrm{tr}}(A_iP_j),\qquad m=\min_is_i .
```

<div id="lem:q3-basic" class="lemma">

**Lemma 53** (Elementary facts in dimension three). *For all $`i`$ and
all $`j\ne i`$:*

1.  *$`x_{ii}=1`$, $`0\le x_{ij}<1`$, $`\sum_kp_kx_{ik}=1/3`$ and
    $`0<p_i\le1/3`$.*

2.  *$`a_{ii}=0`$, $`0\le a_{ij}\le s_i(1-x_{ij})`$ and
    $`\sum_kp_ka_{ik}=s_i/3`$.*

3.  *$`9p_ip_jx_{ij}\le(1-3p_i)(1-3p_j)`$.*

4.  *$`a_{ij}<(1-2\alpha)s_i-\alpha s_j`$ and $`s_j<Rs_i`$. Hence
    $`m\le s_i<8m`$.*

5.  *$`\dfrac{1-v}{v(2-3p_i)}<s_i<\dfrac{1+2v}{1-v+3vp_i}`$ and
    $`p_is_i+(1-p_i)m\le1`$.*

6.  *$`\sum_{k\ne i}p_k=1-p_i`$, $`\sum_{k\ne i}p_kx_{ik}=1/3-p_i`$,
    $`\sum_{k\ne i}p_ka_{ik}/s_i=1/3`$ and
    $`\sum_{k\ne i}p_ks_k=1-p_is_i`$.*

</div>

<div class="proof">

*Proof.* (a)
$`\mathop{\mathrm{tr}}(P_i\sum_kp_kP_k)=\mathop{\mathrm{tr}}(P_i)/3`$.
Distinct rays are distinct projectors, because the rays are linearly
independent; hence $`x_{ij}<1`$. From $`p_iP_i\preceq\sum_kp_kP_k=I/3`$
follows $`p_i\le1/3`$. (b) $`A_iP_i=0`$ gives $`a_{ii}=0`$. A positive
semidefinite matrix with $`\psi_i`$ in its kernel satisfies
$`A_i\preceq\lambda_{\max}(A_i)(I-P_i)\preceq s_i(I-P_i)`$, so
$`a_{ij}\le s_i\mathop{\mathrm{tr}}((I-P_i)P_j)=s_i(1-x_{ij})`$. Finally
$`\sum_kp_ka_{ik}=\mathop{\mathrm{tr}}(A_iI/3)`$. (c) Let $`\Pi`$ be the
projector onto $`\mathop{\mathrm{span}}\{\psi_i,\psi_j\}`$. Then
$`\Pi(I/3-p_iP_i-p_jP_j)\Pi=\Pi\sum_{k\ne i,j}p_kP_k\Pi\succeq0`$. The
determinant of the $`2\times2`$ matrix $`\Pi/3-p_iP_i-p_jP_j`$ on the
range of $`\Pi`$ is $`1/9-(p_i+p_j)/3+p_ip_j(1-x_{ij})\ge0`$. This is
the claim. (d) The first inequality is
Lemma <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a>. With $`a_{ij}\ge0`$ it gives
$`\alpha s_j<(1-2\alpha)s_i`$, that is $`s_j<Rs_i`$. (e) Multiply the
first inequality of (d) by $`p_j`$ and sum over $`j\ne i`$. Parts (b)
and (f) give $`(1-2\alpha)s_i(1-p_i)-s_i/3-\alpha(1-p_is_i)>0`$. With
$`1-3\alpha=v`$ this is $`s_iv(2-3p_i)/3>\alpha`$, the lower bound.
Exchange $`i`$ and $`j`$ in (d), multiply by $`p_j`$ and sum:
$`\alpha s_i(1-p_i)<(1-2\alpha)(1-p_is_i)-\sum_jp_ja_{ji}\le(1-2\alpha)(1-p_is_i)`$.
This is $`s_i(\alpha+vp_i)<1-2\alpha`$, the upper bound. Finally
$`1=\sum_kp_ks_k\ge p_is_i+(1-p_i)m`$. (f) These follow from (a), (b),
$`\sum_kp_k=1`$ and $`\sum_kp_ks_k=1`$. ◻

</div>

#### The STAR strategy with repeated draws removed

Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> defines the ten-coefficient ternary
simulator (STAR) in dimension three. Its coefficients are the archived
row : $`(a,b,c,e,f,g,L,H,J,K)`$ are the first ten integers times
$`4999/(5000\cdot10^8)`$. The simulator draws three labels $`i,j,k`$
independently with probabilities $`p`$, assigns trace-equal effects
$`F_X,F_Y,F_Z`$ with total $`3h\,I`$ to the three slots, and is weighted
by its mass $`3h`$. Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> proves positivity of these effects for
every triple of rays (17, 42 and 75 accepted Bernstein boxes for the
leading minors of orders 1, 2, 3), and it proves that the expected
labelled-basis measurement is $`D_w(E)`$ with $`E_a=3p_aP_a`$ and
``` math
w=\tfrac{2c}{3}-\tfrac{4e}{9}+\tfrac{2f}{9}+\tfrac{2L}{3}=\tfrac{62153811751}{93750000000}.
```
On a draw with three equal labels the total effect is $`3h_*I`$ with
$`h_*=1/3+2a+8b/9+4H/3=746625729989/\allowbreak 2250000000000`$. On a
draw with singleton label $`i`$ and repeated label $`j\ne i`$, put
$`x=x_{ij}`$. Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> writes the singleton effect as
``` math
F_i=d\,I+b_X P_i+b_Y P_j+b_Z(P_iP_j+P_jP_i),\qquad \mathop{\mathrm{tr}}F_i=3h,
```
and the repeated label receives $`3hI-F_i`$. Here $`h,b_X,b_Y`$ are
quadratics and $`b_Z`$ is a constant in $`x`$:
``` math
\begin{aligned}
 h&=\tfrac13-\tfrac b9+(2a+b)x+Hf_x+2Hf_y, & f_x&=\tfrac19-\tfrac{2x}3+x^2,\quad f_y=-\tfrac29+\tfrac{2x}3,\\
 b_X&=\tfrac{2(c+f)}3+2Lx+Jf_x+2Kf_y, & b_Y&=\tfrac{2(2e-c)}3-2L+\tfrac{2(2g-f)}3x-2Kf_x-Jf_y,\\
 b_Z&=-\tfrac{2(e+g)}3, & d&=h-\tfrac{b_X+b_Y+2b_Zx}{3}.
\end{aligned}
```
These are the formulas of the function in of . That file is
byte-identical to in the archive of
Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>. The script (section \[2c\] of
its output) evaluates the chart function of at $`t=1`$, $`r=x`$, $`s=0`$
with a polynomial argument and confirms, as identities of polynomials in
$`x`$, that its entries equal $`d+b_Xx+b_Y+2b_Zx`$, $`d`$,
$`d+b_X(1-x)`$ on the diagonal, $`b_X+b_Z`$ in the scaled $`(0,2)`$
position, and $`h`$; this cross-checks the two code paths. At $`v=7/10`$
put
``` math
U=d-(1-v)h,\qquad V=(1+2v)h-d .
```
The script prints the exact coefficients; for example
$`U=-\tfrac{1929554846749}{45000000000000}-\tfrac{412937091061}{2812500000000}x+\tfrac{6329769507857}{15000000000000}x^2`$.

<div id="lem:q3-net" class="lemma">

**Lemma 54** (Deletion identity in dimension three). *Remove from the
STAR strategy every draw whose three labels are not distinct. The
remaining part is a nonnegative combination of labelled bases. Its
expected surplus is
``` math
\Sigma_{\rm net}=(w-v)+3vh_*\sum_ip_i^3s_i+3\sum_{i<j}p_ip_j\big(p_jH_{ij}+p_iH_{ji}\big),
```
``` math
H_{ij}=s_iU(x_{ij})+s_jV(x_{ij})+b_Y(x_{ij})\,a_{ij}-b_X(x_{ij})\,a_{ji}.
```*

</div>

<div class="proof">

*Proof.* Each draw contributes a trace-equal ternary assignment, which
Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> writes as a nonnegative
combination of labelled bases. The surplus is linear in this combination
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). The full strategy has expected
labelled-basis measurement $`D_w(E)`$ with $`E_a=3p_aP_a`$. Its surplus
is therefore
$`\sum_a[\alpha s_a\mathop{\mathrm{tr}}(D_{w}\!\left(E_a\right))-\mathop{\mathrm{tr}}(A_aD_{w}\!\left(E_a\right))]=\sum_ap_as_a(3\alpha-(1-w))=w-v`$,
because $`\mathop{\mathrm{tr}}(A_aP_a)=0`$ and $`3\alpha=1-v`$.

Removing a draw subtracts its contribution. A draw with all labels equal
to $`i`$ has probability $`p_i^3`$ and total effect $`3h_*I`$ on label
$`i`$. Its contribution is
$`p_i^3\big(3\alpha s_i\cdot3h_*-3h_*s_i\big)=-3vh_*p_i^3s_i`$. Removing
it adds $`3vh_*p_i^3s_i`$.

A draw with singleton $`i`$ and repeated $`j`$ has probability
$`p_ip_j^2`$ for each of the three positions of the singleton. Its
contribution is
``` math
p_ip_j^2\Big[\alpha s_i\mathop{\mathrm{tr}}F_i-\mathop{\mathrm{tr}}(A_iF_i)+\alpha s_j\mathop{\mathrm{tr}}(3hI-F_i)-\mathop{\mathrm{tr}}\big(A_j(3hI-F_i)\big)\Big].
```
Here $`\mathop{\mathrm{tr}}F_i=3h`$ and
$`\mathop{\mathrm{tr}}(3hI-F_i)=6h`$. Since $`A_iP_i=0`$,
$`\mathop{\mathrm{tr}}(A_iF_i)=ds_i+b_Ya_{ij}`$ and
$`\mathop{\mathrm{tr}}(A_jF_i)=ds_j+b_Xa_{ji}`$; the term $`b_Z`$ drops
because
$`\mathop{\mathrm{tr}}(A_iP_iP_j)=\mathop{\mathrm{tr}}(A_iP_jP_i)=0`$,
and similarly for $`A_j`$. With $`3\alpha=1-v`$ the bracket equals
``` math
s_i\big((1-v)h-d\big)+s_j\big(d-(1+2v)h\big)-b_Ya_{ij}+b_Xa_{ji}=-H_{ij}.
```
Removing all three positions adds $`3p_ip_j^2H_{ij}`$. Summing over
ordered pairs gives the stated formula. ◻

</div>

#### Polar pairs with a concave tangent

Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a> describes the polar pair sampler
in dimension three: an ordered pair $`(i,j)`$ is drawn with probability
$`\tfrac32p_ip_j(1-x_{ij})`$, the two proposed rays are orthonormalized
by the polar decomposition inside their plane, the two plane columns
receive the labels $`i`$ and $`j`$, and the normal line receives a fixed
label $`b`$ with $`s_b=m`$. Each slot has marginal $`p_i`$, and the mean
normal-line projector is $`I/3`$
(Lemma <a href="#lem:normal-mean" data-reference-type="ref"
data-reference="lem:normal-mean">26</a> gives the conditional mean
$`(I-P_i)/2`$; averaging over $`i`$ gives $`I/3`$). The plane column
assigned to $`i`$ has population $`\vartheta(x_{ij})`$ on the unit
vector of the plane orthogonal to $`\psi_i`$, where
``` math
\vartheta(x)=\tfrac12\big(1-\sqrt{1-x}\big).
```
The 7/10 verifier uses this strategy through the following inequality.

<div id="lem:q3-polar-f" class="lemma">

**Lemma 55** (Polar-pair inequality with a concave tangent). *Put
$`f(p)=\tfrac12\big(1-(2-3p)^{-1/2}\big)`$ for $`0\le p\le1/3`$. In
strict failure at $`v`$,
``` math
\sum_ip_i\Big[s_if(p_i)-2\alpha+\frac{vm}3\Big]>0 .
```
For every $`q>0`$ and every $`p\in[0,1/3]`$, $`f(p)\le a_q-b_qp`$ with
$`a_q=\tfrac12-\tfrac{3q}4+\tfrac{q^3}2`$ and $`b_q=\tfrac{3q^3}4`$.*

</div>

<div class="proof">

*Proof.* The cost of the plane column labelled $`i`$ is
$`\vartheta(x_{ij})\,a_{ij}/(1-x_{ij})`$, because $`A_i\psi_i=0`$ and
$`a_{ij}=(1-x_{ij})\,\psi_i^{\perp*}A_i\psi_i^\perp`$ for the unit
vector $`\psi_i^\perp`$ of the plane orthogonal to $`\psi_i`$. The two
plane columns therefore cost, in expectation,
``` math
\tfrac32\sum_{i\ne j}p_ip_j\vartheta(x_{ij})(a_{ij}+a_{ji})=3\sum_ip_is_i\sum_{j\ne i}p_jy_{ij}\vartheta(x_{ij}),\qquad y_{ij}=a_{ij}/s_i .
```
The normal column costs
$`\mathop{\mathrm{tr}}(A_bI/3)-\alpha m=m/3-\alpha m`$ in expectation,
and the two plane columns carry the offset
$`2\alpha\sum_ip_is_i=2\alpha`$. The expected surplus is
$`2\alpha-vm/3-3\sum_ip_is_i\sum_{j\ne i}p_jy_{ij}\vartheta(x_{ij})`$,
because $`1-3\alpha=v`$.

Fix $`i`$. Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(b) gives $`x_{ij}+y_{ij}\le1`$. Put
$`g(\tau)=(1-\tau)\vartheta(\tau)`$ for $`\tau\in[0,1]`$. With
$`u=\sqrt{1-\tau}`$, $`g=(u^2-u^3)/2`$ and $`g''(\tau)=-3/(8u)<0`$ on
$`[0,1)`$; $`g`$ is continuous at $`1`$. Hence $`g`$ is concave. If
$`x_{ij}+y_{ij}>0`$, put $`\tau_{ij}=x_{ij}/(x_{ij}+y_{ij})\ge x_{ij}`$.
Since $`\vartheta`$ increases,
$`y_{ij}\vartheta(x_{ij})\le y_{ij}\vartheta(\tau_{ij})=(x_{ij}+y_{ij})g(\tau_{ij})`$.
If $`x_{ij}+y_{ij}=0`$, both sides vanish. Jensen’s inequality for the
concave $`g`$ with weights $`p_j(x_{ij}+y_{ij})`$ and
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(f) give, with
$`W=\sum_{j\ne i}p_j(x_{ij}+y_{ij})=(2-3p_i)/3`$,
``` math
\sum_{j\ne i}p_jy_{ij}\vartheta(x_{ij})\le W\,g\Big(\frac{1/3-p_i}{W}\Big)=\frac13\,\vartheta\Big(\frac{1-3p_i}{2-3p_i}\Big)=\frac{f(p_i)}3 .
```
Hence the polar pair strategy has expected surplus at least
$`2\alpha-vm/3-\sum_ip_is_if(p_i)`$. In strict failure this surplus is
negative (Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>), and $`\sum_ip_i=\sum_ip_is_i=1`$
gives the first claim.

For the tangent, $`f'(p)=-\tfrac34(2-3p)^{-3/2}`$ and
$`f''(p)=-\tfrac{27}8(2-3p)^{-5/2}<0`$ for $`p<2/3`$. Let
$`p_q=(2-q^{-2})/3<2/3`$, so $`(2-3p_q)^{-1/2}=q`$. The tangent of the
concave $`f`$ at $`p_q`$ majorizes $`f`$ on $`(-\infty,2/3)`$. It is
$`f(p_q)+f'(p_q)(p-p_q)=\tfrac{1-q}2-\tfrac{3q^3}4(p-p_q)`$, and
$`\tfrac{1-q}2+\tfrac{3q^3}4p_q=a_q`$. ◻

</div>

#### Small normalized minimum

<div id="lem:q3-small" class="lemma">

**Lemma 56** (Small normalized minimum at $`7/10`$). *If $`m\le 27/80`$,
the polar pair strategy has expected surplus at least
$`7181/1539727000>0`$. Hence strict failure at $`7/10`$ implies
$`m>27/80`$.*

</div>

<div class="proof">

*Proof.* Put $`S=\sum_ip_i^2s_i`$ and $`r_0=\sqrt8`$.
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(d) gives $`s_i\in[m,r_0^2m]`$. The
function $`\sigma\mapsto(\sigma+mr_0)^2/\sigma`$ is convex on
$`(0,\infty)`$ and equals $`m(1+r_0)^2`$ at both $`\sigma=m`$ and
$`\sigma=r_0^2m`$. Cauchy–Schwarz and $`n\le9`$ give
``` math
(1+mr_0)^2=\Big(\sum_ip_i\sqrt{s_i}\cdot\frac{s_i+mr_0}{\sqrt{s_i}}\Big)^2\le S\sum_i\frac{(s_i+mr_0)^2}{s_i}\le 9Sm(1+r_0)^2 .
```
With $`(1+mr_0)^2\ge4mr_0`$ this gives $`S\ge 4r_0/(9(1+r_0)^2)`$. The
map $`r\mapsto r/(1+r)^2`$ decreases for $`r>1`$, and $`r_1=99/35`$
satisfies $`r_1^2=9801/1225>8`$. Hence
$`S\ge4r_1/(9(1+r_1)^2)=385/4489`$.

Lemma <a href="#lem:q3-polar-f" data-reference-type="ref"
data-reference="lem:q3-polar-f">55</a> with $`q=53/70`$
($`q^2=2809/4900>1/2`$) gives $`a_q=102327/686000`$ and
$`b_q=446631/1372000`$. The proof of
Lemma <a href="#lem:q3-polar-f" data-reference-type="ref"
data-reference="lem:q3-polar-f">55</a> bounds the surplus of the polar
pair strategy below by
``` math
2\alpha-\frac{vm}3-\sum_ip_is_i(a_q-b_qp_i)=\frac15-\frac{7m}{30}-a_q+b_qS
 \ge \frac15-\frac7{30}\cdot\frac{27}{80}-a_q+b_q\frac{385}{4489}=\frac{7181}{1539727000}.
```
The verifier function checks $`R=8`$, $`r_1^2>8`$, $`1/2<q^2\le1`$ and
the final value exactly; the script reproduces every intermediate
fraction. The bound is positive, which contradicts strict failure
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). ◻

</div>

The same constants give a positive bound for every
$`m<1455128187/\allowbreak 4311235600\approx0.33752`$. The cutoff
$`27/80=0.3375`$ lies below this value and above the left end
$`337/1000`$ of the first band.

#### Band certificates

<div id="def:q3-band" class="definition">

**Definition 57** (Band certificate at $`7/10`$). A *band* consists of
rationals $`0<m_\ell\le m_h\le1`$; knots $`0=P_0<\dots<P_I=1/3`$ and
$`S_0<\dots<S_J`$ with $`S_0\le m_\ell`$ and $`S_J\ge8m_h`$; a value
$`(A,B,C,D)\in\mathbb{Q}^4`$ at each node $`(a,b)`$ of the grid;
multipliers $`\mu\le0`$, $`\nu`$, a polar multiplier $`\pi\ge0`$ and a
shift $`\delta\ge0`$. The verifier uses $`A-\delta`$ in place of each
stored $`A`$; below $`A`$ denotes the shifted value. On the cell
$`[P_a,P_{a+1}]\times[S_b,S_{b+1}]`$ the four potentials are the
bilinear interpolations of the node values. The cell $`(a,b)`$ is
*required* if
``` math
S_b\le \min\Big\{\frac{1+2v}{1-v+3vP_a},\;m_\ell+\frac{1-m_\ell}{P_a}\Big\}\quad\text{and}\quad S_{b+1}\ge\frac{1-v}{v(2-3P_a)},
```
where the second entry of the minimum is omitted for $`P_a=0`$. A node
is *active* if it is a vertex of a required cell.

</div>

For a band put $`a_q,b_q`$ as in
Lemma <a href="#lem:q3-polar-f" data-reference-type="ref"
data-reference="lem:q3-polar-f">55</a> with $`q=3/4`$, so $`a_q=19/128`$
and $`b_q=81/256`$. The *row polynomial* on a cell is
``` math
\begin{multline}
\label{eq:q3-row}
 \rho_3(p,s)=p\Big[(w-v)s+3vh_*sp^2+3\Big(A(1-p)+B\big(\tfrac13-p\big)+\tfrac C3+D(1-ps)\Big)-\nu(s-1)-10^{-12}\Big]\\
 -\mu(1-9p)-\pi p\Big[s(a_q-b_qp)-2\alpha+\tfrac{vm_h}3\Big].
\end{multline}
```
It has degree at most $`3`$ in $`p`$ and at most $`2`$ in $`s`$. For two
active nodes with coordinates $`(p,s)`$, $`(u,t)`$ and values
$`(A_1,B_1,C_1,D_1)`$, $`(A_2,B_2,C_2,D_2)`$, the *pair function* is
``` math
\begin{multline}
\label{eq:q3-pair}
 \Psi_3(x,y,z)=(su+tp)U+(sp+tu)V+sy\,(ub_Y-pb_X)+tz\,(pb_Y-ub_X)\\
 -\big[A_1+A_2+(B_1+B_2)x+C_1y+C_2z+D_1t+D_2s\big],
\end{multline}
```
with $`U,V,b_X,b_Y`$ evaluated at $`x`$. For the node pair let
$`p_\ell,u_\ell`$ be the knots $`P`$ one step below the two nodes (or
$`0`$), let $`s_\ell,s_h`$ and $`t_\ell,t_h`$ be the knots $`S`$ one
step below and above (clamped at the ends), and put
``` math
c_1=1-2\alpha-\alpha t_\ell/s_h,\qquad c_2=1-2\alpha-\alpha s_\ell/t_h,\qquad
 x_{\max}=\min\Big\{1,\frac{(1-3p_\ell)(1-3u_\ell)}{9p_\ell u_\ell}\Big\}
```
(with $`x_{\max}=1`$ if $`p_\ell u_\ell=0`$). The node pair is
*feasible* if $`\min(c_1,c_2)\ge0`$ and
$`p_\ell s_\ell+u_\ell t_\ell+(1-p_\ell-u_\ell)m_\ell\le1`$.

<div id="lem:q3-band" class="lemma">

**Lemma 58** (What a band certificate proves). *Let a band satisfy the
following two conditions.*

1.  *On every required cell, the tensor Bernstein coefficients of
    $`\rho_3`$ of bidegree $`(3,2)`$ are nonnegative.*

2.  *For every unordered feasible pair of active nodes, possibly equal,
    and every $`x\in[0,x_{\max}]`$, $`\Psi_3(x,y,z)\ge0`$ for
    $`y\in\{0,\min(c_1,1-x)\}`$ and $`z\in\{0,\min(c_2,1-x)\}`$.*

*Then no contact system in strict failure at $`7/10`$ has normalized
minimum trace $`m\in[m_\ell,m_h]`$.*

</div>

<div class="proof">

*Proof.* Suppose such a system exists. Put
$`\Pi_0=\sum_ip_i[s_i(a_q-b_qp_i)-2\alpha+vm_h/3]`$.
Lemma <a href="#lem:q3-polar-f" data-reference-type="ref"
data-reference="lem:q3-polar-f">55</a> and $`m\le m_h`$ give
$`\Pi_0>0`$. Lemma <a href="#lem:q3-net" data-reference-type="ref"
data-reference="lem:q3-net">54</a> gives a nonnegative combination of
labelled bases with surplus $`\Sigma_{\rm net}`$, so
$`\Sigma_{\rm net}\le0`$ in strict failure. Hence
$`\Sigma_{\rm net}-\pi\Pi_0\le 0`$. The proof shows
$`\Sigma_{\rm net}-\pi\Pi_0\ge10^{-12}`$.

*Cells.* Let $`P_a\le p_i\le P_{a+1}`$. The lower bound of
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(e) increases in $`p`$ and the two
upper bounds decrease in $`p`$ (the second is $`m_\ell+(1-m_\ell)/p`$,
which bounds $`s_i`$ because
$`p_is_i+(1-p_i)m_\ell\le p_is_i+(1-p_i)m\le1`$).
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(d) gives
$`S_0\le m_\ell\le m\le s_i\le8m\le S_J`$. Choose $`b`$ with
$`S_b\le s_i\le S_{b+1}`$. Then $`(a,b)`$ is required, so every label
lies in a required cell. Fix such a cell for every label.

*Rows.* On a required cell $`\rho_3`$ is a polynomial of bidegree at
most $`(3,2)`$. Condition (R3) and
Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a> give $`\rho_3(p_i,s_i)\ge0`$.

*Pairs.* Fix labels $`i\ne j`$ with cells $`c(i)`$, $`c(j)`$, and put
$`y=a_{ij}/s_i`$, $`z=a_{ji}/s_j`$, $`x=x_{ij}`$. Let
$`\Psi_3^{\rm act}`$ be $`\Psi_3`$ with $`(p,s,u,t)=(p_i,s_i,p_j,s_j)`$
and with potentials interpolated in the two cells. For fixed
$`(x,y,z)`$, $`\Psi_3^{\rm act}`$ is affine in each of
$`p_i,s_i,p_j,s_j`$ separately, because every term is a product of at
most one coordinate of each label with a bilinear interpolant. Hence
$`\Psi_3^{\rm act}`$ is a convex combination of its values at the $`16`$
pairs of vertices of $`c(i)\times c(j)`$. For each such vertex pair the
knots $`p_\ell\le p_i`$, $`s_\ell\le s_i\le s_h`$, $`u_\ell\le p_j`$,
$`t_\ell\le s_j\le t_h`$ hold, because every cell incident to a node
lies within one knot step of it.
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(d) gives
$`y<1-2\alpha-\alpha s_j/s_i\le c_1`$ and likewise $`z<c_2`$; part (b)
gives $`y,z\le1-x`$; part (c) and the decrease of $`(1-3p)/p`$ give
$`x\le x_{\max}`$; and the vertex pair is feasible, because
$`p s+ut+(1-p-u)m_\ell`$ increases in each coordinate on the region
$`s,t\ge m_\ell`$. For fixed $`x`$ the pair function is affine in $`y`$
and in $`z`$, so its minimum over the box
$`[0,\min(c_1,1-x)]\times[0,\min(c_2,1-x)]`$ is attained at a corner.
Exchanging the two nodes together with $`y`$ and $`z`$ leaves
<a href="#eq:q3-pair" data-reference-type="eqref"
data-reference="eq:q3-pair">[eq:q3-pair]</a> and the box unchanged, so
unordered node pairs suffice. Condition (P3) gives
$`\Psi_3^{\rm act}\ge0`$.

*Summation.* By Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a>(f),
``` math
\sum_{i<j}p_ip_j\big[A_i+A_j+(B_i+B_j)x_{ij}+C_iy_{ij}+C_jz_{ij}+D_is_j+D_js_i\big]=\sum_ip_i\Big[A_i(1-p_i)+B_i\big(\tfrac13-p_i\big)+\tfrac{C_i}3+D_i(1-p_is_i)\Big],
```
where $`y_{ij}=a_{ij}/s_i`$, $`z_{ij}=a_{ji}/s_j`$ and the potentials of
label $`i`$ are evaluated at $`(p_i,s_i)`$.
Lemma <a href="#lem:q3-net" data-reference-type="ref"
data-reference="lem:q3-net">54</a> and $`\sum_ip_i(w-v)s_i=w-v`$
therefore give
``` math
\Sigma_{\rm net}-\pi\Pi_0=\sum_i\Big[\rho_3(p_i,s_i)+\mu(1-9p_i)+\nu p_i(s_i-1)+10^{-12}p_i\Big]+3\sum_{i<j}p_ip_j\Psi_3^{\rm act}.
```
Here $`\sum_ip_i(s_i-1)=0`$, $`\sum_ip_i=1`$ and
$`\sum_i\mu(1-9p_i)=\mu(n-9)\ge0`$ because $`\mu\le0`$ and $`n\le9`$.
All other terms are nonnegative. Hence
$`\Sigma_{\rm net}-\pi\Pi_0\ge10^{-12}`$, a contradiction. ◻

</div>

<div id="rem:q3-checks" class="remark">

*Remark 59* (How the verifier checks (R3) and (P3)). The function
evaluates $`\rho_3`$ exactly at the $`4\times3`$ points
$`\big(P_a+\tfrac k3(P_{a+1}-P_a),\,S_b+\tfrac l2(S_{b+1}-S_b)\big)`$
and applies the inverses of the Bernstein collocation matrices of
degrees $`3`$ and $`2`$ (function ). Interpolation is exact because the
bidegree is at most $`(3,2)`$. The function splits $`[0,x_{\max}]`$ at
$`1-c_1`$ and $`1-c_2`$. On each piece $`\min(c_k,1-x)`$ is either the
constant $`c_k`$ or $`1-x`$, so each corner value of $`\Psi_3`$ is a
polynomial of degree at most $`3`$ in $`x`$. The function proves that
the cubic is nonnegative on the piece: it requires nonnegative values at
both ends and accepts when the two inner Bernstein coefficients are
nonnegative, and otherwise bisects, up to depth $`24`$
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>). Every quantity is a Python . The
band data are decoded by the branch of for files with a key; all nine
bands use that branch, so no floating-point rounding enters. The last
stored coefficient is not read by this branch; in every band it equals
$`8\delta`$.

</div>

#### The nine bands

<div id="prop:q3-bands" class="proposition">

**Proposition 60** (The nine $`7/10`$ bands). *The nine bands of
Table <a href="#tab:qutrit70-bands" data-reference-type="ref"
data-reference="tab:qutrit70-bands">4</a> satisfy (R3) and (P3). Their
intervals are
``` math
\begin{gathered}
 [\tfrac{337}{1000},\tfrac{347}{1000}],\ [\tfrac{173}{500},\tfrac{89}{250}],\ [\tfrac{71}{200},\tfrac{46}{125}],\ [\tfrac{367}{1000},\tfrac{77}{200}],\ [\tfrac{191}{500},\tfrac{201}{500}],\\
 [\tfrac25,\tfrac{91}{200}],\ [\tfrac{91}{200},\tfrac{107}{200}],\ [\tfrac{53}{100},\tfrac{69}{100}],\ [\tfrac{137}{200},1],
\end{gathered}
```
and each left end is at most the right end of its predecessor
($`346/1000\le347/1000`$, $`355/1000\le356/1000`$,
$`367/1000\le368/1000`$, $`382/1000\le385/1000`$,
$`400/1000\le402/1000`$, $`455/1000\le455/1000`$,
$`530/1000\le535/1000`$, $`685/1000\le690/1000`$). Their union is
$`[337/1000,1]`$.*

</div>

*Status:* computer-assisted (exact). The verifier prints, for each band,
the number of required cells and of univariate pair cubics; the script
recomputes both numbers from the JSON data without the verifier and
obtains the same values
(Table <a href="#tab:qutrit70-bands" data-reference-type="ref"
data-reference="tab:qutrit70-bands">4</a>; $`486`$ cells and $`249048`$
cubics in total). The three bands $`[337/1000,347/1000]`$,
$`[173/500,89/250]`$ and $`[71/200,46/125]`$ use a positive polar
multiplier $`\pi`$; the other six use $`\pi=0`$
(Table <a href="#tab:qutrit70-parameters" data-reference-type="ref"
data-reference="tab:qutrit70-parameters">5</a>).
Table <a href="#tab:qutrit70-grids" data-reference-type="ref"
data-reference="tab:qutrit70-grids">6</a> lists all knots.

| \# | file | SHA-256 | $`[m_\ell,m_h]`$ | $`|P|\times|S|`$ | nodes | cells | active | pairs / polys |
|---:|:---|:---|:--:|:--:|:--:|:--:|:--:|:--:|
| B1 |  |  | $`[337/1000,\,347/1000]`$ | $`11\times9`$ | 99 | 80 | 99 | 4894 / 50432 |
| B2 |  |  | $`[173/500,\,89/250]`$ | $`11\times9`$ | 99 | 80 | 99 | 4880 / 50344 |
| B3 |  |  | $`[71/200,\,46/125]`$ | $`11\times9`$ | 99 | 80 | 99 | 4864 / 50240 |
| B4 |  |  | $`[367/1000,\,77/200]`$ | $`9\times7`$ | 63 | 48 | 63 | 1985 / 20576 |
| B5 |  |  | $`[191/500,\,201/500]`$ | $`9\times7`$ | 63 | 48 | 63 | 1972 / 20480 |
| B6 |  |  | $`[2/5,\,91/200]`$ | $`9\times7`$ | 62 | 47 | 62 | 1906 / 19928 |
| B7 |  |  | $`[91/200,\,107/200]`$ | $`9\times7`$ | 61 | 46 | 61 | 1811 / 19080 |
| B8 |  |  | $`[53/100,\,69/100]`$ | $`8\times6`$ | 45 | 32 | 45 | 977 / 10352 |
| B9 |  |  | $`[137/200,\,1]`$ | $`8\times6`$ | 38 | 25 | 38 | 710 / 7616 |
|  | total |  |  |  | 629 | 486 |  | 23999 / 249048 |

The nine qutrit bands at $`v=7/10`$ (member of , members ). Columns as
in Table <a href="#tab:ququart35-profiles" data-reference-type="ref"
data-reference="tab:ququart35-profiles">7</a>; cells are those required
by Definition <a href="#def:q3-band" data-reference-type="ref"
data-reference="def:q3-band">57</a>; pair polynomials count the cubic
checks of Lemma <a href="#lem:q3-band" data-reference-type="ref"
data-reference="lem:q3-band">58</a> (four switch patterns on each piece
of $`[0,x_{\max}]`$). All counts are recomputed from the JSON data. The
cells sum to 486. {#tab:qutrit70-bands}

| \# | $`\pi`$ ( ) | $`\delta`$ ( ) | $`\mu`$ | $`\nu`$ | unused | $`L`$ |
|---:|:---|:---|:---|:---|:---|:---|
| B1 | $`0.1766141703`$ | $`358431/80000000000`$ | $`-0.0050910347`$ | $`-2.1762190848`$ | $`0.0000358431`$ | 30000000000 |
| B2 | $`0.0945708307`$ | $`0.000025578125`$ | $`-0.0050444968`$ | $`-2.1112357024`$ | $`0.000204625`$ | 30000000000 |
| B3 | $`0.0707759759`$ | $`0.00003164385`$ | $`-0.0051551432`$ | $`-2.0401203156`$ | $`0.0002531508`$ | 30000000000 |
| B4 | $`0`$ | $`3239041/80000000000`$ | $`-0.0047980608`$ | $`-1.9261512333`$ | $`0.0003239041`$ | 30000000000 |
| B5 | $`0`$ | $`0.0000625`$ | $`-0.0052090018`$ | $`-1.8446038078`$ | $`0.0005`$ | 30000000000 |
| B6 | $`0`$ | $`0.0000625`$ | $`-0.0051091532`$ | $`-1.6258924313`$ | $`0.0005`$ | 30000000000 |
| B7 | $`0`$ | $`0.0000625`$ | $`-0.0058357169`$ | $`-1.3853072172`$ | $`0.0005`$ | 30000000000 |
| B8 | $`0`$ | $`0.0000625`$ | $`-0.005262043`$ | $`-1.0793351561`$ | $`0.0005`$ | 210000000000 |
| B9 | $`0`$ | $`0.0000625`$ | $`-0.0060686696`$ | $`-0.810862834`$ | $`0.0005`$ | 210000000000 |

Scalar parameters of the 7/10 bands (exact). $`\mu,\nu`$ are the stored
coefficients , divided by $`10^{10}`$; is stored but not read by the
exact decoder. $`\pi`$ ( ) is the multiplier of the optional polar row
term; $`\delta`$ ( ) is subtracted from every stored $`A`$ potential.
Checks: R = row inequality
<a href="#eq:q3-row" data-reference-type="eqref"
data-reference="eq:q3-row">[eq:q3-row]</a> in tensor Bernstein form of
bidegree $`(3,2)`$; P = pair inequality on the box
$`0\le y\le\min(c_1,1-x)`$, $`0\le z\le\min(c_2,1-x)`$,
$`0\le x\le x_{\max}`$; the polar term is active when $`\pi>0`$. Signs
verified: $`\mu\le0`$, $`\pi\ge0`$. $`L`$ is the least common
denominator of the knots. {#tab:qutrit70-parameters}

| \# | $`P`$ knots | $`S`$ knots |
|---:|:---|:---|
| B1 | 0, 1/30, 1/15, 1/10, 2/15, 1/6, 1/5, 7/30, 4/15, 3/10, 1/3 | 337/1000, 4386353167/10000000000, 5709226739/10000000000, 1486212747/2000000000, 967218693/1000000000, 2517841411/2000000000, 4096491709/2500000000, 10663892809/5000000000, 347/125 |
| B2 | 0, 1/30, 1/15, 1/10, 2/15, 1/6, 1/5, 7/30, 4/15, 3/10, 1/3 | 173/500, 4503074007/10000000000, 5860599859/10000000000, 7627374247/10000000000, 4963385941/5000000000, 645968041/500000000, 16814114999/10000000000, 5470751749/2500000000, 356/125 |
| B3 | 0, 1/30, 1/15, 1/10, 2/15, 1/6, 1/5, 7/30, 4/15, 3/10, 1/3 | 71/200, 72258187/156250000, 6024287867/10000000000, 3923868117/5000000000, 319472221/312500000, 13317471037/10000000000, 17348440563/10000000000, 176558713/78125000, 368/125 |
| B4 | 0, 1/24, 1/12, 1/8, 1/6, 5/24, 1/4, 7/24, 1/3 | 367/1000, 5231748273/10000000000, 1864522479/2500000000, 425273559/400000000, 3031231891/2000000000, 21605779579/10000000000, 77/25 |
| B5 | 0, 1/24, 1/12, 1/8, 1/6, 5/24, 1/4, 7/24, 1/3 | 191/500, 5448439621/10000000000, 7771071807/10000000000, 5541913027/5000000000, 15808784561/10000000000, 22547960251/10000000000, 402/125 |
| B6 | 0, 1/24, 1/12, 1/8, 1/6, 5/24, 1/4, 7/24, 1/3 | 2/5, 1155926497/2000000000, 1670207583/2000000000, 12066482503/10000000000, 17434958563/10000000000, 1259595661/500000000, 91/25 |
| B7 | 0, 1/24, 1/12, 1/8, 1/6, 5/24, 1/4, 7/24, 1/3 | 91/200, 6610740741/10000000000, 9604811679/10000000000, 2790985489/2000000000, 20275254373/10000000000, 29458120903/10000000000, 107/25 |
| B8 | 0, 1/21, 2/21, 1/7, 4/21, 5/21, 2/7, 1/3 | 53/100, 8468539377/10000000000, 13531350787/10000000000, 21620901313/10000000000, 17273344729/5000000000, 138/25 |
| B9 | 0, 1/21, 2/21, 1/7, 4/21, 5/21, 2/7, 1/3 | 137/200, 1399846667/1250000000, 18308397699/10000000000, 29931619851/10000000000, 24466965423/5000000000, 8 |

Knot grids of the 7/10 bands (exact). Every $`P`$ grid starts at $`0`$
and ends at $`1/3`$; every $`S`$ grid starts at or below $`m_\ell`$ and
ends at or above $`8m_h`$
(Definition <a href="#def:q3-band" data-reference-type="ref"
data-reference="def:q3-band">57</a>). {#tab:qutrit70-grids}

#### Worked example: one cell of a $`7/10`$ band

The script (section \[5\] of its output, log ) recomputes one row cell
and one pair node of the band without the verifier code. The band has
$`v=7/10`$, $`[m_\ell,m_h]=[337/1000,347/1000]`$,
$`\pi=1766141703/10^{10}`$, $`\delta=358431/(8\cdot10^{10})`$,
$`\mu=-50910347/10^{10}`$ and $`\nu=-42504279/\allowbreak 19531250`$.

*Row cell.* Among its $`80`$ required cells the least Bernstein
coefficient occurs on the cell $`0\le p\le1/30`$,
$`337/1000\le s\le4386353167/10^{10}`$. The four node values
$`(A-\delta,B,C,D)`$ are
``` math
\begin{array}{ll}
 (0,0):\ \big(-\tfrac{39354153519}{8\cdot10^{10}},\tfrac{100851483}{4\cdot10^8},\tfrac{2471775381}{10^{10}},\tfrac{177309527}{2.5\cdot10^8}\big), &
 (0,1):\ \big(-\tfrac{47502092391}{8\cdot10^{10}},\tfrac{70401599}{2.5\cdot10^8},\tfrac{2785726091}{10^{10}},\tfrac{7097445329}{10^{10}}\big),\\[2pt]
 (1,0):\ \big(-\tfrac{22065521247}{8\cdot10^{10}},\tfrac{217123419}{5\cdot10^{9}},\tfrac{13496677}{10^{9}},\tfrac{712775393}{10^{9}}\big), &
 (1,1):\ \big(-\tfrac{25457214103}{8\cdot10^{10}},\tfrac{30993521}{2\cdot10^{9}},-\tfrac{48966839}{2.5\cdot10^{9}},\tfrac{1783316349}{2.5\cdot10^{9}}\big).
\end{array}
```
At $`p=0`$ the row polynomial equals $`-\mu=50910347/10^{10}`$ for every
$`s`$, so the three Bernstein coefficients of index $`0`$ in $`p`$ equal
$`50910347/10^{10}`$. The twelve coefficients are all positive. The
least is the coefficient of index $`(2,2)`$:
``` math
\frac{173778302521750449749}{345600000000000000000000000}\approx5.0283\times10^{-7}.
```
This equals the value printed by the verifier for this band.

*Pair node.* For the active nodes $`(1,1)`$ and $`(2,1)`$,
$`(p,s)=(1/30,\,4386353167/10^{10})`$ and
$`(u,t)=(1/15,\,4386353167/10^{10})`$. Then
$`c_1=c_2=21151906956/\allowbreak 28546133695`$ and $`x_{\max}=1`$. The
interval $`[0,1]`$ splits at
$`1-c_1=7394226739/\allowbreak 28546133695`$. The constant part of
$`\Psi_3`$ is
``` math
\tfrac{29100059568572519592577}{1.5\cdot10^{24}}-\tfrac{3293569305637601909091}{1.25\cdot10^{23}}x+\tfrac{7140052576581200854599}{5\cdot10^{23}}x^2 ,
```
and on the first piece its four Bernstein coefficients are positive, the
least being the right end value $`\approx1.353\times10^{-2}`$. All eight
corner cubics of this node pair are nonnegative on their pieces; one of
them needs one bisection. The script prints every polynomial and every
Bernstein coefficient exactly.

#### Proof of Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>

Suppose $`D_{7/10}(E)\notin\mathrm{Sim}_3(\Omega)`$ for some finite
measurement.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a contact system of
size $`n\le9`$ with linearly independent rays and normalized costs in
strict failure at $`7/10`$. Its normalized minimum trace satisfies
$`0<m\le\sum_ip_is_i=1`$
(Lemma <a href="#lem:zero-cost" data-reference-type="ref"
data-reference="lem:zero-cost">17</a>).
Lemma <a href="#lem:q3-small" data-reference-type="ref"
data-reference="lem:q3-small">56</a> excludes $`m\le27/80`$. Since
$`337/1000<27/80`$,
Proposition <a href="#prop:q3-bands" data-reference-type="ref"
data-reference="prop:q3-bands">60</a> and
Lemma <a href="#lem:q3-band" data-reference-type="ref"
data-reference="lem:q3-band">58</a> exclude every $`m\in[337/1000,1]`$,
including both endpoints. No value of $`m`$ remains.
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a> gives the theorem. ◻

#### Relation to the $`141/200`$ checker

The verifier of
Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> ( , SHA-256 prefix ) and the
$`7/10`$ verifier share code. A byte comparison ( ) gives the following.

1.  in the $`141/200`$ archive, in , and in are byte-identical. The
    functions , , , , , and are therefore the same code.

2.  is byte-identical in all three archives and to . Both qutrit
    verifiers run the same STAR positivity check at $`2703/4000`$ with
    $`17`$, $`42`$ and $`75`$ accepted boxes.

3.  The $`7/10`$ driver checks all nine bands with of (rows
    <a href="#eq:q3-row" data-reference-type="eqref"
    data-reference="eq:q3-row">[eq:q3-row]</a> with the tangent
    $`q=3/4`$; pairs on the box of (P3)), and closes the small minima
    with at $`27/80`$
    (Lemma <a href="#lem:q3-small" data-reference-type="ref"
    data-reference="lem:q3-small">56</a>).

4.  The $`141/200`$ driver checks seven middle bands with (conditional
    polar terms, the trace-norm and span-eigenvalue caps of
    Lemma <a href="#lem:pair-caps" data-reference-type="ref"
    data-reference="lem:pair-caps">23</a>, a degree-six Bernstein test
    in $`u=\sqrt{1-x}`$) and three upper bands with . The file differs
    from in three places only: it imports without a fallback path; its
    row term uses the majorant $`(B+C)-3Bp`$ of a joint bound
    $`\vartheta(x)y\le Bx+Cy`$ (function , $`B=33/250`$) instead of the
    tangent of $`f`$ at $`q=3/4`$; and it has no . The $`141/200`$
    driver closes small minima up to $`7/20`$ with the same joint bound
    and a lower bound for $`S`$ from a rational upper bound of
    $`\sqrt R`$ at scale $`10^8`$.

The cutoffs differ for that reason. At $`7/10`$ the per-label tangent of
Lemma <a href="#lem:q3-small" data-reference-type="ref"
data-reference="lem:q3-small">56</a> gives a positive bound only for
$`m<0.33752`$. At $`141/200`$ the joint bound gives a positive bound up
to $`m\approx0.35081`$, and its cutoff is $`7/20`$.

### The ququart bound $`v_4\ge 3/5`$

This section proves the ququart bound of issue \#89. The proof combines
five ingredients.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> reduces the claim to
contact systems. A planted-ray strategy transfers the qutrit bound of
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a> to the three-dimensional
complement of a contact ray
(Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>). A polar pair strategy settles
small normalized minimum traces
(Lemma <a href="#lem:q4-small" data-reference-type="ref"
data-reference="lem:q4-small">67</a>). A ternary simulator with a spare
fourth column (Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>) supplies the main surplus. Sixteen
rational profiles settle the remaining normalized minimum traces
(Lemma <a href="#lem:q4-profile" data-reference-type="ref"
data-reference="lem:q4-profile">74</a>,
Proposition <a href="#prop:q4-profiles" data-reference-type="ref"
data-reference="prop:q4-profiles">76</a>). Paths are relative to at
commit ; the tree is byte-identical at the original \#89 commit .

<div id="thm:ququart-35" class="theorem">

**Theorem 61** (Ququart visibility $`3/5`$). *Let $`\Omega`$ be a finite
set and let $`E`$ be a measurement on $`\mathbb{C}^4`$ with outcome set
$`\Omega`$. Then $`D_{3/5}(E)\in\mathrm{Sim}_4(\Omega)`$. Equivalently,
$`v_4\ge3/5`$.*

</div>

*Status:* computer-assisted (exact); it uses
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>, which is computer-assisted
(exact). *Certificate:* the archive (SHA-256 prefix ) with the following
members.

- The sixteen profiles
  (Table <a href="#tab:ququart35-profiles" data-reference-type="ref"
  data-reference="tab:ququart35-profiles">7</a>).

- The verifier , byte-identical to (SHA-256 prefix ).

- The STAR module with the row ; it is byte-identical to and to (SHA-256
  prefix ).

- The helper and the nested $`7/10`$ certificate of
  Section <a href="#sec:qutrit-70" data-reference-type="ref"
  data-reference="sec:qutrit-70">7</a>.

*Verifier:* . The entry point runs in a child process, then the STAR
check , the function , the function on every profile, and finally the
interval coverage.
Section <a href="#sec:ququart-replay" data-reference-type="ref"
data-reference="sec:ququart-replay">8.12</a> records the replay.

#### Notation and elementary facts

Throughout this section, except in
Section <a href="#sec:ququart-restricted" data-reference-type="ref"
data-reference="sec:ququart-restricted">8.11</a>, $`d=4`$ and $`v=3/5`$.
Put
``` math
\alpha=\frac{1-v}4=\frac1{10},\qquad R=\frac1\alpha-3=7,\qquad k=\frac13-\alpha=\frac7{30},\qquad K=\frac45 .
```
Fix a contact system $`(P_i,p_i,A_i)_{i\in[n]}`$ in $`\mathbb{C}^4`$
with linearly independent rays and normalized costs, in strict failure
at $`v`$.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives $`n\le16`$. Write
$`P_i=\psi_i\psi_i^*`$ and
``` math
\begin{gather*}
 x_{ij}=\mathop{\mathrm{tr}}(P_iP_j),\qquad a_{ij}=\mathop{\mathrm{tr}}(A_iP_j),\qquad m=\min_is_i,\\
 t_i=\sum_jp_ja_{ji}=\mathop{\mathrm{tr}}(\bar AP_i)\ \ \Big(\bar A=\sum_jp_jA_j\Big),\qquad \rho=4\sum_{i,j}p_ip_jx_{ij}a_{ji}.
\end{gather*}
```

<div id="lem:q4-basic" class="lemma">

**Lemma 62** (Elementary facts in dimension four). *For all $`i`$ and
all $`j\ne i`$:*

1.  *$`x_{ii}=1`$, $`0\le x_{ij}<1`$, $`\sum_kp_kx_{ik}=1/4`$ and
    $`0<p_i\le1/4`$.*

2.  *$`a_{ii}=0`$, $`0\le a_{ij}\le s_i(1-x_{ij})`$,
    $`\sum_kp_ka_{ik}=s_i/4`$ and $`\sum_ip_it_i=1/4`$.*

3.  *$`16p_ip_jx_{ij}\le(1-4p_i)(1-4p_j)`$.*

4.  *$`a_{ij}<(1-3\alpha)s_i-\alpha s_j`$ and $`s_j<Rs_i`$. Hence
    $`m\le s_i<7m`$ and $`m>1/7`$.*

5.  *$`\dfrac{1-v}{v(3-4p_i)}<s_i<\dfrac{1+3v}{1-v+4vp_i}`$ and
    $`p_is_i+(1-p_i)m\le1`$.*

6.  *$`\sum_{k\ne i}p_k=1-p_i`$,
    $`\sum_{k\ne i}p_kx_{ik}=\tfrac14-p_i`$,
    $`\sum_{k\ne i}p_ka_{ik}/s_i=\tfrac14`$,
    $`\sum_{k\ne i}p_ks_k=1-p_is_i`$.*

7.  *$`0\le t_i\le1-m/4`$.*

</div>

<div class="proof">

*Proof.* The proofs of (a)–(f) are those of
Lemma <a href="#lem:q3-basic" data-reference-type="ref"
data-reference="lem:q3-basic">53</a> with $`I/4`$ in place of $`I/3`$.
In (c) the determinant of $`\Pi/4-p_iP_i-p_jP_j`$ on the plane of
$`\psi_i,\psi_j`$ is $`1/16-(p_i+p_j)/4+p_ip_j(1-x_{ij})\ge0`$. In (d),
Lemma <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a> with $`d=4`$ gives the first
inequality. In (e), averaging (d) with weights $`p_j`$ over $`j\ne i`$
gives $`s_i\big[(1-3\alpha)(1-p_i)-\tfrac14+\alpha p_i\big]>\alpha`$;
the bracket equals $`v(3-4p_i)/4`$. Exchanging $`i`$ and $`j`$ and
averaging gives $`\alpha s_i(1-p_i)<(1-3\alpha)(1-p_is_i)-t_i`$, which
yields the upper bound because $`(1-3\alpha)=(1+3v)/4`$ and $`t_i\ge0`$.
For $`m>1/7`$: $`1=\sum_kp_ks_k<7m`$. For (g), $`A_j\preceq s_j(I-P_j)`$
gives
$`\bar A\preceq I-\sum_jp_js_jP_j\preceq I-m\sum_jp_jP_j=(1-m/4)I`$. ◻

</div>

#### Pair caps

<div id="lem:q4-caps" class="lemma">

**Lemma 63** (Pair caps in dimension four). *For $`i\ne j`$ put
$`K_{ij}=(1-3\alpha)s_i-\alpha s_j`$, $`x=x_{ij}`$, $`y=a_{ij}/s_i`$ and
$`z=a_{ji}/s_j`$. In strict failure:*

1.  *$`0\le y<1-3\alpha-\alpha s_j/s_i`$ and $`0\le y\le1-x`$;
    symmetrically for $`z`$.*

2.  *$`a_{ij}+a_{ji}<v(s_i+s_j)\sqrt{1-x}`$.*

3.  *$`a_{ij}<K_{ij}-xK_{ij}^2/(K_{ij}+a_{ji})`$.*

*Consequently, for any rationals $`c_1\ge 1-3\alpha-\alpha s_j/s_i`$,
$`c_2\ge1-3\alpha-\alpha s_i/s_j`$, $`\zeta_1\ge s_j/s_i`$,
$`\zeta_2\ge s_i/s_j`$ and $`0\le r\le\min(s_i/s_j,s_j/s_i)`$:*

1.  *$`y+z\le(1+r)\,v\,\big(\tfrac{41}{40}-\tfrac58x\big)+(1-r)(1-x)`$;*

2.  *if $`c_1>0`$ then $`y\le c_1-x\,c_1^2/(c_1+c_2\zeta_1)`$, and if
    $`c_2>0`$ then $`z\le c_2-x\,c_2^2/(c_2+c_1\zeta_2)`$.*

</div>

<div class="proof">

*Proof.* (C1) is Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(b),(d). (C2) is the trace-norm cap
of Lemma <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>; its proof does not depend on the
dimension. Put $`B_l=A_l-\alpha s_lI`$, so
$`\mathop{\mathrm{tr}}B_l=(1-4\alpha)s_l=vs_l`$. For an orthogonal
projector $`\Pi`$, the labelled basis that labels an orthonormal basis
of $`\operatorname{ran}\Pi`$ by $`i`$ and one of
$`\operatorname{ran}(I-\Pi)`$ by $`j`$ has surplus
$`-\mathop{\mathrm{tr}}\big((B_i-B_j)\Pi\big)-\mathop{\mathrm{tr}}B_j`$.
Strict failure with $`\Pi`$ the spectral projector of the negative part
of $`B_i-B_j`$ gives $`\left\lVert (B_i-B_j)_-\right\rVert_1<vs_j`$;
exchanging $`i`$ and $`j`$ gives
$`\left\lVert (B_i-B_j)_+\right\rVert_1<vs_i`$. Hence
$`\left\lVert B_i-B_j\right\rVert_1<v(s_i+s_j)`$. Pairing $`B_i-B_j`$
with $`P_j-P_i`$, whose operator norm is $`\sqrt{1-x}`$, gives
$`a_{ij}+a_{ji}=\mathop{\mathrm{tr}}\big((B_i-B_j)(P_j-P_i)\big)<v(s_i+s_j)\sqrt{1-x}`$.

(C3) For a unit vector $`\varphi`$, the labelled basis with first column
$`\varphi`$ labelled $`j`$ and the three orthogonal columns labelled
$`i`$ has surplus $`\varphi^*(A_i-A_j)\varphi-K_{ij}`$. Strict failure
gives $`\lambda_{\max}(A_i-A_j)<K_{ij}`$, so $`K_{ij}>0`$. Let $`\Pi`$
project onto the plane of $`\psi_i,\psi_j`$, and let $`C`$ be the
compression of $`A_i-A_j`$ to this plane. Then $`K_{ij}\Pi-C`$ is
positive definite on the plane. The compression of $`A_i`$ is
$`\gamma_i\,\psi_i^\perp\psi_i^{\perp*}`$ with
$`\gamma_i=a_{ij}/(1-x)`$, because $`A_i\psi_i=0`$ and
$`|\langle\psi_i^\perp,\psi_j\rangle|^2=1-x`$; similarly for $`A_j`$.
Hence $`\mathop{\mathrm{tr}}C=(a_{ij}-a_{ji})/(1-x)`$ and
$`\det C=-\gamma_i\gamma_j(1-|\langle\psi_i^\perp,\psi_j^\perp\rangle|^2)=-a_{ij}a_{ji}/(1-x)`$.
Positivity of
$`\det(K_{ij}\Pi-C)=K_{ij}^2-K_{ij}\mathop{\mathrm{tr}}C+\det C`$ gives,
after multiplication by $`1-x>0`$,
$`a_{ij}(K_{ij}+a_{ji})<K_{ij}(K_{ij}+a_{ji})-xK_{ij}^2`$.

(C2$`'`$) Suppose $`s_i\le s_j`$ and put $`\sigma=s_i/s_j\in[r,1]`$. By
(C1) and (C2),
$`y+z=(s_iy+s_jz)/s_j+(1-\sigma)y\le(1+\sigma)v\sqrt{1-x}+(1-\sigma)(1-x)`$.
The tangent inequality
$`\sqrt{1-x}\le\tfrac58\big(\tfrac{41}{25}-x\big)`$ holds because
$`\tfrac58(u^2+\tfrac{16}{25})-u=\tfrac58(u-\tfrac45)^2`$ for
$`u=\sqrt{1-x}`$. Put
$`T=\tfrac58(\tfrac{41}{25}-x)=\tfrac{41}{40}-\tfrac58x`$. If
$`vT\ge1-x`$, then the right-hand side of (C2$`'`$) is at least
$`2(1-x)\ge y+z`$. Otherwise $`v\sqrt{1-x}\le vT<1-x`$, the bound
$`(1+\sigma)v\sqrt{1-x}+(1-\sigma)(1-x)`$ decreases in $`\sigma`$, and
its value at $`\sigma=r`$ is at most the right-hand side. The case
$`s_j\le s_i`$ is symmetric.

(C3$`'`$) The function $`\phi(K,a)=K-xK^2/(K+a)`$ satisfies
$`\partial_a\phi=xK^2/(K+a)^2\ge0`$ and
$`\partial_K\phi=1-x(K^2+2Ka)/(K+a)^2\ge1-x\ge0`$ for $`K>0`$,
$`a\ge0`$. Divide (C3) by $`s_i`$: $`y<\phi(K_{ij}/s_i,\,a_{ji}/s_i)`$.
Here $`0<K_{ij}/s_i\le c_1`$ and
$`a_{ji}/s_i=z\,s_j/s_i\le c_2\zeta_1`$, using (C1) for $`z`$.
Monotonicity gives $`y\le\phi(c_1,c_2\zeta_1)`$. The bound for $`z`$ is
symmetric. ◻

</div>

#### Planting a ray: the transfer lemma

<div id="lem:transfer" class="lemma">

**Lemma 64** (Transfer). *Let $`w\in[0,1]`$ be such that
$`D_w(F)\in\mathrm{Sim}_3(\Omega')`$ for every finite outcome set
$`\Omega'`$ and every measurement $`F`$ on $`\mathbb{C}^3`$. Let
$`(P_j,p_j,A_j)_{j\in[n]}`$ be a contact system in $`\mathbb{C}^4`$ at
visibility $`v'`$, with offset $`\alpha'=(1-v')/4`$, and fix an index
$`i`$. Put $`Q_i=I-P_i`$, $`b=(1-w)/3`$ and
``` math
F^{(i)}_j=4p_j\,Q_iP_jQ_i\qquad(j\in[n]),
```
regarded as operators on the three-dimensional range of $`Q_i`$.*

1.  *$`F^{(i)}`$ is a measurement on
    $`\operatorname{ran}Q_i\cong\mathbb{C}^3`$ with outcome set $`[n]`$,
    and $`\mathop{\mathrm{tr}}F^{(i)}_j=4p_j(1-x_{ij})`$.*

2.  *There is a probability measure $`\mu_i`$ on labelled bases of
    $`\mathbb{C}^4`$ whose first column is $`\psi_i`$ with label $`i`$
    and whose other three columns lie in $`\operatorname{ran}Q_i`$. Its
    expected labelled-basis measurement is
    ``` math
    M^{(i)}_a=[a=i]\,P_i+w\,F^{(i)}_a+b\,\mathop{\mathrm{tr}}\big(F^{(i)}_a\big)\,Q_i\qquad(a\in[n]).
    ```
    In particular $`M^{(i)}\in\mathrm{Sim}_4([n])`$.*

3.  *The expected surplus of $`\mu_i`$ is
    ``` math
    G_i=\alpha's_i+4\sum_jp_j\Big\{(\alpha'-b)(1-x_{ij})s_j+\big[b-(w+b)x_{ij}\big]a_{ji}\Big\}.
    ```*

4.  *For normalized costs, $`\sum_ip_iG_i=K_w(1-\rho)-v'`$ with
    $`K_w=w+b=(1+2w)/3`$.*

</div>

<div class="proof">

*Proof.* (a) $`F^{(i)}_j\succeq0`$ and
$`\sum_jF^{(i)}_j=4Q_i\big(\sum_jp_jP_j\big)Q_i=Q_i`$, which is the
identity of $`\operatorname{ran}Q_i`$. Also
$`\mathop{\mathrm{tr}}(Q_iP_jQ_i)=\mathop{\mathrm{tr}}(P_j)-\mathop{\mathrm{tr}}(P_iP_j)=1-x_{ij}`$.
The term $`j=i`$ vanishes.

\(b\) By hypothesis, $`D_w(F^{(i)})`$ is a finite convex combination
$`\sum_r\theta_r\Pi^{(r)}`$ of labelled-basis measurements of
$`\operatorname{ran}Q_i`$, with orthonormal bases
$`(y^{(r)}_1,y^{(r)}_2,y^{(r)}_3)`$ of $`\operatorname{ran}Q_i`$ and
labels $`\ell_r:\{1,2,3\}\to[n]`$. The depolarization on
$`\operatorname{ran}Q_i`$ uses the identity $`Q_i`$ of that space:
$`D_w(F^{(i)}_a)=wF^{(i)}_a+(1-w)\mathop{\mathrm{tr}}(F^{(i)}_a)Q_i/3`$.
Each vector $`y^{(r)}_k`$ is orthogonal to $`\psi_i`$, so
$`(\psi_i,y^{(r)}_1,y^{(r)}_2,y^{(r)}_3)`$ is an orthonormal basis of
$`\mathbb{C}^4`$. Label its first column $`i`$ and its other columns by
$`\ell_r`$. Its labelled-basis measurement is $`[a=i]P_i+\Pi^{(r)}_a`$.
The measure $`\mu_i`$ chooses $`r`$ with probability $`\theta_r`$. Its
expected measurement is $`[a=i]P_i+D_w(F^{(i)}_a)`$, which is the
displayed $`M^{(i)}_a`$. It is a convex combination of labelled-basis
measurements of $`\mathbb{C}^4`$, so $`M^{(i)}\in\mathrm{Sim}_4([n])`$.

\(c\) For any labelled basis,
$`\sigma=\sum_a\big[\alpha's_a\mathop{\mathrm{tr}}\Pi_a-\mathop{\mathrm{tr}}(A_a\Pi_a)\big]`$.
By linearity the expected surplus of $`\mu_i`$ is
$`\sum_a[\alpha's_a\mathop{\mathrm{tr}}M^{(i)}_a-\mathop{\mathrm{tr}}(A_aM^{(i)}_a)]`$.
The planted column contributes
$`\alpha's_i-\mathop{\mathrm{tr}}(A_iP_i)=\alpha's_i`$. For the other
part use
$`\mathop{\mathrm{tr}}M_a-[a=i]=\mathop{\mathrm{tr}}F^{(i)}_a=4p_a(1-x_{ia})`$
and three identities. First,
$`\mathop{\mathrm{tr}}(A_aQ_i)=s_a-a_{ai}`$. Second, since
$`A_aP_a=P_aA_a=0`$ and $`P_iP_aP_i=x_{ia}P_i`$,
``` math
\mathop{\mathrm{tr}}(A_aQ_iP_aQ_i)=\mathop{\mathrm{tr}}\big(A_a(P_a-P_iP_a-P_aP_i+P_iP_aP_i)\big)=x_{ia}\,a_{ai}.
```
Third, $`\mathop{\mathrm{tr}}(A_aF^{(i)}_a)=4p_ax_{ia}a_{ai}`$. Hence
label $`a`$ contributes
``` math
\alpha's_a\,4p_a(1-x_{ia})-w\,4p_ax_{ia}a_{ai}-b\,4p_a(1-x_{ia})(s_a-a_{ai})
 =4p_a\big\{(\alpha'-b)(1-x_{ia})s_a+[b(1-x_{ia})-wx_{ia}]a_{ai}\big\},
```
and $`b(1-x)-wx=b-(w+b)x`$.

\(d\) Use $`\sum_ip_i(1-x_{ij})=3/4`$, $`\sum_ip_ia_{ji}=s_j/4`$,
$`\sum_jp_js_j=1`$ and $`\sum_ip_is_i=1`$:
$`\sum_ip_iG_i=\alpha'+3(\alpha'-b)+b-(w+b)\rho=4\alpha'-2b-K_w\rho`$.
Finally $`4\alpha'-2b=1-v'-\tfrac23(1-w)=K_w-v'`$. ◻

</div>

<div id="rem:transfer-match" class="remark">

*Remark 65* (Matching of the identity coefficients). At
$`(v',w)=(3/5,7/10)`$ the two noise coefficients coincide: the ququart
offset is $`\alpha'=(1-3/5)/4=1/10`$ and the coefficient of the
complement identity $`Q_i`$ in $`D_{7/10}`$ on $`\operatorname{ran}Q_i`$
is $`b=(1-7/10)/3=1/10`$. By the proof of
Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>(c), label $`a`$ receives the offset
credit $`\alpha's_a\mathop{\mathrm{tr}}(F^{(i)}_a)`$, and the noise part
$`b\mathop{\mathrm{tr}}(F^{(i)}_a)Q_i`$ of $`M^{(i)}_a`$ costs
$`b\mathop{\mathrm{tr}}(F^{(i)}_a)(s_a-a_{ai})`$. For $`\alpha'=b`$ the
credit cancels the noise cost except for
$`b\mathop{\mathrm{tr}}(F^{(i)}_a)a_{ai}`$, the part of the cost that
lies on the planted direction $`\psi_i`$ and that the noise on $`Q_i`$
never meets. Hence the term $`(\alpha'-b)(1-x_{ij})s_j`$ in
Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>(c) vanishes, and
``` math
G_i=\frac{s_i}{10}-\frac25\sum_jp_j(8x_{ij}-1)a_{ji},\qquad \sum_ip_iG_i=\frac45(1-\rho)-\frac35=K\Big(1-\frac vK-\rho\Big).
```
For $`v'<3/5`$ the dropped term is nonnegative, because $`\alpha'>b`$
and $`x_{ij}\le1`$. The constant $`K=w+b=4/5`$ and the pair coefficients
$`\tfrac43b=\tfrac2{15}`$ and $`\tfrac43(w+b)=\tfrac{16}{15}`$ in
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> below are hard-coded in .

</div>

<div id="cor:pivot" class="corollary">

**Corollary 66** (Pivot inequality at $`3/5`$).
*Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a> gives the hypothesis of
Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a> with $`w=7/10`$. In strict failure
at $`3/5`$, every $`i`$ satisfies $`G_i<0`$, that is
$`\sum_jp_j(8x_{ij}-1)a_{ji}>s_i/4`$, and $`\rho>1/4`$. In particular a
contact system with $`x_{ij}\le1/4`$ for all $`i\ne j`$ is never in
strict failure at $`3/5`$.*

</div>

<div class="proof">

*Proof.* $`G_i`$ is the expected surplus of a probability measure on
labelled bases, hence negative in strict failure
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). Averaging gives
$`K(1-\rho)-v<0`$, i.e. $`\rho>1-v/K=1/4`$. If all off-diagonal overlaps
are at most $`1/4`$, then
$`\rho\le4\cdot\tfrac14\sum_{i,j}p_ip_ja_{ji}=\sum_jp_js_j/4=1/4`$,
using $`a_{ii}=0`$. ◻

</div>

#### Small normalized minimum

<div id="lem:q4-small" class="lemma">

**Lemma 67** (Small normalized minimum at $`3/5`$). *If $`m\le43/100`$,
a polar pair strategy in $`\mathbb{C}^4`$ has expected surplus at least
$`173013/664665800>0`$. Hence strict failure at $`3/5`$ implies
$`m>43/100`$.*

</div>

<div class="proof">

*Proof.* *Strategy.* Draw an ordered pair $`(i,j)`$ with probability
$`\pi_{ij}=\tfrac43p_ip_j(1-x_{ij})`$. By
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(a),
$`\sum_{i,j}p_ip_j(1-x_{ij})=1-\tfrac14=\tfrac34`$, so $`\pi`$ is a
probability distribution, and both slots have marginal $`p`$. Pairs with
$`x_{ij}=1`$ have zero mass. Orthonormalize $`\psi_i,\psi_j`$ inside
their plane by the polar decomposition: the columns are
$`\Psi G^{-1/2}`$, where $`\Psi=[\psi_i\ \psi_j]`$ and $`G=\Psi^*\Psi`$.
Label the two columns $`i`$ and $`j`$. Label both columns of an
orthonormal basis of the orthogonal plane $`b`$, where $`s_b=m`$.

*Plane columns.* $`G`$ has eigenvalues $`1\pm g`$ with
$`g=\sqrt{x_{ij}}`$, and the diagonal entries of $`G^{1/2}`$ equal
$`\tfrac12(\sqrt{1+g}+\sqrt{1-g})`$. The overlap of the column labelled
$`i`$ with $`\psi_i`$ is the diagonal entry of
$`\Psi^*\Psi G^{-1/2}=G^{1/2}`$, so its squared modulus is
$`\tfrac14(2+2\sqrt{1-x_{ij}})`$. The column therefore has population
$`\vartheta(x_{ij})=\tfrac12(1-\sqrt{1-x_{ij}})`$ on the unit vector
$`\psi_i^\perp`$ of the plane orthogonal to $`\psi_i`$. Since
$`A_i\psi_i=0`$, its cost is
$`\vartheta(x_{ij})\,\psi_i^{\perp*}A_i\psi_i^\perp=\vartheta(x_{ij})a_{ij}/(1-x_{ij})`$.
The two plane columns cost in expectation
``` math
\sum_{i,j}\pi_{ij}\vartheta(x_{ij})\frac{a_{ij}+a_{ji}}{1-x_{ij}}=\frac43\sum_{i\ne j}p_ip_j\vartheta(x_{ij})(a_{ij}+a_{ji})=\frac83\sum_{i\ne j}\omega_{ij}\,\vartheta(x_{ij})\,y_{ij},
```
with $`\omega_{ij}=p_ip_j(s_i+s_j)/2`$ and
$`y_{ij}=(a_{ij}+a_{ji})/(s_i+s_j)`$. Their offsets contribute
$`2\alpha\sum_ip_is_i=2\alpha=1/5`$.

*Orthogonal plane.* The plane projector satisfies
$`(1-x_{ij})\Pi_{ij}=P_i+P_j-P_iP_j-P_jP_i`$; both sides vanish on
vectors orthogonal to $`\psi_i,\psi_j`$ and agree on $`\psi_i`$ and
$`\psi_j`$. Hence
``` math
\mathbb E[\Pi_{ij}]=\frac43\sum_{i,j}p_ip_j\big(P_i+P_j-P_iP_j-P_jP_i\big)=\frac43\Big(\frac12-\frac18\Big)I=\frac{I}2 ,
```
where the diagonal terms $`i=j`$ vanish. The two columns of the
orthogonal plane labelled $`b`$ contribute
$`2\alpha m-\mathop{\mathrm{tr}}(A_b\,\mathbb E[I-\Pi_{ij}])=2\alpha m-m/2=-vm/2`$.
The expected surplus is therefore
$`\tfrac15-\tfrac{3m}{10}-\tfrac83\sum_{i\ne j}\omega_{ij}\vartheta(x_{ij})y_{ij}`$.

*Pointwise bound.* By
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(b) and (C2),
$`0\le y_{ij}\le\min\big(1-x_{ij},v\sqrt{1-x_{ij}}\big)`$. With
$`A=23/200`$ and $`B=7/500`$, the inequality $`\vartheta(x)y\le Ax+By`$
holds on this domain. It is affine in $`y`$ and holds at $`y=0`$, so it
suffices to check the upper end. Put $`u=\sqrt{1-x}\in[0,1]`$. For
$`u\le3/5`$ the upper end is $`y=u^2`$ and
$`Ax+By-\vartheta(x)y=\tfrac{23}{200}-\tfrac{601}{1000}u^2+\tfrac12u^3`$;
its cubic Bernstein coefficients on $`[0,3/5]`$ are
$`\tfrac{23}{200},\tfrac{23}{200},\tfrac{134}{3125},\tfrac{83}{12500}`$,
all positive. For $`u\ge3/5`$ the upper end is $`y=vu`$ and the
difference is $`\tfrac{23}{200}-\tfrac{729}{2500}u+\tfrac{37}{200}u^2`$;
its discriminant is
$`\tfrac{531441}{6250000}-\tfrac{851}{10000}=-\tfrac{434}{6250000}<0`$,
so it is positive. The verifier checks the same two polynomials with .

*Moments.* By Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(a),(b),
$`\sum_{i\ne j}\omega_{ij}x_{ij}=\sum_ip_is_i(\tfrac14-p_i)=\tfrac14-S`$
with $`S=\sum_ip_i^2s_i`$, and
$`\sum_{i\ne j}\omega_{ij}y_{ij}=\sum_{i\ne j}p_ip_ja_{ij}=\tfrac14`$.

*Lower bound for $`S`$.* Put $`r_0=\sqrt7`$.
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(d) gives $`s_i\in[m,r_0^2m]`$. As
in Lemma <a href="#lem:q3-small" data-reference-type="ref"
data-reference="lem:q3-small">56</a>, Cauchy–Schwarz with $`n\le16`$
gives $`(1+mr_0)^2\le16Sm(1+r_0)^2`$ and hence
$`S\ge4r_0/(16(1+r_0)^2)`$. For $`r_1=1323/500`$,
$`r_1^2=1750329/250000>7`$, and $`r\mapsto r/(1+r)^2`$ decreases for
$`r>1`$. Hence $`S\ge4r_1/(16(1+r_1)^2)=165375/3323329`$.

*Conclusion.* The matched columns cost at most
$`\tfrac83\big[A(\tfrac14-S)+\tfrac B4\big]\le\tfrac{117545647}{1661664500}`$.
For $`m\le43/100`$ the expected surplus is at least
``` math
\frac15-\frac{117545647}{1661664500}-\frac35\cdot\frac{43}{100}\cdot\frac12=\frac{173013}{664665800}>0 .
```
This contradicts strict failure
(Lemma <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a>). The verifier function checks the
two polynomials, $`r_1^2>7`$ and the final value exactly. ◻

</div>

<div id="rem:cutoffs" class="remark">

*Remark 68* (The cutoffs $`43/100`$, $`27/80`$ and $`7/20`$). With the
constants of Lemma <a href="#lem:q4-small" data-reference-type="ref"
data-reference="lem:q4-small">67</a>, the bound
$`\tfrac15-\tfrac{117545647}{1661664500}-\tfrac{3m}{10}`$ is positive
exactly for $`m<71595751/\allowbreak 166166450\approx0.43087`$. The
cutoff $`43/100`$ is the left end of the first profile. Three features
make it larger than the qutrit cutoffs. In $`\mathbb{C}^4`$ the
orthogonal complement of the plane has dimension two and costs $`vm/2`$
at offset $`2\alpha=1/5`$, while in $`\mathbb{C}^3`$ it is a line that
costs $`vm/3`$ at offset $`2\alpha=1/5`$ for $`v=7/10`$. The ququart
argument bounds the matched columns jointly with
$`\vartheta(x)y\le Ax+By`$ and the trace-norm cap (C2). The $`7/10`$
argument of Lemma <a href="#lem:q3-small" data-reference-type="ref"
data-reference="lem:q3-small">56</a> uses only the weaker per-label
concave tangent and stops at $`27/80`$ (positive below $`0.33752`$). The
$`141/200`$ argument of
Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a> uses the joint bound in dimension
three and stops at $`7/20`$ (positive below $`0.35081`$).

</div>

#### The ququart ternary simulator with a spare column

Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> defines the ten-coefficient ternary
simulator in $`\mathbb{C}^3`$ and its certified positivity. The ququart
version below changes three constants, embeds the ternary assignment in
a three-dimensional subspace, and uses the fourth column. It is the
simulator of , section “Dimension four”.

*Data.* The row of has fifteen integers. The ten coefficients
$`(a,b,c,e,f,g,L,H,J,K_0)`$ are the first ten integers times
$`4999/(5000\cdot10^8)`$; the constants $`(m_0,j_0,u_0,T_0,\kappa)`$ are
the last five divided by $`10^8`$. In particular
$`\kappa=29129499/\allowbreak 50000000`$.

*Construction.* Draw labels $`i,j,k`$ independently with probabilities
$`p`$ and put $`X=P_i`$, $`Y=P_j`$, $`Z=P_k`$. Let $`V`$ be a
three-dimensional subspace containing $`\psi_i,\psi_j,\psi_k`$, chosen
by a fixed rule when the span is smaller, let $`\Pi_V`$ be its projector
and let $`Q=I-\Pi_V`$ be the *spare line*. Let
$`D=\det[\langle\psi_a,\psi_b\rangle]_{a,b\in\{i,j,k\}}`$ be the Gram
determinant. Define $`h`$ and the slot operators by the formulas of
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> with three changes: the centered
factors are $`f_C=(x_{CU}-\tfrac14)(x_{CV}-\tfrac14)`$; the scalar is
$`h_0=\tfrac13+a(x_{XY}+x_{YZ}+x_{ZX}-\tfrac34)+b(\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(XYZ)-\tfrac1{16})`$;
and the traceless projection is
$`[B]_0=B-\tfrac13\mathop{\mathrm{tr}}(B)\,I_4`$ for operators $`B`$
supported on $`V`$. The slot effect $`F_X=hI_4+[B_X]_0`$ then has a
$`V`$-part $`F'_X=\Pi_VF_X\Pi_V`$ with $`\mathop{\mathrm{tr}}F'_X=3h`$
and a spare part $`l_XQ`$ with
$`l_X=h-\tfrac13\mathop{\mathrm{tr}}B_X`$. In the chart of
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> ($`Y,Z`$ at
$`(\sqrt{(1+t)/2},\pm\sqrt{(1-t)/2},0)`$, populations of $`X`$ equal to
$`(r,(1-r)s,(1-r)(1-s))`$, relative phase with $`\cos^2\theta=w`$) this
is
``` math
l_X=h-\frac{L(\dot p-2t^2)}3-\frac{(2e+f)(2t^2-\dot p)}9-\frac{(Jf_X+2K_0U_c)-JU_c-2K_0f_X}3,\qquad D=(1-t^2)(1-r)(1-s),
```
with $`\dot p=(1+t)r+(1-t)(1-r)s`$,
$`f_X=(\dot p/2-\tfrac14)^2-(1-t^2)r(1-r)sw`$ and
$`U_c=(\dot p/2-\tfrac14)(t^2-\tfrac14)`$. The function returns the
leading principal minors of $`F'_X`$ and the quantity $`l_X-\kappa D`$.
This identity is proved in exact polynomial arithmetic by : it builds
$`F'_X`$ and $`l_X`$ from the definition above in the chart, checks
$`\mathop{\mathrm{tr}}F'_X=3h`$, $`l_X+l_Y+l_Z=3h`$ and
$`D=(1-t^2)(1-r)(1-s)`$, and finds the three minors, the diagonal, $`h`$
and $`l_X-\kappa D`$ identical, as polynomials in $`(t,r,s,w)`$, to the
outputs of , and $`l_X`$ identical to the displayed formula.

The strategy STAR4 chooses the draw with probability $`3h\,p_ip_jp_k`$.
Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> on $`V`$ writes
$`(F'_X,F'_Y,F'_Z)/(3h)`$ as a convex combination of ordered orthonormal
bases of $`V`$; the three columns receive the labels $`i,j,k`$. The
spare line is the fourth column. It receives the label $`i`$, $`j`$ or
$`k`$ with probability $`(l_X-\kappa D)/(3h)`$, $`(l_Y-\kappa D)/(3h)`$
or $`(l_Z-\kappa D)/(3h)`$, and a fresh label $`a`$, drawn independently
with probability $`p_a`$, with probability $`3\kappa D/(3h)`$.

<div id="lem:star4" class="lemma">

**Lemma 69** (Ququart ternary simulator). *Let $`(P_i,p_i)_{i\in[n]}`$
satisfy $`\sum_ip_iP_i=I/4`$. Then:*

1.  *For every triple of rays $`F'_X\succ0`$ on $`V`$ and
    $`l_X-\kappa D>0`$; the same holds for the slots $`Y`$ and $`Z`$.
    Hence $`h>0`$, the probabilities above are valid, and STAR4 is a
    probability measure on labelled bases of $`\mathbb{C}^4`$ with
    $`\mathbb E[3h]=1`$.*

2.  *The expected labelled-basis measurement of STAR4 is $`D_{w_0}(E)`$
    with $`E_a=4p_aP_a`$ and
    ``` math
    w_0=\frac c2-\frac e4+\frac f8+\frac{3L}8+\frac{3\kappa}{32}=\frac{1116095993893}{2000000000000}\approx0.55805 .
    ```*

3.  *On a draw with $`i=j=k`$ the total effect is $`3h_*I_4`$ on label
    $`i`$, with
    $`h_*=\tfrac13+\tfrac{9a}4+\tfrac{15b}{16}+\tfrac{27H}{16}=\tfrac{412097129089}{750000000000}`$.*

4.  *On a draw with singleton label $`i`$ and repeated label $`j\ne i`$,
    put $`x=x_{ij}`$. Choose an orthonormal basis $`e_0,e_1,e_2,e_3`$
    with $`\psi_j\in\mathbb{C}e_0`$,
    $`\psi_i=\sqrt x\,e_0+\sqrt{1-x}\,e_2`$ (after a phase change),
    $`e_1\in V`$ and $`e_3\in\operatorname{ran}Q`$. Label $`i`$ receives
    ``` math
    F=d_1I_4+(d_0-d_1)e_0e_0^*+(d_2-d_1)e_2e_2^*+\sqrt{x(1-x)}\,o\,(e_0e_2^*+e_2e_0^*),
    ```
    and label $`j`$ receives $`3hI_4-F`$. Here $`D=0`$ and
    ``` math
    \begin{aligned}
     h&=\tfrac{214712069}{1500000000}+\tfrac{1140576839}{7812500000}x+\tfrac{13016381203}{50000000000}x^2,\\
     d_0&=\tfrac{1143318135823}{72000000000000}+\tfrac{1364840472301}{14400000000000}x+\tfrac{6320690609}{31250000000}x^2+\tfrac{23654073239}{100000000000}x^3,\\
     d_1&=\tfrac{388265526409}{18000000000000}-\tfrac{2188665274381}{18000000000000}x+\tfrac{324742523503}{500000000000}x^2,\\
     d_2&=\tfrac{28222157694541}{72000000000000}+\tfrac{33465127180691}{72000000000000}x-\tfrac{35382137157}{500000000000}x^2-\tfrac{23654073239}{100000000000}x^3,\\
     o&=-\tfrac{35620759423}{8000000000000}+\tfrac{95679005371}{100000000000}x+\tfrac{23654073239}{100000000000}x^2 .
    \end{aligned}
    ```*

5.  *Let $`\mathbb E_D`$ denote expectation under the probability
    measure on draws with density $`D/\mathbb E[D]`$ relative to
    $`p^{\otimes3}`$. Then $`\mathbb E[D]=3/8`$, the three labels are
    distinct $`\mathbb E_D`$-almost surely, each slot label has marginal
    $`p`$ under $`\mathbb E_D`$, the law of (labels, $`Q`$) is invariant
    under permutations of the slots, and
    ``` math
    \mathbb E_D[Q]=I/4,\qquad \mathbb E_D[Q\mid\text{slot label }i]=(I-P_i)/3 .
    ```
    The fresh-label part of STAR4 has total weight
    $`g=\mathbb E[3\kappa D]=9\kappa/8=262165491/\allowbreak 400000000`$,
    and its draws are distributed according to $`\mathbb E_D`$.*

</div>

<div class="proof">

*Proof.* (i) *Computer-assisted (exact).* Every triple of rays in
$`\mathbb{C}^4`$ lies in a three-dimensional subspace $`V`$. Inside
$`V`$ the chart of Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a> applies: a unitary of $`V`$ and phase
changes bring every triple to the chart with $`(t,r,s,w)\in[0,1]^4`$,
and $`D=|\det[\psi_i\ \psi_j\ \psi_k]|^2=(1-t^2)(1-r)(1-s)`$. The call
of interpolates the full Bernstein tensors of the three leading
principal minors of $`F'_X`$ (separate degrees at most $`(4n,3n,3n,n)`$
for order $`n`$) and of $`l_X-\kappa D`$ (degrees at most
$`(4,3,3,1)`$), cross-checks each tensor at one off-grid point, rounds
every coefficient down at scale $`10^{42}`$, and subdivides until every
coefficient is positive. It accepts $`30`$, $`33`$, $`63`$ and $`3`$
boxes, respectively. By Sylvester’s criterion $`F'_X\succ0`$. The degree
bounds, and the identification of the interpolated functions with the
minors of $`F'_X`$ and with $`l_X-\kappa D`$, are proved exactly by (log
). For arbitrary values of the fifteen constants it evaluates on a
degree-tracking value (degrees add under products and take maxima under
sums), which gives separate degrees in $`(t,r,s,w)`$ at most
$`(4,3,3,1)`$ for each diagonal entry, $`(8,6,6,2)`$ for the second
minor, $`(12,9,9,3)`$ for the determinant and $`(3,2,2,1)`$ for
$`l_X-\kappa D`$; all lie within the grids $`(4n,3n,3n,n)`$ and
$`(4,3,3,1)`$ used by . For the row the exact degrees are $`(4,3,2,1)`$,
$`(8,5,5,2)`$, $`(11,7,7,3)`$ and $`(3,2,2,1)`$. The slots $`Y,Z`$
follow by the cyclic symmetry of the construction. Finally
$`3h=\mathop{\mathrm{tr}}F'_X>0`$, the four spare probabilities are
nonnegative and sum to $`(l_X+l_Y+l_Z)/(3h)=1`$, because
$`\sum_X\mathop{\mathrm{tr}}B_X=0`$ (the bracketed terms cancel in the
sum over the three slots, as in
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>). Also $`\mathbb E[h]=\tfrac13`$ by the
conditional means in (ii).

\(ii\) The operators $`Y,Z`$ are independent of $`X`$ with
$`\mathbb E[Y]=\mathbb E[Z]=I/4`$. Conditional on $`X`$, the means of
the terms of $`F_X`$ are as follows.
$`\mathbb E[x_{XY}\mid X]=\tfrac14`$ and
$`\mathbb E[\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(XYZ)\mid X]=\tfrac1{16}`$,
so $`\mathbb E[h_0\mid X]=\tfrac13`$. Every $`f_C`$ and every product
$`f_CU`$ in the $`H`$, $`J`$, $`K_0`$ terms has an endpoint that is
neither $`X`$ nor the ray supplying the matrix; integrating over that
endpoint gives zero, as in
Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>. The centered $`c`$ term has mean
$`c\,(X-\tfrac13(X+\tfrac I2))=\tfrac{2c}3X-\tfrac c6I`$. The centered
$`e`$ term has $`X`$-coefficient $`-\tfrac e3`$, from
$`\mathbb E[XZ+ZX+XY+YX\mid X]=X`$. The centered $`f`$ term has
$`X`$-coefficient $`\tfrac f4-\tfrac f{12}=\tfrac f6`$. The $`g`$ term
has mean zero, since all six products of $`X,Y,Z`$ have conditional mean
$`X/16`$. The $`L`$ term has $`X`$-coefficient $`\tfrac L2`$. The
traceless projections and $`h`$ add multiples of $`I_4`$ whose
conditional means do not depend on $`X`$, because
$`\mathbb E[x_{XU}\mid X]=\tfrac14`$. Part (v) gives
$`\mathbb E[\kappa DQ\mid X]=\kappa(I-X)/8`$. Removing $`\kappa DQ`$
from the own label therefore adds $`\tfrac\kappa8`$ to the
$`X`$-coefficient, and the fresh label adds only multiples of $`I_4`$.
Hence $`\mathbb E[\text{effect of slot }X\mid X]=\lambda X+\nu_0I_4`$
with $`\lambda=\tfrac{2c}3-\tfrac e3+\tfrac f6+\tfrac L2+\tfrac\kappa8`$
and $`\nu_0`$ independent of $`X`$. Each label $`a`$ occupies each of
the three slots with probability $`p_a`$, so its expected effect is
$`3p_a(\lambda P_a+\nu_0I)+(\text{fresh part})`$, and the fresh part is
$`p_a\cdot3\kappa\,\mathbb E[DQ]=\tfrac{9\kappa}{32}p_aI`$. The expected
effects sum to $`\mathbb E[3h]I=I`$. Since
$`3\lambda\sum_ap_aP_a=\tfrac{3\lambda}4I`$, the expected effect of
label $`a`$ is $`w_0E_a+(1-w_0)\mathop{\mathrm{tr}}(E_a)I/4`$ with
$`w_0=\tfrac{3\lambda}4`$, which is the displayed formula. The exact
value is printed by the verifier as .

\(iii\) If $`X=Y=Z`$, then $`x_{XY}=x_{YZ}=x_{ZX}=1`$,
$`\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(XYZ)=1`$ and
$`f_C=\tfrac9{16}`$, so
$`h_*=\tfrac13+\tfrac94a+\tfrac{15}{16}b+\tfrac{27}{16}H`$. All columns
carry the label $`i`$, and $`D=0`$. The total effect is $`3h_*I_4`$.

\(iv\) A unitary of $`\mathbb{C}^4`$ that fixes $`\psi_j`$ maps the draw
to the chart point $`t=1`$ ($`Y=Z=e_0`$), $`r=x`$, $`s=0`$; the phase
$`w`$ does not enter because the population of $`X`$ on $`e_1`$
vanishes. In the chart, returns the diagonal $`(d_0,d_1,d_2)`$ and the
entry $`o`$ of the $`(0,2)`$ position divided by $`\sqrt{x(1-x)}`$; the
entries $`(0,1)`$ and $`(1,2)`$ carry the factor
$`\sqrt{p_0p_1}=\sqrt{p_1p_2}=0`$. At $`t=1`$ the spare scalar equals
$`d_1`$: both are
$`h-\tfrac{L(\dot p-2)}3-\tfrac{(2e+f)(2-\dot p)}9-\tfrac13(\ldots)`$
with the same bracket. The script evaluates with a polynomial argument
and prints the displayed polynomials; it also checks $`l_X-d_1=0`$
identically. Both repeated slots carry label $`j`$, so label $`j`$
receives $`3hI_4-F`$. Two equal rays give $`D=0`$.

\(v\) Fix $`X=e_1e_1^*`$ in a suitable basis and let $`y,z`$ be unit
vectors with $`Y=yy^*`$, $`Z=zz^*`$. Put
$`n_l=\sum_{a,b,c}\varepsilon_{labc}\overline{x_ay_bz_c}`$ with the
Levi-Civita symbol $`\varepsilon`$ and $`x=e_1`$. Then $`n`$ is
orthogonal to $`x,y,z`$, $`\left\lvert n\right\rvert^2=D`$
(Cauchy–Binet), and $`nn^*=DQ`$ whenever $`D>0`$. Independence and
$`\mathbb E[y_b\overline{y_{b'}}]=\mathbb E[z_c\overline{z_{c'}}]=\delta_{bb'}/4`$
give
``` math
\mathbb E[n_l\overline{n_{l'}}\mid X]=\frac1{16}\sum_{a,a'}\overline{x_a}x_{a'}\sum_{b,c}\varepsilon_{labc}\varepsilon_{l'a'bc}=\frac18\big(\delta_{ll'}-x_l\overline{x_{l'}}\big),
```
that is $`\mathbb E[DQ\mid X]=(I-X)/8`$. Taking traces,
$`\mathbb E[D\mid X]=3/8`$ for every $`X`$, so $`\mathbb E[D]=3/8`$, the
slot marginals under $`\mathbb E_D`$ are $`p`$, and
$`\mathbb E_D[Q\mid\text{slot label }i]=(I-P_i)/3`$. Averaging over
$`i`$ gives $`\mathbb E_D[Q]=I/4`$. If two labels coincide, two rays
coincide and $`D=0`$. The density $`D`$ and the line $`Q`$ are symmetric
in the three slots. The fresh label is drawn on a draw of mass
$`3h\,p_ip_jp_k`$ with probability $`3\kappa D/(3h)`$, so its total
weight is $`3\kappa\,\mathbb E[D]=9\kappa/8`$ and its draws have density
proportional to $`D`$. The script also verifies
$`\mathbb E[nn^*]=(I-xx^*)/8`$ exactly for a Gaussian-rational $`x`$ and
two fixed orthonormal bases. ◻

</div>

#### Repeated draws and spare-column savings

For a unit vector spanning $`Q`$ and a label $`a`$ write
$`h_a(Q)=\mathop{\mathrm{tr}}(A_aQ)-\alpha s_a`$ for the cost of the
column $`Q`$ with label $`a`$, and $`\bar h(Q)=\sum_ap_ah_a(Q)`$. A
*spare rule* $`\mathcal R`$ replaces the fresh label of STAR4 by a label
chosen as a function of the draw, of $`Q`$ and of independent
randomness. Its *saving* is
$`\Gamma_{\mathcal R}=\mathbb E_D[\bar h(Q)-h_{\mathcal R}(Q)]`$, where
$`h_{\mathcal R}(Q)`$ is the expected cost of the chosen label.

At $`v=3/5`$ define the four repeated-draw polynomials
``` math
U=d_1-\alpha(3h+d_1),\quad V=3h-d_1-\alpha(9h-d_1),\quad Y=\frac{d_a-d_1}{1-x},\quad X=\frac{d_1-d_2}{1-x},
```
with $`d_a=(1-x)d_0+xd_2-2x(1-x)o`$. The numerators of $`Y`$ and $`X`$
are cubics divisible by $`1-x`$, and
``` math
\begin{align*}
 U&=-\tfrac{470582749591}{20000000000000}-\tfrac{3064628286733}{20000000000000}x+\tfrac{2532191275437}{5000000000000}x^2,\\
 V&=\tfrac{5623672405591}{20000000000000}+\tfrac{1664081272169}{4000000000000}x-\tfrac{189242658897}{5000000000000}x^2,\\
 Y&=-\tfrac{45527107757}{8000000000000}+\tfrac{3574094393129}{6000000000000}x-\tfrac{351003250307}{250000000000}x^2,\\
 X&=-\tfrac{1777939705927}{4800000000000}-\tfrac{95679005371}{100000000000}x-\tfrac{23654073239}{100000000000}x^2 .
\end{align*}
```
The verifier function builds these quadratics by interpolation at
$`x=0,\tfrac14,\tfrac12`$ and checks the identities $`(1-x)Y=d_a-d_1`$,
$`(1-x)X=d_1-d_2`$, and the values of $`U,V`$, at the five further
points $`x=\tfrac16,\tfrac27,\tfrac23,\tfrac78,1`$. All four sides are
polynomials of degree at most four in $`x`$ (part (iv) of
Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>), so agreement at eight points proves
the identities. The script obtains the same quadratics by exact
polynomial division.

<div id="lem:q4-net" class="lemma">

**Lemma 70** (Deletion identity in dimension four). *Remove from STAR4
every draw whose labels are not distinct, and use a spare rule
$`\mathcal R`$. The result is a nonnegative combination of labelled
bases. Its expected surplus is
``` math
\Sigma_{\rm net}(\mathcal R)=(w_0-v)+3vh_*\sum_ip_i^3s_i+3\sum_{i<j}p_ip_j\big(p_jH_{ij}+p_iH_{ji}\big)+g\,\Gamma_{\mathcal R},
```
``` math
H_{ij}=s_iU(x_{ij})+s_jV(x_{ij})+Y(x_{ij})\,a_{ij}+X(x_{ij})\,a_{ji}.
```*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>(ii) the full STAR4 strategy has
surplus $`\sum_a\big[4\alpha p_as_a-(1-w_0)p_as_a\big]=w_0-v`$, since
$`\mathop{\mathrm{tr}}(A_aP_a)=0`$ and $`1-4\alpha=v`$. A draw with all
labels $`i`$ contributes
$`p_i^3\big(4\alpha s_i\cdot3h_*-3h_*s_i\big)=-3vh_*p_i^3s_i`$. A draw
with singleton $`i`$ and repeated $`j`$ contributes, for each of the
three positions of the singleton, $`p_ip_j^2`$ times
``` math
\alpha s_i\mathop{\mathrm{tr}}F-\mathop{\mathrm{tr}}(A_iF)+\alpha s_j\mathop{\mathrm{tr}}(3hI-F)-\mathop{\mathrm{tr}}\big(A_j(3hI-F)\big).
```
Here $`\mathop{\mathrm{tr}}F=3h+d_1`$ and
$`\mathop{\mathrm{tr}}(3hI-F)=9h-d_1`$. In the basis of
Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>(iv), $`F-d_1I`$ is supported on the
plane $`\mathop{\mathrm{span}}\{e_0,e_2\}`$ of $`\psi_i,\psi_j`$. Since
$`A_i\psi_i=0`$, the compression of $`A_i`$ to this plane is
$`\gamma_i\psi_i^\perp\psi_i^{\perp*}`$ with
$`\psi_i^\perp=\sqrt{1-x}\,e_0-\sqrt x\,e_2`$ and
$`\gamma_i=a_{ij}/(1-x)`$. Hence
$`\mathop{\mathrm{tr}}(A_iF)=d_1s_i+\gamma_i\,\psi_i^{\perp*}(F-d_1I)\psi_i^\perp=d_1s_i+\gamma_i(d_a-d_1)=d_1s_i+Ya_{ij}`$.
Likewise the compression of $`A_j`$ is $`\gamma_je_2e_2^*`$ with
$`\gamma_j=a_{ji}/(1-x)`$, so
$`\mathop{\mathrm{tr}}(A_j(3hI-F))=(3h-d_1)s_j-\gamma_j(d_2-d_1)=(3h-d_1)s_j+Xa_{ji}`$.
The bracket equals $`-H_{ij}`$. Removing the draws therefore adds
$`3vh_*p_i^3s_i`$ and $`3p_ip_j^2H_{ij}`$.

These draws have $`D=0`$, so they carry no fresh label. On the remaining
draws, a column $`Q`$ with label $`a`$ contributes $`-h_a(Q)`$ to the
surplus. Replacing the fresh label (expected contribution
$`-\bar h(Q)`$) by the rule changes the surplus by
$`\bar h(Q)-h_{\mathcal R}(Q)`$ on the fresh part, whose weight is $`g`$
times the law $`\mathbb E_D`$
(Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>(v)). Every retained draw remains a
nonnegative combination of labelled bases
(Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> on $`V`$, together with a label
for $`Q`$). ◻

</div>

<div id="lem:q4-spare" class="lemma">

**Lemma 71** (Spare rules with an adaptive or fixed report). *Let $`b`$
be a label with $`s_b=m`$. The rule $`\mathcal R_b`$ that always reports
$`b`$ has $`\Gamma_b=v(1-m)/4`$. The rule $`\mathcal R_{\min}`$ that
reports a label minimizing $`h_a(Q)`$ satisfies
$`\Gamma_{\min}\ge\max(0,\Gamma_b)`$ and
``` math
\begin{equation}
\label{eq:q4-S2}
 \Gamma_{\min}=\sum_ip_i\xi_i\ \ge\ 3\sum_ip_i^2\Big[k(s_i-1)+\frac{t_i}3+\xi_i\Big]\ \ge\ 3k\sum_ip_i^2(s_i-1)+\sum_ip_i^2t_i,
\end{equation}
```
where
$`\xi_i=\mathbb E_D[\bar h(Q)-\min_ah_a(Q)\mid\text{slot label }i]`$
satisfies
``` math
\begin{equation}
\label{eq:q4-xi}
 \max\Big(0,\,k(1-m)-\frac{t_i}3\Big)\le\xi_i\le\frac{1-t_i}3+\alpha(Rm-1).
\end{equation}
```*

</div>

<div class="proof">

*Proof.* Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>(v) gives
$`\mathbb E_D[\bar h(Q)]=\sum_ap_as_a(\tfrac14-\alpha)=\tfrac v4`$ and
$`\mathbb E_D[h_b(Q)]=m(\tfrac14-\alpha)=\tfrac{vm}4`$; this is
$`\Gamma_b`$. Pointwise $`\min_ah_a\le h_b`$ and $`\min_ah_a\le\bar h`$,
which gives $`\Gamma_{\min}\ge\max(0,\Gamma_b)`$. By slot symmetry
$`\xi_i`$ does not depend on the slot, and
$`\Gamma_{\min}=\sum_ip_i\xi_i`$ because the slot marginal is $`p`$.
Pointwise $`\bar h(Q)-\min_ah_a(Q)=\sum_ap_a(h_a(Q)-\min h(Q))`$ is a
sum of nonnegative terms; keep the three terms of the three distinct
slot labels. Conditional on slot label $`i`$,
$`\mathbb E_D[h_i(Q)]=\mathop{\mathrm{tr}}(A_i(I-P_i))/3-\alpha s_i=ks_i`$
and
$`\mathbb E_D[\bar h(Q)]=\sum_ap_a\big((s_a-a_{ai})/3-\alpha s_a\big)=k-t_i/3`$,
so $`\mathbb E_D[\min h(Q)]=k-t_i/3-\xi_i`$. Summing
$`p_i\,\mathbb E_D[h_i-\min h]`$ over the three slots gives the first
inequality of <a href="#eq:q4-S2" data-reference-type="eqref"
data-reference="eq:q4-S2">[eq:q4-S2]</a>; dropping $`\xi_i\ge0`$ gives
the second. For <a href="#eq:q4-xi" data-reference-type="eqref"
data-reference="eq:q4-xi">[eq:q4-xi]</a>:
$`\xi_i\ge\mathbb E_D[\bar h-h_b\mid i]=k-\tfrac{t_i}3-km+\tfrac{a_{bi}}3\ge k(1-m)-\tfrac{t_i}3`$;
and $`h_a(Q)\ge-\alpha s_a\ge-\alpha Rm`$ gives
$`\xi_i\le k-\tfrac{t_i}3+\alpha Rm`$, which is the upper bound. ◻

</div>

<div id="lem:q4-conditional" class="lemma">

**Lemma 72** (Spare rules conditioned on a proposed ray). *Under
$`\mathbb E_D`$ let $`i`$ be the label of the first slot. The rules
$`\mathcal R_{\rm dir}`$ and $`\mathcal R_{\rm ch}`$ report $`j\ne i`$
with probability $`4p_jx_{ij}`$ (the overlap of $`\psi_j`$ with the
first proposed ray). They give the remaining probability
$`1-\sum_{j\ne i}4p_jx_{ij}=4p_i`$ to an independent label drawn from
$`p`$ ($`\mathcal R_{\rm dir}`$), or to the fixed least-trace label
$`b`$ ($`\mathcal R_{\rm ch}`$). Then
``` math
\begin{aligned}
 \Gamma_{\rm dir}&=\frac{\rho-1/4}3+4k\sum_ip_i^2(s_i-1)+\frac43\sum_ip_i^2t_i,\\
 \Gamma_{\rm ch}&=\frac{\rho-1/4}3+4k\sum_ip_i^2(s_i-m)+\frac43\sum_ip_i^2a_{bi}.
\end{aligned}
```
If $`m_\ell\le m\le m_h`$ and $`\tau\ge0`$, then
``` math
\sum_ip_i^2a_{bi}\ge\frac{\tau m_\ell}4-\sum_ip_i(\tau-p_i)_+\big[(1-3\alpha)m_h-\alpha s_i\big].
```*

</div>

<div class="proof">

*Proof.* The probabilities are valid by
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(a):
$`\sum_{j\ne i}4p_jx_{ij}=1-4p_i\ge0`$. The reported label is
independent of $`Q`$ given $`i`$, and
$`\mathbb E_D[h_j(Q)\mid i]=\mathop{\mathrm{tr}}(A_j(I-P_i))/3-\alpha s_j=ks_j-a_{ji}/3`$.
For $`\mathcal R_{\rm dir}`$ the expected cost is
``` math
\sum_ip_i\Big[\sum_{j\ne i}4p_jx_{ij}\Big(ks_j-\frac{a_{ji}}3\Big)+4p_i\Big(k-\frac{t_i}3\Big)\Big]
 =k-4k\sum_ip_i^2(s_i-1)-\frac\rho3-\frac43\sum_ip_i^2t_i,
```
because
$`\sum_{i\ne j}p_ip_jx_{ij}s_j=\sum_jp_js_j(\tfrac14-p_j)=\tfrac14-\sum_jp_j^2s_j`$
and $`\sum_{i\ne j}p_ip_jx_{ij}a_{ji}=\rho/4`$. Subtract from
$`\mathbb E_D[\bar h(Q)]=v/4`$ and use $`v/4-k=-1/12`$. For
$`\mathcal R_{\rm ch}`$ replace $`k-t_i/3`$ by $`km-a_{bi}/3`$. For the
last bound, $`p_i\ge\tau-(\tau-p_i)_+`$,
$`\sum_ip_ia_{bi}=s_b/4=m/4\ge m_\ell/4`$, and
$`0\le a_{bi}\le(1-3\alpha)m_h-\alpha s_i`$: for $`i\ne b`$ by
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(d), and for $`i=b`$ because
$`(1-3\alpha)m_h-\alpha m\ge vm\ge0`$. ◻

</div>

#### Profile certificates

<div id="def:q4-profile" class="definition">

**Definition 73** (Ququart profile). A *profile* at $`v=3/5`$ consists
of rationals $`0<m_\ell\le m_h\le1`$; knots $`0=P_0<\dots<P_I=1/4`$ and
$`S_0<\dots<S_J`$ with $`S_0\le m_\ell`$ and $`S_J\ge7m_h`$; a node
value $`(A,B,C,D,\lambda)\in\mathbb{Q}^5`$ with $`\lambda\ge0`$ at each
node; moments $`\mu\le0`$ and $`\nu`$; $`\gamma\ge0`$;
$`\beta,\eta\ge0`$ with $`\beta+\eta\le1`$; a strategy in
$`\{\mathrm{prev},\mathrm{direct},\mathrm{cheap}\}`$; and two flags
*spread* and *eigen*. For the strategy cheap, $`\tau=1/16`$ is not
interior to any interval $`(P_a,P_{a+1})`$. On each cell the five
potentials are the bilinear interpolations of the node values. The cell
$`(a,b)`$ is *required* if
``` math
S_b\le\min\Big\{\frac{1+3v}{1-v+4vP_a},\;m_\ell+\frac{1-m_\ell}{P_a}\Big\}\quad\text{and}\quad S_{b+1}\ge\frac{1-v}{v(3-4P_a)},
```
with the second entry of the minimum omitted for $`P_a=0`$. A node is
*active* if it is a vertex of a required cell.

</div>

*Row polynomial.* With $`g=9\kappa/8`$ and $`\tau=1/16`$ put
``` math
\Gamma_{\rm row}(p,s)=\frac{\beta v(1-m_h)}4+\eta\cdot
 \begin{cases}
 3kp(s-1)&\text{(prev)},\\
 -\tfrac1{12}+4kp(s-1)&\text{(direct)},\\
 -\tfrac1{12}+4kp(s-m_h)+\tfrac43\Big[\tfrac{\tau m_\ell}4-(\tau-p)_+\big((1-3\alpha)m_h-\alpha s\big)\Big]&\text{(cheap)},
 \end{cases}
```
and
``` math
\begin{multline}
\label{eq:q4-row}
 \rho_4(p,s)=p\Big[\gamma\Big(1-\frac vK\Big)+(w_0-v)s+3vh_*sp^2+g\,\Gamma_{\rm row}(p,s)\\
 +3\Big(A(1-p)+B\big(\tfrac14-p\big)+\tfrac C4+D(1-ps)\Big)+\lambda\alpha s-\nu(s-1)-10^{-11}\Big]-\mu(1-16p).
\end{multline}
```
On each cell $`\rho_4`$ is a polynomial of degree at most $`3`$ in $`p`$
and at most $`2`$ in $`s`$; for the strategy cheap the factor
$`(\tau-p)_+`$ is affine on each cell because $`\tau`$ is not interior
to a cell.

*Pair function.* For two active nodes with coordinates $`(p,s)`$,
$`(u,t)`$ and values $`(A_1,B_1,C_1,D_1,\lambda_1)`$,
$`(A_2,B_2,C_2,D_2,\lambda_2)`$ put $`(\theta_1,\theta_2)=(\tfrac13,0)`$
for prev, $`(\tfrac49,\tfrac49)`$ for direct and $`(0,\tfrac49)`$ for
cheap, and
``` math
\begin{multline}
\label{eq:q4-pair}
 \Psi_4(x,y,z)=(su+tp)U+(sp+tu)V+sy\,(uY+pX)+tz\,(pY+uX)
 +g\eta\big[\theta_1(usy+ptz)+\theta_2x(sy+tz)\big]\\
 +\Big(\frac2{15}-\frac{16}{15}x\Big)(\lambda_2sy+\lambda_1tz)-\frac43\gamma x(sy+tz)
 -\big[A_1+A_2+(B_1+B_2)x+C_1y+C_2z+D_1t+D_2s\big],
\end{multline}
```
with $`U,V,Y,X`$ evaluated at $`x`$. For the node pair let
$`p_\ell,u_\ell`$ be the $`P`$ knots one step below the nodes (or
$`0`$), and $`s_\ell,s_h`$, $`t_\ell,t_h`$ the $`S`$ knots one step
below and above (clamped at the ends). Put
``` math
c_1=1-3\alpha-\frac{\alpha t_\ell}{s_h},\quad c_2=1-3\alpha-\frac{\alpha s_\ell}{t_h},\quad r=\min\Big(1,\frac{s_\ell}{t_h},\frac{t_\ell}{s_h}\Big),\quad x_{\max}=\min\Big\{1,\frac{(1-4p_\ell)(1-4u_\ell)}{16p_\ell u_\ell}\Big\}
```
($`x_{\max}=1`$ if $`p_\ell u_\ell=0`$), and, if *eigen* is set,
$`e_1=c_1^2/(c_1+c_2t_h/s_\ell)`$ and $`e_2=c_2^2/(c_2+c_1s_h/t_\ell)`$
(otherwise $`e_1=e_2=0`$; also $`e_k=0`$ if $`c_k=0`$). The polygon
$`\mathcal P(x)`$ is the set of $`(y,z)`$ with
``` math
\begin{gather*}
 0\le y\le\min(c_1-e_1x,1-x),\qquad0\le z\le\min(c_2-e_2x,1-x),\\
 \text{and, if \emph{spread} is set, }\ y+z\le(1+r)v\Big(\frac{41}{40}-\frac58x\Big)+(1-r)(1-x).
\end{gather*}
```
The node pair is *feasible* if $`\min(c_1,c_2)\ge0`$ and
$`p_\ell s_\ell+u_\ell t_\ell+(1-p_\ell-u_\ell)m_\ell\le1`$.

<div id="lem:q4-profile" class="lemma">

**Lemma 74** (What a ququart profile proves). *Let a profile satisfy the
following conditions.*

1.  *On every required cell the tensor Bernstein coefficients of
    $`\rho_4`$ of bidegree $`(3,2)`$ are nonnegative.*

2.  *For every unordered feasible pair of active nodes, possibly equal,
    and every $`x\in[0,x_{\max}]`$, $`\Psi_4(x,y,z)\ge0`$ at every
    vertex $`(y,z)`$ of $`\mathcal P(x)`$.*

*Then no contact system in strict failure at $`3/5`$ has normalized
minimum trace $`m\in[m_\ell,m_h]`$.*

</div>

<div class="proof">

*Proof.* Suppose such a system exists. Let $`\lambda_i\ge0`$ be the
interpolated value of $`\lambda`$ at $`(p_i,s_i)`$ in a required cell
containing it (see below). Combine three strategies.

1.  The strategy of
    Lemma <a href="#lem:q4-net" data-reference-type="ref"
    data-reference="lem:q4-net">70</a> whose spare rule is
    $`\mathcal R_b`$ with probability $`\beta`$, the rule
    $`\mathcal R_\eta`$ with probability $`\eta`$, and the fresh label
    otherwise; $`\mathcal R_\eta`$ is $`\mathcal R_{\min}`$ (prev),
    $`\mathcal R_{\rm dir}`$ (direct) or $`\mathcal R_{\rm ch}`$
    (cheap). Its saving is $`\beta\Gamma_b+\eta\Gamma_\eta`$.

2.  For each $`i`$, the planted strategy $`\mu_i`$ of
    Lemma <a href="#lem:transfer" data-reference-type="ref"
    data-reference="lem:transfer">64</a> with $`w=7/10`$
    (Corollary <a href="#cor:pivot" data-reference-type="ref"
    data-reference="cor:pivot">66</a>), with weight $`p_i\lambda_i`$.

3.  All planted strategies together with weights $`p_i\gamma/K`$.

In strict failure every strategy has negative expected surplus, so
``` math
\Phi:=\Sigma_{\rm net}+\sum_ip_i\lambda_iG_i+\frac\gamma K\sum_ip_iG_i\le0 .
```
The proof shows $`\Phi\ge10^{-11}`$.

*Lower bound for $`\Phi`$.* By
Remark <a href="#rem:transfer-match" data-reference-type="ref"
data-reference="rem:transfer-match">65</a>,
$`\frac\gamma K\sum_ip_iG_i=\gamma(1-\tfrac vK)-\gamma\rho`$ and
$`G_i=\alpha s_i+4\sum_jp_j(\tfrac1{10}-\tfrac45x_{ij})a_{ji}`$.
Lemma <a href="#lem:q4-spare" data-reference-type="ref"
data-reference="lem:q4-spare">71</a> gives $`\Gamma_b\ge v(1-m_h)/4`$
and, for prev, $`\Gamma_{\min}\ge3k\sum_ip_i^2(s_i-1)+\sum_ip_i^2t_i`$.
Lemma <a href="#lem:q4-conditional" data-reference-type="ref"
data-reference="lem:q4-conditional">72</a> gives $`\Gamma_{\rm dir}`$
exactly and, using $`4k\sum_ip_i^2(s_i-m)\ge4k\sum_ip_i^2(s_i-m_h)`$ and
the bound for $`\sum_ip_i^2a_{bi}`$ with $`\tau=1/16`$, a lower bound
for $`\Gamma_{\rm ch}`$. Collect every term of $`\Phi`$ (with these
bounds) that involves one label into a row term and every term that
involves two labels into a pair term. The pair terms are, for an
unordered pair $`\{i,j\}`$ and after division by $`3p_ip_j`$:
$`p_jH_{ij}+p_iH_{ji}`$
(Lemma <a href="#lem:q4-net" data-reference-type="ref"
data-reference="lem:q4-net">70</a>);
$`\tfrac43(\tfrac1{10}-\tfrac45x_{ij})(\lambda_ja_{ij}+\lambda_ia_{ji})`$
from the planted strategies; $`-\tfrac43\gamma x_{ij}(a_{ij}+a_{ji})`$
from $`\rho=4\sum_{i<j}p_ip_jx_{ij}(a_{ij}+a_{ji})`$; and $`g\eta`$
times $`\tfrac13(p_ja_{ij}+p_ia_{ji})`$ (prev, from $`\sum_ip_i^2t_i`$),
or $`\tfrac49(p_ja_{ij}+p_ia_{ji})+\tfrac49x_{ij}(a_{ij}+a_{ji})`$
(direct, from $`\tfrac43\sum_ip_i^2t_i`$ and $`\rho/3`$), or
$`\tfrac49x_{ij}(a_{ij}+a_{ji})`$ (cheap). With
$`(p,s,u,t)=(p_i,s_i,p_j,s_j)`$, $`y=a_{ij}/s_i`$ and $`z=a_{ji}/s_j`$
these are the first two lines of
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a>. Add and subtract the
potentials. Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(f) gives
``` math
\sum_{i<j}p_ip_j\big[A_i+A_j+(B_i+B_j)x_{ij}+C_iy_{ij}+C_jz_{ij}+D_is_j+D_js_i\big]
 =\sum_ip_i\Big[A_i(1-p_i)+B_i\big(\tfrac14-p_i\big)+\tfrac{C_i}4+D_i(1-p_is_i)\Big].
```
The row terms are $`p_i`$ times $`\gamma(1-v/K)`$, $`(w_0-v)s_i`$,
$`3vh_*s_ip_i^2`$, $`g\Gamma_{\rm row}(p_i,s_i)`$ and
$`\lambda_i\alpha s_i`$, because $`\sum_ip_i=\sum_ip_is_i=1`$. Hence
``` math
\Phi\ge\sum_i\Big[\rho_4(p_i,s_i)+\mu(1-16p_i)+\nu p_i(s_i-1)+10^{-11}p_i\Big]+3\sum_{i<j}p_ip_j\Psi_4^{\rm act}(x_{ij},y_{ij},z_{ij}),
```
where $`\Psi_4^{\rm act}`$ is
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> with the actual coordinates
and interpolated potentials. Since $`\sum_ip_i(s_i-1)=0`$ and
$`\sum_i\mu(1-16p_i)=\mu(n-16)\ge0`$, it suffices to show
$`\rho_4(p_i,s_i)\ge0`$ and $`\Psi_4^{\rm act}\ge0`$.

*Rows.* As in the proof of
Lemma <a href="#lem:q3-band" data-reference-type="ref"
data-reference="lem:q3-band">58</a>,
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(d),(e) and the monotonicity of the
three bounds in $`p`$ place every $`(p_i,s_i)`$ in a required cell,
because $`S_0\le m_\ell\le m\le s_i<7m\le S_J`$. Condition (R4) and
Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a> give $`\rho_4(p_i,s_i)\ge0`$.

*Pairs.* Fix $`i\ne j`$ with cells $`c(i)`$ and $`c(j)`$. For fixed
$`(x,y,z)`$ the function $`\Psi_4^{\rm act}`$ is affine in each of
$`p_i,s_i,p_j,s_j`$ separately: every term is a product of at most one
coordinate of each label and of interpolants that are bilinear in the
coordinates of one label. Hence $`\Psi_4^{\rm act}`$ is a convex
combination of the values of
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> at the $`16`$ pairs of
vertices of $`c(i)\times c(j)`$, at the same $`(x,y,z)`$. Fix such a
vertex pair. Every cell incident to a node lies within one knot step, so
$`p_\ell\le p_i`$, $`s_\ell\le s_i\le s_h`$, $`u_\ell\le p_j`$ and
$`t_\ell\le s_j\le t_h`$.
Lemma <a href="#lem:q4-caps" data-reference-type="ref"
data-reference="lem:q4-caps">63</a> applies with $`c_1,c_2`$,
$`\zeta_1=t_h/s_\ell`$, $`\zeta_2=s_h/t_\ell`$ and $`r`$: (C1) gives
$`0\le y\le\min(c_1,1-x)`$ and $`0\le z\le\min(c_2,1-x)`$; (C3$`'`$)
gives the eigenvalue sides; (C2$`'`$) gives the spread side.
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(c) and the decrease of $`(1-4p)/p`$
give $`x\le x_{\max}`$. The vertex pair is feasible: $`c_1>y\ge0`$ and
$`c_2>z\ge0`$ by (C1), and $`ps+ut+(1-p-u)m_\ell`$ increases in each
coordinate when $`s,t\ge m_\ell`$, so its value at the vertex pair is at
most $`p_is_i+p_js_j+(1-p_i-p_j)m\le1`$. So $`(y,z)\in\mathcal P(x)`$.
For fixed $`x`$, <a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> is affine in $`(y,z)`$, so
its minimum over the compact polygon $`\mathcal P(x)`$ is attained at a
vertex. Exchanging the two nodes together with $`y`$ and $`z`$ leaves
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> and $`\mathcal P(x)`$
unchanged (it swaps $`c_1,e_1`$ with $`c_2,e_2`$), so the unordered
pairs of (P4) cover every ordered vertex pair. Condition (P4) gives
$`\Psi_4^{\rm act}\ge0`$.

Therefore $`\Phi\ge10^{-11}>0`$, a contradiction. ◻

</div>

<div id="rem:q4-checks" class="remark">

*Remark 75* (How the verifier checks (R4) and (P4)). The function of
evaluates $`\rho_4`$ exactly at the $`4\times3`$ points
$`\big(P_a+\tfrac l3(P_{a+1}-P_a),S_b+\tfrac{l'}2(S_{b+1}-S_b)\big)`$
and applies the inverse Bernstein collocation matrices ( , ); it raises
an error on a negative coefficient. The function enumerates, for each
feasible node pair, the candidate vertices of $`\mathcal P(x)`$ as pairs
of affine functions of $`x`$: all pairs formed from
$`\{0,\,c_1-e_1x,\,1-x\}`$ and $`\{0,\,c_2-e_2x,\,1-x\}`$, and, with
*spread*, the intersections of the spread side with each of these lines.
Every vertex of $`\mathcal P(x)`$ is the intersection of two of its
sides with independent normals, so it is a candidate. For each candidate
the function computes the exact closed interval of $`x\in[0,x_{\max}]`$
on which the candidate satisfies all sides. On that interval
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> at the candidate is a
polynomial of degree at most $`3`$ in $`x`$ (the quadratics $`U,V,Y,X`$
times affine functions), and proves its nonnegativity
(Lemma <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>). The function also checks
$`0<v\le3/5`$, $`m_\ell\le m_h\le1`$, $`P_0=0`$, $`P_I=1/4`$,
$`S_0\le m_\ell`$, $`S_J\ge7m_h`$, strictly increasing knots,
$`\lambda\ge0`$ at every node, $`\mu\le0`$, $`\gamma\ge0`$,
$`\beta,\eta\ge0`$, $`\beta+\eta\le1`$, $`0\le\omega\le1`$, and the
position of $`\tau`$ for cheap. All archived profiles have $`v=3/5`$ and
$`\omega=0`$; the optional $`\omega`$ term of is therefore inactive and
not used in this paper.

</div>

#### The sixteen profiles

<div id="prop:q4-profiles" class="proposition">

**Proposition 76** (The sixteen ququart profiles). *The sixteen profiles
of Table <a href="#tab:ququart35-profiles" data-reference-type="ref"
data-reference="tab:ququart35-profiles">7</a> satisfy the conditions of
Definition <a href="#def:q4-profile" data-reference-type="ref"
data-reference="def:q4-profile">73</a>, (R4) and (P4). Their intervals,
in increasing order, are
``` math
\begin{gathered}
 [\tfrac{43}{100},\tfrac{51}{100}],\ [\tfrac12,\tfrac{61}{100}],\ [\tfrac{59}{100},\tfrac{69}{100}],\ [\tfrac{17}{25},\tfrac{37}{50}],\ [\tfrac{147}{200},\tfrac{153}{200}],\ [\tfrac{19}{25},\tfrac{39}{50}],\ [\tfrac{77}{100},\tfrac{161}{200}],\ [\tfrac{401}{500},\tfrac{823}{1000}],\\
 [\tfrac{41}{50},\tfrac{21}{25}],\ [\tfrac{419}{500},\tfrac{43}{50}],\ [\tfrac{107}{125},\tfrac{439}{500}],\ [\tfrac78,\tfrac{179}{200}],\ [\tfrac{891}{1000},\tfrac{911}{1000}],\ [\tfrac{227}{250},\tfrac{929}{1000}],\ [\tfrac{927}{1000},\tfrac{947}{1000}],\ [\tfrac{47}{50},1].
\end{gathered}
```
Each left end is at most the right end of its predecessor; in
thousandths the consecutive pairs are $`500\le510`$, $`590\le610`$,
$`680\le690`$, $`735\le740`$, $`760\le765`$, $`770\le780`$,
$`802\le805`$, $`820\le823`$, $`838\le840`$, $`856\le860`$,
$`875\le878`$, $`891\le895`$, $`908\le911`$, $`927\le929`$ and
$`940\le947`$. Their union is $`[43/100,1]`$.*

</div>

*Status:* computer-assisted (exact). The verifier prints, for each
profile, the number of required cells and of univariate pair
polynomials. The script recomputes both numbers from the JSON data alone
(it does not call the verifier) and obtains the same sixteen pairs of
values. The required cells number $`661`$ in total
($`48+47+45+42+39+38+32+34+34+32+58+55+51+47+42+17`$ in the order
above), and the pair polynomials number $`241715`$.
Table <a href="#tab:ququart35-parameters" data-reference-type="ref"
data-reference="tab:ququart35-parameters">8</a> lists the scalar
parameters. The profiles on $`[43/100,69/100]`$ use the strategy prev
with $`\beta=1`$, $`\eta=0`$, all $`\lambda=0`$ and $`\gamma>0`$; they
use the planted strategies only through $`\gamma`$. The profiles on
$`[17/25,39/50]`$ use $`\gamma=0`$ and $`\lambda=0`$; they do not use
Lemma <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a>. The remaining ten profiles use the
strategies cheap or direct, the spread and eigen caps, and positive
$`\lambda`$ at almost every node.
Table <a href="#tab:ququart35-grids" data-reference-type="ref"
data-reference="tab:ququart35-grids">9</a> lists all knots. All sixteen
archive members are byte-identical to the files of the same name in ;
that directory holds eight further files that are not part of the
certificate
(Section <a href="#sec:ququart-replay" data-reference-type="ref"
data-reference="sec:ququart-replay">8.12</a>).

| \# | file | SHA-256 | $`[m_\ell,m_h]`$ | $`|P|\times|S|`$ | nodes | cells | active | pairs / polys |
|---:|:---|:---|:--:|:--:|:--:|:--:|:--:|:--:|
| Q1 |  |  | $`[43/100,\,51/100]`$ | $`9\times7`$ | 63 | 48 | 63 | 1990 / 14812 |
| Q2 |  |  | $`[1/2,\,61/100]`$ | $`9\times7`$ | 62 | 47 | 62 | 1894 / 14237 |
| Q3 |  |  | $`[59/100,\,69/100]`$ | $`9\times7`$ | 60 | 45 | 60 | 1738 / 13188 |
| Q4 |  |  | $`[17/25,\,37/50]`$ | $`9\times7`$ | 57 | 42 | 57 | 1550 / 11870 |
| Q5 |  |  | $`[147/200,\,153/200]`$ | $`9\times7`$ | 54 | 39 | 54 | 1397 / 10772 |
| Q6 |  |  | $`[19/25,\,39/50]`$ | $`9\times7`$ | 53 | 38 | 53 | 1335 / 10316 |
| Q7 |  |  | $`[77/100,\,161/200]`$ | $`9\times6`$ | 46 | 32 | 46 | 1004 / 9791 |
| Q8 |  |  | $`[401/500,\,823/1000]`$ | $`9\times7`$ | 49 | 34 | 49 | 1162 / 11591 |
| Q9 |  |  | $`[41/50,\,21/25]`$ | $`9\times7`$ | 49 | 34 | 49 | 1136 / 11344 |
| Q10 |  |  | $`[419/500,\,43/50]`$ | $`9\times7`$ | 47 | 32 | 47 | 1054 / 10574 |
| Q11 |  |  | $`[107/125,\,439/500]`$ | $`13\times9`$ | 79 | 58 | 79 | 2876 / 28330 |
| Q12 |  |  | $`[7/8,\,179/200]`$ | $`13\times9`$ | 76 | 55 | 76 | 2645 / 26181 |
| Q13 |  |  | $`[891/1000,\,911/1000]`$ | $`13\times9`$ | 72 | 51 | 72 | 2401 / 23835 |
| Q14 |  |  | $`[227/250,\,929/1000]`$ | $`13\times9`$ | 68 | 47 | 68 | 2150 / 21390 |
| Q15 |  |  | $`[927/1000,\,947/1000]`$ | $`13\times9`$ | 63 | 42 | 63 | 1863 / 18589 |
| Q16 |  |  | $`[47/50,\,1]`$ | $`9\times6`$ | 31 | 17 | 31 | 486 / 4895 |
|  | total |  |  |  | 929 | 661 |  | 26681 / 241715 |

The sixteen ququart profiles at $`v=3/5`$ (archive , members ). Columns:
index; file; first 16 hex digits of the SHA-256 of the member; certified
interval $`[m_\ell,m_h]`$ of the normalized minimum trace; grid sizes
$`|P|\times|S|`$; stored nodes; cells required by
Definition <a href="#def:q4-profile" data-reference-type="ref"
data-reference="def:q4-profile">73</a>; active nodes (vertices of
required cells); node pairs that are feasible in the sense of
Definition <a href="#def:q4-profile" data-reference-type="ref"
data-reference="def:q4-profile">73</a>; univariate pair polynomials
(polygon vertices with nonempty domain). All counts are recomputed from
the JSON data by . The cells sum to 661. {#tab:ququart35-profiles}

| \# | strategy | $`\beta`$ | $`\eta`$ | $`\gamma`$ ( ) | $`\mu`$ | $`\nu`$ | $`\min\lambda`$ | checks | $`L`$ |
|---:|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| Q1 | prev | $`1`$ | $`0`$ | $`0.0399868258`$ | $`-0.0013288837`$ | $`-1.7774733798`$ | $`0`$ | R,P | 10000000000 |
| Q2 | prev | $`1`$ | $`0`$ | $`0.0138097189`$ | $`-0.001298632`$ | $`-1.4875748598`$ | $`0`$ | R,P | 10000000000 |
| Q3 | prev | $`1`$ | $`0`$ | $`0.0001281484`$ | $`-0.0014350928`$ | $`-1.314866412`$ | $`0`$ | R,P | 10000000000 |
| Q4 | prev | $`1`$ | $`0`$ | $`0`$ | $`-0.0017078005`$ | $`-1.2319458086`$ | $`0`$ | R,P | 10000000000 |
| Q5 | prev | $`1`$ | $`0`$ | $`0`$ | $`-0.0018652365`$ | $`-1.1950876746`$ | $`0`$ | R,P | 10000000000 |
| Q6 | prev | $`1`$ | $`0`$ | $`0`$ | $`-0.0016928922`$ | $`-1.1629199749`$ | $`0`$ | R,P | 10000000000 |
| Q7 | cheap | $`0.4`$ | $`0.6`$ | $`0`$ | $`-0.0021993717`$ | $`-1.6564052508`$ | $`0.1032462816`$ | R,P,T,E | 5000000000 |
| Q8 | cheap | $`0.37`$ | $`0.63`$ | $`0`$ | $`-0.0028046111`$ | $`-1.9159339946`$ | $`0.1114495833`$ | R,P,T,E | 10000000000 |
| Q9 | cheap | $`0.33`$ | $`0.67`$ | $`0`$ | $`-0.0025413885`$ | $`-1.9986821764`$ | $`0.1288503751`$ | R,P,T,E | 10000000000 |
| Q10 | cheap | $`0.29`$ | $`0.71`$ | $`0`$ | $`-0.002446587`$ | $`-1.9138150813`$ | $`0`$ | R,P,T,E | 10000000000 |
| Q11 | cheap | $`0.16`$ | $`0.84`$ | $`0`$ | $`-0.002426516`$ | $`-2.0635261609`$ | $`0.1572116853`$ | R,P,T,E | 30000000000 |
| Q12 | cheap | $`0.12`$ | $`0.88`$ | $`0`$ | $`-0.0025070127`$ | $`-2.0404087576`$ | $`0.1706241249`$ | R,P,T,E | 30000000000 |
| Q13 | cheap | $`0.09`$ | $`0.91`$ | $`0`$ | $`-0.0025819938`$ | $`-2.0215171292`$ | $`0.1707731791`$ | R,P,T,E | 30000000000 |
| Q14 | cheap | $`0.05`$ | $`0.95`$ | $`0`$ | $`-0.0026971603`$ | $`-1.9950381499`$ | $`0.1843380729`$ | R,P,T,E | 30000000000 |
| Q15 | cheap | $`0.02`$ | $`0.98`$ | $`0`$ | $`-0.0027891651`$ | $`-1.9783043696`$ | $`0.1954123633`$ | R,P,T,E | 30000000000 |
| Q16 | direct | $`0`$ | $`1`$ | $`0`$ | $`-0.0028667655`$ | $`0.1904386873`$ | $`0`$ | R,P,T,E | 10000000000 |

Scalar parameters of the ququart profiles. All values are exact;
decimals are exact decimal fractions. $`\mu,\nu`$ are the stored moments
divided by the scale $`10^{10}`$; the node values $`(A,B,C,D,\lambda)`$
are integers divided by $`10^{10}`$ and are given losslessly by the
archive member named in
Table <a href="#tab:ququart35-profiles" data-reference-type="ref"
data-reference="tab:ququart35-profiles">7</a>. Strategy: *prev* uses the
adaptive spare bounds of
Lemma <a href="#lem:q4-spare" data-reference-type="ref"
data-reference="lem:q4-spare">71</a>; *cheap* and *direct* use
Lemma <a href="#lem:q4-conditional" data-reference-type="ref"
data-reference="lem:q4-conditional">72</a>. Checks: R = row inequality
<a href="#eq:q4-row" data-reference-type="eqref"
data-reference="eq:q4-row">[eq:q4-row]</a> in tensor Bernstein form of
bidegree $`(3,2)`$ on every required cell; P = pair inequality
<a href="#eq:q4-pair" data-reference-type="eqref"
data-reference="eq:q4-pair">[eq:q4-pair]</a> on every vertex of the
polygon cut out by $`y,z\ge0`$, $`y,z\le1-x`$, the binary caps (C1) and
$`x\le x_{\max}`$; T = spread cap (C2’) with the tangent at
$`\sqrt{1-x}=4/5`$; E = affine eigenvalue cap (C3’); all univariate pair
checks are cubic Bernstein checks with bisection. Signs verified by the
script: $`\mu\le0`$, $`\lambda\ge0`$ at every node, $`\gamma\ge0`$,
$`\beta,\eta\ge0`$, $`\beta+\eta\le1`$; $`\omega=0`$ in every profile.
$`L`$ is the least common denominator of the $`P`$ and $`S`$ knots.
{#tab:ququart35-parameters}

| \# | $`P`$ knots | $`S`$ knots |
|---:|:---|:---|
| Q1 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 43/100, 6118830399/10000000000, 4353498309/5000000000, 6194957627/5000000000, 17630648861/10000000000, 6272031989/2500000000, 357/100 |
| Q2 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 1/2, 7148468089/10000000000, 10220119203/10000000000, 3652909799/2500000000, 20890167303/10000000000, 14933269433/5000000000, 427/100 |
| Q3 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 59/100, 4187979391/5000000000, 5945481823/5000000000, 16881054469/10000000000, 23965257021/10000000000, 34022373729/10000000000, 483/100 |
| Q4 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 17/25, 4769238687/5000000000, 1672473357/1250000000, 18768057971/10000000000, 2632627887/1000000000, 9232081447/2500000000, 259/50 |
| Q5 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 147/200, 63960627/62500000, 14248792141/10000000000, 19839165809/10000000000, 13811433843/5000000000, 19230214277/5000000000, 1071/200 |
| Q6 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 19/25, 5278535399/5000000000, 2932940627/2000000000, 10185283501/5000000000, 2829651553/1000000000, 19653178801/5000000000, 273/50 |
| Q7 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 77/100, 5732464429/5000000000, 8535363229/5000000000, 6354372221/2500000000, 1892270791/500000000, 1127/200 |
| Q8 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 401/500, 2785062601/2500000000, 15474461231/10000000000, 21494934287/10000000000, 14928862243/5000000000, 41474130583/10000000000, 5761/1000 |
| Q9 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 41/50, 11386959203/10000000000, 316250829/200000000, 10979070999/5000000000, 15246126043/5000000000, 42343174451/10000000000, 147/25 |
| Q10 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 419/500, 5820220457/5000000000, 646777397/400000000, 22460543181/10000000000, 31199358687/10000000000, 1733528837/400000000, 301/50 |
| Q11 | 0, 1/48, 1/24, 1/16, 1/12, 5/48, 1/8, 7/48, 1/6, 3/16, 5/24, 11/48, 1/4 | 107/125, 10951878411/10000000000, 14012107563/10000000000, 1120465087/625000000, 4587363513/2000000000, 5869187783/2000000000, 37545929307/10000000000, 6004650301/1250000000, 3073/500 |
| Q12 | 0, 1/48, 1/24, 1/16, 1/12, 5/48, 1/8, 7/48, 1/6, 3/16, 5/24, 11/48, 1/4 | 7/8, 11191084651/10000000000, 1431318579/1000000000, 4576573537/2500000000, 585335107/250000000, 2994530163/1000000000, 38299474907/10000000000, 48984304659/10000000000, 1253/200 |
| Q13 | 0, 1/48, 1/24, 1/16, 1/12, 5/48, 1/8, 7/48, 1/6, 3/16, 5/24, 11/48, 1/4 | 891/1000, 2279029983/2000000000, 2914690047/2000000000, 9319116173/5000000000, 23836751037/10000000000, 15242612321/5000000000, 7797614029/2000000000, 24931251639/5000000000, 6377/1000 |
| Q14 | 0, 1/48, 1/24, 1/16, 1/12, 5/48, 1/8, 7/48, 1/6, 3/16, 5/24, 11/48, 1/4 | 227/250, 5806766211/5000000000, 742698983/500000000, 18998587487/10000000000, 24299637857/10000000000, 31079805297/10000000000, 39751798071/10000000000, 10168695941/2000000000, 6503/1000 |
| Q15 | 0, 1/48, 1/24, 1/16, 1/12, 5/48, 1/8, 7/48, 1/6, 3/16, 5/24, 11/48, 1/4 | 927/1000, 11854296067/10000000000, 3031808743/2000000000, 9692545431/5000000000, 6197319481/2500000000, 31700047443/10000000000, 40537405363/10000000000, 51838447137/10000000000, 6629/1000 |
| Q16 | 0, 1/32, 1/16, 3/32, 1/8, 5/32, 3/16, 7/32, 1/4 | 47/50, 2809000953/2000000000, 1311583503/625000000, 31355228169/10000000000, 11712349177/2500000000, 7 |

Knot grids of the ququart profiles (exact). Every $`P`$ grid starts at
$`0`$ and ends at $`1/4`$; every $`S`$ grid starts at or below
$`m_\ell`$ and ends at or above $`7m_h`$
(Definition <a href="#def:q4-profile" data-reference-type="ref"
data-reference="def:q4-profile">73</a>). {#tab:ququart35-grids}

#### Worked example: one cell and one node pair of a ququart profile

The script (section \[4\] of its output, log ) recomputes one row cell
and one node pair of the profile without the verifier code. The profile
has $`[m_\ell,m_h]=[47/50,1]`$, strategy direct, $`\beta=0`$,
$`\eta=1`$, $`\gamma=0`$, $`\mu=-5733531/\allowbreak 2000000000`$ and
$`\nu=1904386873/10^{10}`$. Its seventeen required cells $`(a,b)`$ are
$`(0,0)`$ to $`(0,4)`$, $`(1,0)`$ to $`(1,2)`$, $`(2,0)`$, $`(2,1)`$,
$`(3,0)`$, $`(3,1)`$, $`(4,0)`$, $`(4,1)`$, $`(5,0)`$, $`(6,0)`$ and
$`(7,0)`$.

*Row cell.* The least Bernstein coefficient occurs on the cell
$`(0,4)`$, where $`0\le p\le1/32`$ and $`S_4\le s\le S_5`$ with
$`S_4=\tfrac{11712349177}{2500000000}`$ and $`S_5=7`$. The node values
$`(A,B,C,D,\lambda)`$ are
``` math
\begin{align*}
 (0,4)&:\ \big(\tfrac{9807259703}{5\cdot10^9},\,-2,\,\tfrac{1568985141}{5\cdot10^9},\,-2,\,\tfrac{7858270603}{1.25\cdot10^9}\big), &
 (0,5)&:\ \big(-\tfrac{32979061}{10^{10}},\,-2,\,2,\,-2,\,\tfrac{26547854221}{2.5\cdot10^9}\big),\\
 (1,4)&:\ \big(\tfrac{16955843429}{10^{10}},\,-2,\,\tfrac{7057606287}{10^{10}},\,-2,\,\tfrac{34793839913}{5\cdot10^9}\big), &
 (1,5)&:\ \big(-\tfrac{6783501677}{10^{10}},\,-2,\,2,\,-2,\,\tfrac{55679965299}{5\cdot10^9}\big).
\end{align*}
```
With strategy direct, $`\Gamma_{\rm row}=-\tfrac1{12}+4kp(s-1)`$. The
tensor Bernstein coefficients $`\beta_{lm}`$ ($`l=0,\dots,3`$ in $`p`$,
$`m=0,1,2`$ in $`s`$) of $`\rho_4`$ on this cell are
``` math
\begin{align*}
 \beta_{00}&=\beta_{01}=\beta_{02}=\tfrac{5733531}{2000000000},\\
 \beta_{10}&=\tfrac{1402285401005633289607}{160000000000000000000000},\quad \beta_{11}=\tfrac{1491327034570961221}{960000000000000000000000},\quad \beta_{12}=\tfrac{323865495541}{192000000000000},\\
 \beta_{20}&=\tfrac{21712840601194878457319}{960000000000000000000000},\quad \beta_{21}=\tfrac{2015272946463843227879}{1920000000000000000000000},\quad \beta_{22}=\tfrac{804703281}{256000000000000},\\
 \beta_{30}&=\tfrac{4643517965373734026025899}{102400000000000000000000000},\quad \beta_{31}=\tfrac{1549437401445665753469099}{204800000000000000000000000},\\
 \beta_{32}&=\tfrac{195366411509}{40960000000000000}.
\end{align*}
```
The row $`l=0`$ equals $`\rho_4(0,s)=-\mu`$. All twelve coefficients are
positive; the least is $`\beta_{11}\approx1.5535\times10^{-6}`$.

*Node pair.* Take the active nodes $`(1,1)`$ and $`(2,0)`$:
$`(p,s)=(1/32,\,2809000953/\allowbreak 2000000000)`$ and
$`(u,t)=(1/16,\,47/50)`$. Then
``` math
c_1=\tfrac{8593584521}{13115835030},\quad c_2=\tfrac{17783006671}{28090009530},\quad r=\tfrac{587500000}{1311583503},\quad x_{\max}=1,
```
and $`e_1,e_2`$ are the exact fractions printed by the script
($`e_1\approx0.26812`$, $`e_2\approx0.19123`$). The polygon has eleven
candidate vertices with a nonempty $`x`$-interval. At the vertex
$`y=z=1-x`$ the spread side requires
$`(1+r)(1-x)\le(1+r)\tfrac35(\tfrac{41}{40}-\tfrac58x)`$, that is
$`x\ge77/125`$, independently of $`r`$; the other sides hold there. On
$`[77/125,1]`$ the pair function is the cubic
``` math
\begin{multline*}
 -\tfrac{10552005333044195011181}{2560000000000000000000000}+\tfrac{131972160544211402469869}{2560000000000000000000000}x\\
 -\tfrac{28504062450363212902227}{160000000000000000000000}x^2+\tfrac{6040564227874776154119}{32000000000000000000000}x^3,
\end{multline*}
```
whose Bernstein coefficients on $`[77/125,1]`$ are
``` math
\begin{gather*}
 \tfrac{259822504922422952227665477}{62500000000000000000000000000},\quad
 \tfrac{12709630288400959308437147}{1250000000000000000000000000},\\
 \tfrac{98272444378208485045967}{4000000000000000000000000},\quad
 \tfrac{1160939798713577291817}{20000000000000000000000},
\end{gather*}
```
all positive. All eleven vertex cubics of this node pair are nonnegative
on their intervals; one of them needs one bisection. The script prints
every vertex, interval, cubic and Bernstein coefficient exactly.

#### Proof of Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>

Suppose $`D_{3/5}(E)\notin\mathrm{Sim}_4(\Omega)`$ for some finite
measurement $`E`$.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a contact system of
size $`n\le16`$ with linearly independent rays and normalized costs, in
strict failure at $`3/5`$.
Lemma <a href="#lem:zero-cost" data-reference-type="ref"
data-reference="lem:zero-cost">17</a> gives $`m>0`$, and
$`m\le\sum_ip_is_i=1`$.
Lemma <a href="#lem:q4-small" data-reference-type="ref"
data-reference="lem:q4-small">67</a> excludes $`m\le43/100`$.
Proposition <a href="#prop:q4-profiles" data-reference-type="ref"
data-reference="prop:q4-profiles">76</a> and
Lemma <a href="#lem:q4-profile" data-reference-type="ref"
data-reference="lem:q4-profile">74</a> exclude every $`m\in[43/100,1]`$,
including both endpoints; the planted strategies used there rest on
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>. No value of $`m`$ remains, which
contradicts strict failure.
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a> gives
$`D_{3/5}(E)\in\mathrm{Sim}_4(\Omega)`$ for every finite measurement. ◻

The verifier performs the same interval assembly: it starts from the
band $`[0,43/100]`$ of , adds the sixteen profile intervals in
increasing order, requires every left end to be at most the current
right end, and asserts that the final right end is at least $`1`$.

#### Restricted and superseded ququart results

The note (SHA-256 prefix ) and its verifier (SHA-256 prefix ; data ,
prefix ; entry point identical to , prefix ) prove ququart bounds that
do not use the transfer lemma. They are stated here with their exact
hypotheses. Only
Theorem <a href="#thm:ququart-real-61" data-reference-type="ref"
data-reference="thm:ququart-real-61">78</a> and
Proposition <a href="#prop:q4-outcome-count" data-reference-type="ref"
data-reference="prop:q4-outcome-count">79</a> go beyond
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>; the unrestricted statements at
$`59/100`$ and $`5669/10000`$ are superseded by
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a> and
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>.

<div id="prop:q4-spare-family" class="proposition">

**Proposition 77** (Spare-label certificates for few contacts). *Let
$`(N,v_N)`$ be one of the pairs $`(6,\tfrac{131}{200})`$,
$`(8,\tfrac58)`$, $`(10,\tfrac{61}{100})`$, $`(12,\tfrac35)`$ and
$`(16,\tfrac{59}{100})`$. Every ququart contact system of size
$`n\le N`$ with normalized costs has a labelled basis with nonnegative
surplus at visibility $`v_N`$.*

</div>

*Status:* computer-assisted (exact); verifier , function ; it checks
$`830`$, $`957`$, $`1139`$, $`1224`$ and $`1344`$ collision intervals
and $`240`$ cubics for each $`N`$.

<div class="proof">

*Proof.* Fix $`(N,v)=(N,v_N)`$, $`\alpha=(1-v)/4`$,
$`k=\tfrac13-\alpha`$, $`R=1/\alpha-3`$, and suppose a contact system
with $`n\le N`$ is in strict failure at $`v`$. Then $`m\in[1/R,1]`$ by
Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(d). The data of under the key $`N`$
are a policy $`(a_0,b_0,c_0,e_0)`$ and, for each of ten equal intervals
of $`m`$ covering $`[1/R,1]`$, rationals
$`(T_0,T_1,T_2,\beta,\eta,\chi)`$ with $`\beta,\eta\ge0`$ and
$`0\le\chi\le1`$ (all integers divided by $`10^9`$).

*Repeated draws.* On a draw with singleton $`a`$ and repeated $`b`$
($`x=x_{ab}`$, $`r=s_a/s_b\in[1/R,R]`$,
$`z_a=a_{ab}/((1-x)s_a)\in[0,1]`$, $`z_b=a_{ba}/((1-x)s_b)\in[0,1]`$)
two recoveries are available. The first removes the constant branches
$`u_0I`$ from the singleton effect and $`(m_0+j_0x)I`$ from the repeated
effect; this is valid because verifies $`F\succeq u_0I`$ and
$`3hI-F\succeq(m_0+j_0x)I`$ for all $`x\in[0,1]`$ (degree-six univariate
Bernstein tests of the diagonal entries and of the $`2\times2`$ minor in
the basis of Lemma <a href="#lem:star4" data-reference-type="ref"
data-reference="lem:star4">69</a>(iv)), and the residual binary
measurement has commuting effects. Its gain divided by $`s_b`$ is
$`v(u_0r+m_0+j_0x)`$. The second removes the whole branch; by the proof
of Lemma <a href="#lem:q4-net" data-reference-type="ref"
data-reference="lem:q4-net">70</a> its gain divided by $`s_b`$ is
$`r[U+z_a(d_a-d_1)]+V+z_b(d_1-d_2)`$. The function subdivides $`[0,1]`$
dyadically and, on each interval, finds a fixed mixing weight
$`\lambda\in[0,1]`$ such that
$`\lambda\cdot(\text{second})+(1-\lambda)\cdot(\text{first})-\big(a_0r+b_0+c_0x+e_0z_b(1-x)\big)`$
has nonnegative degree-four Bernstein coefficients in $`x`$ at all eight
corners $`r\in\{1/R,R\}`$, $`z_a,z_b\in\{0,1\}`$. The difference is
affine in each of $`r,z_a,z_b`$, so the corners suffice. Summing the
bound with masses $`3p_b^2p_a`$ over $`a\ne b`$
(Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(a),(b)) and adding the all-equal
draws gives a collision gain of at least $`\sum_bC(p_b,s_b)`$ with
``` math
C(p,s)=3a_0p^2+s\Big\{\big[3b_0+\tfrac34(c_0+e_0)\big]p^2+3\big(vh_*-a_0-b_0-c_0\big)p^3\Big\}.
```
Using only the first recovery gives $`\sum_bC_0(p_b,s_b)`$ with
$`C_0(p,s)=3vu_0p^2+vs\big(3(h_*-m_0-j_0-u_0)p^3+3(m_0+\tfrac{j_0}4)p^2\big)`$.
The weight $`\chi`$ mixes the two strategies.

*Spare column.* Use the rule $`\mathcal R_{\min}`$.
Lemma <a href="#lem:q4-spare" data-reference-type="ref"
data-reference="lem:q4-spare">71</a> gives
$`\Gamma_{\min}=\sum_ip_i\xi_i`$, $`\Gamma_{\min}\ge v(1-m)/4`$ and
<a href="#eq:q4-S2" data-reference-type="eqref"
data-reference="eq:q4-S2">[eq:q4-S2]</a>. Hence
$`\Gamma_{\min}\ge(1-\beta-\eta)\sum_ip_i\xi_i+\beta v(1-m)/4+3\eta\sum_ip_i^2[k(s_i-1)+t_i/3+\xi_i]`$
for all $`\beta,\eta\ge0`$; the first term is an identity, so
$`1-\beta-\eta`$ may be negative.

*Slots.* Pad the labels with zero-weight dummies to $`N`$ slots. The
surplus of the mixed strategy is at least the sum over slots of
``` math
\begin{multline*}
 \frac{w_0-v}N+(1-\chi)C_0(p,s)+\chi C(p,s)+g\Big[(1-\beta-\eta)p\xi+\frac{\beta v(1-m)}{4N}+\eta p^2\big(3k(s-1)+t+3\xi\big)\Big]\\
 -T_0\Big(p-\frac1N\Big)-T_1\Big(ps-\frac1N\Big)-T_2\Big(pt-\frac1{4N}\Big),
\end{multline*}
```
because the three multiplier terms sum to zero
($`\sum_ip_i=\sum_ip_is_i=1`$, $`\sum_ip_it_i=\tfrac14`$). For fixed
$`p`$ this expression is affine in $`(m,s,t,\xi)`$. The admissible set
is the polytope $`m\in[m',m'']`$ (one of the ten intervals),
$`m\le s\le Rm`$, $`0\le t\le1-m/4`$
(Lemma <a href="#lem:q4-basic" data-reference-type="ref"
data-reference="lem:q4-basic">62</a>(g)) and
<a href="#eq:q4-xi" data-reference-type="eqref"
data-reference="eq:q4-xi">[eq:q4-xi]</a>. The verifier asserts at both
ends of the interval that the kink $`t=3k(1-m)`$ of the lower bound for
$`\xi`$ lies in $`[0,1-m/4]`$ and that the lower bound for $`\xi`$ does
not exceed the upper bound; both conditions, and the difference of the
two bounds for $`\xi`$, are affine in $`m`$, so a coincidence of two
sides at an interior $`m`$ forces the coincidence on the whole interval;
hence the combinatorial type of the cross-section is constant on the
interval, and every vertex of the polytope has $`m\in\{m',m''\}`$,
$`s\in\{m,Rm\}`$, $`t\in\{0,3k(1-m),1-m/4\}`$ and $`\xi`$ at one of its
two bounds. For each of these $`2\cdot2\cdot3\cdot2=24`$ vertices and
each of the ten intervals, proves that the resulting cubic in $`p`$ is
strictly positive on $`[0,1/4]`$ by exact Bernstein interpolation and
subdivision. This gives $`240`$ cubics. Hence every slot term is
positive, the surplus of the mixed strategy is positive, and strict
failure is contradicted. ◻

</div>

<div id="thm:ququart-real-61" class="theorem">

**Theorem 78** (Jointly real ququart measurements). **(Restricted.)* Let
$`E`$ be a measurement on $`\mathbb{C}^4`$ with a finite outcome set
$`\Omega`$ such that all effects $`E_a`$ are real symmetric matrices in
one orthonormal basis. Then $`D_{61/100}(E)\in\mathrm{Sim}_4(\Omega)`$.*

</div>

*Status:* written proof of the reduction; computer-assisted (exact) for
the case $`N=10`$ of
Proposition <a href="#prop:q4-spare-family" data-reference-type="ref"
data-reference="prop:q4-spare-family">77</a>.

<div class="proof">

*Proof.* Work in the basis in which $`E`$ is real, and write $`\bar X`$
for the entrywise complex conjugate. Suppose
$`D_v(E)\notin\mathrm{Sim}_4(\Omega)`$ with $`v=61/100`$. Step 1 of the
proof of
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a separating $`W`$.
Complex conjugation maps labelled bases to labelled bases, so
$`\mathrm{Sim}_4(\Omega)`$ is invariant under $`F\mapsto\bar F`$, and
$`\mathop{\mathrm{tr}}(\bar W_aX)=\overline{\mathop{\mathrm{tr}}(W_a\bar X)}=\mathop{\mathrm{tr}}(W_a\bar X)`$
for Hermitian $`X`$. Since $`D_v(E)`$ is real, $`W'=(W+\bar W)/2`$ is
real symmetric and separates with the same constant. In Step 2,
$`B_a=D_v(W'_a)`$ is real; if $`F^\star`$ maximizes
$`\sum_a\mathop{\mathrm{tr}}(B_aF_a)`$, so does $`\bar F^\star`$, hence
the real measurement $`(F^\star+\bar F^\star)/2`$ is a maximizer. Use
it. Then $`H`$ and $`A_a=H-B_a`$ are real symmetric, the spectral
splitting of Step 4 gives real unit vectors, and Step 5 selects an
affinely independent subfamily inside the real symmetric trace-one
$`4\times4`$ matrices, an affine space of dimension $`9`$. Hence
$`n\le10`$. Steps 6 and 7 apply unchanged. The resulting contact system
of size at most $`10`$ is in strict failure at $`61/100`$, which
contradicts
Proposition <a href="#prop:q4-spare-family" data-reference-type="ref"
data-reference="prop:q4-spare-family">77</a> with $`N=10`$. ◻

</div>

<div id="prop:q4-outcome-count" class="proposition">

**Proposition 79** (Few outcomes). **(Restricted.)* Let $`E`$ be a
measurement on $`\mathbb{C}^4`$ with at most $`k`$ outcomes. Then
$`D_v(E)\in\mathrm{Sim}_4(\Omega)`$ for
$`(k,v)\in\{(3,\tfrac{131}{200}),(5,\tfrac58),(8,\tfrac{61}{100}),(11,\tfrac35)\}`$.*

</div>

<div class="proof">

*Proof.* Run the proof of
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> with one change in Step 2:
the maximizers of the linear score form a nonempty compact convex face
of the set of measurements, so it has an extreme point $`F^\star`$,
which is an extreme point of the set of measurements. Let
$`r_a=\mathop{\mathrm{rank}}F^\star_a`$ for the at most $`k`$ nonzero
effects. The real spaces $`\mathrm{Herm}(\operatorname{ran}F^\star_a)`$
are linearly independent: if $`\sum_aX_a=0`$ with
$`X_a\in\mathrm{Herm}(\operatorname{ran}F^\star_a)`$ not all zero, then
$`F^\star_a\pm\varepsilon X_a`$ are measurements for small
$`\varepsilon>0`$, which contradicts extremality. Hence
$`\sum_ar_a^2\le16`$. The spectral splitting gives $`\sum_ar_a`$ rays,
so $`n\le\sum_ar_a`$. Cauchy–Schwarz gives
$`\sum_ar_a\le\sqrt{16k}=4\sqrt k`$, and $`(r_a-1)(r_a-2)\ge0`$ gives
$`3\sum_ar_a\le\sum_ar_a^2+2k\le16+2k`$. For $`k=3,5,8,11`$ these give
$`n\le6,8,10,12`$.
Proposition <a href="#prop:q4-spare-family" data-reference-type="ref"
data-reference="prop:q4-spare-family">77</a> with $`N=6,8,10,12`$
concludes. The case $`k=11`$ is superseded by
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>. ◻

</div>

<div id="prop:q4-superseded" class="proposition">

**Proposition 80** (Superseded unrestricted ququart bounds).
**(Superseded by
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>.)* (a) $`v_4\ge59/100`$: this is
Proposition <a href="#prop:q4-spare-family" data-reference-type="ref"
data-reference="prop:q4-spare-family">77</a> with $`N=16`$ and
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>. (b) $`v_4\ge5669/10000`$:
STAR4 with the fresh label, the constant recoveries $`u_0I`$ and
$`(m_0+j_0x)I`$ on repeated draws, and removal of all-equal draws has
surplus at least
$`\sum_is_i\big[(w_0-v+\tfrac{3vu_0}{16})p_i+v(A'p_i^3+B'p_i^2)\big]`$
with $`A'=3(h_*-m_0-j_0-u_0)`$ and $`B'=3(m_0+\tfrac{j_0}4)`$, using
$`\sum_jp_j^2\ge1/16`$ and $`u_0\ge0`$; the call of (SHA-256 prefix ;
replayed by , and , SHA-256 prefix ) proves
$`s[(w_0-v+\tfrac{3vu_0}{16})p+v(A'p^3+B'p^2)]>T_0(p-\tfrac1{16})`$ for
$`s\in\{1,R\}`$ and $`p\in[0,1/4]`$, with costs normalized by
$`\min_is_i=1`$; padding to $`16`$ slots makes the $`T_0`$ terms sum to
zero.*

</div>

<div id="rem:q4-reducing-line" class="remark">

*Remark 81* (A common reducing line). also states a bound $`0.66361698`$
for ququart measurements with a common reducing line, from a coherent
four-column lift in applied to
Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>. The verifier checks only the
final arithmetic $`(4w-h)/(4-h)>66361698/10^8`$ at $`w=7/10`$ with a
rational upper bound for $`\sqrt3`$. **\[GAP: the lift formula
$`h=(9w-4)/5-B(1-w)^2/(3A)`$, $`A=1-w+3w^2`$, $`B=3-4\sqrt3/5`$, and the
reduction to a qutrit block plus a classical response are not proved in
this section. The statement is not used anywhere in this paper.\]**

</div>

#### Replay

All commands ran from empty directories with Python 3.15.2 on macOS
(Darwin 25.4.0, arm64), assertions enabled, and the standard library
only. Logs are in .

<div class="center">

| command (log)          | wall (s) |   RSS (MB) | result                         |
|:-----------------------|---------:|-----------:|:-------------------------------|
| ( )                    |     33.2 | 27.3$`^*`$ | exit 0; output equals          |
| , extracted member ( ) |     14.3 |       25.3 | exit 0                         |
| ( )                    |      7.4 |       25.3 | exit 0                         |
| ( )                    |      5.6 |       21.8 | exit 0                         |
| ( )                    |     69.1 |       27.1 | 7 rejections; control accepted |
| ( )                    |        8 |          – | exit 0; 661 cells              |
| ( )                    |   $`<1`$ |          – | exit 0                         |

Archives ran as *archive*, tools as *tool* *TRY* …; RSS is the peak
resident set size. $`^*`$Outer process only; the nested runs as a child
process and is measured in the second row.

</div>

The printed output of (lines between the start and the timing block) is
identical to . The corruption tests change one item in a copy of an
archive and run the copy with from an empty directory. Each of the
following exits with a nonzero code: (T1) the $`A`$ potential of one
node of raised by $`1/5`$ (pair check fails); (T2) the first coefficient
of the nested band raised by $`1/5`$ (nested pair check fails, outer run
stops); (T3) the profile deleted (the gap $`(61/100,17/25)`$ fails the
coverage assertion); (T4) the nested band deleted (the nested coverage
assertion fails); (T5) the unmodified archive run with (the guard
refuses to run without assertions); (T6) the constant $`b_0`$ of the
$`N=10`$ policy in raised by $`1/10`$ (a collision interval does not
close); (T7) the multiplier $`T_1`$ of the first $`N=10`$ interval
multiplied by $`100`$ (a cubic fails). A control (C1) sets that $`T_1`$
to $`0`$; the verifier accepts it, which is correct, because $`T_1`$
multiplies $`\sum_i(p_is_i-1/N)=0`$ and every cubic stays positive. The
sixteen archive profiles and the nine nested bands are byte-identical to
the loose files in and . The loose directory of the ququart profiles
contains eight further files that does not package: (an alternative
profile on $`[19/20,1]`$ with $`\omega=1`$; the extracted verifier
accepts it, but it is redundant because $`[47/50,1]`$ covers its
interval) and seven profiles at $`v=593/1000`$.

### End of Part I

<span id="sec:part1-end" data-label="sec:part1-end"></span>

Theorems <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>,
<a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>
and <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a> complete the argument of
issue #89. Together with
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a> they give
``` math
v_3\ge\tfrac{141}{200},\qquad v_4\ge\tfrac35 .
```
The ququart bound has the scope stated in
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>: every finite measurement on
$`\mathbb{C}^4`$, of any ranks and any finite number of outcomes.
Part II improves only the qutrit bound. No result in this paper improves
$`v_4\ge3/5`$.

# Part II. The improved qutrit bound $`v_3\ge 19/25`$

### The unrestricted qutrit bound $`19/25`$

This section proves $`v_3\ge 19/25`$ for all finite qutrit measurements.
The proof is **computer-assisted (exact)**. A written argument reduces
the bound to one strict inequality between two rational numbers. The
rational numbers are computed from an integer certificate by the
stand-alone verifier . The verifier uses only integer and rational
arithmetic. No floating-point number, tolerance, grid or numerical
optimization enters the acceptance test. The same argument, the same
verifier and the same file format give separate certificates at $`3/4`$
and at $`151/200`$.

The written argument is a restatement of Sections 1–8 of and of . All
repository paths are relative to at commit .
Section <a href="#sec:q1925-format" data-reference-type="ref"
data-reference="sec:q1925-format">9.13</a> specifies the certificate
files.
Section <a href="#sec:q1925-verification" data-reference-type="ref"
data-reference="sec:q1925-verification">9.14</a> records the replays,
the cross-checks and the negative controls.

Throughout this section $`d=3`$, the visibility $`v\in(0,1)`$ is
rational, and
``` math
\begin{equation}
\label{eq:q1925-params}
 \alpha=\frac{1-v}{3},\qquad R=\frac1\alpha-2 .
\end{equation}
```
Since $`\alpha<1/3`$, $`R>1`$. The three visibilities used below give
``` math
v=\tfrac{19}{25}:\ \alpha=\tfrac{2}{25},\ R=\tfrac{21}{2};\qquad
 v=\tfrac34:\ \alpha=\tfrac1{12},\ R=10;\qquad
 v=\tfrac{151}{200}:\ \alpha=\tfrac{49}{600},\ R=\tfrac{502}{49}.
```

#### Statements

<div id="thm:qutrit-1925" class="theorem">

**Theorem 82** (Unrestricted qutrit bound $`19/25`$; computer-assisted
(exact)). *Let $`\Omega`$ be a finite set and let
$`E=(E_a)_{a\in\Omega}`$ be a measurement on $`\mathbb{C}^3`$, with
arbitrary ranks and with unused or repeated labels allowed. Then
``` math
\Bigl(\tfrac{19}{25}\,E_a+\tfrac{2}{25}\mathop{\mathrm{tr}}(E_a)\,I\Bigr)_{a\in\Omega}=D_{19/25}\!\left(E\right)\in\mathrm{Sim}_3(\Omega).
```
Hence $`v^{*}(E)\ge 19/25`$ for every finite measurement $`E`$ on
$`\mathbb{C}^3`$, and $`v_3\ge19/25`$.*

**Certificate:* , SHA-256 . *Verifier:* , SHA-256 , run as . *Exact net*
(Definition <a href="#def:q1925-net" data-reference-type="ref"
data-reference="def:q1925-net">103</a>):
$`14837787123729201/\allowbreak 19703248369745920>0`$. Format and
replay: Sections <a href="#sec:q1925-format" data-reference-type="ref"
data-reference="sec:q1925-format">9.13</a>
and <a href="#sec:q1925-verification" data-reference-type="ref"
data-reference="sec:q1925-verification">9.14</a>, and
Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a>.*

</div>

<div id="thm:qutrit-34" class="theorem">

**Theorem 83** (Unrestricted qutrit bound $`3/4`$; computer-assisted
(exact)). *For every finite measurement $`E`$ on $`\mathbb{C}^3`$,
$`\bigl(\tfrac34E_a+\tfrac1{12}\mathop{\mathrm{tr}}(E_a)I\bigr)_{a}=D_{3/4}\!\left(E\right)\in\mathrm{Sim}_3(\Omega)`$.*

**Certificate:* , SHA-256 . *Verifier:* as above, run as . *Exact net:*
$`662726296582250139/\allowbreak 22517998136852480>0`$.*

</div>

<div id="thm:qutrit-151" class="theorem">

**Theorem 84** (Unrestricted qutrit bound $`151/200`$; computer-assisted
(exact)). *For every finite measurement $`E`$ on $`\mathbb{C}^3`$,
$`\bigl(\tfrac{151}{200}E_a+\tfrac{49}{600}\mathop{\mathrm{tr}}(E_a)I\bigr)_{a}=D_{151/200}\!\left(E\right)\in\mathrm{Sim}_3(\Omega)`$.*

**Certificate:* , SHA-256 . *Verifier:* as above, run as . *Exact net:*
$`211971359341989283090371/\allowbreak 19386420135960405606400>0`$.*

</div>

Theorems <a href="#thm:qutrit-34" data-reference-type="ref"
data-reference="thm:qutrit-34">83</a>
and <a href="#thm:qutrit-151" data-reference-type="ref"
data-reference="thm:qutrit-151">84</a> also follow from
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> by
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>. They are stated separately because each
has its own certificate. The three certificate files share one block
structure and differ only in their integer coefficients
(Section <a href="#sec:q1925-format" data-reference-type="ref"
data-reference="sec:q1925-format">9.13</a>). Each file is checked on its
own.

<div id="cor:qutrit-milestones" class="corollary">

**Corollary 85** (Earlier unrestricted milestones; computer-assisted
(exact)). *For every finite measurement $`E`$ on $`\mathbb{C}^3`$ and
every $`v'\in[0,19/25]`$,
$`D_{v'}\!\left(E\right)\in\mathrm{Sim}_3(\Omega)`$. In particular
$`v_3`$ is at least each of
``` math
\tfrac{141}{200},\ \tfrac{7}{10},\ \tfrac{35401}{50000},\ \tfrac{143}{200},\ \tfrac{18}{25},\ \tfrac{29}{40},\ \tfrac{147}{200},\ \tfrac{59}{80},\ \tfrac{37}{50},\ \tfrac{149}{200},\ \tfrac34,\ \tfrac{151}{200}.
```*

</div>

<div class="proof">

*Proof.* Apply Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> to
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>. Every listed number is at most
$`19/25`$. ◻

</div>

<div id="rem:q1925-milestones" class="remark">

*Remark 86* (Scope of
Corollary <a href="#cor:qutrit-milestones" data-reference-type="ref"
data-reference="cor:qutrit-milestones">85</a>).
Corollary <a href="#cor:qutrit-milestones" data-reference-type="ref"
data-reference="cor:qutrit-milestones">85</a> does *not* replace the
original proofs of the earlier bounds. The bound $`141/200`$ of
issue #89 has its own proof in Part I
(Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>), and the separate qutrit bound
$`7/10`$ is Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>. Those proofs use different
strategies and different certificates. The corollary is a second, later
route to the same statements. It depends on the certificate of
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.

</div>

The bounds above are universal lower bounds in the sense of
Remark <a href="#rem:kinds" data-reference-type="ref"
data-reference="rem:kinds">11</a>. They do not determine $`v_3`$. The
conjectured value $`(1+4\cos(\pi/9))/6\approx0.7931`$ is larger than
$`19/25=0.76`$.

The proof of all three theorems runs through the following criterion.
Its proof is written
(Sections <a href="#sec:q1925-slots" data-reference-type="ref"
data-reference="sec:q1925-slots">9.2</a>–<a href="#sec:q1925-conclusion" data-reference-type="ref"
data-reference="sec:q1925-conclusion">9.11</a>); only the evaluation of
the net for a concrete file is computer-assisted.

<div id="thm:q1925-criterion" class="theorem">

**Theorem 87** (Certificate criterion; written proof). *Let
$`v\in(0,1)`$ be rational. Let $`\mathcal F`$ be a certificate file in
the format of
Section <a href="#sec:q1925-format" data-reference-type="ref"
data-reference="sec:q1925-format">9.13</a> with visibility field $`v`$.
Suppose that $`\mathcal F`$ passes the structural checks (F1)–(F7) of
Section <a href="#sec:q1925-format" data-reference-type="ref"
data-reference="sec:q1925-format">9.13</a>, and that its net
$`N(\mathcal F)`$
(Definition <a href="#def:q1925-net" data-reference-type="ref"
data-reference="def:q1925-net">103</a>) is positive. Then
$`D_{v}\!\left(E\right)\in\mathrm{Sim}_3(\Omega)`$ for every finite
measurement $`E`$ on $`\mathbb{C}^3`$.*

</div>

The alternative certificate for $`v=19/25`$ uses a slightly more general
rule for one family of blocks.
Section <a href="#sec:q1925-affine" data-reference-type="ref"
data-reference="sec:q1925-affine">9.12</a> states and proves that
variant.

#### Nine slots, losses and valid tests

Fix a rational $`v\in(0,1)`$ and suppose, for contradiction, that
$`D_{v}\!\left(E\right)\notin\mathrm{Sim}_3(\Omega)`$ for some finite
measurement $`E`$.
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> gives a contact system
$`(\psi_c,p_c,A_c)_{c\in[n]}`$ with $`n\le9`$, normalized costs and
strict failure at visibility $`v`$
(Definitions <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>
and <a href="#def:strict-failure" data-reference-type="ref"
data-reference="def:strict-failure">[def:strict-failure]</a>).

###### Conversion to the notation of the source.

The source note works with the weights $`u=9p`$, with the *loss*, which
is the negative of the surplus, and with the mean trace
$`M=\frac19\sum u_ks_k=\sum_cp_cs_c`$. This section uses that notation
from here on. Under the normalization of
Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>, $`M=1`$. The argument only
uses $`M>0`$; the symbol $`M`$ is kept so that every bound below is
visibly homogeneous in the costs.

###### Slots.

Put $`[9]=\{1,\dots,9\}`$ and define $`\chi:[9]\to[n]`$ by $`\chi(k)=k`$
for $`k\le n`$ and $`\chi(k)=1`$ for $`k>n`$. For a slot $`k\in[9]`$ put
``` math
\psi_k=\psi_{\chi(k)},\quad P_k=\psi_k\psi_k^*,\quad A_k=A_{\chi(k)},\quad s_k=\mathop{\mathrm{tr}}A_k,\quad
 u_k=\begin{cases}9p_k,&k\le n,\\0,&k>n.\end{cases}
```
Slots $`k>n`$ duplicate contact $`1`$ with weight zero. For a labelled
basis $`(x,\ell)`$ with $`\ell:\{1,2,3\}\to[9]`$ define the *loss*
``` math
\begin{equation}
\label{eq:q1925-loss}
 \lambda(x,\ell)=\sum_{b=1}^{3}\Bigl[x_b^*A_{\ell(b)}x_b-\alpha\,s_{\ell(b)}\Bigr]=-\sigma(x,\chi\circ\ell).
\end{equation}
```
Exponents of weights follow the convention $`0^0=1`$.

<div id="lem:q1925-slots" class="lemma">

**Lemma 88** (Nine-slot normalization; written proof). *The slot data
satisfy:*

1.  *$`0\le u_k\le3`$, $`\sum_ku_k=9`$, $`\sum_ku_kP_k=3I`$,
    $`A_k\succeq0`$, $`A_k\psi_k=0`$ and $`s_k>0`$ for all $`k\in[9]`$;*

2.  *$`M=\frac19\sum_ku_ks_k=1>0`$;*

3.  *$`\lambda(x,\ell)>0`$ for every labelled basis $`(x,\ell)`$ with
    labels in $`[9]`$;*

4.  *$`s_k\le R\,s_m`$ for all $`k,m\in[9]`$, and consequently
    $`s_k\le RM`$ and $`\sum_{k\in[9]}s_k\le 9RM`$.*

</div>

<div class="proof">

*Proof.* (1)
Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a> gives $`\sum_cp_cP_c=I/3`$
and $`p_c\le1/3`$. Multiplication by $`9`$ gives the frame identity and
$`u_k\le3`$; taking traces gives $`\sum_ku_k=9`$. The relations
$`A_k\succeq0`$, $`A_kP_k=0`$ hold for the contact $`\chi(k)`$;
$`A_kP_k=0`$ is equivalent to $`A_k\psi_k=0`$.
Lemma <a href="#lem:zero-cost" data-reference-type="ref"
data-reference="lem:zero-cost">17</a> gives $`s_k>0`$. (2) Slots $`k>n`$
have $`u_k=0`$, so $`\frac19\sum_ku_ks_k=\sum_cp_cs_c=1`$. (3)
By <a href="#eq:q1925-loss" data-reference-type="eqref"
data-reference="eq:q1925-loss">[eq:q1925-loss]</a>,
$`\lambda(x,\ell)=-\sigma(x,\chi\circ\ell)`$, which is positive by
strict failure. (4) If $`\chi(k)=\chi(m)`$, then $`s_k=s_m\le Rs_m`$
because $`R>1`$. Otherwise
Lemma <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a> with $`i=\chi(m)`$ and
$`j=\chi(k)`$ gives $`s_k<Rs_m`$. Averaging $`s_k\le Rs_m`$ over $`m`$
with the weights $`u_m/9`$ gives $`s_k\le RM`$. Summing over the nine
slots gives $`\sum_ks_k\le9RM`$. ◻

</div>

<div id="lem:q1925-tests" class="lemma">

**Lemma 89** (Valid tests; written proof). *Let $`k_0,k_1\in[9]`$ be
slots, let $`H\in\mathrm{Herm}_3`$ with $`H\succeq0`$, and let $`h\ge0`$
be real. Then:*

\(S\)  
*$`\mathop{\mathrm{tr}}(A_{k_0}H)\ge0`$.*

\(B\)  
*$`\mathop{\mathrm{tr}}\bigl((A_{k_1}-A_{k_0})H\bigr)+\bigl[(1-2\alpha)s_{k_0}-\alpha s_{k_1}\bigr]\mathop{\mathrm{tr}}H\ge0`$.*

\(R\)  
*$`h\,(s_{k_0}-s_{k_1}/R)\ge0`$.*

\(P\)  
*For pairwise distinct slots $`k_0,k_1,k_2`$ and any slot $`k`$,
$`s_k\mathop{\mathrm{tr}}\bigl[H\bigl(3I-u_{k_0}P_{k_0}-u_{k_1}P_{k_1}-u_{k_2}P_{k_2}\bigr)\bigr]\ge0`$.*

\(T\)  
*Let $`F_1,F_2,F_3\succeq0`$ satisfy
$`\mathop{\mathrm{tr}}F_1=\mathop{\mathrm{tr}}F_2=\mathop{\mathrm{tr}}F_3=t`$
and $`F_1+F_2+F_3=tI`$, and let $`l_1,l_2,l_3\in[9]`$. Then
$`\sum_{a=1}^3\bigl[\mathop{\mathrm{tr}}(A_{l_a}F_a)-\alpha\,s_{l_a}\,t\bigr]\ge0`$.*

</div>

<div class="proof">

*Proof.* (S) holds because $`A_{k_0}\succeq0`$ and $`H\succeq0`$.

\(B\) Write $`H=\sum_r\eta_ry_ry_r^*`$ with $`\eta_r\ge0`$ and unit
vectors $`y_r`$. Complete $`y_r`$ to an orthonormal basis
$`(y_r,y_r',y_r'')`$ and label it $`(k_1,k_0,k_0)`$.
Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(3) gives
``` math
0<y_r^*A_{k_1}y_r-\alpha s_{k_1}+\mathop{\mathrm{tr}}\bigl(A_{k_0}(I-y_ry_r^*)\bigr)-2\alpha s_{k_0}
 =y_r^*(A_{k_1}-A_{k_0})y_r+(1-2\alpha)s_{k_0}-\alpha s_{k_1}.
```
Multiply by $`\eta_r`$ and sum over $`r`$; use
$`\sum_r\eta_r=\mathop{\mathrm{tr}}H`$.

\(R\) Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(4) gives
$`s_{k_1}\le Rs_{k_0}`$.

\(P\) By Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(1),
$`3I-\sum_{a=0}^2u_{k_a}P_{k_a}=\sum_{k'\notin\{k_0,k_1,k_2\}}u_{k'}P_{k'}\succeq0`$.
The trace of a product of two positive semidefinite matrices is
nonnegative, and $`s_k>0`$.

\(T\) Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> writes
$`(F_1,F_2,F_3)=\sum_q\mu_q\,(x_{q,1}x_{q,1}^*,x_{q,2}x_{q,2}^*,x_{q,3}x_{q,3}^*)`$
with $`\mu_q\ge0`$, $`\sum_q\mu_q=t`$ and orthonormal bases $`x_q`$.
Hence
``` math
\sum_a\bigl[\mathop{\mathrm{tr}}(A_{l_a}F_a)-\alpha s_{l_a}t\bigr]=\sum_q\mu_q\sum_a\bigl[x_{q,a}^*A_{l_a}x_{q,a}-\alpha s_{l_a}\bigr]=\sum_q\mu_q\,\lambda(x_q,l)\ge0
```
by Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(3), where $`l(a)=l_a`$. ◻

</div>

Test (T) is the only test that needs three effects at once. It is used
after the corrections of
Sections <a href="#sec:q1925-D3" data-reference-type="ref"
data-reference="sec:q1925-D3">9.9</a>
and <a href="#sec:q1925-D4" data-reference-type="ref"
data-reference="sec:q1925-D4">9.10</a>.

#### Polynomial encoding

<div id="def:q1925-monomials" class="definition">

**Definition 90** (Local tuples, edges and monomials). Let
$`\mathcal T_3`$ be the set of ordered triples
$`\tau=(\tau_0,\tau_1,\tau_2)`$ of pairwise distinct slots, and
$`\mathcal T_4`$ the set of ordered quartets
$`\tau=(\tau_0,\dots,\tau_3)`$ of pairwise distinct slots. Thus
$`\left\lvert \mathcal T_3\right\rvert=9\cdot8\cdot7=504`$ and
$`\left\lvert \mathcal T_4\right\rvert=3024`$. The positions $`0,1,2`$
(or $`0,\dots,3`$) are the *local slots*. For a local tuple $`\tau`$ put
``` math
G_{ab}=G_{ab}(\tau)=\psi_{\tau_a}^*\psi_{\tau_b},\qquad u^e_\tau=\prod_a u_{\tau_a}^{e_a}\ \ (e\in\mathbb{N}^3\text{ or }\mathbb{N}^4),\qquad w_\tau=u_{\tau_0}u_{\tau_1}u_{\tau_2}u_{\tau_3}\ \ (\tau\in\mathcal T_4).
```

1.  An *edge* is an integer $`\varepsilon=4a+b`$ with local slots
    $`a\ne b`$. It denotes $`G_{ab}`$. An *edge list* $`x`$ is a finite
    multiset of edges, and
    $`g_x=\prod_{\varepsilon\in x}G_{\lfloor\varepsilon/4\rfloor,\,\varepsilon\bmod4}`$,
    with $`g_\emptyset=1`$. The reversed list $`\bar x`$ replaces each
    $`4a+b`$ by $`4b+a`$; then $`g_{\bar x}=\overline{g_x}`$.

2.  A *matrix monomial* is a triple $`\mu=(a,b,x)`$. If $`a,b`$ are
    local slots, $`\mu(\tau)=g_x\,\psi_{\tau_a}\psi_{\tau_b}^*`$. If
    $`a=b=-1`$, $`\mu(\tau)=g_xI`$; such a $`\mu`$ is called *scalar*,
    and paired with a cost it gives
    $`\mathop{\mathrm{tr}}(A\,\mu(\tau))=g_x\mathop{\mathrm{tr}}A`$.

3.  A *generator* is a pair $`\gamma=(C,x)`$ where $`C`$ is a list of at
    most two distinct local slots. Its value is $`\gamma(\tau)=g_x`$ if
    $`C=()`$, $`g_x\psi_{\tau_c}`$ if $`C=(c)`$, and
    $`g_x\,\overline{\psi_{\tau_c}\times\psi_{\tau_{c'}}}`$ if
    $`C=(c,c')`$. Here $`\times`$ is the cross product on
    $`\mathbb{C}^3`$ and the bar is entrywise complex conjugation.

For a permutation $`p`$ of the local slots define
$`p\cdot\varepsilon=4p(a)+p(b)`$ for $`\varepsilon=4a+b`$,
$`p\cdot x=\{p\cdot\varepsilon:\varepsilon\in x\}`$ and
$`p\cdot(a,b,x)=(p(a),p(b),p\cdot x)`$, with $`p(-1)=-1`$. For a map
that identifies two slots, edges that become loops $`4h+h`$ are deleted.

</div>

<div id="lem:q1925-monomials" class="lemma">

**Lemma 91** (Monomial facts; written proof). *Let $`\tau`$ be a local
tuple and $`\mu=(a,b,x)`$ a matrix monomial.*

1.  *$`\left\lvert G_{ab}\right\rvert\le1`$ and
    $`\left\lVert \mu(\tau)\right\rVert\le1`$ in operator norm.*

2.  *$`\mu(\tau)^*=\mu^*(\tau)`$ with $`\mu^*=(b,a,\bar x)`$.*

3.  *$`\mathop{\mathrm{tr}}\mu(\tau)=g_{x\cup\{4b+a\}}`$ if $`a\ne b`$
    are local slots, $`\mathop{\mathrm{tr}}\mu(\tau)=g_x`$ if
    $`a=b\ge0`$, and $`\mathop{\mathrm{tr}}\mu(\tau)=3g_x`$ if $`\mu`$
    is scalar. In each case
    $`\mathop{\mathrm{tr}}\mu(\tau)=n_\mu\,\hat\mu(\tau)`$ with
    $`n_\mu\in\{1,3\}`$ and a scalar monomial $`\hat\mu`$.*

4.  *$`(p\cdot\mu)(\tau)=\mu(\tau\circ p)`$, where
    $`(\tau\circ p)_a=\tau_{p(a)}`$.*

5.  *Let $`A\succeq0`$ with $`A\psi_{\tau_c}=0`$. If $`c\in\{a,b\}`$,
    then $`\mathop{\mathrm{tr}}(A\mu(\tau))=0`$. For every matrix $`Z`$,
    $`\left\lvert \mathop{\mathrm{tr}}(AZ)\right\rvert\le\left\lVert Z\right\rVert\mathop{\mathrm{tr}}A`$.*

</div>

<div class="proof">

*Proof.* (1) Unit vectors give $`\left\lvert G_{ab}\right\rvert\le1`$,
and $`\left\lVert \psi\phi^*\right\rVert=1`$ for unit $`\psi,\phi`$. (2)
$`(g_x\psi_{\tau_a}\psi_{\tau_b}^*)^*=\overline{g_x}\psi_{\tau_b}\psi_{\tau_a}^*`$
and $`\overline{G_{ab}}=G_{ba}`$. (3)
$`\mathop{\mathrm{tr}}(\psi_{\tau_a}\psi_{\tau_b}^*)=\psi_{\tau_b}^*\psi_{\tau_a}=G_{ba}`$,
which is $`1`$ if $`a=b`$. (4)
$`G_{p(a)p(b)}(\tau)=\psi_{\tau_{p(a)}}^*\psi_{\tau_{p(b)}}=G_{ab}(\tau\circ p)`$.
(5) If $`c=a`$ then
$`\mathop{\mathrm{tr}}(A\psi_{\tau_a}\psi_{\tau_b}^*)=\psi_{\tau_b}^*A\psi_{\tau_a}=0`$.
If $`c=b`$ then the same trace is $`(A\psi_{\tau_b})^*\psi_{\tau_a}=0`$,
as $`A`$ is Hermitian. Finally
$`\left\lvert \mathop{\mathrm{tr}}(AZ)\right\rvert\le\left\lVert Z\right\rVert\,\left\lVert A\right\rVert_1=\left\lVert Z\right\rVert\mathop{\mathrm{tr}}A`$
for $`A\succeq0`$. ◻

</div>

<div id="lem:adjugate-identity" class="lemma">

**Lemma 92** (Adjugate identity; written proof). *Let $`k\ge1`$, let
$`U=[u_1,\dots,u_k]`$ and $`W=[w_1,\dots,w_k]`$ be complex $`3\times k`$
matrices, and let $`J=U^*W`$. Put
``` math
\begin{equation}
\label{eq:q1925-adj}
 \Xi(U,W)=(\det J)\,I-W\,\mathop{\mathrm{adj}}(J)\,U^* .
\end{equation}
```*

1.  *If $`k=2`$, then $`\Xi(U,W)=n(U)\,n(W)^*`$ with
    $`n(U)=\overline{u_1\times u_2}`$.*

2.  *If $`k=3`$, then $`\Xi(U,W)=0`$.*

3.  *If $`k=4`$, then $`\det J=0`$.*

*These identities hold for all $`U,W`$, including singular
configurations and repeated columns.*

</div>

<div class="proof">

*Proof.* (1) For $`y,z\in\mathbb{C}^3`$ form the $`3\times3`$ matrices
$`[U\,y]`$ and $`[W\,z]`$. Then
$`[U\,y]^*[W\,z]=\left(\begin{smallmatrix}J&U^*z\\y^*W&y^*z\end{smallmatrix}\right)`$.
The bordered determinant formula
$`\det\left(\begin{smallmatrix}A&\beta\\\gamma^{\mathsf T}&\delta\end{smallmatrix}\right)=\delta\det A-\gamma^{\mathsf T}\mathop{\mathrm{adj}}(A)\beta`$
holds for every square $`A`$. Hence
``` math
\overline{\det[U\,y]}\,\det[W\,z]=(\det J)\,y^*z-y^*W\mathop{\mathrm{adj}}(J)U^*z=y^*\,\Xi(U,W)\,z .
```
The triple product gives
$`\det[u_1\,u_2\,y]=(u_1\times u_2)^{\mathsf T}y=n(U)^*y`$, so
$`\overline{\det[U\,y]}=y^*n(U)`$. Likewise $`\det[W\,z]=n(W)^*z`$. Thus
$`y^*\Xi z=y^*n(U)n(W)^*z`$ for all $`y,z`$. (2) If $`U`$ and $`W`$ are
invertible, then
$`\mathop{\mathrm{adj}}(J)=\det(J)J^{-1}=\det(J)W^{-1}U^{-*}`$ and
$`W\mathop{\mathrm{adj}}(J)U^*=\det(J)I`$. The entries of $`\Xi(U,W)`$
are polynomials in the real and imaginary parts of the entries of
$`U,W`$. They vanish on the dense set of invertible pairs, hence
everywhere. (3) $`J=U^*W`$ is a $`4\times4`$ matrix of rank at most
$`3`$. ◻

</div>

Expanding $`\det J=\sum_\pi\operatorname{sgn}(\pi)\prod_rJ_{r\pi(r)}`$
and $`\mathop{\mathrm{adj}}(J)_{cr}=(-1)^{r+c}\det J^{(r,c)}`$, where
$`J^{(r,c)}`$ deletes row $`r`$ and column $`c`$, writes $`\Xi(U,W)`$ as
an explicit integer combination of matrix monomials whenever the columns
of $`U`$ and $`W`$ are local contact vectors: $`J_{rc}=G_{a_rb_c}`$ for
$`U=[\psi_{\tau_{a_1}},\dots]`$ and $`W=[\psi_{\tau_{b_1}},\dots]`$, and
$`W\mathop{\mathrm{adj}}(J)U^*=\sum_{r,c}(-1)^{r+c}\det J^{(r,c)}\,\psi_{\tau_{b_c}}\psi_{\tau_{a_r}}^*`$.
Write $`\Xi_{a,b}`$ for this monomial expansion with column lists
$`a=(a_1,\dots,a_k)`$ and $`b=(b_1,\dots,b_k)`$. By
Lemma <a href="#lem:adjugate-identity" data-reference-type="ref"
data-reference="lem:adjugate-identity">92</a>(1), for two generators
$`\gamma=(C,x)`$ and $`\gamma'=(C',x')`$ with
$`\left\lvert C\right\rvert=\left\lvert C'\right\rvert`$,
``` math
\begin{equation}
\label{eq:q1925-product}
 \gamma(\tau)\gamma'(\tau)^*=g_{x\cup\bar x'}\cdot
 \begin{cases}
 1, & \left\lvert C\right\rvert=0,\\
 \psi_{\tau_c}\psi_{\tau_{c'}}^*, & C=(c),\ C'=(c'),\\
 \Xi_{C,C'}(\tau), & \left\lvert C\right\rvert=2 .
 \end{cases}
\end{equation}
```
This is how every product of generators becomes a finite integer
combination of matrix monomials.

<div id="lem:q1925-bareiss" class="lemma">

**Lemma 93** (Fraction-free elimination; written proof). *Let
$`B=(B_{rs})_{r,s=0}^{n-1}`$ be a symmetric integer matrix. Run the
following procedure on its lower triangle $`b_{rs}=B_{rs}`$
$`(s\le r)`$. Set $`q=1`$. For $`t=0,\dots,n-1`$: let $`p=b_{tt}`$ and
require $`p>0`$; for all $`t<s\le r`$ replace $`b_{rs}`$ by
$`(p\,b_{rs}-b_{rt}b_{st})/q`$ and require that this division is exact;
then set $`q=p`$. If every requirement holds, then $`B`$ is positive
definite. Conversely, if $`B`$ is positive definite, every requirement
holds.*

</div>

<div class="proof">

*Proof.* Let $`D_t`$ be the leading principal minor of order $`t`$, with
$`D_0=1`$. For $`t\le n`$ let $`S^{(t)}`$ be the Schur complement of the
leading $`t\times t`$ block in $`B`$ when $`D_t\ne0`$, indexed by
$`t\le r,s<n`$. Claim: if the pivots of the steps $`0,\dots,t-1`$ were
nonzero, then after these steps $`b_{rs}=D_t\,S^{(t)}_{rs}`$ for
$`t\le s\le r`$, and the stored $`q`$ equals $`D_t`$. For $`t=0`$ this
is the definition. Suppose it holds for $`t`$ and the pivot
$`p=b_{tt}=D_tS^{(t)}_{tt}`$ is nonzero. The Schur determinant formula
gives $`D_{t+1}=D_tS^{(t)}_{tt}=p`$. The quotient property of Schur
complements gives
$`S^{(t+1)}_{rs}=S^{(t)}_{rs}-S^{(t)}_{rt}S^{(t)}_{ts}/S^{(t)}_{tt}`$.
Hence, using the symmetry $`S^{(t)}_{ts}=S^{(t)}_{st}`$,
``` math
\frac{p\,b_{rs}-b_{rt}b_{st}}{D_t}=D_t\bigl(S^{(t)}_{tt}S^{(t)}_{rs}-S^{(t)}_{rt}S^{(t)}_{st}\bigr)=D_{t+1}S^{(t+1)}_{rs}.
```
This proves the claim. By the Schur determinant formula,
$`D_{t+1}S^{(t+1)}_{rs}`$ is the determinant of the submatrix of $`B`$
with rows $`\{0,\dots,t,r\}`$ and columns $`\{0,\dots,t,s\}`$, an
integer. So the divisions are exact whenever the pivots are nonzero. The
pivots are $`D_1,\dots,D_n`$. All of them are positive if and only if
$`B`$ is positive definite, by Sylvester’s criterion. ◻

</div>

<div id="lem:q1925-psd" class="lemma">

**Lemma 94** (Positive blocks; written proof). *Let $`B`$ be a real
symmetric positive definite $`n\times n`$ matrix, let $`f_1,\dots,f_n`$
all lie in $`\mathbb{C}^3`$ or all lie in $`\mathbb{C}`$, and let
$`\omega_1,\dots,\omega_n`$ be real. Then
$`\sum_{r,s}B_{rs}\,\omega_r\omega_s\,f_rf_s^*\succeq0`$. For every set
$`S`$ of local slots, the principal Gram minor
$`\det\bigl(G_{ab}(\tau)\bigr)_{a,b\in S}`$ is real and nonnegative; for
$`S=\emptyset`$ it is $`1`$.*

</div>

<div class="proof">

*Proof.* Write $`B=\sum_q\beta_q\beta_q^{\mathsf T}`$ with real vectors
$`\beta_q`$. Then the sum equals $`\sum_q\phi_q\phi_q^*`$ with
$`\phi_q=\sum_r(\beta_q)_r\omega_rf_r`$. The Gram matrix
$`(G_{ab})_{a,b\in S}=\Psi_S^*\Psi_S`$ is positive semidefinite, where
$`\Psi_S`$ has the columns $`\psi_{\tau_a}`$, $`a\in S`$. ◻

</div>

#### The signed target

The target is a sum over ordered triples whose total is $`84\delta M`$
for every nine-slot configuration. It is the only place where the
coefficient $`\delta>0`$ enters.

Fix $`\tau\in\mathcal T_3`$. Write $`X=P_{\tau_0}`$, $`Y=P_{\tau_1}`$,
$`Z=P_{\tau_2}`$, $`u_a=u_{\tau_a}`$ for $`a=0,1,2`$, $`A=A_{\tau_0}`$
and $`s=s_{\tau_0}`$. Put
``` math
\omega=\mathop{\mathrm{tr}}(XY)=\left\lvert G_{01}\right\rvert^2,\qquad r=2\omega-1,
```
``` math
L=u_2\bigl(Z-\tfrac13I\bigr)+\tfrac17\Bigl[u_0\bigl(X-\tfrac13I\bigr)+u_1\bigl(Y-\tfrac13I\bigr)\Bigr],\qquad
 \Delta=u_2-\frac{9-u_0-u_1}{7},
```
``` math
\ell_0=\mathop{\mathrm{tr}}(XL),\quad\ell_1=\mathop{\mathrm{tr}}(YL),\quad\ell_2=\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(XYL),\qquad \sigma_Y=\mathop{\mathrm{tr}}(AY).
```
All of these are real. For a real function $`f`$ of $`(u_0,u_1)`$ define
the *conditional list* $`\Gamma(f)`$ of $`35`$ terms, in this order:

- for $`h=0,1,2`$, the nine terms
  $`f\,r^h\cdot\bigl(s\ell_0,\ s\ell_1,\ s\ell_2,\ \sigma_Y\ell_0,\ \sigma_Y\ell_1,\ \sigma_Y\ell_2,\ \mathop{\mathrm{tr}}(AL),\ \mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(AYL),\ \mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(AYXL)\bigr)`$;

- then, for $`h=0,1,2,3`$, the two terms
  $`f\,r^h\Delta\cdot\bigl(s,\ \sigma_Y\bigr)`$.

For a real function $`f`$ of $`u_0`$ define the *row list* $`\rho(f)`$
of three terms
``` math
f\cdot\Bigl(s\bigl[u_1-\tfrac{9-u_0}{8}\bigr],\ \ s\bigl[u_1\omega-\tfrac{3-u_0}{8}\bigr],\ \ u_1\sigma_Y-\tfrac{3s}{8}\Bigr).
```
The *target list* $`(t_0(\tau),\dots,t_{289}(\tau))`$ is the
concatenation
``` math
\Gamma(u_0^2),\ \Gamma(u_1^2),\ \Gamma(u_0^2u_1),\ \Gamma(u_0u_1^2),\ \rho(u_0^2),\ \Gamma(1),\ \Gamma(u_0),\ \Gamma(u_1),\ \Gamma(u_0u_1),\ \rho(u_0),\ \rho(1),\ \tfrac16u_0s .
```
It has $`8\cdot35+3\cdot3+1=290`$ entries. The index ranges are
$`\Gamma(u_0^2)`$: $`0`$–$`34`$, $`\Gamma(u_1^2)`$: $`35`$–$`69`$,
$`\Gamma(u_0^2u_1)`$: $`70`$–$`104`$, $`\Gamma(u_0u_1^2)`$:
$`105`$–$`139`$, $`\rho(u_0^2)`$: $`140`$–$`142`$, $`\Gamma(1)`$:
$`143`$–$`177`$, $`\Gamma(u_0)`$: $`178`$–$`212`$, $`\Gamma(u_1)`$:
$`213`$–$`247`$, $`\Gamma(u_0u_1)`$: $`248`$–$`282`$, $`\rho(u_0)`$:
$`283`$–$`285`$, $`\rho(1)`$: $`286`$–$`288`$, and $`t_{289}=u_0s/6`$.
Inside $`\Gamma(f)`$ starting at index $`q_0`$, the term
$`f r^h\cdot(\text{entry }c)`$ of the first group has index $`q_0+9h+c`$
($`0\le c\le8`$), and $`f r^h\Delta\cdot(s,\sigma_Y)`$ has indices
$`q_0+27+2h`$ and $`q_0+28+2h`$.

<div id="lem:q1925-target" class="lemma">

**Lemma 95** (Target identity; written proof). *For every nine-slot
configuration satisfying
Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(1),
``` math
\sum_{\tau\in\mathcal T_3}t_q(\tau)=0\quad(0\le q\le288),\qquad \sum_{\tau\in\mathcal T_3}t_{289}(\tau)=84M .
```
Consequently, for integers $`z_0,\dots,z_{289}`$ and a positive integer
$`\mathrm{scale}`$, with $`\delta=z_{289}/\mathrm{scale}`$,
``` math
\begin{equation}
\label{eq:q1925-target}
 \sum_{\tau\in\mathcal T_3}\sum_{q=0}^{289}\frac{z_q}{\mathrm{scale}}\,t_q(\tau)=84\,\delta\,M .
\end{equation}
```*

</div>

<div class="proof">

*Proof.* *Conditional terms.* Fix the first two slots $`\tau_0,\tau_1`$
and sum over the seven completions $`\tau_2=k\notin\{\tau_0,\tau_1\}`$.
By Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(1),
$`\sum_ku_kP_k=3I-u_0X-u_1Y`$ and $`\sum_ku_k=9-u_0-u_1`$. Hence
``` math
\sum_kL=3I-u_0X-u_1Y-\tfrac{9-u_0-u_1}{3}I+u_0\bigl(X-\tfrac13I\bigr)+u_1\bigl(Y-\tfrac13I\bigr)=0,\qquad
 \sum_k\Delta=(9-u_0-u_1)-(9-u_0-u_1)=0 .
```
Every term of $`\Gamma(f)`$ has the form $`F\cdot\Phi(L)`$ or
$`F\cdot\Delta`$, where $`F`$ depends only on $`(\tau_0,\tau_1)`$
(through $`f,r,s,\sigma_Y,A,X,Y`$) and $`\Phi`$ is real linear. So each
term sums to zero over the completions.

*Row terms.* Fix $`\tau_0`$ and sum over the eight choices
$`\tau_1=j\ne\tau_0`$, for fixed $`f=f(u_0)`$. Then $`\sum_ju_j=9-u_0`$,
$`\sum_ju_j\mathop{\mathrm{tr}}(XP_j)=\mathop{\mathrm{tr}}\bigl(X(3I-u_0X)\bigr)=3-u_0`$
and
$`\sum_ju_j\mathop{\mathrm{tr}}(AP_j)=\mathop{\mathrm{tr}}\bigl(A(3I-u_0X)\bigr)=3s`$,
because $`AX=0`$. Each of the three row terms therefore sums to zero
over $`j`$. They do not depend on $`\tau_2`$, so the sum over
$`\mathcal T_3`$ is seven times this zero.

*Last term.* Each slot is the first entry of $`8\cdot7=56`$ ordered
triples. Hence
$`\sum_\tau u_{\tau_0}s_{\tau_0}/6=\frac{56}{6}\sum_ku_ks_k=\frac{56\cdot9}{6}M=84M`$. ◻

</div>

In the certificate the vector $`z`$ has exactly $`290`$ entries, and the
verifier asserts this. In all four certificate files of this section the
entries $`z_{176}`$ and $`z_{177}`$ are zero; they multiply
$`r^3\Delta s`$ and $`r^3\Delta\sigma_Y`$ in $`\Gamma(1)`$. This is a
property of the data and is not used.

The verifier records the target as cost terms at local slot $`0`$. A
term $`\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(AW)`$ for a word $`W`$
in $`X,Y,Z,I`$ is recorded as the Hermitian part of the matrix monomial
of $`W`$: a word $`P_{c_1}P_{c_2}\cdots P_{c_m}`$ is the monomial
$`(c_1,c_m,\{4c_\iota+c_{\iota+1}:c_\iota\ne c_{\iota+1}\})`$, and a
closed trace $`\mathop{\mathrm{tr}}(P_{c_1}\cdots P_{c_m})`$ adds the
closing edge $`4c_m+c_1`$. The factor $`r^h`$ is expanded as
$`\sum_{\eta}\binom{h}{\eta}2^\eta(-1)^{h-\eta}\omega^\eta`$ with
$`\omega=g_{\{1,4\}}`$.

#### Positive blocks and their test values

All integer coefficients of a certificate are divided by the positive
integer $`\mathrm{scale}`$ of the file. This division is implicit in
every total below.

###### Triple blocks.

A triple block is
$`\beta=[\textit{mode},i,j,\textit{factors},S,\textit{rows},\textit{lower}]`$
with
$`\textit{mode}\in\{\mathrm T,\mathrm S,\mathrm B,\mathrm P,\mathrm R\}`$,
local slots $`i,j\in\{0,1,2\}`$, a list *factors* of signed tags, a set
$`S\subseteq\{0,1,2\}`$, rows $`(t_r,\gamma_r)_{r<n}`$ and the lower
triangle of a symmetric integer matrix $`B^\beta`$. Each row has a
multiset $`t_r`$ of positive tags in $`\{1,2,3\}`$ and a generator
$`\gamma_r`$ on the local slots $`\{0,1,2\}`$; all generators of a block
have column lists of the same length. A positive tag $`\phi`$ stands for
$`u_{\tau_{\phi-1}}`$, a negative tag for
$`3-u_{\tau_{\left\lvert \phi\right\rvert-1}}`$. For
$`\tau\in\mathcal T_3`$ put
``` math
\Phi_\beta(\tau)=\prod_{\phi\in\textit{factors}}\begin{cases}u_{\tau_{\phi-1}},&\phi>0\\3-u_{\tau_{\left\lvert \phi\right\rvert-1}},&\phi<0\end{cases},\qquad
 H_\beta(\tau)=\Phi_\beta(\tau)\,\det\bigl(G_{ab}(\tau)\bigr)_{a,b\in S}\sum_{r,s}B^\beta_{rs}\,u_\tau^{t_r}u_\tau^{t_s}\,\gamma_r(\tau)\gamma_s(\tau)^*,
```
where $`u_\tau^{t_r}=\prod_{\phi\in t_r}u_{\tau_{\phi-1}}`$. If
$`B^\beta\succ0`$, then $`H_\beta(\tau)\succeq0`$ by
Lemma <a href="#lem:q1925-psd" data-reference-type="ref"
data-reference="lem:q1925-psd">94</a> and $`u\le3`$. If the generators
are scalars, $`H_\beta(\tau)`$ is a number $`h_\beta(\tau)\ge0`$; in the
modes T, S, B, P it is used as the matrix $`h_\beta(\tau)I`$. The *test
value* of $`\beta`$ at $`\tau`$ is
``` math
\theta_\beta(\tau)=\begin{cases}
 \mathop{\mathrm{tr}}(A_{\tau_i}H) & \mathrm S,\\
 \mathop{\mathrm{tr}}\bigl((A_{\tau_j}-A_{\tau_i})H\bigr)+\bigl[(1-2\alpha)s_{\tau_i}-\alpha s_{\tau_j}\bigr]\mathop{\mathrm{tr}}H & \mathrm B,\\
 h\,(s_{\tau_i}-s_{\tau_j}/R) & \mathrm R\ (\text{scalar rows only}),\\
 s_{\tau_i}\mathop{\mathrm{tr}}\bigl[H\bigl(3I-\textstyle\sum_{a=0}^2u_{\tau_a}P_{\tau_a}\bigr)\bigr] & \mathrm P,\\
 \mathop{\mathrm{tr}}(A_{\tau_i}H)-\alpha\,s_{\tau_i}\mathop{\mathrm{tr}}H & \mathrm T,
 \end{cases}
 \qquad H=H_\beta(\tau).
```
In mode T the matrix $`H_\beta(\tau)`$ is also recorded as an *effect
assigned to the local slot* $`i`$. Put
``` math
L_3^{\circ}=\sum_{\tau\in\mathcal T_3}\ \sum_{\beta:\ \textit{mode}\ne\mathrm T}\theta_\beta(\tau)\ \ge0,\qquad
 \Lambda_3=\sum_{\tau\in\mathcal T_3}\ \sum_{\beta:\ \textit{mode}=\mathrm T}\theta_\beta(\tau).
```
The inequality $`L_3^\circ\ge0`$ follows from
Lemma <a href="#lem:q1925-tests" data-reference-type="ref"
data-reference="lem:q1925-tests">89</a>. The raw loss $`\Lambda_3`$ has
no sign; Section <a href="#sec:q1925-D3" data-reference-type="ref"
data-reference="sec:q1925-D3">9.9</a> corrects it.

###### Quartet blocks.

A quartet block is
$`\beta=[\textit{mode},S,\textit{rows},\textit{lower}]`$ with
$`\textit{mode}\in\{\mathrm T,\mathrm B,\mathrm S,\mathrm R\}`$ and
$`S\subseteq\{0,1,2,3\}`$. Each row is an integer combination
$`\rho_r=\sum_\iota c_{r\iota}\gamma_{r\iota}`$ of generators on the
local slots $`\{0,1,2,3\}`$. For $`\tau\in\mathcal T_4`$ put
$`H_\beta(\tau)=\det(G_{ab}(\tau))_{a,b\in S}\sum_{r,s}B^\beta_{rs}\rho_r(\tau)\rho_s(\tau)^*\succeq0`$.
The test value $`\theta_\beta(\tau)`$ is given by the same table with
$`(i,j)=(0,1)`$; mode P does not occur. In mode T the effect
$`H_\beta(\tau)`$ is assigned to local slot $`0`$, and local slot $`3`$
is the *excluded slot*. Put
``` math
L_4^\circ=\sum_{\tau\in\mathcal T_4}w_\tau\sum_{\beta:\ \textit{mode}\ne\mathrm T}\theta_\beta(\tau)\ \ge0,\qquad
 \Lambda_4=\sum_{\tau\in\mathcal T_4}w_\tau\sum_{\beta:\ \textit{mode}=\mathrm T}\theta_\beta(\tau).
```

###### Expansion into cost terms.

Every test value is a finite real combination of *cost terms*
$`\mathop{\mathrm{tr}}(A_{\tau_a}\mu(\tau))`$, with weights
$`u_\tau^e`$. Indeed, expand
$`H_\beta(\tau)=\sum_\mu h_\mu\,u_\tau^{e_\mu}\mu(\tau)`$
with <a href="#eq:q1925-product" data-reference-type="eqref"
data-reference="eq:q1925-product">[eq:q1925-product]</a>, the
multiplication of $`\Phi_\beta`$ (a polynomial with integer
coefficients, nonnegative on the configurations) and the determinant
expansion of the Gram minor. Write
$`\mathop{\mathrm{tr}}\mu=n_\mu\hat\mu`$ by
Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
data-reference="lem:q1925-monomials">91</a>(3), so that
$`s_{\tau_a}\mathop{\mathrm{tr}}\mu(\tau)=n_\mu\mathop{\mathrm{tr}}(A_{\tau_a}\hat\mu(\tau))`$.
Then, per monomial $`\mu`$ of $`H`$ with coefficient $`h_\mu`$:

- S: $`h_\mu\mathop{\mathrm{tr}}(A_{\tau_i}\mu)`$;

- B:
  $`h_\mu\bigl[-\mathop{\mathrm{tr}}(A_{\tau_i}\mu)+\mathop{\mathrm{tr}}(A_{\tau_j}\mu)+(1-2\alpha)n_\mu\mathop{\mathrm{tr}}(A_{\tau_i}\hat\mu)-\alpha n_\mu\mathop{\mathrm{tr}}(A_{\tau_j}\hat\mu)\bigr]`$;

- R:
  $`h_\mu\bigl[\mathop{\mathrm{tr}}(A_{\tau_i}\mu)-R^{-1}\mathop{\mathrm{tr}}(A_{\tau_j}\mu)\bigr]`$
  for scalar $`\mu`$;

- P: $`3h_\mu n_\mu\mathop{\mathrm{tr}}(A_{\tau_i}\hat\mu)`$ at the
  weight $`u^{e_\mu}`$, and
  $`-h_\mu\mathop{\mathrm{tr}}(A_{\tau_i}\mu_{[c]})`$ at the weight
  $`u^{e_\mu}u_{\tau_c}`$ for $`c=0,1,2`$, where
  $`\mu_{[c]}=(-1,-1,x\cup\{4b+c,4c+a\})`$ for $`\mu=(a,b,x)`$ (loops
  deleted) and $`\mu_{[c]}=\mu`$ for scalar $`\mu`$; this is
  $`\mathop{\mathrm{tr}}(\mu P_{\tau_c})`$;

- T:
  $`h_\mu\bigl[\mathop{\mathrm{tr}}(A_{\tau_i}\mu)-\alpha n_\mu\mathop{\mathrm{tr}}(A_{\tau_i}\hat\mu)\bigr]`$,
  and $`h_\mu\mu`$ is added to the effect at local slot $`i`$.

#### Conditional matrix squares

<div id="lem:cond-squares" class="lemma">

**Lemma 96** (Conditional matrix squares; written proof). *Let
$`k_0\ne k_1`$ be slots and $`K=[9]\setminus\{k_0,k_1\}`$. Let
$`(\varphi_k)_{k\in K}`$ be vectors in $`\mathbb{C}^3`$, or all scalars.
Then
``` math
\begin{equation}
\label{eq:q1925-cond}
 H_0=\Bigl(\sum_{k\in K}u_k\varphi_k\Bigr)\Bigl(\sum_{l\in K}u_l\varphi_l\Bigr)^*\succeq0,\qquad
 H_1=\sum_{k\in K}u_k\varphi_k\varphi_k^*-\frac13\sum_{k,l\in K}u_ku_l\,G_{kl}\,\varphi_k\varphi_l^*\succeq0,
\end{equation}
```
where $`G_{kl}=\psi_k^*\psi_l`$.*

</div>

<div class="proof">

*Proof.* $`H_0`$ is an outer square. For $`H_1`$ let $`D`$ be the
$`3\times\left\lvert K\right\rvert`$ matrix with columns
$`\sqrt{u_k}\,\psi_k`$ and $`F`$ the matrix with columns
$`\sqrt{u_k}\,\varphi_k`$, $`k\in K`$.
Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(1) gives
$`DD^*=\sum_{k\in K}u_kP_k\preceq\sum_{k\in[9]}u_kP_k=3I`$. Hence
$`\left\lVert D\right\rVert^2\le3`$ and $`D^*D\preceq3I`$. Since
$`(D^*D)_{kl}=\sqrt{u_ku_l}\,G_{kl}`$,
``` math
H_1=F\Bigl(I-\tfrac13D^*D\Bigr)F^*\succeq0 .
```
 ◻

</div>

A *kernel block* is
$`\kappa=[\textit{mode},e,(\gamma_1,\dots,\gamma_n),\textit{lower}]`$
with $`\textit{mode}\in\{\mathrm B,\mathrm S,\mathrm R\}`$, type
$`e\in\{0,1\}`$, generators $`\gamma_r`$ on the local slots
$`\{0,1,2\}`$ and a symmetric integer matrix $`B^\kappa\succ0`$. For an
ordered pair $`(k_0,k_1)`$ of distinct slots and $`k\in K`$, the
generator is evaluated at the triple $`(k_0,k_1,k)`$. Write
$`B^\kappa=\sum_q\beta_q\beta_q^{\mathsf T}`$ and put
$`\varphi^{(q)}_k=\sum_r(\beta_q)_r\gamma_r(k_0,k_1,k)`$. The same
vectors $`\varphi^{(q)}_k`$ are used for every completion $`k`$.
Summing <a href="#eq:q1925-cond" data-reference-type="eqref"
data-reference="eq:q1925-cond">[eq:q1925-cond]</a> over $`q`$ gives the
positive semidefinite matrix
``` math
H_\kappa(k_0,k_1)=\sum_{r,s}B^\kappa_{rs}\sum_{k,l\in K}\varpi_e(k,l)\,\gamma_r(k_0,k_1,k)\,\gamma_s(k_0,k_1,l)^*,\qquad
 \varpi_0(k,l)=u_ku_l,\quad \varpi_1(k,l)=u_k[k=l]-\tfrac13u_ku_lG_{kl}.
```
The factorization of $`B^\kappa`$ is used only in this argument; the
verifier expands both triangles of $`B^\kappa`$ directly. Apply test S,
B or R of the block at the slots $`(k_0,k_1)`$, that is, with local
$`(i,j)=(0,1)`$ in the table of
Section <a href="#sec:q1925-blocks" data-reference-type="ref"
data-reference="sec:q1925-blocks">9.5</a>, and multiply by
$`u_{k_0}u_{k_1}`$. Summing over ordered pairs gives
``` math
L_{\mathrm{pair}}=\sum_{(k_0,k_1)}u_{k_0}u_{k_1}\sum_\kappa\theta_\kappa\bigl(H_\kappa(k_0,k_1)\bigr)\ \ge0 .
```
Split $`H_\kappa`$ into the terms with $`k=l`$ and the terms with
$`k\ne l`$. Since every test is linear in $`H`$, this splits
$`L_{\mathrm{pair}}`$:

- *Diagonal part.* The terms $`k=l`$ give, over the ordered triples
  $`\tau=(k_0,k_1,k)\in\mathcal T_3`$, the weight
  $`u_{\tau_0}u_{\tau_1}\bigl(e\,u_{\tau_2}+c_eu_{\tau_2}^2\bigr)`$ with
  $`c_0=1`$, $`c_1=-\frac13`$. These are triple terms at the exponents
  $`(1,1,1)`$ and $`(1,1,2)`$, with the generators of both factors at
  the local slots $`(0,1,2)`$. Their total is $`L_{\mathrm{diag}}`$.

- *Off-diagonal part.* The terms $`k\ne l`$ give, over the ordered
  quartets $`\tau=(k_0,k_1,k,l)\in\mathcal T_4`$, the weight
  $`w_\tau\,c_e\,G_{23}^{\,e}`$ (with $`G_{23}^0=1`$). The first factor
  uses $`\gamma_r`$ at the local slots $`(0,1,2)`$, the second uses
  $`\gamma_s`$ with local slot $`2`$ renamed to $`3`$. Their total is
  $`L_{\mathrm{off}}`$.

The same coefficient matrix supplies both parts. The only sign
information used about them is
``` math
\begin{equation}
\label{eq:q1925-pair}
 L_{\mathrm{off}}+L_{\mathrm{diag}}=L_{\mathrm{pair}}\ge0 .
\end{equation}
```
Neither $`L_{\mathrm{off}}`$ nor $`L_{\mathrm{diag}}`$ is claimed to be
nonnegative.

#### Zero identities and transfers

###### Zero identities.

A zero entry is $`[k,a,b,x,r]`$ with an array index $`k\in\{0,1,2\}`$,
lists $`a,b`$ of local quartet slots of a common length $`3`$ or $`4`$,
an edge list $`x`$ on $`\{0,1,2,3\}`$ and an integer $`r`$. Its matrix
is $`r\,g_x\,\Xi_{a,b}`$ if the length is $`3`$, and
$`r\,g_x\det(G_{a_\iota b_{\iota'}})I`$ if the length is $`4`$. By
Lemma <a href="#lem:adjugate-identity" data-reference-type="ref"
data-reference="lem:adjugate-identity">92</a>(2),(3) it vanishes at
every $`\tau\in\mathcal T_4`$. For $`k=0`$ it is paired with
$`A_{\tau_0}`$ and weighted by $`w_\tau`$; for $`k=1`$ it is added to
the matrix array; for $`k=2`$ (length $`4`$ only) its scalar part is
added to the trace array of
Section <a href="#sec:q1925-D4" data-reference-type="ref"
data-reference="sec:q1925-D4">9.10</a>. Every zero entry contributes the
number $`0`$ to every total; it only changes the representation of the
totals.

###### Transfers.

A transfer entry is $`[0,a,b,x,z,r]`$ with a matrix monomial
$`\mu=(a,b,x)`$ on the local quartet slots, an *eliminated slot*
$`z\in\{1,2,3\}`$ and an integer $`r`$. Its quartet value is (the letter
$`Y`$ for transfer totals follows the source and is unrelated to the
projector $`Y=P_{\tau_1}`$ of
Section <a href="#sec:q1925-target" data-reference-type="ref"
data-reference="sec:q1925-target">9.4</a>)
``` math
Y_\mu=r\sum_{\tau\in\mathcal T_4}w_\tau\,\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\bigl(A_{\tau_0}\mu(\tau)\bigr),\qquad Y=\sum_{\text{transfer entries}}Y_\mu .
```
The slot $`z`$ occurs as a *column* once for each edge $`4\ell+z`$ and
once if $`a=z`$; it occurs as a *conjugate column* once for each edge
$`4z+m`$ and once if $`b=z`$. The entry is admissible if both counts are
equal and at most $`1`$. Then $`\mu(\tau)`$ is linear in $`P_{\tau_z}`$:
$`\mu(\tau)=\mathcal L(P_{\tau_z})`$ for a linear map $`\mathcal L`$
that depends on the other three slots, and $`\mu`$ does not involve
$`\psi_{\tau_z}`$ at all if the counts are $`0`$.

<div id="def:q1925-elimination" class="definition">

**Definition 97** (Slot elimination). For an admissible $`\mu`$ define
the *identity part* $`\mu^{I}`$ and, for each retained local slot
$`h\ne z`$, the *substitution* $`\mu^{z\to h}`$:

- if the counts are $`0`$: $`\mu^{I}=\mu^{z\to h}=\mu`$;

- if edges $`4\ell+z`$ and $`4z+m`$ occur: $`\mu^{I}`$ replaces both by
  the single edge $`4\ell+m`$ (deleted if $`\ell=m`$);

- if $`a=z`$ and the edge $`4z+m`$ occurs:
  $`\mu^{I}=(m,b,x\setminus\{4z+m\})`$;

- if $`b=z`$ and the edge $`4\ell+z`$ occurs:
  $`\mu^{I}=(a,\ell,x\setminus\{4\ell+z\})`$;

- if $`a=b=z`$: $`\mu^{I}=(-1,-1,x)`$;

- $`\mu^{z\to h}`$ renames $`z`$ to $`h`$ everywhere and deletes the
  resulting loops.

Put $`c_\mu=3`$ if the counts are $`1`$ and $`c_\mu=9`$ if they are
$`0`$.

</div>

<div id="lem:q1925-transfer" class="lemma">

**Lemma 98** (Transfer identity; written proof). *Let $`\mu`$ be
admissible with eliminated slot $`z\in\{1,2,3\}`$. Let
$`\sigma\in\mathcal T_3`$, and for a slot $`t\notin\sigma`$ let
$`\sigma\oplus_zt\in\mathcal T_4`$ be the quartet that has $`t`$ at
position $`z`$ and the entries of $`\sigma`$, in order, at the other
positions. Relabel $`\mu^{I}`$ and $`\mu^{z\to h}`$ to the triple
positions by the order-preserving map
$`\{0,1,2,3\}\setminus\{z\}\to\{0,1,2\}`$. Then
``` math
\sum_{t\notin\sigma}u_t\,\mu(\sigma\oplus_zt)=c_\mu\,\mu^{I}(\sigma)-\sum_{h=0}^{2}u_{\sigma_h}\,\mu^{z\to h}(\sigma).
```
Consequently
``` math
Y_\mu=r\sum_{\sigma\in\mathcal T_3}u_\sigma^{(1,1,1)}\Bigl[c_\mu\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\bigl(A_{\sigma_0}\mu^{I}(\sigma)\bigr)-\sum_{h=0}^2u_{\sigma_h}\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\bigl(A_{\sigma_0}\mu^{z\to h}(\sigma)\bigr)\Bigr].
```*

</div>

<div class="proof">

*Proof.* If $`\mu`$ does not involve $`\psi_{\tau_z}`$, the claim is
$`\sum_{t\notin\sigma}u_t=9-\sum_hu_{\sigma_h}`$. Otherwise
$`\mu(\sigma\oplus_zt)=\mathcal L(P_t)`$ and
Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(1) gives
$`\sum_{t\notin\sigma}u_tP_t=3I-\sum_hu_{\sigma_h}P_{\sigma_h}`$. By
linearity it remains to identify $`\mathcal L(I)`$ and
$`\mathcal L(P_{\sigma_h})`$. The single column $`\psi_z`$ and the
single conjugate column $`\psi_z^*`$ combine into one factor $`P_z`$:
$`G_{\ell z}G_{zm}=\psi_\ell^*P_z\psi_m`$,
$`G_{zm}\psi_z\psi_b^*=P_z\psi_m\psi_b^*`$,
$`G_{\ell z}\psi_a\psi_z^*=\psi_a\psi_\ell^*P_z`$, and
$`\psi_z\psi_z^*=P_z`$. Replacing $`P_z`$ by $`I`$ gives $`\mu^{I}`$;
replacing it by $`P_{\sigma_h}`$ gives the same expressions with $`z`$
renamed to $`h`$, where $`G_{hh}=1`$. The weight is
$`w_{\sigma\oplus_zt}=u_t\,u_\sigma^{(1,1,1)}`$. Since $`z\ne0`$, the
cost slot $`\tau_0=\sigma_0`$ is retained. Real parts commute with the
finite sums. ◻

</div>

In the bookkeeping below, $`+Y`$ is entered in the quartet array of
costs and $`-Y`$, in the triple form of
Lemma <a href="#lem:q1925-transfer" data-reference-type="ref"
data-reference="lem:q1925-transfer">98</a>, is entered in the triple
costs. The two entries cancel exactly. The verifier asserts
admissibility of every transfer and $`z\ne0`$.

#### Bookkeeping and canonical forms

The verifier collects all contributions into finitely many coefficients.
This section states the grouping rules and why they preserve the totals.

<div id="lem:q1925-relabel" class="lemma">

**Lemma 99** (Relabelling; written proof). *Let $`e\in\mathbb{N}^3`$,
let $`a`$ be a local slot, $`\mu`$ a matrix monomial on $`\{0,1,2\}`$
and $`p`$ a permutation of $`\{0,1,2\}`$. Define $`e'`$ by
$`e'_{p(c)}=e_c`$. Then
``` math
\sum_{\tau\in\mathcal T_3}u_\tau^e\mathop{\mathrm{tr}}\bigl(A_{\tau_a}\mu(\tau)\bigr)=\sum_{\tau\in\mathcal T_3}u_\tau^{e'}\mathop{\mathrm{tr}}\bigl(A_{\tau_{p(a)}}(p\cdot\mu)(\tau)\bigr).
```
More precisely, for each unordered triple $`\{k,k',k''\}`$ the two sums
restricted to its six orders agree term by term after the bijection
$`\tau'\mapsto\tau'\circ p`$. The same holds for effects: the effect
$`\mu`$ at local slot $`a`$ with weight $`u^e`$ equals, after summation
over the six orders of an unordered triple, the effect $`p\cdot\mu`$ at
local slot $`p(a)`$ with weight $`u^{e'}`$. The analogous statements
hold on $`\mathcal T_4`$ for permutations of $`\{0,1,2,3\}`$, and for
the adjoint $`\mu^*`$ in place of $`\mu`$ when real parts are taken.*

</div>

<div class="proof">

*Proof.* For $`\tau=\tau'\circ p`$ one has $`\tau_a=\tau'_{p(a)}`$,
$`u_\tau^e=\prod_cu_{\tau'_{p(c)}}^{e_c}=u_{\tau'}^{e'}`$ and
$`\mu(\tau)=(p\cdot\mu)(\tau')`$ by
Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
data-reference="lem:q1925-monomials">91</a>(4). The map
$`\tau'\mapsto\tau'\circ p`$ permutes the orders of each unordered
tuple. For adjoints,
$`\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(A\mu^*)=\mathop{\mathrm{Re}}\overline{\mathop{\mathrm{tr}}(A\mu)}=\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(A\mu)`$
for Hermitian $`A`$. ◻

</div>

###### Triple canonical form.

For $`e\in\mathbb{N}^3`$ let $`\bar e`$ be its decreasing rearrangement,
$`\Pi_e=\{p\in S_3:\ e_c=\bar e_{p(c)}\text{ for }c=0,1,2\}`$ and
$`g_e=\left\lvert \Pi_e\right\rvert`$, the order of the stabilizer of
$`\bar e`$. A contribution with coefficient $`\xi`$, weight $`u^e`$,
cost slot $`a`$ and monomial $`\mu`$ is recorded by adding $`\xi`$ to
the coefficient of $`p\cdot\mu`$ in the polynomial $`C_{\bar e,p(a)}`$,
for *every* $`p\in\Pi_e`$. A raw T effect is recorded the same way in
$`T_{\bar e,p(a)}`$. By
Lemma <a href="#lem:q1925-relabel" data-reference-type="ref"
data-reference="lem:q1925-relabel">99</a>, each $`p\in\Pi_e`$ gives an
equal sum, so the recorded polynomials represent $`g_{\bar e}`$ copies,
and the totals are recovered with the factor $`1/g_{\bar e}`$. In the
certificates the sorted exponents that occur are the ten vectors
``` math
(0,0,0),\ (1,0,0),\ (1,1,0),\ (1,1,1),\ (2,0,0),\ (2,1,0),\ (2,1,1),\ (2,2,0),\ (3,0,0),\ (3,1,0).
```
The triple contributions are: the target
terms <a href="#eq:q1925-target" data-reference-type="eqref"
data-reference="eq:q1925-target">[eq:q1925-target]</a>; the negative
transfer terms of
Lemma <a href="#lem:q1925-transfer" data-reference-type="ref"
data-reference="lem:q1925-transfer">98</a>; the expanded test values of
all triple blocks, including the raw T losses; and the diagonal part of
the kernel blocks. With $`\mathcal C`$ the resulting total,
``` math
\begin{equation}
\label{eq:q1925-book3}
 \mathcal C:=\sum_{\tau\in\mathcal T_3}\sum_{\bar e}\frac{u_\tau^{\bar e}}{g_{\bar e}}\sum_{a=0}^2\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\bigl(A_{\tau_a}C_{\bar e,a}(\tau)\bigr)=84\delta M-Y+L_3^\circ+\Lambda_3+L_{\mathrm{diag}} .
\end{equation}
```
Each $`T_{\bar e,a}(\tau)`$ is Hermitian: within one block the pairs
$`(r,s)`$ and $`(s,r)`$ have the same weight exponent and equal
coefficients $`B_{rs}=B_{sr}`$, and relabelling commutes with adjoints.

###### Quartet arrays.

The quartet contributions are collected in three arrays of real
coefficients on equivalence classes of monomials.

- *Array 0 (costs).* A contribution
  $`\xi\,w_\tau\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}(A_{\tau_a}\mu(\tau))`$
  is discarded if $`a`$ is an endpoint of $`\mu`$ (its value is $`0`$ by
  Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
  data-reference="lem:q1925-monomials">91</a>(5)). Otherwise $`\xi`$ is
  added to the class of $`\mu`$ under the relabellings $`p\in S_4`$ with
  $`p(a)=0`$ and under adjoints. Contributions: the cost terms of all
  quartet tests (including the raw T losses), $`L_{\mathrm{off}}`$, the
  transfers $`+Y`$ and the zero entries with $`k=0`$.

- *Array 1 (centred effects).* For each quartet T block, the monomials
  of $`H-\frac13\mathop{\mathrm{tr}}(H)I`$, with the class under the
  relabellings $`p\in S_4`$ with $`p(3)=3`$ and under adjoints. Zero
  entries with $`k=1`$ are added to this array.

- *Array 2 (marked traces).* For each quartet T block and each mark
  $`c\in\{0,1,2\}`$, the scalar monomials of $`\mathop{\mathrm{tr}}H`$
  with coefficient $`2`$ if $`c=0`$ (the assigned slot) and $`-1`$ if
  $`c\in\{1,2\}`$, with the class under the relabellings $`p\in S_4`$
  with $`p(c)=0`$, $`p(3)=3`$ and under complex conjugation. Zero
  entries with $`k=2`$ are added to this array.

Let $`Q_k(\nu)`$ be the total coefficient of the class $`\nu`$ in array
$`k`$, and put $`e_k=\sum_\nu\left\lvert Q_k(\nu)\right\rvert`$. (The
letter $`e_k`$ for these sums follows the source; it is unrelated to the
exponent vectors $`e`$.) By
Lemma <a href="#lem:q1925-relabel" data-reference-type="ref"
data-reference="lem:q1925-relabel">99</a>,
``` math
\begin{equation}
\label{eq:q1925-book4}
 \sum_{\tau\in\mathcal T_4}w_\tau\sum_\nu Q_0(\nu)\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\bigl(A_{\tau_0}\nu(\tau)\bigr)=Y+L_4^\circ+\Lambda_4+L_{\mathrm{off}},
\end{equation}
```
where $`\nu(\tau)`$ is evaluated at any representative of the class with
the cost moved to slot $`0`$.

#### Triple correction and the charge $`D_3`$

<div id="def:q1925-bound" class="definition">

**Definition 100** (Coefficient bounds). Let $`Z=\sum_\mu z_\mu\mu`$ be
a finite real combination of matrix monomials on $`\{0,1,2\}`$. The
*cycle reduction* repeatedly takes a scalar monomial $`(-1,-1,x)`$ whose
edge list contains the three edges $`1,6,8`$ (the cycle
$`G_{01}G_{12}G_{20}`$), and replaces $`G_{01}G_{12}G_{20}I`$ by
$`-\bigl(\Xi_{(0,1,2),(0,1,2)}-G_{01}G_{12}G_{20}I\bigr)`$, multiplied
by $`g_{x\setminus\{1,6,8\}}`$. Then

- $`b(Z)`$ is the sum of the absolute values of the coefficients after
  the reduction;

- $`b_a(Z)`$ is the same sum after omitting the monomials with endpoint
  $`a`$.

</div>

The replacement uses $`\Xi_{(0,1,2),(0,1,2)}=0`$
(Lemma <a href="#lem:adjugate-identity" data-reference-type="ref"
data-reference="lem:adjugate-identity">92</a>(2)), in which the cycle
appears in $`\det(G)`$ with coefficient $`+1`$. So the reduction does
not change the value of $`Z(\tau)`$. The other scalar terms of
$`\Xi_{(0,1,2),(0,1,2)}`$ are $`1`$, $`-G_{01}G_{10}`$,
$`-G_{02}G_{20}`$, $`-G_{12}G_{21}`$ and $`G_{02}G_{21}G_{10}`$; each
contains at most one of the edges $`1,6,8`$. Hence each replacement
lowers the number of edges from $`\{1,6,8\}`$ in scalar monomials by at
least two, and the reduction terminates. The source note phrases
termination as a decrease of the number of copies of the cycle; the edge
count is the decreasing quantity. Since the reduction of each monomial
is a fixed linear combination, the result does not depend on the order
of the replacements. By
Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
data-reference="lem:q1925-monomials">91</a>(1),(5),
``` math
\begin{equation}
\label{eq:q1925-bnorm}
 \left\lVert Z(\tau)\right\rVert\le b(Z),\qquad \left\lvert \mathop{\mathrm{tr}}\bigl(A_{\tau_a}Z(\tau)\bigr)\right\rvert\le s_{\tau_a}\,b_a(Z)\qquad(\tau\in\mathcal T_3).
\end{equation}
```

Fix a sorted exponent $`\bar e`$. Write $`T_a=T_{\bar e,a}`$,
$`C_a=C_{\bar e,a}`$ and $`U=T_0+T_1+T_2`$. Define
``` math
K_a=\bigl(2\mathop{\mathrm{tr}}U-3\mathop{\mathrm{tr}}T_a\bigr)I-3U,\qquad h_{\bar e}=\frac19\max_{a}b(K_a),
 \qquad d_{\bar e,a}=b_a\Bigl(C_a+\tfrac19\bigl(K_a-\alpha\mathop{\mathrm{tr}}(K_a)I\bigr)\Bigr)+v\,h_{\bar e}.
```
Here $`\mathop{\mathrm{tr}}`$ is applied monomialwise by
Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
data-reference="lem:q1925-monomials">91</a>(3). Put
``` math
N_t=9\cdot3^{\max(0,t-1)}\quad(t\ge0),\qquad
 D_{3,\bar e}=\frac{N_{\bar e_0}N_{\bar e_1}N_{\bar e_2}}{g_{\bar e}}\sum_{a=0}^2R^{[\bar e_a=0]}\,d_{\bar e,a},\qquad
 D_3=\sum_{\bar e}D_{3,\bar e}.
```

<div id="lem:q1925-triple-charge" class="lemma">

**Lemma 101** (Triple charge; written proof). *Let $`\Lambda_3'`$ be the
sum, over unordered triples of slots, of the losses of the corrected
effects defined in the proof, and $`L_3=L_3^\circ+\Lambda_3'`$. Then
$`L_3\ge0`$ and
``` math
\begin{equation}
\label{eq:q1925-D3}
 84\delta M-Y+L_3+L_{\mathrm{diag}}\le D_3\,M .
\end{equation}
```*

</div>

<div class="proof">

*Proof.* *The corrected effects.* Fix $`\bar e`$ and
$`\tau\in\mathcal T_3`$. The matrix $`K_a(\tau)`$ is Hermitian, and
$`\left\lVert K_a(\tau)\right\rVert\le b(K_a)\le9h_{\bar e}`$
by <a href="#eq:q1925-bnorm" data-reference-type="eqref"
data-reference="eq:q1925-bnorm">[eq:q1925-bnorm]</a>. Hence
$`K_a(\tau)/9+h_{\bar e}I\succeq0`$. Put $`T'_a=T_a+K_a/9+h_{\bar e}I`$.
From
$`\mathop{\mathrm{tr}}K_a=3\mathop{\mathrm{tr}}U-9\mathop{\mathrm{tr}}T_a`$
and $`\sum_aK_a=3\mathop{\mathrm{tr}}(U)I-9U`$,
``` math
\mathop{\mathrm{tr}}T'_a=\tfrac13\mathop{\mathrm{tr}}U+3h_{\bar e}\ \ (a=0,1,2),\qquad T'_0+T'_1+T'_2=\Bigl(\tfrac13\mathop{\mathrm{tr}}U+3h_{\bar e}\Bigr)I.
```
Now fix an unordered triple $`\{k,k',k''\}`$ of slots. For each of its
labels $`l`$ let $`F_l`$ be the sum, over the six orders $`\tau`$ of the
triple and over $`\bar e`$, of
$`g_{\bar e}^{-1}u_\tau^{\bar e}T'_{\bar e,a}(\tau)`$ with $`\tau_a=l`$.
By Lemma <a href="#lem:q1925-relabel" data-reference-type="ref"
data-reference="lem:q1925-relabel">99</a>, the raw part of $`F_l`$
equals the sum of the original T block effects $`H_\beta(\tau)`$
assigned to $`l`$, over the six orders. That sum is positive
semidefinite by
Section <a href="#sec:q1925-blocks" data-reference-type="ref"
data-reference="sec:q1925-blocks">9.5</a>. The correction part of
$`F_l`$ is a sum of positive semidefinite matrices with nonnegative
weights $`u^{\bar e}_\tau`$. Hence $`F_l\succeq0`$. Each pair
$`(\tau,\bar e)`$ contributes equal traces to the three labels and a
multiple of $`I`$ to their sum. So the three $`F_l`$ have a common trace
$`t`$ and sum to $`tI`$.
Lemma <a href="#lem:q1925-tests" data-reference-type="ref"
data-reference="lem:q1925-tests">89</a>(T) shows that their loss
$`\sum_l[\mathop{\mathrm{tr}}(A_lF_l)-\alpha s_lt]`$ is nonnegative.
Summing over unordered triples gives $`\Lambda_3'\ge0`$, and $`L_3\ge0`$
follows from $`L_3^\circ\ge0`$.

*The cost of the correction.* The added part $`K_a/9+h_{\bar e}I`$ at
slot $`\tau_a`$ changes the loss by
$`\mathop{\mathrm{tr}}\bigl(A_{\tau_a}(K_a-\alpha\mathop{\mathrm{tr}}(K_a)I)\bigr)/9+(1-3\alpha)h_{\bar e}s_{\tau_a}`$,
and $`1-3\alpha=v`$. Hence
``` math
\Lambda_3'=\Lambda_3+\sum_{\tau}\sum_{\bar e}\frac{u_\tau^{\bar e}}{g_{\bar e}}\sum_a\Bigl[\tfrac19\mathop{\mathrm{tr}}\bigl(A_{\tau_a}(K_a-\alpha\mathop{\mathrm{tr}}(K_a)I)(\tau)\bigr)+v\,h_{\bar e}s_{\tau_a}\Bigr].
```
Add this to <a href="#eq:q1925-book3" data-reference-type="eqref"
data-reference="eq:q1925-book3">[eq:q1925-book3]</a>. Since the
left-hand side is real, it equals its real part, and
``` math
84\delta M-Y+L_3+L_{\mathrm{diag}}=\sum_{\tau}\sum_{\bar e}\frac{u_\tau^{\bar e}}{g_{\bar e}}\sum_a\Bigl[\mathop{\mathrm{Re}}\mathop{\mathrm{tr}}\Bigl(A_{\tau_a}\bigl(C_a+\tfrac19(K_a-\alpha\mathop{\mathrm{tr}}(K_a)I)\bigr)(\tau)\Bigr)+v\,h_{\bar e}s_{\tau_a}\Bigr]
 \le\sum_{\bar e}\frac1{g_{\bar e}}\sum_ad_{\bar e,a}\sum_\tau u_\tau^{\bar e}s_{\tau_a},
```
by <a href="#eq:q1925-bnorm" data-reference-type="eqref"
data-reference="eq:q1925-bnorm">[eq:q1925-bnorm]</a>.

*Weight sums.* The terms $`u_\tau^{\bar e}s_{\tau_a}`$ are nonnegative.
Extending the sum from $`\mathcal T_3`$ to all of $`[9]^3`$ gives
$`\sum_\tau u_\tau^{\bar e}s_{\tau_a}\le\prod_{c\ne a}\bigl(\sum_ku_k^{\bar e_c}\bigr)\cdot\sum_ku_k^{\bar e_a}s_k`$.
For $`t=0`$, $`\sum_ku_k^0=9`$; for $`t\ge1`$, $`u_k^t\le3^{t-1}u_k`$
gives $`\sum_ku_k^t\le3^{t-1}\cdot9`$. So $`\sum_ku_k^t\le N_t`$. For
$`t\ge1`$, $`\sum_ku_k^ts_k\le3^{t-1}\sum_ku_ks_k=N_tM`$. For $`t=0`$,
$`\sum_ks_k\le9RM=N_0RM`$ by
Lemma <a href="#lem:q1925-slots" data-reference-type="ref"
data-reference="lem:q1925-slots">88</a>(4). Hence
$`\sum_\tau u_\tau^{\bar e}s_{\tau_a}\le N_{\bar e_0}N_{\bar e_1}N_{\bar e_2}R^{[\bar e_a=0]}M`$,
and <a href="#eq:q1925-D3" data-reference-type="eqref"
data-reference="eq:q1925-D3">[eq:q1925-D3]</a> follows.

*Averaging.* The verifier computes $`C_a`$, $`T_a`$, $`K_a`$ and
$`h_{\bar e}`$ from the $`g_{\bar e}`$-fold recorded polynomials and
divides the result by $`g_{\bar e}`$. All these quantities are
positively homogeneous of degree one in the recorded data, so this
equals the computation on the average over $`\Pi_e`$. The average
removes any dependence of the bound on the chosen representative. ◻

</div>

#### Quartet correction and the charge $`D_4`$

<div id="lem:q1925-quartet-charge" class="lemma">

**Lemma 102** (Quartet charge; written proof). *Let $`e_0,e_1,e_2`$ be
the coefficient sums of the quartet arrays
(Section <a href="#sec:q1925-bookkeeping" data-reference-type="ref"
data-reference="sec:q1925-bookkeeping">9.8</a>), and put
``` math
h_4=2e_1+\tfrac29e_2,\qquad D_4=9\cdot8\cdot7\cdot6\cdot\bigl(\tfrac98\bigr)^3\,(e_0+h_4).
```
Let $`\Lambda_4'`$ be the sum of the losses of the corrected quartet
effects defined in the proof, and $`L_4=L_4^\circ+\Lambda_4'`$. Then
$`L_4\ge0`$ and
``` math
\begin{equation}
\label{eq:q1925-D4}
 Y+L_4+L_{\mathrm{off}}\le D_4\,M .
\end{equation}
```*

</div>

<div class="proof">

*Proof.* *Array 0.*
By <a href="#eq:q1925-book4" data-reference-type="eqref"
data-reference="eq:q1925-book4">[eq:q1925-book4]</a> and
Lemma <a href="#lem:q1925-monomials" data-reference-type="ref"
data-reference="lem:q1925-monomials">91</a>(1),(5),
``` math
Y+L_4^\circ+\Lambda_4+L_{\mathrm{off}}\le e_0\sum_{\tau\in\mathcal T_4}w_\tau s_{\tau_0}.
```

*Effects of one exclusion.* Fix an unordered triple $`\{k,k',k''\}`$ and
an excluded slot $`m\notin\{k,k',k''\}`$. The six quartets
$`\tau=(\sigma,m)`$, with $`\sigma`$ an order of the triple, all have
the weight $`w=u_ku_{k'}u_{k''}u_m`$. For a label $`l`$ of the triple
let $`T_l`$ be the sum of $`w\,H_\beta(\tau)`$ over these six quartets
and the quartet T blocks $`\beta`$ with $`\tau_0=l`$. Then
$`T_l\succeq0`$. Put $`U=T_k+T_{k'}+T_{k''}`$ and
$`\bar\tau=\mathop{\mathrm{tr}}U/3`$. The matrix $`U-\bar\tau I`$ is the
six-order sum of $`w(H_\beta-\frac13\mathop{\mathrm{tr}}(H_\beta)I)`$,
plus zero identities. By
Lemma <a href="#lem:q1925-relabel" data-reference-type="ref"
data-reference="lem:q1925-relabel">99</a> it equals $`w`$ times the
six-order sum of the array-1 classes. That sum is Hermitian, so it
equals the sum of $`Q_1(\nu)`$ times the Hermitian parts of the class
representatives, each of norm at most $`1`$. Hence
$`\left\lVert U-\bar\tau I\right\rVert\le6e_1w`$. For a label $`l`$ the
six-order sum of the marked traces equals
$`2\mathop{\mathrm{tr}}T_l-\sum_{l'\ne l}\mathop{\mathrm{tr}}T_{l'}=3(\mathop{\mathrm{tr}}T_l-\bar\tau)`$.
After the relabelling that moves the mark to slot $`0`$ and fixes slot
$`3`$, two orders remain, those with $`\sigma_0=l`$. Hence
$`3\left\lvert \mathop{\mathrm{tr}}T_l-\bar\tau\right\rvert\le2e_2w`$.

*Correction.* Put
$`T'_l=T_l+(\bar\tau-\mathop{\mathrm{tr}}T_l)I/3-(U-\bar\tau I)/3+h_4wI`$.
The added matrix lies between $`0`$ and $`2h_4wI`$, because
$`\left\lVert (U-\bar\tau I)/3\right\rVert\le2e_1w`$ and
$`\left\lvert \bar\tau-\mathop{\mathrm{tr}}T_l\right\rvert/3\le\frac29e_2w`$.
Hence $`T'_l\succeq0`$. A direct computation gives
$`\mathop{\mathrm{tr}}T'_l=\bar\tau+3h_4w`$ for each $`l`$ and
$`\sum_lT'_l=(\bar\tau+3h_4w)I`$.
Lemma <a href="#lem:q1925-tests" data-reference-type="ref"
data-reference="lem:q1925-tests">89</a>(T) gives a nonnegative loss for
$`(T'_l)_l`$. An added matrix $`0\preceq\Upsilon\preceq2h_4wI`$ at label
$`l`$ changes the loss by
$`\mathop{\mathrm{tr}}(A_l\Upsilon)-\alpha s_l\mathop{\mathrm{tr}}\Upsilon\le\mathop{\mathrm{tr}}(A_l\Upsilon)\le2h_4w\,s_l`$.

*Summation.* Let $`\Lambda_4'`$ be the sum of these corrected losses
over all unordered triples and exclusions. Then $`\Lambda_4'\ge0`$, so
$`L_4\ge0`$, and
$`\Lambda_4'\le\Lambda_4+\sum 2h_4w\,(s_k+s_{k'}+s_{k''})`$. In one
unordered quartet each label lies in three of the four triples. So the
correction cost per unordered quartet is at most
$`6h_4w\sum_{l}s_l=h_4\sum_\tau w_\tau s_{\tau_0}`$, the sum over its
$`24`$ orders. Therefore
``` math
Y+L_4+L_{\mathrm{off}}\le(e_0+h_4)\sum_{\tau\in\mathcal T_4}w_\tau s_{\tau_0}.
```

*Weight sum.*
$`\sum_{\tau\in\mathcal T_4}w_\tau s_{\tau_0}=\sum_ku_ks_k\cdot3!\,e_3(u_{-k})`$,
where $`e_3(u_{-k})`$ is the third elementary symmetric polynomial of
the eight weights $`u_{k'}`$, $`k'\ne k`$. These are nonnegative with
sum $`9-u_k\le9`$. Maclaurin’s inequality gives
$`e_3\le\binom83(9/8)^3`$. (Equivalently, replacing two of the weights
by their mean keeps their sum and does not decrease $`e_3`$.) Hence
$`\sum_\tau w_\tau s_{\tau_0}\le6\binom83(\frac98)^3\cdot9M=9\cdot8\cdot7\cdot6\cdot(\frac98)^3M`$. ◻

</div>

#### Conclusion

<div id="def:q1925-net" class="definition">

**Definition 103** (Net). The *net* of a certificate is
$`N=84\delta-D_3-D_4`$, with $`\delta=z_{289}/\mathrm{scale}`$, $`D_3`$
from Section <a href="#sec:q1925-D3" data-reference-type="ref"
data-reference="sec:q1925-D3">9.9</a> and $`D_4`$ from
Lemma <a href="#lem:q1925-quartet-charge" data-reference-type="ref"
data-reference="lem:q1925-quartet-charge">102</a>.

</div>

<div class="proof">

*Proof of
Theorem <a href="#thm:q1925-criterion" data-reference-type="ref"
data-reference="thm:q1925-criterion">87</a>.* Suppose that
$`D_{v}\!\left(E\right)\notin\mathrm{Sim}_3(\Omega)`$ for some finite
$`E`$, and use the nine-slot data of
Section <a href="#sec:q1925-slots" data-reference-type="ref"
data-reference="sec:q1925-slots">9.2</a>. The structural checks
guarantee that every block matrix is positive definite
(Lemma <a href="#lem:q1925-bareiss" data-reference-type="ref"
data-reference="lem:q1925-bareiss">93</a>), that every transfer is
admissible, and that the bookkeeping of
Section <a href="#sec:q1925-bookkeeping" data-reference-type="ref"
data-reference="sec:q1925-bookkeeping">9.8</a> is the one described.
Add <a href="#eq:q1925-D3" data-reference-type="eqref"
data-reference="eq:q1925-D3">[eq:q1925-D3]</a>
and <a href="#eq:q1925-D4" data-reference-type="eqref"
data-reference="eq:q1925-D4">[eq:q1925-D4]</a>. The transfer total $`Y`$
cancels, and <a href="#eq:q1925-pair" data-reference-type="eqref"
data-reference="eq:q1925-pair">[eq:q1925-pair]</a> gives
``` math
84\delta M\le84\delta M+L_3+L_4+L_{\mathrm{pair}}\le(D_3+D_4)M .
```
Since $`M>0`$, $`84\delta\le D_3+D_4`$, that is, $`N\le0`$. This
contradicts $`N>0`$. ◻

</div>

<div class="proof">

*Proof of Theorems <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>,
<a href="#thm:qutrit-34" data-reference-type="ref"
data-reference="thm:qutrit-34">83</a>
and <a href="#thm:qutrit-151" data-reference-type="ref"
data-reference="thm:qutrit-151">84</a>.* The replays of
Section <a href="#sec:q1925-verification" data-reference-type="ref"
data-reference="sec:q1925-verification">9.14</a> check (F1)–(F7) for the
three files and compute their nets exactly. The nets are the positive
fractions stated in the theorems.
Theorem <a href="#thm:q1925-criterion" data-reference-type="ref"
data-reference="thm:q1925-criterion">87</a> applies. ◻

</div>

Table <a href="#tab:qutrit1925-charges" data-reference-type="ref"
data-reference="tab:qutrit1925-charges">10</a> lists the ten triple
charges $`D_{3,\bar e}`$, the target $`84\delta`$, $`D_3`$, $`D_4`$ and
the net for $`v=19/25`$ and $`v=3/4`$. For $`v=151/200`$ the replay
gives $`84\delta=96554093808711/\allowbreak 8796093022208`$,
$`D_3=4434898891879815831/\allowbreak 605825629248762675200`$,
$`D_4=2011932388537841259/\allowbreak 56520175323499724800`$ and net
$`211971359341989283090371/\allowbreak 19386420135960405606400`$.

| Quantity | $`V=19/25`$ ( ) | $`V=3/4`$ ( ) |
|:---|:---|:---|
| $`D_{3,(0,0,0)}`$ | $`90849561201/14073748835532800`$ | $`5417005815/985162418487296`$ |
| $`D_{3,(1,0,0)}`$ | $`10960609079799/49258120924364800`$ | $`9022054387257/4925812092436480`$ |
| $`D_{3,(1,1,0)}`$ | $`798171767559/3518437208883200`$ | $`9025410415059/4925812092436480`$ |
| $`D_{3,(1,1,1)}`$ | $`5895395379/219902325555200`$ | $`172800163593/703687441776640`$ |
| $`D_{3,(2,0,0)}`$ | $`3291162901479/49258120924364800`$ | $`742686935391/4925812092436480`$ |
| $`D_{3,(2,1,0)}`$ | $`10530870296157/6157265115545600`$ | $`683026664031/61572651155456`$ |
| $`D_{3,(2,1,1)}`$ | $`40052951523/615726511554560`$ | $`485366281029/703687441776640`$ |
| $`D_{3,(2,2,0)}`$ | $`170668762641/439804651110400`$ | $`2676542257899/1231453023109120`$ |
| $`D_{3,(3,0,0)}`$ | $`52730307207/3518437208883200`$ | $`17534833101/1231453023109120`$ |
| $`D_{3,(3,1,0)}`$ | $`114845793219/2462906046218240`$ | $`958381378713/4925812092436480`$ |
| target $`84\delta`$ | $`220551059295/274877906944`$ | $`130961342284353/4398046511104`$ |
| $`D_3=\sum_e D_{3,e}`$ | $`273331917656739/98516241848729600`$ | $`12828746392047/703687441776640`$ |
| $`D_4`$ | $`81843430625451/1759218604441600`$ | $`7385256029091717/22517998136852480`$ |
| net $`84\delta-D_3-D_4`$ | $`14837787123729201/19703248369745920`$ | $`662726296582250139/22517998136852480`$ |
| net (decimal) | $`\approx 0.7530629897`$ | $`\approx 29.4309597396`$ |

Exact charges of the certificates for
Theorems <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>
and <a href="#thm:qutrit-34" data-reference-type="ref"
data-reference="thm:qutrit-34">83</a>, as coefficients of the mean trace
$`M`$. The ten triple charges $`D_{3,e}`$ are indexed by the sorted
weight exponent $`e=(e_0,e_1,e_2)`$; their sum is $`D_3`$
in <a href="#eq:q1925-D3" data-reference-type="eqref"
data-reference="eq:q1925-D3">[eq:q1925-D3]</a>. $`D_4`$ is the quartet
charge of <a href="#eq:q1925-D4" data-reference-type="eqref"
data-reference="eq:q1925-D4">[eq:q1925-D4]</a>. Every entry is printed
by ; the identities $`D_3=\sum_e D_{3,e}`$ and net $`=84\delta-D_3-D_4`$
were rechecked in exact arithmetic. {#tab:qutrit1925-charges}

The size of the net is not comparable between files: the vector $`z`$ is
defined only up to a positive factor, and each file fixes
$`\mathrm{scale}=2^{45}`$. Only the sign of the net matters. The
certificates leave most of the target after the charges:
$`N/(84\delta)\approx0.939`$ at $`19/25`$ and $`\approx0.988`$ at
$`3/4`$. This is not slack in the visibility. The cancellations in
$`C_{\bar e,a}`$ depend on $`v`$: the same coefficients with the
visibility field changed to $`77/100`$ give a negative net
(Section <a href="#sec:q1925-verification" data-reference-type="ref"
data-reference="sec:q1925-verification">9.14</a>).

#### Alternative certificate with a free pair term

The file (SHA-256 ) is checked by (SHA-256 ). That script imports and
changes only the treatment of kernel blocks of type $`0`$.

<div id="prop:q1925-affine" class="proposition">

**Proposition 104** (Free pair term; computer-assisted (exact)). *In a
kernel block of type $`0`$, let some generators carry a tag
$`\vartheta\in\{(0,0),(1,0),(0,1)\}`$ and use only the local slots
$`0,1`$; the other generators are untagged. Write the coefficient matrix
as $`\sum_q\beta_q\beta_q^{\mathsf T}`$. For an ordered pair
$`(k_0,k_1)`$ of distinct slots, $`k\in K`$ and each $`q`$ put
``` math
\varphi^{(q)}_k=\sum_{r\ \text{untagged}}(\beta_q)_r\,\gamma_r(k_0,k_1,k),\qquad
 b^{(q)}=\sum_{r\ \text{tagged}}(\beta_q)_r\,u_{k_0}^{\vartheta_{r,0}}u_{k_1}^{\vartheta_{r,1}}\,\gamma_r(k_0,k_1),
```
where $`\vartheta_r=(\vartheta_{r,0},\vartheta_{r,1})`$ is the tag of
row $`r`$. Then
``` math
H_0'(k_0,k_1)=\sum_q\Bigl(b^{(q)}+\sum_{k\in K}u_k\varphi^{(q)}_k\Bigr)\Bigl(b^{(q)}+\sum_{l\in K}u_l\varphi^{(q)}_l\Bigr)^*\succeq0 .
```
The certificate , with $`H_0'`$ in place of $`H_0`$ for its kernel
blocks of type $`0`$, has the exact net
$`1137500628808064973/\allowbreak 1379227385882214400>0`$. It gives a
second proof of
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.*

</div>

<div class="proof">

*Proof.* $`H_0'`$ is a sum of outer squares; the verifier checks the
coefficient matrix positive definite on the whole block, tagged and
untagged rows together. Expand the squares and sum over $`q`$; this
replaces $`\sum_q\beta_q\beta_q^{\mathsf T}`$ by the matrix itself.
Products of two untagged generators are treated as in
Section <a href="#sec:q1925-kernels" data-reference-type="ref"
data-reference="sec:q1925-kernels">9.6</a>, using the principal
submatrix of untagged generators. A product of a tagged generator
$`\vartheta`$ with an untagged one at completion $`k`$ is a triple term
at the exponent $`(1,1,1)+(\vartheta,0)`$. A product of two tagged
generators $`\vartheta,\vartheta'`$ does not involve a completion. It is
written as $`\frac17`$ times its sum over the seven completions, which
is a triple term at the exponent
$`(1,1,0)+(\vartheta,0)+(\vartheta',0)`$. All parts keep the factor
$`u_{k_0}u_{k_1}`$ of the test. Only the sum of all parts is used, as
in <a href="#eq:q1925-pair" data-reference-type="eqref"
data-reference="eq:q1925-pair">[eq:q1925-pair]</a>. The remaining
argument is unchanged. The verifier multiplies its internal integer
multiplier by $`7`$ so that the division by $`7`$ is exact. ◻

</div>

The replay of
Section <a href="#sec:q1925-verification" data-reference-type="ref"
data-reference="sec:q1925-verification">9.14</a> gives
$`84\delta=3770837350539/\allowbreak 4398046511104`$,
$`D_3=899973178641711/\allowbreak 344806846470553600`$ and
$`D_4=845593298089767/\allowbreak 28147497671065600`$ for this file. The
file is optional;
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> rests on .

#### Certificate format

This section specifies the files , , and precisely enough for an
independent implementation. A file is a gzip-compressed JSON object. All
numbers are JSON integers of arbitrary size, except the visibility.

###### Top-level keys.

  
The visibility as a string . The verifier compares it with the
command-line value.

  
A positive integer, the common divisor of all coefficients. All four
files use $`2^{45}=35184372088832`$.

  
A list of $`290`$ integers $`z_0,\dots,z_{289}`$ with $`z_{289}>0`$;
$`z_q/\mathrm{scale}`$ multiplies the target term $`t_q`$ of
Section <a href="#sec:q1925-target" data-reference-type="ref"
data-reference="sec:q1925-target">9.4</a>.

  
A list of entries $`[0,a,b,x,z,r]`$
(Section <a href="#sec:q1925-transfers" data-reference-type="ref"
data-reference="sec:q1925-transfers">9.7</a>). Either $`a=b=-1`$, or
$`a,b\in\{0,1,2,3\}`$. The edge list $`x`$ has edges on $`\{0,1,2,3\}`$,
$`z\in\{1,2,3\}`$, and $`r`$ is an integer.

  
A list of triple blocks
$`[\textit{mode},i,j,\textit{factors},S,\textit{rows},\textit{lower}]`$
(Section <a href="#sec:q1925-blocks" data-reference-type="ref"
data-reference="sec:q1925-blocks">9.5</a>). Each row is
$`[\textit{tags},\textit{columns},\textit{edges}]`$: *tags* is a list of
integers in $`\{1,2,3\}`$, *columns* a list of at most two distinct
local slots in $`\{0,1,2\}`$, *edges* an edge list on $`\{0,1,2\}`$. The
entries of *factors* are in $`\{\pm1,\pm2,\pm3\}`$. $`S`$ is a list of
distinct local slots.

  
A list of quartet blocks
$`[\textit{mode},S,\textit{rows},\textit{lower}]`$. Each row is a list
of pairs $`[c,[\textit{columns},\textit{edges}]]`$ with an integer $`c`$
and a generator on $`\{0,1,2,3\}`$.

  
A list of kernel blocks
$`[\textit{mode},e,\textit{generators},\textit{lower}]`$
(Section <a href="#sec:q1925-kernels" data-reference-type="ref"
data-reference="sec:q1925-kernels">9.6</a>), with generators
$`[\textit{columns},\textit{edges}]`$ on $`\{0,1,2\}`$. In each
generator is $`[\vartheta,[\textit{columns},\textit{edges}]]`$ with
$`\vartheta\in\{[\,],[0,0],[1,0],[0,1]\}`$.

  
A list of zero entries $`[k,a,b,x,r]`$
(Section <a href="#sec:q1925-transfers" data-reference-type="ref"
data-reference="sec:q1925-transfers">9.7</a>).

An edge is the integer $`4a+b`$ for local slots $`a\ne b`$. The *lower*
list of a block with $`n`$ rows has $`n(n+1)/2`$ entries, the lower
triangle in row order $`(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),\dots`$.

###### Structural checks.

The verifier asserts the following; any failure stops it with a nonzero
exit code.

(F1)  
Types: every number except is an integer; $`0<v<1`$;
$`\mathrm{scale}>0`$; has $`290`$ entries and $`z_{289}>0`$; modes lie
in $`\{\mathrm T,\mathrm S,\mathrm B,\mathrm P,\mathrm R\}`$ for
triples, $`\{\mathrm T,\mathrm B,\mathrm S,\mathrm R\}`$ for quartets
and $`\{\mathrm B,\mathrm S,\mathrm R\}`$ for kernels; $`e\in\{0,1\}`$.

(F2)  
Every coefficient matrix passes
Lemma <a href="#lem:q1925-bareiss" data-reference-type="ref"
data-reference="lem:q1925-bareiss">93</a>.

(F3)  
Ranges: slots, tags and subsets are in range; edges have distinct
endpoints in the local slot set; column lists have at most two distinct
entries; all generators of a block have column lists of one length; R
blocks have scalar generators; mode P occurs only in triples.

(F4)  
Every transfer is admissible
(Section <a href="#sec:q1925-transfers" data-reference-type="ref"
data-reference="sec:q1925-transfers">9.7</a>), with $`z\ne0`$.

(F5)  
Zero entries have lists of equal length $`3`$ or $`4`$; array $`k=2`$
only with length $`4`$.

(F6)  
Every division in the rational bookkeeping is exact after multiplication
by
$`3\operatorname{lcm}(42,8,\operatorname{den}\alpha,\operatorname{num}R)`$;
for this multiplier is further multiplied by $`7`$.

(F7)  
The net is computed exactly as in
Definition <a href="#def:q1925-net" data-reference-type="ref"
data-reference="def:q1925-net">103</a>, and $`N>0`$.

###### Implementation conventions.

A reimplementation that wants to reproduce the printed fractions exactly
must use the same grouping. Edge lists are kept sorted. The triple
canonical form is the one of
Section <a href="#sec:q1925-bookkeeping" data-reference-type="ref"
data-reference="sec:q1925-bookkeeping">9.8</a>, with all $`p\in\Pi_e`$.
The array classes are those of
Section <a href="#sec:q1925-bookkeeping" data-reference-type="ref"
data-reference="sec:q1925-bookkeeping">9.8</a>; the verifier represents
a class by the lexicographically smallest tuple
$`(a,b,\textit{sorted edges})`$ among its members. The cycle reduction
of Definition <a href="#def:q1925-bound" data-reference-type="ref"
data-reference="def:q1925-bound">100</a> is applied before taking
absolute values. Kernel blocks enter the triple polynomials at
$`(1,1,2)`$ with coefficient $`c_e`$ and, for $`e=1`$, at $`(1,1,1)`$
with coefficient $`1`$. Their off-diagonal monomials get the extra edge
$`11`$ ($`=G_{23}`$) when $`e=1`$. Any other valid grouping gives a
valid bound, but possibly a different net.

###### Counts.

The four files have the same block structure: the modes, rows,
generators, subsets, factor lists, zero-entry shapes and transfer
monomials coincide, and only the integer coefficients differ. in
addition has tagged generators. The counts below were recomputed from
the files.

<div class="center">

| Component | , , |  |
|:---|:---|:---|
| triple blocks | $`4780`$: T $`630`$, S $`630`$, B $`965`$, P $`70`$, R $`2485`$ | same |
| rows / max rows / matrix entries | $`44038`$ / $`90`$ / $`545582`$ | same |
| column lengths of rows | $`0`$: $`11656`$; $`1`$: $`28764`$; $`2`$: $`3618`$ | same |
| quartet blocks | $`292`$: T $`109`$, B $`109`$, S $`63`$, R $`11`$ | same |
| rows / max rows / matrix entries | $`7046`$ / $`129`$ / $`147435`$ | same |
| kernel blocks | $`51`$: (B,0) $`12`$, (B,1) $`9`$, (S,0) $`12`$, (S,1) $`9`$, (R,0) $`5`$, (R,1) $`4`$ | same |
| generators / max / matrix entries | $`568`$ / $`30`$ / $`4840`$ | $`775`$ / $`45`$ / $`9097`$ |
| tagged generators | none | $`69`$ each of $`(0,0),(1,0),(0,1)`$ |
| zero entries | $`693`$: $`(k,\text{len})=(0,3)`$ $`310`$, $`(1,3)`$ $`310`$, $`(0,4)`$ $`18`$, $`(1,4)`$ $`18`$, $`(2,4)`$ $`37`$ | same |
| transfers | $`786`$: $`z=1`$: $`79`$, $`z=2`$: $`221`$, $`z=3`$: $`486`$ | same |
| monomial types | scalar $`210`$, $`a=b`$: $`262`$, $`a\ne b`$: $`314`$ | same |
| target vector | $`290`$ entries, $`288`$ nonzero ($`z_{176}=z_{177}=0`$) | same |

</div>

Of the $`4780`$ triple blocks, $`2100`$ have a factor list with a
negative tag, $`2060`$ have $`S=\emptyset`$, $`701`$ each have
$`S=\{0,1\},\{0,2\},\{1,2\}`$, and $`617`$ have $`S=\{0,1,2\}`$. The P
blocks have $`(i,j)=(0,0)`$ ($`35`$), $`(1,0)`$ ($`21`$) and $`(2,0)`$
($`14`$); the index $`j`$ is not used by P. The total number of positive
blocks is $`4780+292+51=5123`$. The values
$`\delta=z_{289}/\mathrm{scale}`$ are
$`10502431395/\allowbreak 1099511627776`$ ( ),
$`6236254394493/\allowbreak 17592186044416`$ ( ),
$`4597813990891/\allowbreak 35184372088832`$ ( ) and
$`179563683359/\allowbreak 17592186044416`$ ( ).

#### Verification record

###### Environment.

The replays ran on macOS (Darwin 25.4.0, 12 cores, 24 GiB) with Python
3.15.2 from the standard library only. Each command ran in a new empty
directory as , with assertions enabled. Up to five commands ran
concurrently, so wall times include contention. The logs are in .

###### Exact replays.

All of the following exited with code $`0`$.

<div class="center">

| Command (verifier, data, visibility) | Exact net | Wall (s) | Peak RSS (MB) |
|:---|:---|---:|---:|
|  | $`14837787123729201/\allowbreak 19703248369745920`$ | $`20.9`$ | $`114.7`$ |
|  | $`662726296582250139/\allowbreak 22517998136852480`$ | $`19.6`$ | $`118.7`$ |
|  | $`211971359341989283090371/\allowbreak 19386420135960405606400`$ | $`19.2`$ | $`122.2`$ |
|  | $`1137500628808064973/\allowbreak 1379227385882214400`$ | $`16.6`$ | $`131.4`$ |
|  | as for | $`16.3`$ | $`133.1`$ |
|  | as for | $`15.7`$ | $`121.7`$ |
|  | $`14837787123729201/\allowbreak 19703248369745920`$ | $`34.8`$ | $`108.8`$ |
|  | $`662726296582250139/\allowbreak 22517998136852480`$ | $`33.2`$ | $`99.9`$ |
|  | $`211971359341989283090371/\allowbreak 19386420135960405606400`$ | $`32.7`$ | $`99.6`$ |

</div>

The four nets of and agree with the fractions recorded in the source
logs , , and . The arithmetic $`84\delta-D_3-D_4=N`$ and
$`D_3=\sum_{\bar e}D_{3,\bar e}`$ was rechecked in exact arithmetic from
the printed values.

###### Files.

SHA-256 prefixes (first 16 hex digits); all files match the shipped .

<div class="center">

|     |     |     |     |
|:----|:----|:----|:----|
|     |     |     |     |
|     |     |     |     |
|     |     |     |     |
|     |     |     |     |
|     |     |     |     |
|     |     |     |     |

</div>

###### What the cross-check verifies.

The file is the original encoding of the same solution. Its coefficient
lists are ordered by generator lists that the first implementation
constructs in code. The translator rewrites it with explicit rows,
minors and identities. Running the translator on gives a file whose
decompressed JSON is byte-identical to that of (SHA-256 of the
decompressed content for both). The same holds for against ( ) and for
against ( ). The gzip containers differ only in compression. Therefore
and contain the same integer certificate. The cross-check is a check of
the *implementation*: two independently written programs, and , evaluate
the same mathematical inequality on the same data and print the same
fraction. It is not an independent second certificate. is not
stand-alone. It imports $`16`$ further modules from the directories , ,
, , , , , and at ; their hashes are in the log . The field
$`\__nxx_tt:n {lo} =0.4`$ in is inert: with the flag $`=0`$, adds no
trace-interval tests and asserts that the trace-interval array is zero,
and it prints “unrestricted”. The alternative certificate is a different
solution with different coefficients and a different net.

###### Negative controls.

rejected a negative first pivot in the first triple, quartet and kernel
block, a singular and an indefinite $`2\times2`$ matrix, a weight tag
$`4`$, and a transfer that eliminates the cost slot. With all $`51`$
kernel blocks removed it reported the negative net
$`-7384578618559164482133/\allowbreak 7881299347898368`$ at $`19/25`$
and $`-1153985191348616965773/\allowbreak 1125899906842624`$ at $`3/4`$;
restoring them in a different summation order gave the stated positive
nets. These numbers only show that the conditional squares are needed
for these particular coefficients. They give no upper bound on $`v_3`$.
Ten further corruptions, each changing one item of a copy of a
certificate, were all rejected with exit code $`1`$:

<div class="center">

| Change (file) | Verifier | Rejection |
|:---|:---|:---|
| $`z_{289}\times10`$ ( ) |  | net $`-48680917953230799/\allowbreak 19703248369745920`$ |
| visibility field $`19/25\to77/100`$ ( ) |  | net $`-15437545492530173341728537/\allowbreak 575531884880278323200`$ |
| $`z_0\mapsto z_0+10^{12}`$ ( ) |  | net $`-11006610886721277963/\allowbreak 98516241848729600`$ |
| last diagonal entry of triple block $`2390\to-1`$ |  | pivot assertion |
| entry $`(1,0)`$ of quartet block $`100\to10^{30}`$ |  | pivot assertion |
| diagonal entry $`(1,1)`$ of kernel block $`7\to0`$ |  | pivot assertion |
| first edge of transfer $`400\to`$ loop edge $`5`$ |  | edge assertion |
| $`z_{289}\times10`$ ( ) |  | net $`-48680917953230799/\allowbreak 19703248369745920`$ |
| first kernel coefficient negated ( ) |  | pivot assertion |
| tagged generator moved to slot $`2`$ ( ) |  | slot assertion |

</div>

###### Floating-point checks of this restatement.

Three floating-point computations, which are **floating-point only** and
not part of any proof, compare the description in this section with on
random configurations. (i) On a configuration without the frame
condition, the sum over $`\mathcal T_3`$ of each target term $`t_q`$ as
defined in Section <a href="#sec:q1925-target" data-reference-type="ref"
data-reference="sec:q1925-target">9.4</a> agrees with the verifier’s
cost polynomial for the unit vector $`z=e_q`$, for all $`290`$ indices,
to relative accuracy $`7\times10^{-14}`$. On a frame configuration the
first $`289`$ sums vanish to $`2\times10^{-13}`$ and the last equals
$`84M`$. (ii) For $`25`$ randomly chosen transfers of , the direct
quartet sum $`Y_\mu`$ equals both the verifier’s array-0 entry and the
negative of its triple insertion, to $`4\times10^{-13}`$. (iii) For one
kernel block of each $`(\textit{mode},e)`$, $`L_{\mathrm{pair}}`$
computed directly
from <a href="#eq:q1925-cond" data-reference-type="eqref"
data-reference="eq:q1925-cond">[eq:q1925-cond]</a> equals the verifier’s
$`L_{\mathrm{diag}}+L_{\mathrm{off}}`$ to $`9\times10^{-13}`$ relative
to the cancelling parts. The scripts and logs are in the log directory.

# Part III. Polar bases and the Hesse configuration (work in progress)

### Status of Part III

<span id="sec:part3-status" data-label="sec:part3-status"></span>

**Work in progress.** Part III records results of the continuing
research on the Hesse configuration, frozen at commit . That research
continues after this snapshot. The results below are exact and their
checkers replay, but they are reported here for completeness only. They
are not among the claims of the N22 contribution that this paper
supports, which are the universal bounds of Parts I and II and the
restricted bounds of Part IV.

None of the statements in Part III is a bound on $`v_3`$. The sharp
polar theorem concerns a restricted family of strategies. The local and
stability theorems concern neighbourhoods of Hesse configurations. The
conjecture $`v_3=v_{\mathrm{H}}`$ remains open.

### The sharp polar bound, local theorems at the Hesse visibility, and polar stability

This section works in dimension $`d=3`$. It concerns the conjectured
qutrit value
``` math
v_{\mathrm{H}}=\frac{1+4\cos(\pi/9)}{6}=0.7931284138\ldots
```
and proves three results.

1.  Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
    data-reference="thm:sharp-polar">113</a> is a sharp lower bound for
    a polar objective of contact rays and contact weights. Equality
    holds exactly for the Hesse configuration. It is a **written
    proof**.

2.  Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a> gives two local statements
    at the exact visibility $`v_{\mathrm{H}}`$. Part (1) concerns input
    measurements in a Frobenius ball of radius $`1/270`$ around the
    Hesse measurement. Part (2) concerns contact rays in an
    operator-norm ball of radius $`1/50`$ around the Hesse rays, with
    arbitrary costs. Both parts rest on a frame estimate for $`72`$
    polar bases on a $`55`$-dimensional space
    (Proposition <a href="#prop:hesse-frame" data-reference-type="ref"
    data-reference="prop:hesse-frame">116</a>). The theorem is
    **computer-assisted (exact)**.

3.  Theorem <a href="#thm:polar-stability" data-reference-type="ref"
    data-reference="thm:polar-stability">120</a> shows that a polar
    objective within $`10^{-8}`$ of its minimum forces the contact rays
    into the ball of
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(2). It is a **written
    proof**. Its consequence for costs
    (Corollary <a href="#cor:polar-cost" data-reference-type="ref"
    data-reference="cor:polar-cost">121</a>) is **computer-assisted
    (exact)**, because it uses
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(2).

Remark <a href="#rem:polar-scope" data-reference-type="ref"
data-reference="rem:polar-scope">122</a> states what these results imply
for $`v_3`$ and what they do not imply. None of them proves
$`v_3=v_{\mathrm{H}}`$.
Remark <a href="#rem:old-tube" data-reference-type="ref"
data-reference="rem:old-tube">123</a> states the earlier neighbourhood
of radius $`1/12000`$ at visibility $`3/4`$ and separates it from the
radii of this section.

###### Sources.

Paths are relative to at commit . The sources are (SHA-256 prefix ), ( )
and ( ). An earlier form of
Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a> is ( ). The proofs below follow
the sources. Every step has been rederived for this paper, and every
rational constant has been recomputed
(Section <a href="#sec:polar-replay" data-reference-type="ref"
data-reference="sec:polar-replay">10.9</a>).

###### Conventions.

The inner product is $`\langle x,y\rangle=x^*y`$. For matrices,
$`\left\lVert \cdot\right\rVert_F`$ is the Frobenius norm and
$`\left\lVert \cdot\right\rVert_{\rm op}`$ is the operator norm. For a
tuple $`Z=(Z_i)_i`$ of Hermitian matrices,
$`\left\lVert Z\right\rVert_F=(\sum_i\left\lVert Z_i\right\rVert_F^2)^{1/2}`$.
Throughout, $`\omega=e^{2\pi i/3}`$. For a rank-one projector $`P`$ put
$`Q=I-P`$. Every Hermitian $`X`$ splits as
$`X=PXP+\mathrm{off}_P(X)+QXQ`$ with $`\mathrm{off}_P(X)=PXQ+QXP`$. The
three parts are orthogonal for the Hilbert–Schmidt inner product. The
sources write *loss* for $`-\sigma`$. This section uses the surplus
$`\sigma`$ of
Definition <a href="#def:surplus" data-reference-type="ref"
data-reference="def:surplus">13</a>.

#### The constants

Put $`c_9=\cos(\pi/9)`$ and define
``` math
T_{\rm H}=3(1+2v_{\mathrm{H}})=4+4c_9,\qquad
 b_{\rm H}=\frac{T_{\rm H}(T_{\rm H}-6)}{4},\qquad
 \alpha_{\rm H}=\frac{1-v_{\mathrm{H}}}{3}.
```
For $`u\in\mathbb{R}`$ put $`b(u)=u(u-6)/4`$, so
$`b_{\rm H}=b(T_{\rm H})`$.

<div id="lem:polar-constants" class="lemma">

**Lemma 105** (Minimal polynomials and rational isolation; written
proof).

1.  *$`c_9`$ is the unique root in $`(1/2,1)`$ of $`8c^3-6c-1`$.*

2.  *$`v_{\mathrm{H}}`$ is the unique root in $`(1/2,1)`$ of
    ``` math
    m(v)=72v^3-36v^2-18v+1 .
    ```
    The polynomial $`m`$ is irreducible over $`\mathbb{Q}`$, so it is
    the minimal polynomial of $`v_{\mathrm{H}}`$ up to a scalar. Its
    other two roots lie in $`(-1,0)`$ and $`(0,1/10)`$.*

3.  *$`T_{\rm H}`$ is the unique root in $`(6,\infty)`$ of
    $`T^3-12T^2+36T-24=T(T-6)^2-24`$.*

4.  *$`b_{\rm H}^2=3T_{\rm H}/2`$, $`b_{\rm H}^2/(4T_{\rm H})=3/8`$,
    $`\sqrt{3/8}/\sqrt{T_{\rm H}}=(T_{\rm H}-6)/8`$, and $`b_{\rm H}`$
    is the root in $`(3,4)`$ of $`x^3-9x-9`$.*

5.  *The following rational bounds hold:
    ``` math
    \begin{gather*}
     0.79312841385727225603<v_{\mathrm{H}}<0.79312841385727225604,\qquad \tfrac{79}{100}<v_{\mathrm{H}}<\tfrac45,\\
     \tfrac{31}{4}<T_{\rm H}<\tfrac{194}{25},\qquad 3<b_{\rm H}<\tfrac{342}{100}.
    \end{gather*}
    ```*

</div>

<div class="proof">

*Proof.* (1) The triple-angle formula
$`\cos3\theta=4\cos^3\theta-3\cos\theta`$ at $`\theta=\pi/9`$ gives
$`4c_9^3-3c_9=1/2`$. Since $`0<\pi/9<\pi/3`$, $`c_9\in(1/2,1)`$. The
derivative $`24c^2-6`$ is positive on $`(1/2,1)`$, so the root there is
unique.

\(2\) Put $`v=(1+4c)/6`$. Expanding gives
$`m\big((1+4c)/6\big)=\tfrac83(8c^3-6c-1)`$. Hence
$`m(v_{\mathrm{H}})=0`$. The factorization $`m'(v)=18(6v+1)(2v-1)`$
shows that $`m`$ increases strictly on $`[1/2,1]`$, so
$`v_{\mathrm{H}}`$ is its only root there. Also $`m(-1)<0<m(0)`$ and
$`m(1/10)<0`$, which places the other roots. A rational root of $`m`$
has the form $`\pm1/q`$ with $`q\mid72`$ by the rational root test.
Evaluation at these $`24`$ candidates gives no zero. A cubic without a
rational root is irreducible over $`\mathbb{Q}`$.

\(3\) At $`T=3+6v`$ one has $`T(T-6)^2-24=3m(v)`$. Hence $`T_{\rm H}`$
is a root. For $`T>6`$ the derivative of $`T(T-6)^2`$ is
$`(T-6)(3T-6)>0`$, so the root in $`(6,\infty)`$ is unique.
$`T_{\rm H}=4+4c_9>6`$.

\(4\)
$`b_{\rm H}^2=T_{\rm H}\cdot T_{\rm H}(T_{\rm H}-6)^2/16=24T_{\rm H}/16=3T_{\rm H}/2`$.
Hence $`b_{\rm H}^2/(4T_{\rm H})=3/8`$. Also
$`(T_{\rm H}-6)^2/64=24/(64T_{\rm H})=3/(8T_{\rm H})`$, and
$`T_{\rm H}-6>0`$. Substituting $`T_{\rm H}=2b_{\rm H}^2/3`$ into
$`b_{\rm H}=T_{\rm H}(T_{\rm H}-6)/4`$ gives
$`b_{\rm H}=b_{\rm H}^4/9-b_{\rm H}^2`$, so
$`b_{\rm H}^3-9b_{\rm H}-9=0`$ since $`b_{\rm H}\neq0`$.

\(5\) The decimal bracket follows from $`200`$ bisection steps for $`m`$
on $`[1/2,1]`$ in exact rational arithmetic. The other bounds follow
from the sign changes $`m(79/100)<0<m(4/5)`$, from $`T(T-6)^2<24`$ at
$`T=31/4`$ and $`T(T-6)^2>24`$ at $`T=194/25`$, and from the
monotonicity of $`b(u)`$ for $`u>3`$: $`b(31/4)=217/64>3`$ and
$`b(194/25)=2134/625<342/100`$. ◻

</div>

The package tool , Part A, checks every identity and inequality of
Lemma <a href="#lem:polar-constants" data-reference-type="ref"
data-reference="lem:polar-constants">105</a> in exact arithmetic. The
source verifiers check the bracket $`31/4<T_{\rm H}<194/25`$ ( , , ).

#### Triples, polar bases and the polar objective

<div id="def:triple-data" class="definition">

**Definition 106** (Triple data and polar basis). Let
$`u_1,u_2,u_3\in\mathbb{C}^3`$ be unit vectors, $`V=[u_1\,u_2\,u_3]`$
and $`G=V^*V`$. Put
``` math
x=\left\lvert G_{12}\right\rvert^2,\quad y=\left\lvert G_{23}\right\rvert^2,\quad z=\left\lvert G_{31}\right\rvert^2,\quad S=x+y+z,\quad B=G_{12}G_{23}G_{31},\quad D=\det G .
```
The *polar trace* of the triple is $`t=\mathop{\mathrm{tr}}\sqrt G`$.
The triple is *independent* if $`D>0`$. Then its *polar basis* is the
orthonormal basis formed by the columns $`w_1,w_2,w_3`$ of
$`W=VG^{-1/2}`$, with $`w_i`$ labelled by $`u_i`$.

</div>

<div id="def:polar-objective" class="definition">

**Definition 107** (Polar objective and score). In this section *contact
rays and contact weights* denote unit vectors
$`\psi_1,\dots,\psi_n\in\mathbb{C}^3`$ with $`P_i=\psi_i\psi_i^*`$ and
weights $`p_i>0`$ with $`\sum_ip_iP_i=I/3`$ and $`n\le9`$, as in
Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a> but without costs. A set
$`J=\{i,j,k\}`$ of three distinct indices is an *independent triple* if
$`\psi_i,\psi_j,\psi_k`$ are linearly independent. Write $`t_J`$ for its
polar trace. The *polar objective* is
``` math
\Lambda(\psi,p)=\max\{t_J^2: J\text{ an independent triple}\}.
```
The *score* of a labelled basis $`(x,\ell)`$ with
$`\ell:\{1,2,3\}\to\{1,\dots,n\}`$ is
$`\mathrm{sc}(x,\ell)=\sum_{j=1}^3\left\lvert \langle x_j,\psi_{\ell(j)}\rangle\right\rvert^2`$.
Put $`M(\psi)=\max_{(x,\ell)}\mathrm{sc}(x,\ell)`$.

</div>

An independent triple exists, because $`\sum_ip_iP_i=I/3`$ forces the
$`\psi_i`$ to span $`\mathbb{C}^3`$. The maximum in $`M(\psi)`$ exists
by compactness of the unitary group. The polar objective, the score and
$`M`$ depend only on the rays, not on costs. The surplus of
Definition <a href="#def:surplus" data-reference-type="ref"
data-reference="def:surplus">13</a> also depends on costs.

<div id="lem:polar-trace" class="lemma">

**Lemma 108** (Polar trace identity; written proof). *In the notation of
Definition <a href="#def:triple-data" data-reference-type="ref"
data-reference="def:triple-data">106</a>:*

1.  *$`D=1-S+2\mathop{\mathrm{Re}}B`$, the second elementary symmetric
    function of the eigenvalues of $`G`$ is $`3-S`$,
    $`\sqrt3\le t\le3`$, and
    ``` math
    \begin{equation}
    \label{eq:polar-identity}
     \Big(\frac{t^2-3}{2}\Big)^2=3-S+2t\sqrt D .
    \end{equation}
    ```*

2.  *For $`r\ge\sqrt3`$ put
    $`\varphi(r)=\big(((r^2-3)/2)^2-3+S\big)/(2r)`$. Then
    $`\varphi(t)=\sqrt D`$, $`\varphi`$ is strictly increasing on
    $`[\sqrt3,\infty)`$, and
    $`\varphi(\sqrt\tau)=\big(S-3/4+b(\tau)\big)/(2\sqrt\tau)`$ for
    $`\tau\ge3`$.*

3.  *Let $`\tau\ge3`$. If $`t^2\le\tau`$, then
    ``` math
    \begin{equation}
    \label{eq:polar-det}
     4\tau D\le\big(S-\tfrac34+b(\tau)\big)^2 .
    \end{equation}
    ```
    If moreover $`D>0`$ and $`t^2<\tau`$, the inequality is strict.*

4.  *If $`D>0`$, $`S=3/4`$ and $`D=3/8`$, then $`t^2=T_{\rm H}`$.*

</div>

<div class="proof">

*Proof.* (1) Expansion of the determinant of the Hermitian matrix $`G`$
with unit diagonal gives
$`D=1-x-y-z+G_{12}G_{23}G_{31}+\overline{G_{12}G_{23}G_{31}}`$. The
second elementary symmetric function equals the sum of the principal
$`2\times2`$ minors $`1-\left\lvert G_{ab}\right\rvert^2`$. Let
$`\lambda_1,\lambda_2,\lambda_3\ge0`$ be the eigenvalues of $`G`$ and
$`\sigma_k=\sqrt{\lambda_k}`$. Then
$`\sum_k\lambda_k=\mathop{\mathrm{tr}}G=3`$. So
$`t^2=\sum_k\sigma_k^2+2e_2(\sigma)=3+2e_2(\sigma)\ge3`$, and
$`t^2\le3\sum_k\lambda_k=9`$ by Cauchy–Schwarz. The polynomial identity
$`e_2(\sigma)^2=e_2(\lambda)+2e_3(\sigma)e_1(\sigma)`$ with
$`e_2(\sigma)=(t^2-3)/2`$, $`e_2(\lambda)=3-S`$, $`e_3(\sigma)=\sqrt D`$
and $`e_1(\sigma)=t`$ gives
<a href="#eq:polar-identity" data-reference-type="eqref"
data-reference="eq:polar-identity">[eq:polar-identity]</a>.

\(2\) The identity $`\varphi(t)=\sqrt D`$ is
<a href="#eq:polar-identity" data-reference-type="eqref"
data-reference="eq:polar-identity">[eq:polar-identity]</a>. With
$`g(r)=((r^2-3)/2)^2-3+S`$ one has $`g'(r)=r(r^2-3)`$ and
``` math
\varphi'(r)=\frac{2r\,g'(r)-2g(r)}{4r^2}=\frac{3(r^2-1)^2-4S}{8r^2}.
```
Each squared overlap is at most $`1`$, so $`S\le3`$. For $`r>\sqrt3`$,
$`3(r^2-1)^2>12\ge4S`$. Hence $`\varphi`$ is strictly increasing on
$`[\sqrt3,\infty)`$. Finally
$`((\tau-3)/2)^2-3+S=S-3/4+\tau(\tau-6)/4`$.

\(3\) If $`t^2\le\tau`$, then
$`\sqrt D=\varphi(t)\le\varphi(\sqrt\tau)`$ by (2). Both sides are
nonnegative, so squaring gives
<a href="#eq:polar-det" data-reference-type="eqref"
data-reference="eq:polar-det">[eq:polar-det]</a>. If $`t^2<\tau`$, then
$`\sqrt D<\varphi(\sqrt\tau)`$, and squaring keeps the strict
inequality.

\(4\) By (2) and
Lemma <a href="#lem:polar-constants" data-reference-type="ref"
data-reference="lem:polar-constants">105</a>(4),
$`\varphi(\sqrt{T_{\rm H}})=b_{\rm H}/(2\sqrt{T_{\rm H}})=\sqrt{b_{\rm H}^2/(4T_{\rm H})}=\sqrt{3/8}=\sqrt D=\varphi(t)`$.
Strict monotonicity gives $`t=\sqrt{T_{\rm H}}`$. ◻

</div>

<div id="lem:polar-score" class="lemma">

**Lemma 109** (Polar basis and score bounds; written proof). *In the
notation of
Definition <a href="#def:triple-data" data-reference-type="ref"
data-reference="def:triple-data">106</a>, let $`D>0`$.*

1.  *$`W`$ is unitary and $`\langle u_i,w_i\rangle=(\sqrt G)_{ii}>0`$.
    The assigned squared overlaps satisfy
    $`\sum_i\left\lvert \langle u_i,w_i\rangle\right\rvert^2\ge t^2/3`$.*

2.  *Suppose $`x=y=z`$. Then $`(\sqrt G)_{ii}=t/3`$ for $`i=1,2,3`$. For
    every orthonormal basis $`\chi_1,\chi_2,\chi_3`$ and every map
    $`\ell:\{1,2,3\}\to\{1,2,3\}`$,
    ``` math
    \sum_{j=1}^3\left\lvert \langle \chi_j,u_{\ell(j)}\rangle\right\rvert^2\le\frac{t^2}{3}.
    ```
    The polar basis attains this value with $`\ell=\mathrm{id}`$.*

*Moreover, for arbitrary unit vectors $`u'_1,u'_2,u'_3`$ that span a
subspace of dimension at most $`2`$, every orthonormal basis $`\chi`$
satisfies
$`\sum_j\left\lvert \langle \chi_j,u'_j\rangle\right\rvert^2\le2`$.*

</div>

<div class="proof">

*Proof.* (1) $`W^*W=G^{-1/2}GG^{-1/2}=I`$. Also
$`V^*W=G\,G^{-1/2}=\sqrt G`$, so
$`\langle u_i,w_i\rangle=(\sqrt G)_{ii}`$, which is positive because
$`\sqrt G\succ0`$. By Cauchy–Schwarz,
$`\sum_i(\sqrt G)_{ii}^2\ge(\sum_i(\sqrt G)_{ii})^2/3=t^2/3`$.

\(2\) The diagonal of $`G`$ is $`1`$ and the diagonal of $`G^2`$ is
$`1+2x`$ in every position. Let $`\kappa`$ be the polynomial of degree
at most $`2`$ that interpolates the square root on the spectrum of
$`G`$. Then $`\sqrt G=\kappa(G)`$, so the diagonal of $`\sqrt G`$ is
constant, equal to $`q=t/3`$. Put $`Y=q\,(VV^*)^{1/2}`$. From
$`V=W\sqrt G`$ follows $`(VV^*)^{1/2}=W\sqrt GW^*`$ and
$`u_i=W\sqrt G e_i`$. Hence $`u_i^*Y^{-1}u_i=q^{-1}e_i^*\sqrt G e_i=1`$.
For $`Y\succ0`$ and a vector $`u`$, $`uu^*\preceq Y`$ holds if and only
if $`u^*Y^{-1}u\le1`$. So $`u_iu_i^*\preceq Y`$ for each $`i`$.
Therefore
``` math
\sum_j\left\lvert \langle \chi_j,u_{\ell(j)}\rangle\right\rvert^2\le\sum_j\chi_j^*Y\chi_j=\mathop{\mathrm{tr}}Y=q\,\mathop{\mathrm{tr}}\sqrt G=t^2/3 .
```
For the polar basis, (1) gives the value $`3q^2=t^2/3`$.

For the last claim let $`\Theta`$ be the orthogonal projector onto the
span, of rank at most $`2`$. For a unit vector $`u`$ in its range,
$`\left\lvert \langle \chi,u\rangle\right\rvert^2=\left\lvert \langle \Theta\chi,u\rangle\right\rvert^2\le\left\lVert \Theta\chi\right\rVert^2`$.
The sum is at most $`\mathop{\mathrm{tr}}\Theta\le2`$. ◻

</div>

#### Determinant moments

Fix contact rays and contact weights $`(\psi_i,p_i)_{i\le n}`$ with
$`n\le9`$. Draw three indices $`i,j,k`$ independently with law $`p`$,
and apply
Definition <a href="#def:triple-data" data-reference-type="ref"
data-reference="def:triple-data">106</a> to $`(\psi_i,\psi_j,\psi_k)`$.
Write $`x_{ab}=\left\lvert \langle \psi_a,\psi_b\rangle\right\rvert^2`$,
so $`x=x_{ij}`$, $`y=x_{jk}`$, $`z=x_{ki}`$. Repeated indices are
allowed and give $`D=0`$. Define the *frame variance*
``` math
\nu=\mathbb E[x^2]-\frac16=\sum_{a,b}p_ap_bx_{ab}^2-\frac16 .
```

<div id="lem:det-moments" class="lemma">

**Lemma 110** (Determinant moments; written proof).

1.  *$`0\le\nu\le1/6`$.*

2.  *$`\mathbb E[x]=1/3`$, $`\mathbb E[xy]=1/9`$,
    $`\mathbb E[B\mid i,j]=x/3`$ and $`\mathbb E[D\mid i,j]=(1-x)/3`$.*

3.  *$`\mathbb E[D]=2/9`$ and $`\mathbb E[D(S-3/4)]=-\nu`$.*

4.  *Pad the weights with zeros to nine positions. Then
    ``` math
    \begin{equation}
    \label{eq:nu-split}
     \nu=\frac9{16}\sum_{a=1}^{9}\Big(p_a-\frac19\Big)^2+\sum_{a\neq b}p_ap_b\Big(x_{ab}-\frac14\Big)^2 .
    \end{equation}
    ```*

5.  *$`\mathbb E[D(S-3/4)^2]\le3\nu`$.*

6.  *$`\mathbb E[D^2]\ge1/12+5\nu^2`$.*

</div>

<div class="proof">

*Proof.* (1) Let $`\mathcal M=\sum_ap_aP_a\otimes P_a`$ on
$`\mathbb{C}^3\otimes\mathbb{C}^3`$. It is positive semidefinite with
trace $`1`$. Its range lies in the symmetric subspace, of dimension
$`6`$, because
$`P_a\otimes P_a=(\psi_a\otimes\psi_a)(\psi_a\otimes\psi_a)^*`$. Also
$`\mathop{\mathrm{tr}}\mathcal M^2=\sum_{a,b}p_ap_b\mathop{\mathrm{tr}}(P_aP_b)^2=\mathbb E[x^2]`$.
Cauchy–Schwarz on at most six nonzero eigenvalues gives
$`\mathop{\mathrm{tr}}\mathcal M^2\ge1/6`$, so $`\nu\ge0`$. Since
$`x^2\le x`$ and $`\mathbb E[x]=1/3`$ (item (2)), $`\nu\le1/3-1/6`$.

\(2\) The condition $`\sum_ap_aP_a=I/3`$ gives $`\mathbb E[P_k]=I/3`$.
Hence $`\mathbb E[x\mid i]=\psi_i^*\mathbb E[P_j]\psi_i=1/3`$. Given
$`j`$, the variables $`x=x_{ij}`$ and $`y=x_{jk}`$ are independent with
conditional means $`1/3`$, so $`\mathbb E[xy]=1/9`$. Next
$`\mathbb E[B\mid i,j]=G_{ij}\,\psi_j^*\mathbb E[P_k]\psi_i=G_{ij}G_{ji}/3=x/3`$.
Finally
$`\mathbb E[D\mid i,j]=1-x-\mathbb E[y+z\mid i,j]+2\mathop{\mathrm{Re}}\mathbb E[B\mid i,j]=1-x-2/3+2x/3`$.

\(3\) $`\mathbb E[D]=(1-1/3)/3=2/9`$. The determinant is invariant under
permutations of the three vectors, and the law of $`(i,j,k)`$ is
exchangeable. Hence
$`\mathbb E[Dy]=\mathbb E[Dz]=\mathbb E[Dx]=\mathbb E[x(1-x)]/3=(1/3-1/6-\nu)/3`$.
So $`\mathbb E[DS]=1/6-\nu`$ and
$`\mathbb E[D(S-3/4)]=1/6-\nu-(3/4)(2/9)=-\nu`$.

\(4\)
$`\mathbb E[(x-1/4)^2]=\mathbb E[x^2]-\mathbb E[x]/2+1/16=1/16+\nu`$.
The pairs with $`a=b`$ have $`x_{aa}=1`$ and contribute
$`(9/16)\sum_ap_a^2`$. With nine positions,
$`\sum_a(p_a-1/9)^2=\sum_ap_a^2-1/9`$. Hence
$`(9/16)\sum_ap_a^2=(9/16)\sum_a(p_a-1/9)^2+1/16`$, which gives
<a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a>.

\(5\) $`D\ge0`$ as a Gram determinant. By
$`(\sum_{k=1}^3c_k)^2\le3\sum_kc_k^2`$ and exchangeability,
``` math
\mathbb E[D(S-3/4)^2]\le9\,\mathbb E[D(x-1/4)^2]=9\,\mathbb E\big[(x-1/4)^2\,\mathbb E[D\mid i,j]\big]=3\,\mathbb E[(1-x)(x-1/4)^2].
```
Pairs with $`i=j`$ contribute zero because $`x=1`$. For the others
$`0\le1-x\le1`$. By <a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a> the remaining sum is at
most $`3\sum_{a\neq b}p_ap_b(x_{ab}-1/4)^2\le3\nu`$. This step uses
$`n\le9`$ through <a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a>.

\(6\) Let $`\mathcal N`$ be the operator
$`X\mapsto\sum_ap_aP_a\mathop{\mathrm{tr}}(P_aX)`$ on
$`M_3(\mathbb{C})`$ with the Hilbert–Schmidt inner product. It is
positive semidefinite with
$`\mathop{\mathrm{tr}}\mathcal N=\sum_ap_a\mathop{\mathrm{tr}}(P_a^2)=1`$
and
$`\mathop{\mathrm{tr}}\mathcal N^2=\sum_{a,b}p_ap_b\mathop{\mathrm{tr}}(P_aP_b)^2=\mathbb E[x^2]`$.
Since $`\mathcal N(I)=I/3`$, the identity is an eigenvector with
eigenvalue $`1/3`$. Multiplying out three independent factors gives
``` math
\mathop{\mathrm{tr}}\mathcal M^3=\mathbb E[\mathop{\mathrm{tr}}(P_iP_jP_k)^2]=\mathbb E[B^2],\qquad
 \mathop{\mathrm{tr}}\mathcal N^3=\mathbb E[x\,y\,z]=\mathbb E[\left\lvert B\right\rvert^2],
```
because $`\mathop{\mathrm{tr}}(P_iP_jP_k)=G_{ij}G_{jk}G_{ki}=B`$. For
nonnegative numbers $`\mu_k`$, Cauchy–Schwarz gives
$`(\sum\mu_k^2)^2\le(\sum\mu_k)(\sum\mu_k^3)`$. Applied to
$`\mathcal M`$ this gives
$`\mathop{\mathrm{tr}}\mathcal M^3\ge(1/6+\nu)^2`$. Applied to the
eigenvalues of $`\mathcal N`$ other than the eigenvalue $`1/3`$ at
$`I`$, with sum $`2/3`$ and sum of squares $`1/18+\nu`$, it gives
$`\mathop{\mathrm{tr}}\mathcal N^3\ge1/27+\tfrac32(1/18+\nu)^2`$.

Now
$`D^2=(1-S)^2+4(1-S)\mathop{\mathrm{Re}}B+2\mathop{\mathrm{Re}}(B^2)+2\left\lvert B\right\rvert^2`$.
By item (2), $`\mathbb E[S]=1`$ and
$`\mathbb E[S^2]=3\mathbb E[x^2]+6\mathbb E[xy]`$, so
$`\mathbb E[(1-S)^2]=1/6+3\nu`$. Also $`\mathbb E[B]=1/9`$ and
$`\mathbb E[xB]=\mathbb E[x^2]/3`$. The cyclic shift
$`(i,j,k)\mapsto(j,k,i)`$ preserves $`B`$ and the law, and it maps $`x`$
to $`y`$ and $`y`$ to $`z`$. Hence $`\mathbb E[SB]=\mathbb E[x^2]`$ and
$`\mathbb E[(1-S)B]=1/9-1/6-\nu`$, a real number. Therefore
``` math
\mathbb E[D^2]=2(\mathop{\mathrm{tr}}\mathcal M^3+\mathop{\mathrm{tr}}\mathcal N^3)-\frac1{18}-\nu
 \ge2\Big[\Big(\frac16+\nu\Big)^2+\frac1{27}+\frac32\Big(\frac1{18}+\nu\Big)^2\Big]-\frac1{18}-\nu=\frac1{12}+5\nu^2. \qedhere
```
 ◻

</div>

#### The Hesse configuration

For $`j,m\in\{0,1,2\}`$ let $`h_{3j+m}`$ be the cyclic shift of
$`(1,-\omega^m,0)/\sqrt2`$ by $`j`$ positions to the left. So the nine
*Hesse rays* are
``` math
\tfrac1{\sqrt2}(1,-\omega^m,0),\qquad\tfrac1{\sqrt2}(-\omega^m,0,1),\qquad\tfrac1{\sqrt2}(0,1,-\omega^m),\qquad m=0,1,2 .
```
Put $`P^{\rm H}_i=h_ih_i^*`$. The *Hesse measurement* is
$`E^{\rm H}=(P^{\rm H}_i/3)_{i\le9}`$. This is the Weyl–Heisenberg orbit
of $`(0,1,-1)/\sqrt2`$, with the labels of .

<div id="lem:hesse-data" class="lemma">

**Lemma 111** (Hesse data; written proof).

1.  *$`\left\lvert \langle h_a,h_b\rangle\right\rvert^2=1/4`$ for
    $`a\neq b`$, and $`\sum_aP^{\rm H}_a=3I`$. With $`p_a=1/9`$ the
    frame variance is $`\nu=0`$.*

2.  *Of the $`84`$ sets of three distinct indices, $`12`$ are dependent
    and $`72`$ are independent. Every independent triple has $`D=3/8`$
    and $`t^2=T_{\rm H}`$. Every pair lies in exactly one dependent
    triple. Every index lies in exactly $`24`$ independent triples.*

3.  *The Hilbert–Schmidt Gram matrix of
    $`P^{\rm H}_1,\dots,P^{\rm H}_9`$ is $`(3I+J)/4`$, with $`J`$ the
    all-ones matrix. It is positive definite. Hence the $`P^{\rm H}_a`$
    form a basis of $`\mathrm{Herm}_3`$.*

</div>

<div class="proof">

*Proof.* (1) For two rays in one group,
$`\left\lvert \langle h_a,h_b\rangle\right\rvert^2=\left\lvert 1+\omega^r\right\rvert^2/4=1/4`$
for $`r\in\{1,2\}`$. For two rays in different groups, the inner product
is $`-\omega^s/2`$ for some $`s`$, of squared modulus $`1/4`$. Each
coordinate has squared modulus $`1/2`$ in exactly six rays, so
$`\sum_aP^{\rm H}_a`$ has diagonal $`3`$. The off-diagonal entries
vanish because $`\sum_m\omega^m=0`$. Then
$`\nu=9\cdot\frac1{81}+72\cdot\frac1{81}\cdot\frac1{16}-\frac16=0`$.

\(2\) The column determinant of $`(1,-\omega^p,0)`$, $`(-\omega^q,0,1)`$
and $`(0,1,-\omega^r)`$ equals $`\omega^{p+q+r}-1`$ up to sign, so
$`D=\left\lvert 1-\omega^{p+q+r}\right\rvert^2/8\in\{0,3/8\}`$. Three
rays of one group lie in a coordinate plane, so $`D=0`$. For two rays of
one group and one of another, expansion along the coordinate that
vanishes on the two gives a determinant of modulus
$`\left\lvert \omega^{p}-\omega^{q}\right\rvert=\sqrt3`$ up to a unit
factor, so $`D=3/8`$. Hence the dependent triples are the three groups
and the nine triples with one ray in each group and
$`p+q+r\equiv0\pmod 3`$. These $`12`$ triples are the lines of the
affine plane $`\mathbb F_3^2`$, and every pair lies on exactly one line.
Each index lies on four lines, hence in $`28-4=24`$ independent triples.
Independent triples have $`S=3/4`$ and $`D=3/8`$, so $`t^2=T_{\rm H}`$
by Lemma <a href="#lem:polar-trace" data-reference-type="ref"
data-reference="lem:polar-trace">108</a>(4).

\(3\) The entries are
$`\mathop{\mathrm{tr}}(P^{\rm H}_aP^{\rm H}_b)=\left\lvert \langle h_a,h_b\rangle\right\rvert^2`$.
The eigenvalues of $`(3I+J)/4`$ are $`3/4`$ (eight times) and $`3`$.
Nine linearly independent matrices span the nine-dimensional real space
$`\mathrm{Herm}_3`$. ◻

</div>

Part C of recomputes
Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a> in $`\mathbb Z[\omega]`$. The
source check enumerates the $`504`$ ordered triples of distinct indices
and finds $`8D=0`$ for $`72`$ and $`8D=3`$ for $`432`$ of them.

<div id="lem:hesse-rigidity" class="lemma">

**Lemma 112** (Rigidity of the Hesse configuration; written proof). *Let
$`\phi_1,\dots,\phi_9\in\mathbb{C}^3`$ be unit vectors with
$`\sum_a\phi_a\phi_a^*=3I`$ and
$`\left\lvert \langle \phi_a,\phi_b\rangle\right\rvert^2=1/4`$ for
$`a\neq b`$. Suppose that every set of three distinct indices has Gram
determinant $`0`$ or $`3/8`$. Then there are a unitary $`U`$, a
permutation $`\pi`$ of $`\{1,\dots,9\}`$ and unimodular numbers $`c_a`$
with $`U\phi_a=c_ah_{\pi(a)}`$ for all $`a`$.*

</div>

<div class="proof">

*Proof.* *Pair count.* Apply
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(2) with $`p_a=1/9`$. For
$`a\neq b`$, $`\sum_k\tfrac19D_{abk}=(1-1/4)/3`$, so
$`\sum_kD_{abk}=9/4`$. The terms with $`k\in\{a,b\}`$ vanish, and the
others lie in $`\{0,3/8\}`$. Hence exactly six of the seven other
indices $`k`$ give $`D_{abk}=3/8`$, and exactly one gives $`D_{abk}=0`$.
Since $`\phi_a,\phi_b`$ are independent, this $`k`$ is the unique other
index with $`\phi_k`$ in the plane of $`\phi_a,\phi_b`$.

*A dependent triple.* Let $`\{a,b,c\}`$ be dependent. Its vectors span a
plane, since they are pairwise independent. The matrix
$`\Xi_{abc}=\phi_a\phi_a^*+\phi_b\phi_b^*+\phi_c\phi_c^*`$ has rank
$`2`$, trace $`3`$ and $`\mathop{\mathrm{tr}}\Xi_{abc}^2=3+6/4=9/2`$.
Its two nonzero eigenvalues $`\lambda_1,\lambda_2`$ satisfy
$`(\lambda_1-\lambda_2)^2=2\cdot\frac92-9=0`$, so
$`\Xi_{abc}=\tfrac32E`$ with $`E`$ the projector onto the plane. The
Gram matrix $`\Gamma`$ of $`(\phi_a,\phi_b,\phi_c)`$ has the same
nonzero eigenvalues, so $`\Gamma=\tfrac32(I-kk^*)`$ for a unit vector
$`k\in\mathbb{C}^3`$. Its unit diagonal gives
$`\left\lvert k_r\right\rvert^2=1/3`$. Multiplying
$`\phi_a,\phi_b,\phi_c`$ by unimodular numbers replaces $`k`$ by a
rephased vector, so one may take $`k=(1,\omega,\omega^2)/\sqrt3`$. The
vectors $`f_r=(1,-\omega^r,0)/\sqrt2`$, $`r=0,1,2`$, have Gram matrix
with entries $`(1+\omega^{s-r})/2=-\omega^{r-s}/2`$ for $`r\neq s`$,
which is the same matrix $`\tfrac32(I-kk^*)`$. Two triples of vectors
with equal Gram matrices differ by an isometry between their spans, and
this isometry extends to a unitary of $`\mathbb{C}^3`$. Hence one may
assume $`\phi_a=f_0`$, $`\phi_b=f_1`$, $`\phi_c=f_2`$, and $`E`$ is the
projector onto the first two coordinates.

*The other six vectors.* Let $`\phi=(\alpha,\beta,\gamma)`$ be one of
them. Then
$`\tfrac32\left\lVert E\phi\right\rVert^2=\phi^*\Xi_{abc}\phi=3/4`$, so
$`\left\lvert \alpha\right\rvert^2+\left\lvert \beta\right\rvert^2=1/2=\left\lvert \gamma\right\rvert^2`$.
Also
$`\left\lvert \langle f_r,\phi\rangle\right\rvert^2=\tfrac12\big(\tfrac12-2\mathop{\mathrm{Re}}(\omega^{-r}\bar\alpha\beta)\big)=1/4`$
for $`r=0,1,2`$. So
$`\mathop{\mathrm{Re}}(\omega^{-r}\bar\alpha\beta)=0`$ for $`r=0,1`$,
which forces $`\bar\alpha\beta=0`$. The $`(1,1)`$ entry of
$`\sum_a\phi_a\phi_a^*=3I`$ receives $`3/2`$ from $`f_0,f_1,f_2`$ and
$`\left\lvert \alpha\right\rvert^2\in\{0,1/2\}`$ from each other vector.
Hence exactly three of the six have $`\beta=0`$ and three have
$`\alpha=0`$. After rephasing, the vectors with $`\alpha=0`$ are
$`(0,1,-a_r)/\sqrt2`$ with $`\left\lvert a_r\right\rvert=1`$. Their
pairwise squared overlaps
$`\left\lvert 1+\bar a_ra_s\right\rvert^2/4=1/4`$ force
$`\bar a_ra_s\in\{\omega,\omega^2\}`$, so they are
$`(0,1,-a\omega^r)/\sqrt2`$, $`r=0,1,2`$, for one unimodular $`a`$. In
the same way the vectors with $`\beta=0`$ are
$`(-a'\omega^r,0,1)/\sqrt2`$.

*The phases.* The unique dependent triple through $`f_0`$ and
$`g_0=(0,1,-a)/\sqrt2`$ cannot contain a vector with third coordinate
$`0`$, since $`g_0`$ is not in the plane $`E`$. It cannot contain a
vector with first coordinate $`0`$, since $`f_0`$ has first coordinate
$`\neq0`$. So it is $`\{f_0,g_0,(-a'\omega^r,0,1)/\sqrt2\}`$ for some
$`r`$. The determinant of these three columns is
$`(1-aa'\omega^r)/(2\sqrt2)`$, hence $`aa'=\omega^{-r}`$. Apply the
diagonal unitary $`\mathrm{diag}(1,1,\bar a)`$ and multiply each vector
of the last group by $`a`$. The three groups become $`(1,-\omega^r,0)`$,
$`(0,1,-\omega^r)`$ and $`(-\omega^{r'},0,1)`$, divided by $`\sqrt2`$,
with $`r'`$ running over $`\{0,1,2\}`$. These are the Hesse rays. ◻

</div>

#### The sharp polar theorem

<div id="thm:sharp-polar" class="theorem">

**Theorem 113** (Sharp polar bound with Hesse equality; written proof).
*Let $`(\psi_i,p_i)_{i\le n}`$ be contact rays and contact weights with
$`n\le9`$ and frame variance $`\nu`$.*

1.  *There is an independent triple $`J`$ with
    $`t_J^2\ge T_{\rm H}+\nu`$. If $`\nu>0`$, there is one with
    $`t_J^2>T_{\rm H}+\nu`$. Hence
    $`\Lambda(\psi,p)\ge T_{\rm H}+\nu`$.*

2.  *$`M(\psi)\ge\Lambda(\psi,p)/3\ge1+2v_{\mathrm{H}}+\nu/3`$. The
    polar basis of $`J`$ with labels $`J`$ attains a score of at least
    $`t_J^2/3`$.*

3.  *If $`\Lambda(\psi,p)\le T_{\rm H}`$, or if
    $`M(\psi)\le1+2v_{\mathrm{H}}`$, then $`\nu=0`$, $`n=9`$,
    $`p_i=1/9`$ for all $`i`$, and there are a unitary $`U`$, a
    permutation $`\pi`$ and unimodular $`c_i`$ with
    $`U\psi_i=c_ih_{\pi(i)}`$.*

4.  *For the Hesse rays with $`p_i=1/9`$, every independent triple has
    $`t_J^2=T_{\rm H}`$, so $`\Lambda=T_{\rm H}`$, and
    $`M=1+2v_{\mathrm{H}}=T_{\rm H}/3`$.*

*Consequently the minimum of $`\Lambda`$ over all contact rays and
contact weights with $`n\le9`$ is $`T_{\rm H}`$, the minimum of $`M`$ is
$`1+2v_{\mathrm{H}}`$, and both minima are attained exactly at the Hesse
configuration, up to a unitary, phases and a permutation.*

</div>

<div class="proof">

*Proof.* *Averaged inequality.* Let $`\tau\ge3`$ and suppose that
$`t_J^2\le\tau`$ for every independent triple. Then
<a href="#eq:polar-det" data-reference-type="eqref"
data-reference="eq:polar-det">[eq:polar-det]</a> holds for every draw
$`(i,j,k)`$: on independent triples by
Lemma <a href="#lem:polar-trace" data-reference-type="ref"
data-reference="lem:polar-trace">108</a>(3), and trivially when $`D=0`$.
Multiply by $`D\ge0`$ and take expectations.
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(3),(5) give
``` math
\begin{equation}
\label{eq:averaged}
 4\tau\,\mathbb E[D^2]\le\mathbb E[D(S-\tfrac34)^2]+2b(\tau)\,\mathbb E[D(S-\tfrac34)]+b(\tau)^2\,\mathbb E[D]
 \le3\nu-2b(\tau)\nu+\tfrac29b(\tau)^2 .
\end{equation}
```

*Part (1), case $`\nu>0`$.* Suppose that $`t_J^2\le\tau=T_{\rm H}+\nu`$
for every independent triple. By
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(1),
$`T_{\rm H}\le\tau\le T_{\rm H}+1/6<8`$
(Lemma <a href="#lem:polar-constants" data-reference-type="ref"
data-reference="lem:polar-constants">105</a>(5)). On $`[3,8]`$ the
derivative $`b'(u)=(u-3)/2`$ lies in $`[0,5/2]`$. Hence
$`b_{\rm H}\le b(\tau)\le b_{\rm H}+\tfrac52\nu`$. Combine
<a href="#eq:averaged" data-reference-type="eqref"
data-reference="eq:averaged">[eq:averaged]</a> with
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(6):
``` math
4(T_{\rm H}+\nu)\Big(\frac1{12}+5\nu^2\Big)\le\frac29\Big(b_{\rm H}+\frac52\nu\Big)^2-2b_{\rm H}\nu+3\nu .
```
With $`b_{\rm H}^2=3T_{\rm H}/2`$, the left side minus the right side
equals
``` math
\Big(\frac{8b_{\rm H}}9-\frac83\Big)\nu+\Big(20T_{\rm H}-\frac{25}{18}\Big)\nu^2+20\nu^3 .
```
Since $`b_{\rm H}>3`$, every coefficient is positive, and the expression
is positive for $`\nu>0`$. This contradiction proves the strict claim.

*Part (1), case $`\nu=0`$.* Suppose that $`t_J^2<T_{\rm H}`$ for every
independent triple. By
Lemma <a href="#lem:polar-trace" data-reference-type="ref"
data-reference="lem:polar-trace">108</a>(3),
<a href="#eq:polar-det" data-reference-type="eqref"
data-reference="eq:polar-det">[eq:polar-det]</a> with $`\tau=T_{\rm H}`$
is strict on every independent triple. Independent triples have positive
probability, since $`\mathbb E[D]=2/9>0`$ and $`D=0`$ elsewhere. Hence
$`4T_{\rm H}\mathbb E[D^2]<\mathbb E[D(S-\tfrac34+b_{\rm H})^2]\le\tfrac29b_{\rm H}^2=T_{\rm H}/3`$
by <a href="#eq:averaged" data-reference-type="eqref"
data-reference="eq:averaged">[eq:averaged]</a> with $`\nu=0`$.
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(6) gives
$`4T_{\rm H}\mathbb E[D^2]\ge T_{\rm H}/3`$, a contradiction.

*Part (2).* Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(1) applied to the triple $`J`$
of part (1).

*Part (3).* If $`M(\psi)\le1+2v_{\mathrm{H}}`$, then
$`\Lambda\le3M\le T_{\rm H}`$ by part (2). Assume
$`\Lambda\le T_{\rm H}`$. Part (1) excludes $`\nu>0`$, so $`\nu=0`$. By
<a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a>, all nine padded weights
equal $`1/9`$, so $`n=9`$, and $`x_{ab}=1/4`$ for $`a\neq b`$. Apply
<a href="#eq:averaged" data-reference-type="eqref"
data-reference="eq:averaged">[eq:averaged]</a> with $`\tau=T_{\rm H}`$
and $`\nu=0`$, and
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(6):
``` math
0\le\mathbb E\big[D\big((S-\tfrac34+b_{\rm H})^2-4T_{\rm H}D\big)\big]\le\frac{T_{\rm H}}3-\frac{T_{\rm H}}3=0 .
```
The integrand is nonnegative for every draw, and every ordered triple of
distinct indices has probability $`9^{-3}>0`$. Hence every independent
triple has $`4T_{\rm H}D=(S-\tfrac34+b_{\rm H})^2=b_{\rm H}^2`$, that
is, $`D=3/8`$. The vectors $`\phi_a=\psi_a`$ satisfy the hypotheses of
Lemma <a href="#lem:hesse-rigidity" data-reference-type="ref"
data-reference="lem:hesse-rigidity">112</a>, because
$`\sum_a\psi_a\psi_a^*=9\sum_ap_aP_a=3I`$.

*Part (4).* Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>(2) gives $`t_J^2=T_{\rm H}`$ for
all $`72`$ independent triples. Let $`(x,\ell)`$ be a labelled basis. If
the rays $`h_{\ell(1)},h_{\ell(2)},h_{\ell(3)}`$ are three distinct rays
of an independent triple,
Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(2) applies because all pairwise
overlaps equal $`1/4`$, and the score is at most $`T_{\rm H}/3`$.
Otherwise the three rays span at most a plane, and the score is at most
$`2<T_{\rm H}/3`$ by the last claim of
Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>. The polar bases attain
$`T_{\rm H}/3`$.

The final sentence combines parts (1), (3) and (4). ◻

</div>

Part B of verifies the polynomial identities used above:
<a href="#eq:polar-identity" data-reference-type="eqref"
data-reference="eq:polar-identity">[eq:polar-identity]</a>, the formula
for $`\varphi'`$, the moment algebra of
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a> and the cubic gap with
coefficients $`8b_{\rm H}/9-8/3>0.3657`$ and $`20T_{\rm H}-25/18>0`$.
The source check (SHA-256 prefix ) tests the identities of
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a> in exact rational arithmetic on
three explicit frames with $`3`$, $`6`$ and $`9`$ positive weights.
These are consistency tests on examples. They are not part of the proof.

<div id="cor:isotropic-polar" class="corollary">

**Corollary 114** (Isotropic and near-isotropic costs; written proof).
*Let $`(P_i,p_i,A_i)_{i\le n}`$ be a contact system in $`d=3`$ with
$`n\le9`$ and frame variance $`\nu`$.*

1.  *If $`A_i=a(I-P_i)`$ for one $`a>0`$, then for every
    $`v\le v_{\mathrm{H}}+\nu/6`$ some labelled basis has
    $`\sigma(x,\ell)\ge0`$ at offset $`\alpha=(1-v)/3`$. The system is
    not in strict failure at such $`v`$.*

2.  *Let $`L=\max_i\left\lVert A_i\right\rVert_{\rm op}`$ and let $`s`$
    be the sum of the three smallest traces $`s_i`$. If
    $`L\big(3-\Lambda(\psi,p)/3\big)\le\alpha_{\rm H}s`$, then some
    labelled basis has $`\sigma\ge0`$ at $`v_{\mathrm{H}}`$. Since
    $`\Lambda\ge T_{\rm H}+\nu`$, the condition
    $`L\big(3-(T_{\rm H}+\nu)/3\big)\le\alpha_{\rm H}s`$ suffices.*

</div>

<div class="proof">

*Proof.* (1) Here $`s_i=2a`$ and
$`x_j^*A_{\ell(j)}x_j=a(1-\left\lvert \langle x_j,\psi_{\ell(j)}\rangle\right\rvert^2)`$.
Hence
$`\sigma(x,\ell)=a\big(6\alpha-3+\mathrm{sc}(x,\ell)\big)=a\big(\mathrm{sc}(x,\ell)-(1+2v)\big)`$.
By Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a>(2) some labelled basis has
$`\mathrm{sc}\ge1+2v_{\mathrm{H}}+\nu/3\ge1+2v`$.

\(2\) $`A_iP_i=0`$ gives $`A_i=Q_iA_iQ_i\preceq LQ_i`$ with
$`Q_i=I-P_i`$. Take the polar basis $`w`$ of an independent triple $`J`$
with $`t_J^2=\Lambda(\psi,p)`$, labelled by $`J`$. By
Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(1),
``` math
\sigma\ge\alpha_{\rm H}\sum_{i\in J}s_i-L\sum_{i\in J}\big(1-\left\lvert \langle w_i,\psi_i\rangle\right\rvert^2\big)\ge\alpha_{\rm H}s-L\Big(3-\frac{\Lambda(\psi,p)}3\Big)\ge0. \qedhere
```
 ◻

</div>

Corollary <a href="#cor:isotropic-polar" data-reference-type="ref"
data-reference="cor:isotropic-polar">114</a>(1) is sharp. For the Hesse
rays with $`p_i=1/9`$ and $`A_i=I-P^{\rm H}_i`$,
Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a>(4) gives
$`\sigma=\mathrm{sc}-1-2v<0`$ for every labelled basis when
$`v>v_{\mathrm{H}}`$. It supersedes the isotropic visibility $`463/600`$
obtained from the earlier polar bound $`t^2>763/100`$ of .

#### Local theorems at the Hesse visibility

In this subsection $`P_i=P^{\rm H}_i`$ and $`Q_i=I-P_i`$ for
$`i=1,\dots,9`$. Let $`\mathcal J`$ be the set of the $`72`$ independent
triples of Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>. For $`J\in\mathcal J`$ let
$`W_J`$ be the polar basis of $`(h_i)_{i\in J}`$
(Definition <a href="#def:triple-data" data-reference-type="ref"
data-reference="def:triple-data">106</a>). For $`i\in J`$ let $`R_{Ji}`$
be the projector onto the column of $`W_J`$ labelled by $`i`$, and put
$`R_{Ji}=0`$ for $`i\notin J`$. Then $`R_J=(R_{Ji})_{i\le9}`$ is a
labelled-basis measurement.
Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(1),(2) and
Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>(2) give
``` math
\begin{equation}
\label{eq:hesse-diag}
 \mathop{\mathrm{tr}}(P_iR_{Ji})=\frac{T_{\rm H}}9=v_{\mathrm{H}}+\alpha_{\rm H}\qquad(i\in J).
\end{equation}
```

Let $`\mathcal H=\mathrm{Herm}_3^9`$ with
$`\langle Z,Z'\rangle=\sum_i\mathop{\mathrm{tr}}(Z_iZ'_i)`$. Define
``` math
\mathcal H_0=\{Z\in\mathcal H:\mathop{\mathrm{tr}}Z_i=0,\ P_iZ_iP_i=0\ \text{for all }i\},\qquad
 \mathcal W=\Big\{Z\in\mathcal H_0:\sum_i[P_i,Z_i]=0\Big\}.
```
Let $`\Gamma:\mathcal H_0\to\mathcal H_0`$ be
$`\Gamma(Z)_i=Z_i+3Q_iZ_iQ_i`$. It multiplies the plane block
$`Q_iZ_iQ_i`$ by $`4`$ and leaves $`\mathrm{off}_{P_i}(Z_i)`$ unchanged.
It is invertible. Put
``` math
L_{Ji}=R_{Ji}-\mathbf 1[i\in J]\,(v_{\mathrm{H}}P_i+\alpha_{\rm H}I),\qquad B_J=\Gamma(L_J).
```

<div id="lem:hesse-W" class="lemma">

**Lemma 115** (The $`55`$-dimensional space; written proof).

1.  *$`\dim_\mathbb{R}\mathcal H_0=63`$ and
    $`\dim_\mathbb{R}\mathcal W=55`$.*

2.  *For every $`J\in\mathcal J`$, $`\sum_i[P_i,R_{Ji}]=0`$.*

3.  *For every $`J\in\mathcal J`$, $`L_J\in\mathcal W`$ and
    $`B_J\in\mathcal W`$.*

</div>

<div class="proof">

*Proof.* (1) In an orthonormal basis adapted to $`P_i`$, an element of
$`\mathcal H_0`$ in slot $`i`$ has the form
$`\left(\begin{smallmatrix}0&w^*\\w&K\end{smallmatrix}\right)`$ with
$`w\in\mathbb{C}^2`$ and $`K`$ a traceless Hermitian $`2\times2`$
matrix. This gives $`4+3=7`$ real dimensions per slot and $`63`$ in
total. Let $`\mathfrak{su}(3)`$ be the traceless skew-Hermitian
matrices, with the inner product $`-\mathop{\mathrm{tr}}(KK')`$. The map
$`\mathcal C(Z)=\sum_i[P_i,Z_i]`$ sends $`\mathcal H_0`$ into
$`\mathfrak{su}(3)`$. For $`K\in\mathfrak{su}(3)`$,
$`\mathop{\mathrm{tr}}(K\,\mathcal C(Z))=\sum_i\mathop{\mathrm{tr}}([K,P_i]Z_i)`$.
The tuple $`([K,P_i])_i`$ lies in $`\mathcal H_0`$: $`[K,P_i]`$ is
Hermitian and traceless, and $`P_i[K,P_i]P_i=0`$. Hence
$`\mathcal W=\ker\mathcal C`$ is the orthogonal complement in
$`\mathcal H_0`$ of $`\{([K,P_i])_i:K\in\mathfrak{su}(3)\}`$. The map
$`K\mapsto([K,P_i])_i`$ is injective: if $`K`$ commutes with every
$`P_i`$, it commutes with $`\mathrm{Herm}_3`$ by
Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>(3), hence with
$`M_3(\mathbb{C})=\mathrm{Herm}_3+i\mathrm{Herm}_3`$, so $`K`$ is scalar
and traceless, hence $`0`$. So the complement has dimension $`8`$ and
$`\dim\mathcal W=55`$.

\(2\) For a unitary $`V`$, the tuple $`(VR_{Ji}V^*)_i`$ is again a
labelled-basis measurement with labels in $`J`$. By
Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(2) and
Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>(1),
$`f(V)=\sum_i\mathop{\mathrm{tr}}(P_iVR_{Ji}V^*)\le T_{\rm H}/3=f(I)`$.
For skew-Hermitian $`K`$ the function $`s\mapsto f(e^{sK})`$ has a
maximum at $`s=0`$, so its derivative
$`\sum_i\mathop{\mathrm{tr}}(P_i[K,R_{Ji}])=\mathop{\mathrm{tr}}\big(K\sum_i[R_{Ji},P_i]\big)`$
vanishes. The matrix $`A=\sum_i[R_{Ji},P_i]`$ is skew-Hermitian. The
choice $`K=A`$ gives
$`\mathop{\mathrm{tr}}(A^2)=-\left\lVert A\right\rVert_F^2=0`$.

\(3\) For $`i\in J`$,
$`\mathop{\mathrm{tr}}L_{Ji}=1-v_{\mathrm{H}}-3\alpha_{\rm H}=0`$, and
$`P_iL_{Ji}P_i=(\mathop{\mathrm{tr}}(P_iR_{Ji})-v_{\mathrm{H}}-\alpha_{\rm H})P_i=0`$
by <a href="#eq:hesse-diag" data-reference-type="eqref"
data-reference="eq:hesse-diag">[eq:hesse-diag]</a>. For $`i\notin J`$,
$`L_{Ji}=0`$. Since $`[P_i,P_i]=[P_i,I]=0`$, part (2) gives
$`\sum_i[P_i,L_{Ji}]=0`$. The map $`\Gamma`$ preserves the trace
condition, because
$`\mathop{\mathrm{tr}}(Q_iZQ_i)=\mathop{\mathrm{tr}}Z-\mathop{\mathrm{tr}}(P_iZP_i)=0`$
on $`\mathcal H_0`$. It preserves the condition $`P_iZP_i=0`$. It
preserves the commutator condition, because $`[P_i,Q_iZQ_i]=0`$. ◻

</div>

<div id="prop:hesse-frame" class="proposition">

**Proposition 116** (Frame estimate for the $`72`$ polar bases;
computer-assisted (exact)).
*``` math
\sum_{J\in\mathcal J}B_J=0\qquad\text{and}\qquad
 \sum_{J\in\mathcal J}\langle B_J,Z\rangle^2\ge\Big(\frac9{10}\Big)^2\left\lVert Z\right\rVert_F^2\quad\text{for all }Z\in\mathcal W .
```
Consequently $`\sum_JL_J=0`$.*

</div>

<div class="proof">

*Proof.* Let $`\mathsf K`$ be the $`72\times72`$ Gram matrix
$`\mathsf K_{JJ'}=\langle B_J,B_{J'}\rangle`$, and let
$`\mathcal A:\mathbb{R}^{72}\to\mathcal W`$,
$`\mathcal A(c)=\sum_Jc_JB_J`$. Then
$`\mathcal A^*\mathcal A=\mathsf K`$, and
$`\sum_J\langle B_J,Z\rangle^2=\langle Z,\mathcal A\mathcal A^*Z\rangle`$.
The verifier establishes two facts.

1.  $`\sum_JB_J=0`$ exactly.

2.  $`\mathsf K`$ has at least $`55`$ eigenvalues larger than
    $`41/50-72/10^6>81/100`$.

By Lemma <a href="#lem:hesse-W" data-reference-type="ref"
data-reference="lem:hesse-W">115</a>(3),
$`\operatorname{rank}\mathsf K\le\dim\mathcal W=55`$. With (b),
$`\mathsf K`$ has exactly $`55`$ nonzero eigenvalues, all larger than
$`81/100`$. The operator $`\mathcal A\mathcal A^*`$ on $`\mathcal W`$
has the same nonzero eigenvalues and rank $`55=\dim\mathcal W`$. Hence
$`\mathcal A\mathcal A^*\succeq(81/100)I`$ on $`\mathcal W`$. The
identity $`\sum_JL_J=\Gamma^{-1}(\sum_JB_J)=0`$ follows from (a).

*The computation.* The verifier is (SHA-256 prefix ); it reads no data
file, see Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a> and
Table <a href="#tab:claim-ledger" data-reference-type="ref"
data-reference="tab:claim-ledger">16</a>. It works in the ring
$`\mathbb Z[T,\omega]`$ modulo $`T^3-12T^2+36T-24`$ and
$`\omega^2+\omega+1`$. An identity in this ring holds after the
substitution $`T=T_{\rm H}`$, $`\omega=e^{2\pi i/3}`$, by
Lemma <a href="#lem:polar-constants" data-reference-type="ref"
data-reference="lem:polar-constants">105</a>(3). The verifier performs
the following steps.

1.  It takes the unnormalized rays $`\sqrt2h_i`$. For each of the $`84`$
    triples it forms $`H=V_0^*V_0=2G`$ and checks $`\det H\in\{0,3\}`$.
    It finds $`72`$ independent triples.

2.  For an independent triple, the characteristic polynomial of
    $`\sqrt G`$ is
    $`\lambda^3-\sqrt{T_{\rm H}}\lambda^2+e\lambda-\sqrt{3/8}`$ with
    $`e=(T_{\rm H}-3)/2`$, by
    Lemma <a href="#lem:polar-trace" data-reference-type="ref"
    data-reference="lem:polar-trace">108</a>(1). Cayley–Hamilton and
    $`\sqrt G^2=G`$ give
    $`\sqrt G(G+eI)=\sqrt{T_{\rm H}}\,G+\sqrt{3/8}\,I`$. With
    $`\sqrt{3/8}/\sqrt{T_{\rm H}}=(T_{\rm H}-6)/8`$
    (Lemma <a href="#lem:polar-constants" data-reference-type="ref"
    data-reference="lem:polar-constants">105</a>(4)), the columns of
    $`VG^{-1/2}`$ equal the columns of
    $`Y=V_0\mathsf C\operatorname{adj}\mathsf U`$ divided by
    $`\sqrt{2T_{\rm H}}\det\mathsf U`$, where $`\mathsf U=4H+(T-6)I`$
    and $`\mathsf C=4H+4(T-3)I`$. The verifier checks
    $`Y^*Y=\mathsf DI`$ with $`\mathsf D=2T(\det\mathsf U)^2`$, the same
    element for all $`72`$ triples, and $`\mathsf D>0`$ at
    $`T=T_{\rm H}`$.

3.  It forms $`36\mathsf D\,L_{Ji}`$ and checks its trace and its
    $`P_i`$-block for zero. It forms the scaled rows
    $`72\mathsf D\,B_{Ji}`$ and checks $`24`$ occurrences per index and
    $`\sum_JB_{Ji}=0`$ in the ring. This is (a).

4.  Each entry $`(72\mathsf D)^2\mathsf K_{JJ'}`$ is a real element of
    $`\mathbb Z[T]`$. The verifier encloses $`T_{\rm H}`$ by $`150`$
    rational bisections of $`[31/4,194/25]`$ and evaluates the entries
    and $`72\mathsf D`$ in interval arithmetic. It rounds each
    $`\mathsf K_{JJ'}`$ to an integer multiple $`y_{JJ'}/10^6`$ and
    checks
    $`\left\lvert \mathsf K_{JJ'}-y_{JJ'}/10^6\right\rvert\le10^{-6}`$.

5.  It runs fraction-free symmetric elimination on the integer matrix
    $`(y_{JJ'}-820000\,\delta_{JJ'})`$. Every division is checked to be
    exact, and every leading principal minor is nonzero. The signs of
    consecutive minor ratios give the inertia $`(55,17)`$ by Sylvester’s
    law. So the rounded matrix minus $`(41/50)I`$ has $`55`$ positive
    eigenvalues. The rounding error has Frobenius norm at most
    $`72\cdot10^{-6}`$. Weyl’s inequality gives (b).

 ◻

</div>

###### Independent recomputation.

Part D of rebuilds the $`72`$ rows from a different polar formula. With
$`\beta=b_{\rm H}`$, the root in $`(3,4)`$ of $`\beta^3-9\beta-9`$, one
has $`T_{\rm H}=2\beta^2/3`$, and the polar columns are proportional to
the columns of
$`V_0\big(3G_0+(2\beta^2-9)I\big)\operatorname{adj}(2\beta G_0+3I)`$,
$`G_0=V_0^*V_0`$ (the formula of ). The tool works in
$`\mathbb{Q}(\beta)(\omega)`$ with exact rational coefficients. It
checks orthonormality, that $`V_0^*Y`$ is positive definite (so $`Y`$ is
a positive multiple of the polar factor),
equation <a href="#eq:hesse-diag" data-reference-type="eqref"
data-reference="eq:hesse-diag">[eq:hesse-diag]</a>,
Lemma <a href="#lem:hesse-W" data-reference-type="ref"
data-reference="lem:hesse-W">115</a>(2) and (3) for each row, and the
zero sums of $`B`$ and $`L`$. It encloses each Gram entry with width
below $`10^{-40}`$, rounds to multiples of $`10^{-15}`$, and computes
inertias by exact integer elimination. The $`55`$th eigenvalue of
$`\mathsf K`$ lies in $`[0.83184188,0.83184257]`$. This is above the
value $`81/100`$ used in
Proposition <a href="#prop:hesse-frame" data-reference-type="ref"
data-reference="prop:hesse-frame">116</a>. The tool also confirms the
eigenvalue counts of the floating-point diagnostic for the Gram matrix
of the rows $`L_J`$ at six thresholds.

<div id="thm:hesse-local" class="theorem">

**Theorem 117** (Local theorems at the exact Hesse visibility;
computer-assisted (exact)). *Let $`P_i=P^{\rm H}_i`$.*

1.  **Input measurements, Frobenius norm on the effect tuple.* Let
    $`E=(E_i)_{i\le9}`$ be a measurement on $`\mathbb{C}^3`$ with nine
    outcomes. Suppose that there are a unitary $`U`$ and a permutation
    $`\pi`$ of $`\{1,\dots,9\}`$ with
    ``` math
    \Big(\sum_{i=1}^9\left\lVert UE_{\pi(i)}U^*-P_i/3\right\rVert_F^2\Big)^{1/2}\le\frac1{270}.
    ```
    Then
    $`D_{v_{\mathrm{H}}}\!\left(E\right)\in\mathrm{Sim}_3(\{1,\dots,9\})`$.
    No condition is imposed on the ranks or the traces of the $`E_i`$.
    The simulation is a convex combination of the $`72`$ rotated polar
    measurements and the nine constant labelled-basis measurements.*

2.  **Dual contact rays, operator norm on each projector.* Let
    $`X_1,\dots,X_9`$ be rank-one projectors on $`\mathbb{C}^3`$.
    Suppose that there are a unitary $`U`$ and a permutation $`\pi`$
    with
    $`\max_i\left\lVert UX_{\pi(i)}U^*-P_i\right\rVert_{\rm op}\le1/50`$.
    Let $`A_i\succeq0`$ with $`A_iX_i=0`$ and
    $`s_i=\mathop{\mathrm{tr}}A_i`$. Then some labelled basis with
    labels in $`\{1,\dots,9\}`$ has $`\sigma\ge0`$ at the offset
    $`\alpha_{\rm H}`$, computed with the costs $`A_i`$. It can be taken
    to be a rotated Hesse polar basis. No condition on weights, traces,
    isotropy or tightness of the $`X_i`$ is imposed.*

</div>

The two radii measure different objects. In part (1), $`1/270`$ bounds
the Frobenius distance of the input measurement $`E`$ to $`E^{\rm H}`$,
summed over the nine effects. In part (2), $`1/50`$ bounds the operator
distance of each dual contact ray $`X_i`$ to $`P_i`$. Part (2) applies
to every contact system
(Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>) with nine contact rays in
this ball. Such a system is not in strict failure at $`v_{\mathrm{H}}`$.
Neither part covers configurations outside its ball.

<div class="proof">

*Proof of Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(1).* Relabel by $`\pi`$ and
choose $`U_0`$ that minimizes
$`\sum_i\left\lVert U_0E_iU_0^*-P_i/3\right\rVert_F^2`$; the unitary
group is compact. Replace $`E`$ by $`U_0EU_0^*`$. Simulability is
invariant under a common unitary, because $`D_v`$ commutes with it and
it maps labelled bases to labelled bases. Let $`\epsilon\le1/270`$ be
the minimal distance.

*Stationarity.* The distance equals
$`\sum_i(\left\lVert E_i\right\rVert_F^2+1/9)-\tfrac23\sum_i\mathop{\mathrm{tr}}(P_iE_i)`$,
and the last sum is maximal at the identity rotation. Differentiating
along $`e^{sK}`$ for skew-Hermitian $`K`$ gives
$`\sum_i\mathop{\mathrm{tr}}(K[E_i,P_i])=0`$, hence
$`\sum_i[P_i,E_i]=0`$ as in
Lemma <a href="#lem:hesse-W" data-reference-type="ref"
data-reference="lem:hesse-W">115</a>(2).

*Decomposition.* Put $`d_i=\mathop{\mathrm{tr}}(Q_iE_i)/2\ge0`$,
$`d=\sum_id_i`$, $`O_i=\mathrm{off}_{P_i}(E_i)`$ and
$`H_i=Q_iE_iQ_i-d_iQ_i`$. Since $`Q_iP_i=0`$, Cauchy–Schwarz gives
``` math
d=\tfrac12\sum_i\mathop{\mathrm{tr}}\big(Q_i(E_i-P_i/3)\big)\le\tfrac12\sqrt2\sum_i\left\lVert E_i-P_i/3\right\rVert_F\le\tfrac{\sqrt{18}}2\,\epsilon\le3\epsilon .
```
The parts $`O_i`$ and $`H_i`$ are the orthogonal projections of
$`E_i-P_i/3`$ onto the off-diagonal block and onto the traceless plane
block. Hence
$`\sum_i(\left\lVert O_i\right\rVert_F^2+\left\lVert H_i\right\rVert_F^2)\le\epsilon^2`$.
Put $`Z=v_{\mathrm{H}}\,\Gamma(O+H)=v_{\mathrm{H}}(O+4H)`$. Then
$`\left\lVert Z\right\rVert_F\le4v_{\mathrm{H}}\epsilon`$. Also
$`Z\in\mathcal W`$: the trace and $`P_i`$-block conditions hold by
construction, and
$`\sum_i[P_i,Z_i]=v_{\mathrm{H}}\sum_i[P_i,O_i]=v_{\mathrm{H}}\sum_i[P_i,E_i]=0`$,
because $`P_iE_iP_i`$ and $`Q_iE_iQ_i`$ commute with $`P_i`$.

*Coefficients.* By
Proposition <a href="#prop:hesse-frame" data-reference-type="ref"
data-reference="prop:hesse-frame">116</a>,
$`\mathcal A\mathcal A^*\succeq(81/100)I`$ on $`\mathcal W`$. The
minimum-norm solution $`c=\mathcal A^*(\mathcal A\mathcal A^*)^{-1}Z`$
of $`\sum_Jc_JB_J=Z`$ satisfies
$`\left\lVert c\right\rVert_2\le(10/9)\left\lVert Z\right\rVert_F`$. It
lies in $`(\ker\mathcal A)^\perp`$. The all-ones vector lies in
$`\ker\mathcal A`$ by
Proposition <a href="#prop:hesse-frame" data-reference-type="ref"
data-reference="prop:hesse-frame">116</a>, so $`\sum_Jc_J=0`$. With
$`v_{\mathrm{H}}<4/5`$ and $`\epsilon\le1/270`$,
``` math
\left\lVert c\right\rVert_\infty\le\frac{10}9\cdot4\cdot\frac45\cdot\frac1{270}=\frac{32}{2430}<\frac{1-3/270}{72}\le\frac{1-d}{72}.
```
Applying $`\Gamma^{-1}`$ gives $`\sum_Jc_JL_J=v_{\mathrm{H}}(O+H)`$.

*The mixture.* Use the weight $`(1-d)/72+c_J>0`$ on the labelled-basis
measurement $`R_J`$ for each $`J\in\mathcal J`$, and the weight $`d_i`$
on the labelled basis with all three columns labelled $`i`$. The weights
are nonnegative and sum to $`(1-d)+0+d=1`$. Let $`F`$ be the resulting
measurement. Apply the slotwise map
$`\Psi_i(X)=X-\mathop{\mathrm{tr}}(X)(v_{\mathrm{H}}P_i+\alpha_{\rm H}I)`$.
It maps $`R_{Ji}`$ to $`L_{Ji}`$, and it maps the constant effect $`I`$
in slot $`i`$ to $`v_{\mathrm{H}}(I-3P_i)`$, since
$`1-3\alpha_{\rm H}=v_{\mathrm{H}}`$. Using $`\sum_JL_J=0`$,
``` math
\Psi_i(F_i)=v_{\mathrm{H}}\big(O_i+H_i+d_i(I-3P_i)\big)=v_{\mathrm{H}}\big(E_i-\mathop{\mathrm{tr}}(E_i)P_i\big)=\Psi_i\big(D_{v_{\mathrm{H}}}\!\left(E_i\right)\big).
```
The middle equality follows from
$`E_i=\mathop{\mathrm{tr}}(P_iE_i)P_i+O_i+H_i+d_iQ_i`$ and
$`\mathop{\mathrm{tr}}E_i=\mathop{\mathrm{tr}}(P_iE_i)+2d_i`$. The last
equality uses
$`D_{v_{\mathrm{H}}}\!\left(E_i\right)=v_{\mathrm{H}}E_i+\alpha_{\rm H}\mathop{\mathrm{tr}}(E_i)I`$,
whose trace is $`\mathop{\mathrm{tr}}E_i`$. Hence
$`F_i-D_{v_{\mathrm{H}}}\!\left(E_i\right)=\mu_i(v_{\mathrm{H}}P_i+\alpha_{\rm H}I)`$
for real $`\mu_i`$. Both tuples sum to $`I`$, so
$`\sum_i\mu_iD_{v_{\mathrm{H}}}\!\left(P_i\right)=0`$. The map
$`D_{v_{\mathrm{H}}}`$ is invertible
(Lemma <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a>) and the $`P_i`$ are linearly
independent (Lemma <a href="#lem:hesse-data" data-reference-type="ref"
data-reference="lem:hesse-data">111</a>(3)), so every $`\mu_i=0`$. Thus
$`F=D_{v_{\mathrm{H}}}\!\left(E\right)`$. ◻

</div>

<div class="proof">

*Proof of Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(2).* Relabel by $`\pi`$. Choose
a unitary that minimizes $`\sum_i(1-\mathop{\mathrm{tr}}(P_iVX_iV^*))`$
and apply it to all $`X_i`$ and $`A_i`$. The surplus of a labelled basis
is invariant when the basis is rotated with them. For rank-one
projectors,
$`1-\mathop{\mathrm{tr}}(PX)=\left\lVert X-P\right\rVert_{\rm op}^2`$.
Hence $`e_i=1-\mathop{\mathrm{tr}}(P_iX_i)`$ satisfies
$`E_*:=\sum_ie_i\le9/2500`$.

*The tangent tuple.* Put
$`F_i=\mathrm{off}_{P_i}(X_i)=P_iX_i+X_iP_i-2P_iX_iP_i`$. Stationarity
of the rotation gives $`\sum_i[P_i,X_i]=0`$ as in part (1), so
$`F\in\mathcal W`$. Writing $`X_i=\xi\xi^*`$ and $`P_i=hh^*`$, one gets
$`\left\lVert F_i\right\rVert_F^2=2\mathop{\mathrm{tr}}(P_iX_iQ_iX_i)=2(1-e_i)e_i`$,
so $`\left\lVert F\right\rVert_F^2\le2E_*`$.

*The cost tuple.* Put $`a_i=\mathop{\mathrm{tr}}(P_iA_i)\ge0`$ and
$`a=\sum_ia_i`$. Define $`Z\in\mathcal H_0`$ by
$`Z_i=\mathrm{off}_{P_i}(A_i)+\tfrac14\big(Q_iA_iQ_i-\tfrac12\mathop{\mathrm{tr}}(Q_iA_i)Q_i\big)`$,
and let $`Z^0`$ be its orthogonal projection onto $`\mathcal W`$. Since
$`F\in\mathcal W`$ and only the off-diagonal parts pair,
``` math
-\langle F,Z^0\rangle=-\langle F,Z\rangle=-\sum_i\mathop{\mathrm{tr}}(F_iA_i)=2\sum_i(1-e_i)a_i\ge2(1-E_*)a .
```
Here $`A_iX_i=X_iA_i=0`$ removes $`\mathop{\mathrm{tr}}(A_iP_iX_i)`$ and
$`\mathop{\mathrm{tr}}(A_iX_iP_i)`$, and $`P_iX_iP_i=(1-e_i)P_i`$.
Cauchy–Schwarz gives
$`2(1-E_*)a\le\sqrt{2E_*}\,\left\lVert Z^0\right\rVert_F`$.

*Surplus of the polar bases.* Let $`b_J=-\sigma`$ for the labelled basis
$`R_J`$, that is,
$`b_J=\sum_{i\in J}\mathop{\mathrm{tr}}\big(A_i(R_{Ji}-\alpha_{\rm H}I)\big)`$.
For $`i\in J`$,
$`\mathop{\mathrm{tr}}(B_{Ji}Z_i)=\mathop{\mathrm{tr}}(L_{Ji}A_i)`$: the
off-diagonal parts pair directly, the plane parts pair with the factors
$`4\cdot\frac14`$, the scalar part of $`Q_iA_iQ_i`$ pairs with
$`\mathop{\mathrm{tr}}(Q_iL_{Ji}Q_i)=0`$, and $`P_iL_{Ji}P_i=0`$. Since
$`B_J\in\mathcal W`$,
``` math
b_J=\langle B_J,Z^0\rangle+v_{\mathrm{H}}h_J,\qquad h_J=\sum_{i\in J}a_i .
```
Suppose $`b_J>0`$ for all $`J`$. Each index lies in $`24`$ triples, and
$`\sum_JB_J=0`$, so $`\sum_Jb_J=24v_{\mathrm{H}}a`$. If $`a=0`$ this sum
is $`0`$, a contradiction. Let $`a>0`$. Since $`b_J>0`$ and
$`0\le h_J\le a`$,
``` math
\Big(\frac9{10}\Big)^2\left\lVert Z^0\right\rVert_F^2\le\sum_J\langle B_J,Z^0\rangle^2=\left\lVert b-v_{\mathrm{H}}h\right\rVert_2^2\le\sum_Jb_J^2+v_{\mathrm{H}}^2\sum_Jh_J^2\le(24v_{\mathrm{H}}a)^2+24v_{\mathrm{H}}^2a^2=600\,v_{\mathrm{H}}^2a^2 .
```
The cross term was dropped because $`b_Jh_J\ge0`$, and
$`\sum_Jh_J^2\le a\sum_Jh_J=24a^2`$. Combining with the bound from the
tangent tuple gives $`2(81/100)(1-E_*)^2\le600\,v_{\mathrm{H}}^2E_*`$.
The left side decreases and the right side increases in $`E_*`$. At
$`E_*=9/2500`$ and with $`v_{\mathrm{H}}<4/5`$, the right side is less
than $`1.39`$ and the left side is greater than $`1.60`$. This
contradiction shows $`b_J\le0`$, that is $`\sigma\ge0`$, for some
$`J`$. ◻

</div>

<div id="cor:hesse-threshold" class="corollary">

**Corollary 118** (Exact threshold of the Hesse measurement).
*$`v^{*}(E^{\rm H})=v_{\mathrm{H}}`$. Consequently
$`v_3\le v_{\mathrm{H}}`$. The upper bound
$`v^{*}(E^{\rm H})\le v_{\mathrm{H}}`$ has a **written proof**. The
lower bound is the case $`\epsilon=0`$ of
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(1). It uses only the exact
identity $`\sum_JL_J=0`$: the uniform mixture of the $`72`$ measurements
$`R_J`$ equals $`D_{v_{\mathrm{H}}}\!\left(E^{\rm H}\right)`$
(**computer-assisted (exact)**).*

</div>

<div class="proof">

*Proof.* Suppose
$`D_{v}\!\left(E^{\rm H}\right)=\sum_\lambda q_\lambda\Pi^{x_\lambda,\ell_\lambda}`$
with $`q_\lambda\ge0`$ and $`\sum_\lambda q_\lambda=1`$. Pair both sides
with $`(Q_i)_i`$. On the left,
$`\mathop{\mathrm{tr}}\big(Q_iD_{v}\!\left(P_i/3\right)\big)=2(1-v)/9`$,
with total $`2(1-v)`$. On the right, each labelled basis gives
$`\sum_j(1-\left\lvert \langle x_j,h_{\ell(j)}\rangle\right\rvert^2)=3-\mathrm{sc}(x,\ell)\ge3-(1+2v_{\mathrm{H}})`$
by Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a>(4). Hence
$`2(1-v)\ge2(1-v_{\mathrm{H}})`$, that is $`v\le v_{\mathrm{H}}`$. For
the lower bound take $`E=E^{\rm H}`$, $`U=I`$ and $`\pi=\mathrm{id}`$ in
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(1). Then $`\epsilon=0`$,
$`d=0`$ and $`c=0`$, so the mixture is $`\tfrac1{72}\sum_JR_J`$. The
bound $`v_3\le v^{*}(E^{\rm H})`$ is
Definition <a href="#def:universal-visibility" data-reference-type="ref"
data-reference="def:universal-visibility">10</a>. ◻

</div>

<div id="rem:hesse-threshold-prior" class="remark">

*Remark 119* (Relation to prior work).
Corollary <a href="#cor:hesse-threshold" data-reference-type="ref"
data-reference="cor:hesse-threshold">118</a> is not new as a statement.
Cobucci et al. (Cobucci et al. 2026) gave an explicit projective
simulation of $`D_{v_{\mathrm{H}}}\!\left(E^{\rm H}\right)`$, and the
catalogue records a rigorous proof of the matching upper bound by
Wang (Wang 2026a). The proof above is an independent derivation from
Theorems <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a>
and <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>. It is part of the work in
progress of Part III.

</div>

#### Polar stability

Put $`r=10^{-4}`$ and $`\eta=r^2=10^{-8}`$.

<div id="thm:polar-stability" class="theorem">

**Theorem 120** (Polar stability; written proof). *Let
$`(\psi_i,p_i)_{i\le n}`$ be contact rays and contact weights with
$`n\le9`$. Suppose that $`t_J^2\le T_{\rm H}+\eta`$ for every
independent triple $`J`$. Then $`n=9`$,
$`\left\lvert p_i-1/9\right\rvert\le4r/3`$ for all $`i`$, and there are
a unitary $`U`$ and a permutation $`\pi`$ with
``` math
\max_i\left\lVert P_i-UP^{\rm H}_{\pi(i)}U^*\right\rVert_{\rm op}<\frac1{50}.
```*

</div>

<div id="cor:polar-cost" class="corollary">

**Corollary 121** (Cost criterion at the exact visibility;
computer-assisted (exact)). *Let $`(P_i,p_i,A_i)_{i\le n}`$ be a contact
system in $`d=3`$ with $`n\le9`$. Let
$`L=\max_i\left\lVert A_i\right\rVert_{\rm op}`$ and let $`s`$ be the
sum of the three smallest traces $`s_i`$. If
``` math
\begin{equation}
\label{eq:polar-cost}
 L\,(9-T_{\rm H}-\eta)\le(1-v_{\mathrm{H}})\,s ,
\end{equation}
```
then some labelled basis has $`\sigma\ge0`$ at $`v_{\mathrm{H}}`$. In
particular $`6L\le(1+8\cdot10^{-9})\,s`$ suffices. No condition on the
geometry of the contact rays is imposed.*

</div>

<div class="proof">

*Proof of Corollary <a href="#cor:polar-cost" data-reference-type="ref"
data-reference="cor:polar-cost">121</a>.* If every independent triple
has $`t_J^2\le T_{\rm H}+\eta`$,
Theorem <a href="#thm:polar-stability" data-reference-type="ref"
data-reference="thm:polar-stability">120</a> puts the nine contact rays
in the ball of
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(2), which gives a labelled
basis with $`\sigma\ge0`$ for any costs. Otherwise some independent
triple has $`t_J^2>T_{\rm H}+\eta`$. Its polar basis has squared sine
error
$`\sum_{i\in J}(1-\left\lvert \langle w_i,\psi_i\rangle\right\rvert^2)<3-(T_{\rm H}+\eta)/3`$
by Lemma <a href="#lem:polar-score" data-reference-type="ref"
data-reference="lem:polar-score">109</a>(1). As in
Corollary <a href="#cor:isotropic-polar" data-reference-type="ref"
data-reference="cor:isotropic-polar">114</a>(2),
$`\sigma\ge\alpha_{\rm H}s-L\big(3-(T_{\rm H}+\eta)/3\big)`$, which is
nonnegative by <a href="#eq:polar-cost" data-reference-type="eqref"
data-reference="eq:polar-cost">[eq:polar-cost]</a>. For the simpler
condition, $`9-T_{\rm H}=6(1-v_{\mathrm{H}})`$ and $`9-T_{\rm H}<5/4`$.
So $`1/(1-\eta/(9-T_{\rm H}))>1+\eta/(9-T_{\rm H})>1+8\cdot10^{-9}`$,
and $`6L\le(1+8\cdot10^{-9})s`$ implies
<a href="#eq:polar-cost" data-reference-type="eqref"
data-reference="eq:polar-cost">[eq:polar-cost]</a>. ◻

</div>

<div class="proof">

*Proof of
Theorem <a href="#thm:polar-stability" data-reference-type="ref"
data-reference="thm:polar-stability">120</a>.* All rational comparisons
below are listed in
Table <a href="#tab:polar-stability-constants" data-reference-type="ref"
data-reference="tab:polar-stability-constants">11</a>.

*Step 1: moment gap.* Put $`\tau=T_{\rm H}+\eta`$ and
$`f(S)=(S-3/4+b(\tau))^2/(4\tau)`$. By
Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a>(1),
$`T_{\rm H}+\nu\le\Lambda\le T_{\rm H}+\eta`$, so $`\nu\le\eta`$.
Lemma <a href="#lem:polar-trace" data-reference-type="ref"
data-reference="lem:polar-trace">108</a>(3) gives $`D\le f(S)`$ for
every draw. The expansion in
<a href="#eq:averaged" data-reference-type="eqref"
data-reference="eq:averaged">[eq:averaged]</a> uses only
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(3),(5), so
$`4\tau\,\mathbb E[Df(S)]\le3\nu-2b(\tau)\nu+\tfrac29b(\tau)^2`$. With
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(6),
$`b_{\rm H}\le b(\tau)\le b_{\rm H}+5\eta/2`$ and
$`\tfrac29b_{\rm H}^2=T_{\rm H}/3`$,
``` math
0\le4\tau\,\mathbb E[D(f(S)-D)]\le\tfrac29\big(b_{\rm H}+\tfrac52\eta\big)^2+(3-2b_{\rm H})\nu-4\tau\big(\tfrac1{12}+5\nu^2\big)
 \le\eta\Big(\frac{10}9b_{\rm H}-\frac13+\frac{25}{18}\eta\Big)\le4\eta .
```
The last steps drop $`(3-2b_{\rm H})\nu\le0`$ and $`-20\tau\nu^2\le0`$.

*Step 2: weights and overlaps.* Pad to nine positions. By
<a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a>,
$`\frac9{16}(p_a-\frac19)^2\le\nu\le r^2`$, so
$`\left\lvert p_a-1/9\right\rvert\le4r/3`$. Put $`p_-=1/9-4r/3`$ and
$`p_+=1/9+4r/3`$. Then $`0.11<p_-\le p_a\le p_+<0.112`$. All nine
positions are positive, so $`n=9`$. For $`a\neq b`$ put
$`\delta_{ab}=\left\lvert x_{ab}-1/4\right\rvert`$. Since
$`p_ap_b>1/100`$, <a href="#eq:nu-split" data-reference-type="eqref"
data-reference="eq:nu-split">[eq:nu-split]</a> gives
$`\sum_{a\neq b}\delta_{ab}^2\le100r^2`$ over ordered pairs. So
$`2\delta_{ab}^2\le100r^2`$, $`\delta_{ab}<10r`$ and
$`x_{ab}\in(0.249,0.251)`$. For three distinct indices,
$`\left\lvert S-3/4\right\rvert<30r`$.

*Step 3: determinant bands.* For
$`\left\lvert S-3/4\right\rvert\le30r`$,
$`0<f'(S)=(S-3/4+b(\tau))/(2\tau)<0.23`$. At $`S=3/4`$,
$`f=b(\tau)^2/(4\tau)`$. The bounds
$`b(\tau)^2/(4\tau)\le(b_{\rm H}+5\eta/2)^2/(4T_{\rm H})`$ and
$`b(\tau)^2/(4\tau)\ge b_{\rm H}^2/(4\tau)=\tfrac38\,T_{\rm H}/\tau`$
give $`\left\lvert f(3/4)-3/8\right\rvert\le\eta`$. Hence
$`\left\lvert f(S)-3/8\right\rvert<\eta+0.23\cdot30r<0.0007`$ for three
distinct indices. An unordered triple of distinct indices has
probability at least $`6p_-^3`$. Step 1 and $`D(f-D)\ge0`$ give
$`D(f-D)\le\eta/(6p_-^3T_{\rm H})<25\eta`$ for each such triple. Call a
triple *small* if $`D<0.18`$ and *large* otherwise. A small triple has
$`f-D>0.3743-0.18`$, so $`D<130\eta`$. A large triple has
$`f-D\le25\eta/0.18<140\eta`$, so $`0.374<D<0.376`$.

*Step 4: pair counts.* For $`a\neq b`$,
Lemma <a href="#lem:det-moments" data-reference-type="ref"
data-reference="lem:det-moments">110</a>(2) gives
$`\sum_kp_kD_{abk}=(1-x_{ab})/3\in[0.749/3,0.751/3]`$. The terms
$`k\in\{a,b\}`$ vanish. If at most five of the seven other $`k`$ were
large, the sum would be at most
$`5p_+\cdot0.376+7p_+\cdot130\eta<0.749/3`$. If all seven were large, it
would be at least $`7p_-\cdot0.374>0.751/3`$. Hence every pair lies in
exactly one small triple and in six large ones.

*Step 5: rounding the cyclic phases.* For $`a\neq b`$ put
$`g_{ab}=\langle \psi_a,\psi_b\rangle\neq0`$ and
$`z_{ab}=g_{ab}/\left\lvert g_{ab}\right\rvert`$, so
$`z_{ba}=\bar z_{ab}`$. For an ordered triple put
$`\zeta_{abc}=z_{ab}z_{bc}z_{ca}`$. Then
$`B=\sqrt{x_{ab}x_{bc}x_{ca}}\,\zeta_{abc}`$, so
``` math
\mathop{\mathrm{Re}}\zeta_{abc}=\frac{D+S-1}{2\sqrt{x_{ab}x_{bc}x_{ca}}},\qquad 0.248<2\sqrt{x_{ab}x_{bc}x_{ca}}<0.252 .
```
*Large triples.* Let $`\mathsf h(x,y,z)=(f(S)+S-1)/(2\sqrt{xyz})`$ on
$`[0.249,0.251]^3`$, with $`S=x+y+z`$. Replacing $`D`$ by $`f`$ changes
$`\mathop{\mathrm{Re}}\zeta`$ by at most $`140\eta/0.248`$. The partial
derivative
$`\partial_x\mathsf h=(f'(S)+1)/(2\sqrt{xyz})-(f(S)+S-1)/(4x\sqrt{xyz})`$
is a difference of two positive terms. The first is less than
$`1.23/0.248<5`$. The second is less than
$`0.13/(0.248\cdot2\cdot0.249)<5`$, because $`0<f+S-1<0.13`$. So
$`\left\lvert \partial\mathsf h\right\rvert<5`$. At the centre,
$`\mathsf h=4f(3/4)-1`$ differs from $`1/2`$ by at most
$`4\eta\le\eta/0.248`$. The mean value theorem gives
``` math
\left\lvert \mathop{\mathrm{Re}}\zeta_{abc}-\tfrac 12\right\rvert\le5(\delta_{ab}+\delta_{bc}+\delta_{ca})+\frac{141\eta}{0.248}\le5(\delta_{ab}+\delta_{bc}+\delta_{ca})+600\eta<0.016 .
```
Define $`\rho_{abc}=e^{\pm i\pi/3}`$ with the sign of
$`\mathop{\mathrm{Im}}\zeta_{abc}`$, and
$`q_{abc}=\left\lvert \zeta_{abc}-\rho_{abc}\right\rvert`$. The chord is
at most the arc, and
$`\left\lvert \arccos'(u)\right\rvert=(1-u^2)^{-1/2}<1.25`$ for
$`\left\lvert u\right\rvert\le0.516`$. Hence
$`q_{abc}\le7(\delta_{ab}+\delta_{bc}+\delta_{ca})+800\eta`$.

*Small triples.* Here
$`\mathop{\mathrm{Re}}\zeta_{abc}\le(130\eta+0.753-1)/0.252<-0.979`$.
Put $`\rho_{abc}=-1`$. Then
$`q_{abc}^2=2+2\mathop{\mathrm{Re}}\zeta_{abc}<0.042<0.21^2`$.

Reversing the orientation conjugates $`\zeta`$ and $`\rho`$, so $`q`$
depends only on the unordered triple; write $`q_J`$.

*Cocycle.* For four distinct indices,
$`\zeta_{abc}=\zeta_{abd}\zeta_{bcd}\zeta_{cad}`$, because
$`z_{ed}z_{de}=1`$. Let $`\{a,b,c\}`$ be small and $`d\notin\{a,b,c\}`$.
Each of $`\{a,b,d\},\{b,c,d\},\{c,a,d\}`$ contains a pair of
$`\{a,b,c\}`$ and is therefore large by Step 4. The product
$`\rho_{abd}\rho_{bcd}\rho_{cad}`$ is an odd power of $`e^{i\pi/3}`$.
For unimodular numbers,
$`\left\lvert \prod_k\zeta_k-\prod_k\rho_k\right\rvert\le\sum_k\left\lvert \zeta_k-\rho_k\right\rvert`$.
Hence the product lies within $`0.21+3(7\cdot30r+800\eta)<1`$ of $`-1`$.
The odd sixth roots $`e^{\pm i\pi/3}`$ have distance $`\sqrt3`$ from
$`-1`$, so the product is $`-1=\rho_{abc}`$. Therefore
$`q_{abc}\le q_{abd}+q_{bcd}+q_{cad}`$.

*Averaging.* Squaring gives
$`q_{abc}^2\le3(q_{abd}^2+q_{bcd}^2+q_{cad}^2)`$. Average over the six
choices of $`d`$ and sum over small triples. A large triple $`K`$ occurs
in the resulting double sum only through a pair $`e\subset K`$, the
unique small triple containing $`e`$, and $`d=K\setminus e`$. So it
occurs at most three times, and
``` math
\sum_{\text{small}}q_J^2\le\frac36\cdot3\sum_{\text{large}}q_K^2=\frac32\sum_{\text{large}}q_K^2 .
```
There are at most $`84`$ triples, and each pair lies in seven. By the
triangle inequality in $`\ell^2`$ and
$`(\sum_{e\subset K}\delta_e)^2\le3\sum_{e\subset K}\delta_e^2`$,
``` math
\Big(\sum_{\text{large}}q_K^2\Big)^{1/2}\le7\Big(3\cdot7\sum_{\{a,b\}}\delta_{ab}^2\Big)^{1/2}+800\sqrt{84}\,\eta\le7\sqrt{1050}\,r+8000\eta<230r .
```
Hence $`\sum_Jq_J^2\le\frac52(230r)^2`$. Each triple contains three
indices, so some index $`h`$ satisfies
$`\sum_{J\ni h}q_J^2\le\frac13\sum_Jq_J^2`$. Counting ordered pairs,
``` math
\sum_{\substack{i\neq j\\ i,j\neq h}}q_{hij}^2\le\frac23\cdot\frac52(230r)^2<(300r)^2 .
```

*Step 6: a Hesse Gram matrix.* Multiply each $`\psi_i`$, $`i\neq h`$, by
a unimodular number so that $`g_{hi}>0`$. This changes neither the
projectors nor any $`\zeta`$. Now $`z_{hi}=1`$ and
$`z_{ij}=\zeta_{hij}`$ for $`i,j\neq h`$. Define the Hermitian
$`9\times9`$ matrix $`\widehat G`$ by $`\widehat G_{ii}=1`$,
$`\widehat G_{hi}=\widehat G_{ih}=1/2`$ and
$`\widehat G_{ij}=\rho_{hij}/2`$ for distinct $`i,j\neq h`$. Let
$`G=(g_{ij})`$ be the Gram matrix of the nine columns. Since
$`\left\lvert \sqrt{x}-1/2\right\rvert=\left\lvert x-1/4\right\rvert/(\sqrt x+1/2)\le\delta/0.99`$,
``` math
\left\lVert \widehat G-G\right\rVert_F\le\frac{1}{0.99}\Big(\sum_{a\neq b}\delta_{ab}^2\Big)^{1/2}+\frac12\Big(\sum_{i,j\neq h}q_{hij}^2\Big)^{1/2}<11r+150r<0.017 .
```
Let $`V=[\psi_1\cdots\psi_9]`$. The frame identity
$`V\mathrm{diag}(p)V^*=I/3`$ gives $`G\,\mathrm{diag}(p)\,G=G/3`$, so
$`G^2-3G=G(I-9\,\mathrm{diag}(p))G`$. Also
$`\left\lVert G\right\rVert_{\rm op}=\left\lVert VV^*\right\rVert_{\rm op}\le1/(3p_-)<3.01`$
and $`\max_a\left\lvert 1-9p_a\right\rvert\le12r`$. With
$`\Delta=\widehat G-G`$,
``` math
\left\lVert \widehat G^2-3\widehat G\right\rVert_{\rm op}\le12r\,(3.01)^2+(2\cdot3.01+0.017+3)\cdot0.017<0.165<\tfrac14 .
```
The entries of $`\widehat G`$ lie in $`\tfrac12\mathbb Z[\omega]`$,
because the sixth roots of unity lie in $`\mathbb Z[\omega]`$. So the
entries of $`\widehat G^2-3\widehat G`$ lie in
$`\tfrac14\mathbb Z[\omega]`$. A nonzero element $`a+b\omega`$ of
$`\mathbb Z[\omega]`$ has
$`\left\lvert a+b\omega\right\rvert^2=a^2-ab+b^2\ge1`$. Each entry has
modulus at most the operator norm, which is less than $`1/4`$. Hence
$`\widehat G^2=3\widehat G`$. So $`\widehat G/3`$ is an orthogonal
projector of rank $`\mathop{\mathrm{tr}}\widehat G/3=3`$, and
$`\widehat G=\Phi^*\Phi`$ for some $`\Phi\in\mathbb{C}^{3\times9}`$ with
$`\Phi\Phi^*=3I`$. Its columns $`\phi_a`$ are unit vectors with pairwise
squared overlaps $`1/4`$ and $`\sum_a\phi_a\phi_a^*=3I`$. For three
distinct indices the cyclic product of entries of $`\widehat G`$ is
$`1/8`$ times a product of one or three odd sixth roots of unity, hence
$`1/8`$ times an odd sixth root. So the Gram determinant is
$`1/4+\tfrac14\mathop{\mathrm{Re}}(\cdot)\in\{0,3/8\}`$.
Lemma <a href="#lem:hesse-rigidity" data-reference-type="ref"
data-reference="lem:hesse-rigidity">112</a> identifies the $`\phi_a`$
with the Hesse rays up to a unitary, phases and a permutation.

*Step 7: alignment.* Let $`\mathsf P=\widehat G/3`$, the orthogonal
projector onto the row space of $`\Phi`$. Put $`C=V\Phi^*/3`$ and let
$`A`$ be a unitary polar factor of $`C`$. Since $`V\Phi^*\Phi/3=C\Phi`$,
``` math
V-A\Phi=V(I-\mathsf P)+(C-A)\Phi .
```
The rows of the first term lie in the range of $`I-\mathsf P`$, and the
rows of the second lie in the range of $`\mathsf P`$. So the two terms
are orthogonal in the Frobenius inner product. First,
$`V^*V(I-\mathsf P)=(G-\widehat G)(I-\mathsf P)`$ because
$`\widehat G(I-\mathsf P)=\widehat G-\widehat G^2/3=0`$. From
$`V\mathrm{diag}(p)V^*=I/3`$ and $`p\le p_+`$ follows
$`VV^*\succeq I/(3p_+)\succ2I`$. Hence
$`2\left\lVert V(I-\mathsf P)\right\rVert_F^2\le\left\lVert V^*V(I-\mathsf P)\right\rVert_F^2\le\left\lVert G-\widehat G\right\rVert_F^2`$.
Second, $`C^*C=\Phi G\Phi^*/9`$ and
$`\Phi\widehat G\Phi^*/9=(\Phi\Phi^*)^2/9=I`$, so
$`C^*C-I=\Phi(G-\widehat G)\Phi^*/9`$ and
$`\left\lVert C^*C-I\right\rVert_F\le\left\lVert G-\widehat G\right\rVert_F/3`$.
With the singular values $`\sigma_k\ge0`$ of $`C`$,
$`\left\lVert C-A\right\rVert_F^2=\sum_k(\sigma_k-1)^2\le\sum_k(\sigma_k^2-1)^2`$.
Hence
``` math
\left\lVert V-A\Phi\right\rVert_F^2\le\Big(\frac12+\frac13\Big)\left\lVert G-\widehat G\right\rVert_F^2<\frac56(0.017)^2<\Big(\frac1{50}\Big)^2 .
```
For unit vectors $`\xi,\zeta'`$,
$`\left\lVert \xi\xi^*-\zeta'\zeta'^*\right\rVert_{\rm op}=(1-\left\lvert \langle \xi,\zeta'\rangle\right\rvert^2)^{1/2}\le\left\lVert \xi-\zeta'\right\rVert`$.
So $`\left\lVert P_a-A\phi_a\phi_a^*A^*\right\rVert_{\rm op}<1/50`$ for
every $`a`$. Together with Step 6 this proves the theorem. ◻

</div>

| Inequality | Role | Checked by |
|:---|:---|:---|
| $`\tfrac{10}9b_{\rm H}-\tfrac13+\tfrac{25}{18}\eta<4`$ | Step 1 | C, T |
| $`\tfrac9{16}(4r/3)^2=\eta`$, $`0.11<p_-`$, $`p_+<0.112`$ | Step 2 | C, T |
| $`p_-^2>1/100`$, so $`\sum\delta^2<100r^2`$ | Step 2 | T |
| $`1/(6p_-^3T_{\rm H})<25`$ | Step 3 | C, T |
| $`\tfrac52(2b_{\rm H}+\tfrac52\eta)/(4T_{\rm H})<1`$ and $`\tfrac38/T_{\rm H}<1`$ | Step 3, $`\left\lvert f(3/4)-3/8\right\rvert\le\eta`$ | C, T |
| $`(b(T_{\rm H}+\eta)+30r)/(2T_{\rm H})<0.23`$ | Step 3, $`f'`$ | C, T |
| $`\eta+0.23\cdot30r<0.0007`$ | Step 3 | C, T |
| $`25/(0.3743-0.18)<130`$, $`25/0.18<140`$, $`0.3743-140\eta>0.374`$ | Step 3 | C, T |
| $`5p_+\cdot0.376+7p_+\cdot130\eta<0.749/3`$, $`7p_-\cdot0.374>0.751/3`$ | Step 4 | C, T |
| $`0.248^2<4\cdot0.249^3`$, $`4\cdot0.251^3<0.252^2`$ | Step 5 | C, T |
| $`1.23/0.248<5`$, $`0.13/(0.248\cdot2\cdot0.249)<5`$ | Step 5 | C, T |
| $`141/0.248<600`$, $`150r+600\eta<0.016`$ | Step 5 | C, T |
| $`1/(1-0.52^2)<1.25^2`$, $`1.25\cdot5<7`$, $`1.25\cdot600<800`$ | Step 5 | C, T |
| $`(130\eta+0.753-1)/0.252<-0.979`$, $`2(1-0.979)<0.21^2`$ | Step 5 | C, T |
| $`0.21+3(210r+800\eta)<1`$ | Step 5 | C, T |
| $`32.5^2>1050`$, $`10^2>84`$, $`7\cdot32.5\,r+8000\eta<230r`$ | Step 5 | C, T |
| $`\tfrac23\cdot\tfrac52\cdot230^2<300^2`$ | Step 5 | C, T |
| $`0.49^2<0.249`$, $`10/0.99<11`$, $`161r<0.017`$ | Step 6 | C, T |
| $`1/(3p_-)<3.01`$; $`12r(3.01)^2+(9.037)(0.017)<1/4`$ | Step 6 | C, T |
| $`1/(3p_+)>2`$; $`\tfrac56(0.017)^2<(1/50)^2`$ | Step 7 | C, T |
| $`1+8\cdot10^{-9}<1/(1-\eta/(9-31/4))`$ | Corollary <a href="#cor:polar-cost" data-reference-type="ref"
data-reference="cor:polar-cost">121</a> | C, T |

Rational comparisons in the proof of
Theorem <a href="#thm:polar-stability" data-reference-type="ref"
data-reference="thm:polar-stability">120</a>. “C” is (SHA-256 prefix );
“T” is Part F of . Bounds for $`T_{\rm H}`$ and $`b_{\rm H}`$ come from
Lemma <a href="#lem:polar-constants" data-reference-type="ref"
data-reference="lem:polar-constants">105</a>(5).
{#tab:polar-stability-constants}

The constants of
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a> are checked in the same way.
The comparisons
$`\tfrac{10}9\cdot4\cdot\tfrac45\cdot\tfrac1{270}<(1-3/270)/72`$,
$`600(4/5)^2(9/2500)<2(81/100)(1-9/2500)^2`$ and
$`41/50-72/10^6>81/100`$ are asserted in and in Part E of the package
tool. With the constant $`81/100`$ and the exact value of
$`v_{\mathrm{H}}`$, the first comparison holds for all
$`\epsilon<1/256.8`$, and the second for all operator radii below
$`0.0218`$. These margins are recorded for information only. The theorem
uses $`1/270`$ and $`1/50`$.

#### Scope

<div id="rem:polar-scope" class="remark">

*Remark 122* (Polar objective versus simulation). The polar objective
$`\Lambda`$ and the score maximum $`M`$ are functions of the contact
rays alone. The simulation problem involves arbitrary costs. By
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>, $`v_3<v_{\mathrm{H}}`$
holds if and only if some contact system with $`n\le9`$ is in strict
failure at $`v_{\mathrm{H}}`$. Its costs $`A_i`$ are arbitrary positive
semidefinite matrices with $`A_iP_i=0`$.

1.  Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
    data-reference="thm:sharp-polar">113</a> is a statement about the
    score of the best labelled basis. It excludes strict failure at
    $`v_{\mathrm{H}}`$ only for equal isotropic costs
    (Corollary <a href="#cor:isotropic-polar" data-reference-type="ref"
    data-reference="cor:isotropic-polar">114</a>(1)) and for costs with
    $`L(3-\Lambda/3)\le\alpha_{\rm H}s`$
    (Corollary <a href="#cor:isotropic-polar" data-reference-type="ref"
    data-reference="cor:isotropic-polar">114</a>(2)). It does not show
    that the Hesse measurement minimizes $`v^{*}`$ among all
    measurements.

2.  Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(1) gives
    $`v^{*}(E)\ge v_{\mathrm{H}}`$ for every nine-outcome measurement
    $`E`$ in the Frobenius ball of radius $`1/270`$ around
    $`E^{\rm H}`$, modulo a common unitary and relabelling. It is a
    restricted bound in the sense of
    Remark <a href="#rem:kinds" data-reference-type="ref"
    data-reference="rem:kinds">11</a>.

3.  Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(2) excludes strict failure
    at $`v_{\mathrm{H}}`$ for every contact system whose nine contact
    rays lie within operator distance $`1/50`$ of the Hesse rays, with
    arbitrary costs.

4.  Theorem <a href="#thm:polar-stability" data-reference-type="ref"
    data-reference="thm:polar-stability">120</a> and
    Corollary <a href="#cor:polar-cost" data-reference-type="ref"
    data-reference="cor:polar-cost">121</a> together show the following.
    A contact system in strict failure at $`v_{\mathrm{H}}`$ must have
    an independent triple with $`t_J^2>T_{\rm H}+10^{-8}`$, and its
    costs must violate
    <a href="#eq:polar-cost" data-reference-type="eqref"
    data-reference="eq:polar-cost">[eq:polar-cost]</a>, in particular
    $`6L>(1+8\cdot10^{-9})s`$.

5.  No result of this section excludes contact systems with both
    properties in item 4. Hence none of them proves
    $`v_3\ge v_{\mathrm{H}}`$, and none proves $`v_3=v_{\mathrm{H}}`$.
    The only global statement about $`v_3`$ here is the upper bound
    $`v_3\le v_{\mathrm{H}}`$ of
    Corollary <a href="#cor:hesse-threshold" data-reference-type="ref"
    data-reference="cor:hesse-threshold">118</a>. The universal lower
    bound proved in this paper is
    Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
    data-reference="thm:qutrit-1925">82</a>.

</div>

<div id="rem:old-tube" class="remark">

*Remark 123* (The earlier tube of radius $`1/12000`$ at visibility
$`3/4`$). The source (SHA-256 prefix ) proves the following earlier
statement. Let $`(P_i)_{i\le9}`$ be a phased SIC, that is, the
Weyl–Heisenberg orbit of $`(0,1,e^{i\theta})/\sqrt2`$ for some real
$`\theta`$, in any unitary coordinates and with any labelling. The Hesse
rays are the member $`\theta=\pi`$. Let $`(P'_i)_{i\le9}`$ be rank-one
projectors with $`\sum_iP'_i=3I`$ and
$`\max_i\left\lVert P'_i-P_i\right\rVert_{\rm op}\le1/12000`$. Then
$`D_{3/4}\!\left((P'_i/3)_i\right)`$ is a convex combination of
labelled-basis measurements. The simulation transports the $`84`$-clock
bases of the phased SIC to the perturbed rays and corrects the effects
by a stochastic relabelling. The rational constants (correction at most
$`37/6786`$, reserve at least $`4/711`$) are checked by (SHA-256 prefix
). The same check is part of . The written argument in was not rederived
for this paper.

This statement differs from
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a> in five respects.

1.  Visibility: $`3/4`$, not $`v_{\mathrm{H}}`$.

2.  Inputs: rank-one, equal-weight measurements $`(P'_i/3)_i`$ only.
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(1) allows any ranks and
    traces.

3.  Norm: the maximum operator distance of the input projectors, at most
    $`1/12000`$.
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(1) uses the Frobenius
    distance of the effect tuple, at most $`1/270`$.
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(2) uses the operator
    distance of dual contact rays, at most $`1/50`$, and concerns costs,
    not inputs.

4.  Centre: the whole phased-SIC family, not only the Hesse rays.

5.  Simulators: the $`84`$-clock bases of the perturbed rays, not the
    $`72`$ fixed Hesse polar bases.

At the Hesse centre the earlier tube is contained in the ball of
Theorem <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a>(1). For rank-one projectors
$`\left\lVert P'_i-P_i\right\rVert_F=\sqrt2\left\lVert P'_i-P_i\right\rVert_{\rm op}`$,
so the tuple distance is at most $`\sqrt2/12000<1/270`$. The conclusion
of the earlier tube at $`3/4`$ also follows from
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> and
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>. It is recorded here only to keep the
radii apart.

</div>

<div id="rem:72" class="remark">

*Remark 124* (Other occurrences of the number $`72`$). The $`72`$ polar
bases of this section are indexed by the $`72`$ independent triples of
Hesse rays. The source reports that exactly $`72`$ of the $`84`$ six-ray
subsets of the Hesse rays carry a positive mixture of polar bases at
$`v_{\mathrm{H}}`$. Those $`72`$ subsets are the complements of the
independent triples. That statement concerns supports of certificates on
the fixed Hesse frame. It is not used here.

</div>

#### Replay

Each verifier was run as from an empty directory with Python 3.15.2.
Logs are in of the package.

<div class="center">

| Verifier | SHA-256 prefix | Exit | Time (s) | Output                            |
|:---------|:---------------|-----:|---------:|:----------------------------------|
|          |                |    0 |      0.2 | identical to                      |
|          |                |    0 |      0.6 | inertia $`(55,17)`$; identical to |
|          |                |    0 |      0.1 | identical to                      |
|          |                |    1 |      0.1 | needs NumPy; floating point only  |
|          |                |    0 |       20 | PASS                              |
|          |                |    0 |      0.1 | tube $`1/12000`$ at $`3/4`$       |
|          |                |    0 |      7.5 | all checks passed                 |

</div>

The check imports and, through it, files of , , , and . These
directories are absent from the sparse checkout. They were extracted
from commit with into a scratch tree with the same layout. The
diagnostic needs NumPy, which is not installed, and it cannot run under
. It is not part of any proof. Part D of the package tool reproduces its
eigenvalue counts in exact arithmetic. Corrupting one rational constant
in an exact verifier makes it exit with status $`1`$. At least two such
tests were run for each of , , and the package tool, and one for (logs
). Raising the shift in from $`820000`$ to $`831000`$ still passes, and
raising it to $`832000`$ fails. This agrees with the bracket
$`[0.83184188,0.83184257]`$ for the $`55`$th eigenvalue.

# Part IV. Restricted results and the flagged Hesse threshold

### Restricted qutrit results

This section collects the restricted bounds, contact-level theorems,
symmetric-family results and exact obstructions that the project proved
in dimension three before or beside the universal bounds.
Remark <a href="#rem:kinds" data-reference-type="ref"
data-reference="rem:kinds">11</a> fixes the four kinds of statements.
Every item below states its scope and its status: **written proof**,
**computer-assisted (exact)** or **floating-point only**. Paths are
relative to at commit . Replay logs are in of this package.
Table <a href="#tab:restricted-replays" data-reference-type="ref"
data-reference="tab:restricted-replays">12</a> lists every replay.
Section <a href="#sec:ledger" data-reference-type="ref"
data-reference="sec:ledger">17</a> gives the dated history of all
claims.

Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> proves $`v_3\ge 19/25`$. By
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>, every restricted bound
$`v^{*}(E)\ge v`$ with $`v\le 19/25`$ is therefore a consequence of
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.
Remark <a href="#rem:r-converse" data-reference-type="ref"
data-reference="rem:r-converse">125</a> below shows the same for every
contact-level statement at a visibility $`v\le19/25`$. Such results are
recorded here because their proofs and certificates are separate from
the proof of
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>, and because the upstream review
of issue \#89 lists several of them as unchecked. No proof in this
section uses
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>. Results with $`v>19/25`$ are
not implied by it;
Subsection <a href="#ssec:r-above" data-reference-type="ref"
data-reference="ssec:r-above">11.4</a> lists them.

#### From restricted inputs to small contact systems

<div id="rem:r-converse" class="remark">

*Remark 125* (Converse of the contact reduction). Let
$`(P_i,\allowbreak p_i,\allowbreak A_i)_{i\in[n]}`$ be a contact system
in $`\mathbb{C}^d`$
(Definition <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>) in strict failure at
visibility $`v`$. Then the rank-one measurement
$`E=(d\,\allowbreak p_iP_i)_{i\in[n]}`$ satisfies $`v^{*}(E)<v`$.

</div>

<div class="proof">

*Proof.* Put $`\alpha=(1-v)/d`$ and $`W_i=A_i-\alpha s_iI`$. Since
$`A_iP_i=0`$ and $`\mathop{\mathrm{tr}}E_i=dp_i`$,
``` math
\mathop{\mathrm{tr}}\big(W_iD_{v}\!\left(E_i\right)\big)=v\,d\,p_i\mathop{\mathrm{tr}}(A_iP_i)+(1-v)p_is_i-\alpha s_i\,d\,p_i=0
```
for every $`i`$. For a labelled basis $`(x,\allowbreak \ell)`$ with
labels in $`[n]`$,
$`\sum_i\mathop{\mathrm{tr}}(W_i\Pi^{x,\ell}_i)=\sum_j[x_j^*A_{\ell(j)}x_j-\alpha s_{\ell(j)}]=-\sigma(x,\allowbreak \ell)>0`$.
The set of labelled bases is compact and $`\sigma`$ is continuous, so
$`-\sigma`$ has a positive minimum $`\mu`$ on it. The linear functional
$`F\mapsto\sum_i\mathop{\mathrm{tr}}(W_iF_i)`$ is therefore at least
$`\mu`$ on $`\mathrm{Sim}_d([n])`$, and it vanishes at
$`D_{v}\!\left(E\right)`$. Hence
$`D_{v}\!\left(E\right)\notin\mathrm{Sim}_d([n])`$, and
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> gives $`v^{*}(E)<v`$. ◻

</div>

Consequently, if $`v_3\ge v`$, then no contact system in
$`\mathbb{C}^3`$ is in strict failure at $`v`$. Every contact-level
theorem at a visibility $`v\le 19/25`$ in
Subsection <a href="#ssec:r-contact" data-reference-type="ref"
data-reference="ssec:r-contact">11.3</a> is therefore implied by
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.

<div id="lem:r-extremal-ranks" class="lemma">

**Lemma 126** (Ranks of extremal measurements). *Let
$`F=(F_a)_{a\in\Omega}`$ be an extreme point of the convex set of
measurements on $`\mathbb{C}^d`$ with outcome set $`\Omega`$, and let
$`r_a=\mathop{\mathrm{rank}}F_a`$. Then*

1.  *the ranges of $`F_a`$ and $`F_b`$ intersect only in $`0`$ for
    $`a\ne b`$;*

2.  *$`\sum_a r_a^2\le d^2`$.*

*In $`d=3`$, at most one effect has rank at least two. An effect of rank
three is the only nonzero effect. If one effect has rank two, at most
six effects are nonzero.*

</div>

<div class="proof">

*Proof.* Let $`V_a`$ be the range of $`F_a`$. Suppose that Hermitian
matrices $`X_a`$ with range in $`V_a`$ satisfy $`\sum_aX_a=0`$ and are
not all zero. Let $`\lambda>0`$ be the smallest positive eigenvalue
among all $`F_a`$. For
$`0<\epsilon\le\lambda/\max_a\left\lVert X_a\right\rVert`$ the tuples
$`F\pm\epsilon X`$ are measurements, because
$`F_a\succeq\lambda\Pi_{V_a}`$ and
$`\pm\epsilon X_a\succeq-\lambda\Pi_{V_a}`$, where $`\Pi_{V_a}`$ is the
projector onto $`V_a`$. Then $`F`$ is their midpoint, a contradiction.
Hence the real-linear map $`(X_a)_a\mapsto\sum_aX_a`$ is injective on
$`\prod_a\mathrm{Herm}(V_a)`$. This domain has real dimension
$`\sum_ar_a^2`$ and the target $`\mathrm{Herm}_d`$ has dimension
$`d^2`$. This proves (2). For (1), a unit vector $`\psi\in V_a\cap V_b`$
gives $`X_a=\psi\psi^*=-X_b`$ and $`X_c=0`$ otherwise, which contradicts
injectivity. In $`d=3`$, two subspaces of dimension at least two
intersect nontrivially, and a subspace of dimension three meets every
nonzero subspace. With one effect of rank two and $`k-1`$ effects of
rank one, (2) gives $`4+(k-1)\le 9`$, so $`k\le 6`$. ◻

</div>

<div id="lem:r-reduction" class="lemma">

**Lemma 127** (Restricted contact reduction). *Let $`d=3`$,
$`v\in(0,\allowbreak 1]`$, and let $`E`$ be a measurement with a finite
outcome set $`\Omega`$ and
$`D_{v}\!\left(E\right)\notin\mathrm{Sim}_3(\Omega)`$. Put
$`N(k)=\min(k+1,\allowbreak 7)`$ for $`2\le k\le 7`$ and $`N(k)=9`$ for
$`k\ge8`$.*

1.  *There is a contact system of size
    $`n\le N(\left\lvert \Omega\right\rvert)`$ in strict failure at
    $`v`$. It arises from an extreme measurement $`F^\star`$ as in the
    proof of
    Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
    data-reference="thm:contact-reduction">15</a>: its rays are
    eigenvectors of the effects $`F^\star_a`$, and rays from the same
    effect carry the same cost.*

2.  *If every $`E_a`$ is a real matrix in one orthonormal basis, there
    is a contact system of size $`n\le 6`$ in strict failure at $`v`$
    whose rays are real in that basis.*

</div>

<div class="proof">

*Proof.* (1) Follow the proof of
Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>. In Step 2 the set of
maximizers of $`F\mapsto\sum_a\mathop{\mathrm{tr}}(B_aF_a)`$ is a
nonempty compact convex face of the set of measurements. By the
Krein–Milman theorem it has an extreme point $`F^\star`$, which is an
extreme point of the set of measurements. Apply
Lemma <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> to this maximizer. Steps 3–7 are
unchanged. Step 4 produces $`\sum_ar_a`$ rays, where
$`r_a=\mathop{\mathrm{rank}}F^\star_a`$, and Step 5 keeps a subfamily.
By Lemma <a href="#lem:r-extremal-ranks" data-reference-type="ref"
data-reference="lem:r-extremal-ranks">126</a>, either all nonzero
effects have rank one and
$`\sum_ar_a\le\min(\left\lvert \Omega\right\rvert,\allowbreak 9)`$; or
one effect has rank two and $`\sum_ar_a=k+1\le7`$ with
$`k\le\min(\left\lvert \Omega\right\rvert,\allowbreak 6)`$ nonzero
effects; or one effect has rank three and $`\sum_ar_a=3`$. In all cases
$`\sum_ar_a\le N(\left\lvert \Omega\right\rvert)`$. Step 6 assigns to
each ray the cost of its effect.

\(2\) Work in the basis where every $`E_a`$ is real, and write
$`\overline{X}`$ for entrywise complex conjugation. Then
$`D_{v}\!\left(E_a\right)`$ is real. The set $`\mathrm{Sim}_3(\Omega)`$
is invariant under conjugation, since the conjugate of a labelled basis
is a labelled basis. If $`W`$ separates as in Step 1, so does
$`\overline W`$, because
$`\sum_a\mathop{\mathrm{tr}}(\overline{W_a}F_a)=\overline{\sum_a\mathop{\mathrm{tr}}(W_a\overline{F_a})}`$
and both sides of the separation are real. Hence the real symmetric
witness $`(W+\overline W)/2`$ separates. Then every
$`B_a=D_{v}\!\left(W_a\right)`$ is real. If $`F^\star`$ maximizes
$`F\mapsto\sum_a\mathop{\mathrm{tr}}(B_aF_a)`$, so does
$`\overline{F^\star}`$, and so does the real measurement
$`F^{\mathrm R}=(F^\star+\overline{F^\star})/2`$. Apply
Lemma <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> to $`F^{\mathrm R}`$. The matrix
$`H`$ and the costs $`A_a`$ are real. Choose real eigenvectors in
Step 4. In Step 5 the rays lie in the real space of real symmetric
$`3\times3`$ matrices, of dimension $`6`$, so Carathéodory’s theorem
gives $`n\le6`$. Steps 6–7 are unchanged; strict failure holds for all
complex labelled bases by (R1). ◻

</div>

<div id="cor:r-small-systems" class="corollary">

**Corollary 128**. *Let $`v\in(0,\allowbreak 1]`$ and $`k\ge2`$. If
every contact system in $`\mathbb{C}^3`$ of size at most $`N(k)`$ has a
labelled basis with nonnegative surplus at $`v`$, then $`v^{*}(E)\ge v`$
for every measurement with at most $`k`$ outcomes. If every contact
system of size at most $`6`$ has such a basis, then $`v^{*}(E)\ge v`$
for every jointly real qutrit measurement, with any number of outcomes.*

</div>

<div class="proof">

*Proof.* This is the contrapositive of
Lemma <a href="#lem:r-reduction" data-reference-type="ref"
data-reference="lem:r-reduction">127</a>, with
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>. ◻

</div>

#### Bounded numbers of outcomes

<div id="thm:r-three-outcomes" class="theorem">

**Theorem 129** (Three outcomes; computer-assisted (exact)). *Every
qutrit measurement with at most three outcomes, of arbitrary ranks,
satisfies $`v^{*}(E)\ge 351/400`$.*

</div>

<div class="proof">

*Proof sketch and certificate.* The source is . By
Lemma <a href="#lem:r-extremal-ranks" data-reference-type="ref"
data-reference="lem:r-extremal-ranks">126</a> it suffices to treat
extreme measurements. Three rank-one effects form a basis, and two
effects commute. The remaining rank pattern is
$`(2,\allowbreak 1,\allowbreak 1)`$. A line orthogonal to the two
rank-one supports reduces all three effects, so the measurement is a
sharp flag on a line plus a qubit measurement
$`c_i(I+n_i\cdot\sigma)/2`$ with coplanar Bloch vectors, $`\sum_ic_i=2`$
and $`\sum_ic_in_i=0`$. Put $`b=\tfrac{877567}{1000000}`$. The regular
$`256`$-gon of unit Bloch directions contains the disk of radius
$`(351/400)/b`$. Each $`n_i`$ is replaced by a convex mixture of polygon
nodes, and the resulting weights are split into vertices with at most
three distinct nodes. Branches with at most two distinct reports commute
and are simulated in a common eigenbasis. The $`4032`$ vertex classes
with three distinct reports are certified by exact decompositions in
(SHA-256 prefix ). **Replay.** The data file is absent from commit . It
is a member of the release (SHA-256 prefix , as listed in the release
manifest). The combined verifier from the same release (SHA-256 prefix )
bundles this file with .
Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a> describes the digest-checked fetch. In
continuous-integration run the combined verifier exits $`0`$ and prints
“All 4032 planar vertices passed. Every three-label qutrit POVM
simulates at 351/400.” ◻

</div>

<div id="thm:r-corank-one" class="theorem">

**Theorem 130** (Rank-one measurements with $`d+1`$ outcomes;
computer-assisted (exact)). *Every rank-one qutrit measurement with at
most four outcomes satisfies $`v^{*}(E)\ge 41/50`$. The regular simplex
of four rays has threshold exactly $`8/9`$.*

</div>

<div class="proof">

*Proof sketch and certificate.* The source is . A rank-one frame of
$`d+1`$ rays is the row space of a $`d\times(d+1)`$ isometry $`V`$ with
$`V^*V=I-zz^*`$. Column phases make $`z`$ real and nonnegative, and a
Householder chart parametrizes the ordered orthant. Rational basis
templates at the corners of dyadic boxes give exact simulations at the
corners. A variance bound for independent Bernoulli vertices transfers
corner simulations to the box interior, with the inverse map
$`D_u^{-1}`$ of a previously proved universal visibility $`u`$ absorbing
the residual. Boxes near the origin use the coordinate basis. The
$`d=3`$ cover uses $`648`$ interpolated and $`35`$ near-origin leaves.
For the simplex, the polar basis of three of the four rays attains the
threshold formula $`\big[((d-1)\sqrt{d+1}+1)^2/d^2-1\big]/(d-1)`$, which
equals $`8/9`$ for $`d=3`$; a twirl over the simplex symmetries and the
dominating matrix $`Y=a\sqrt{TT^*}`$ give the matching upper bound
(written proof in the source). **Replay.** The node files and are absent
from commit . The release contains them and the stand-alone verifier
(SHA-256 prefix ). In continuous-integration run that verifier exits
$`0`$ and prints “Dimension 3 rank-one outcomes 4 visibility 41/50 …
checked nodes 660” and “Dimension 4 rank-one outcomes 5 visibility 4/5 …
checked nodes 3721”. The combined verifier of the same run prints the
$`d=3`$ line again from its own copy of the data. ◻

</div>

<div id="rem:r-vora-ternary" class="remark">

*Remark 131*. The manuscript of issue \#67
(<span class="nocase">0xVora</span> 2026) (commit , Theorem 6b) states
the bound $`(16+18\sqrt2)/49\approx0.8460`$ for every rank-one qutrit
measurement with four outcomes and for every three-outcome qutrit
measurement, with equality at a flagged qubit trine. The upstream
catalogue entry and its review of issue \#67 do not record this
statement, and this package does not check it.
Theorem <a href="#thm:r-corank-one" data-reference-type="ref"
data-reference="thm:r-corank-one">130</a> is weaker for four rank-one
outcomes.
Theorem <a href="#thm:r-three-outcomes" data-reference-type="ref"
data-reference="thm:r-three-outcomes">129</a> is stronger for three
outcomes.

</div>

<div id="lem:r-whitening" class="lemma">

**Lemma 132** (Whitening a subframe; written proof). *Let
$`(P_i,\allowbreak p_i,\allowbreak A_i)`$ be a contact system in
$`\mathbb{C}^3`$ and let $`T\subseteq[n]`$. Let $`a_i>0`$ for $`i\in T`$
with $`S=\sum_{i\in T}a_iP_i\succ0`$ and condition number $`\kappa(S)`$.
Let $`0<v<b\le1`$ and $`r=\sqrt{(b-v)/(3b)}`$. Suppose that the
measurement $`\tilde E=(a_iS^{-1/2}P_iS^{-1/2})_{i\in T}`$ satisfies
$`v^{*}(\tilde E)\ge b`$ and $`\kappa(S)\le((1+r)/(1-r))^2`$. Then some
labelled basis has nonnegative surplus at $`v`$.*

</div>

<div class="proof">

*Proof.* Let $`\psi_i`$ span $`P_i`$, let
$`q_i=S^{-1/2}\psi_i/\left\lVert S^{-1/2}\psi_i\right\rVert`$ and let
$`\theta_i`$ be the angle between $`\psi_i`$ and $`q_i`$. The
eigenvalues of $`S^{-1/2}`$ lie in $`[\mu,\allowbreak M]`$ with
$`M/\mu=\sqrt{\kappa(S)}`$. The Kantorovich inequality gives
$`\cos^2\theta_i\ge4\mu M/(\mu+M)^2`$, hence
$`\sin\theta_i\le(\sqrt{\kappa}-1)/(\sqrt{\kappa}+1)\le r`$. A
simulation of $`D_{b}\!\left(\tilde E\right)`$ is a mixture of labelled
bases with labels in $`T`$; by linearity its expected surplus is
$`\sum_{i\in T}\big[\alpha s_i\mathop{\mathrm{tr}}M_i-\mathop{\mathrm{tr}}(A_iM_i)\big]`$
with $`M_i=D_{b}\!\left(\tilde E_i\right)`$ and $`\alpha=(1-v)/3`$.
Since $`\tilde E_i=t_iq_iq_i^*`$ with
$`t_i=\mathop{\mathrm{tr}}\tilde E_i`$, $`A_i\psi_i=0`$ and
$`\lambda_{\max}(A_i)\le s_i`$, one has
$`q_i^*A_iq_i\le s_i\sin^2\theta_i`$. Hence the term for $`i`$ is at
least
$`t_is_i\big[\alpha-b\sin^2\theta_i-(1-b)/3\big]=t_is_i\big[(b-v)/3-b\sin^2\theta_i\big]\ge0`$.
Some labelled basis in the mixture has nonnegative surplus. ◻

</div>

<div id="thm:r-four-outcomes" class="theorem">

**Theorem 133** (At most four outcomes; computer-assisted (exact)).
*Every qutrit measurement with at most four outcomes, of arbitrary
ranks, satisfies $`v^{*}(E)\ge 7583/10000`$.*

</div>

<div class="proof">

*Proof structure and certificate.* The source is . Let $`v=7583/10000`$
and suppose $`D_{v}\!\left(E\right)\notin\mathrm{Sim}_3(\Omega)`$ with
$`\left\lvert \Omega\right\rvert\le4`$.
Lemma <a href="#lem:r-reduction" data-reference-type="ref"
data-reference="lem:r-reduction">127</a>(1) gives a contact system in
strict failure from an extreme maximizer $`F^\star`$. If it has at most
four rays, Remark <a href="#rem:r-converse" data-reference-type="ref"
data-reference="rem:r-converse">125</a> produces a rank-one measurement
with at most four outcomes and threshold below $`v<41/50`$, contrary to
Theorem <a href="#thm:r-corank-one" data-reference-type="ref"
data-reference="thm:r-corank-one">130</a>. Otherwise $`F^\star`$ has
rank pattern $`(2,\allowbreak 1,\allowbreak 1,\allowbreak 1)`$ and the
system has five rays: two orthogonal rays $`0,\allowbreak 1`$ of the
rank-two effect $`f`$, which share one cost, and three singletons. Write
$`\sum_ic_iP_i=I`$ with $`c_i=3p_i`$, $`u_i=1-c_i`$ and $`\sum_iu_i=2`$.

1.  *Omission tests.* Omitting ray $`j`$ leaves $`S_j=I-c_jP_j`$ with
    $`\kappa(S_j)=1/(1-c_j)`$.
    Lemma <a href="#lem:r-whitening" data-reference-type="ref"
    data-reference="lem:r-whitening">132</a> applies if
    $`c_j\le C(b)=4r(b)/(1+r(b))^2`$, $`r(b)=\sqrt{(b-v)/(3b)}`$, with
    $`b=41/50`$ when $`j\in\{0,1\}`$ (four rank-one reports,
    Theorem <a href="#thm:r-corank-one" data-reference-type="ref"
    data-reference="thm:r-corank-one">130</a>) and $`b=351/400`$ when
    $`j`$ is a singleton (three reports with the merged rank-two effect,
    Theorem <a href="#thm:r-three-outcomes" data-reference-type="ref"
    data-reference="thm:r-three-outcomes">129</a>). Omitting both rays
    of $`f`$ leaves three rays whose whitening is an orthonormal basis
    ($`b=1`$), which applies if $`c_1\le C(1)`$. Outside these tests
    each $`c_i`$ has an explicit positive lower bound.

2.  *Common mixture.* In branch $`j`$ omit ray $`j`$, whiten the rest
    and run the simulator at $`b_j`$. Mix the branches with masses
    proportional to $`c_j/(b_jh_j^2)`$, $`h_j=u_j^{-1/2}-1`$. With
    $`\eta_j=(b_j-v)/(3b_j)`$, $`g(s)=(1+\sqrt s)/(1-\sqrt s)`$ and
    $`a_j=c_j\mathop{\mathrm{tr}}(P_iP_j)`$, a sufficient condition at
    row $`i`$ is
    ``` math
    \frac{u_i}{1+u_i}\le\sum_{j\ne i}\eta_j\,g(u_j)\,(u_j+a_j),
    ```
    where $`\sum_{j\ne i}a_j=u_i`$ and
    $`0\le a_j\le\min\big(1-u_j,\allowbreak \,\allowbreak u_iu_j/(1-u_i)\big)`$
    by the complementary Gram minor, and $`a_j=0`$ for the other ray of
    $`f`$. The left side bounds the complementary operator cost at ray
    $`i`$ (the five-ray computation of ).

3.  *Certificate.* (SHA-256 prefix ) encloses $`(u_i)`$ in boxes with
    endpoints of denominator $`10^7`$, lower-bounds the right side by
    monotonicity and convexity of $`s\,\allowbreak g(s)`$ and a greedy
    fractional allocation of the overlap mass, and bisects until all
    five row tests hold. It certifies $`117123`$ boxes.

**Replay.** (SHA-256 prefix ), which bundles , exits with code $`0`$ in
$`22.7`$ s and prints “Exact qutrit four-report theorem at 7583/10000
with 117123 certified weight boxes” (log ). The two inputs
Theorem <a href="#thm:r-three-outcomes" data-reference-type="ref"
data-reference="thm:r-three-outcomes">129</a> and
Theorem <a href="#thm:r-corank-one" data-reference-type="ref"
data-reference="thm:r-corank-one">130</a> are not replayable from the
snapshot. The full derivation of the row test is left to the companion
volume. ◻

</div>

The same archive certifies the weaker bound $`\tfrac{14557}{20000}`$ for
at most four outcomes by a single leave-one-out mixture ( , ).
Theorem <a href="#thm:r-four-outcomes" data-reference-type="ref"
data-reference="thm:r-four-outcomes">133</a> supersedes it, and
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> supersedes both.

<div id="thm:r-few-contacts" class="theorem">

**Theorem 134** (Few contacts; computer-assisted (exact)). *Every
contact system in $`\mathbb{C}^3`$ of size at most $`6`$ has a labelled
basis with nonnegative surplus at $`29/40`$. Every contact system of
size at most $`7`$ has one at $`71/100`$. A contact system of size $`8`$
has one at $`71/100`$ if $`m\le44/125`$ or $`m\ge11/20`$. A contact
system of size $`9`$ has one at $`71/100`$ if $`m\le44/125`$ or
$`m\ge5/8`$. Here $`m`$ is the normalized minimum trace.*

</div>

<div id="cor:r-five-seven" class="corollary">

**Corollary 135**. *Every qutrit measurement with at most five outcomes,
and every jointly real qutrit measurement, satisfies
$`v^{*}(E)\ge29/40`$. Every qutrit measurement with at most seven
outcomes satisfies $`v^{*}(E)\ge71/100`$. Ranks are arbitrary.*

</div>

<div class="proof">

*Proof.*
Corollary <a href="#cor:r-small-systems" data-reference-type="ref"
data-reference="cor:r-small-systems">128</a> with $`N(5)=6`$ and
$`N(7)=7`$, and
Theorem <a href="#thm:r-few-contacts" data-reference-type="ref"
data-reference="thm:r-few-contacts">134</a>. ◻

</div>

<div class="proof">

*Proof of
Theorem <a href="#thm:r-few-contacts" data-reference-type="ref"
data-reference="thm:r-few-contacts">134</a>: structure and certificate.*
The source is . The strategies are the polar pair sampler of
Lemma <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a> and the profile tables of
Section <a href="#sec:qutrit-141" data-reference-type="ref"
data-reference="sec:qutrit-141">4</a>, with two changes.

1.  *Optimized plane assignment.* Draw the ordered pair
    $`(i,\allowbreak j)`$ with probability $`3p_ip_j(1-x)/2`$,
    $`x=\mathop{\mathrm{tr}}(P_iP_j)`$. Put $`u=\sqrt{1-x}`$,
    $`a=\mathop{\mathrm{tr}}(A_iP_j)`$,
    $`b=\mathop{\mathrm{tr}}(A_jP_i)`$, $`y=(a+b)/(s_i+s_j)`$,
    $`D=(a-b)/(s_i+s_j)`$, $`h=(s_i-s_j)/(s_i+s_j)`$, $`k=1-\alpha`$.
    The compressed costs in the ray plane have rank at most one, traces
    $`a/u^2,\allowbreak b/u^2`$, and supporting lines with squared
    overlap $`x`$. Diagonalizing their difference gives the minimum
    plane cost $`3\sum_{i\ne j}\omega_{ij}y(1-Q)/2`$ with
    $`Q=\sqrt{u^2+x(D/y)^2}`$ and $`\omega_{ij}=p_ip_j(s_i+s_j)/2`$. If
    every binary assignment fails, pinching $`A_i-A_j-\alpha(s_i-s_j)I`$
    into the plane and the normal line gives
    $`yQ+\left\lvert ku^2h-D\right\rvert\le vu^2`$ (compare
    Lemma <a href="#lem:binary-cap" data-reference-type="ref"
    data-reference="lem:binary-cap">18</a>).

2.  *Gains and contact caps.* The pinching inequality yields the gains
    $`(1-u)y/2\le Bx+Cy-\tfrac{2}{125}h^2y`$ and
    $`(1-Q)y/2\le Bx+Cy-\tfrac{9}{100}\min(h^2,\allowbreak 4/25)y`$ at
    $`v=71/100`$ with $`B=33/250`$, $`C=1671/100000`$; at $`29/40`$ the
    tail uses $`B=139/1000`$, $`C=\tfrac{13777}{1000000}`$. A cap
    $`n\le N`$ on the number of contacts strengthens the small-trace
    bound to $`\sum_ip_i^2s_i\ge4r/[N(1+r)^2]`$, $`r=\sqrt{3/(1-v)-2}`$.

3.  *Certificate.* (SHA-256 prefix ) checks the gain polynomials by
    exact tensor Bernstein coefficients ($`105929`$ leaf boxes for the
    second gain) and $`23`$ rational profiles stored in the archive: ten
    at $`29/40`$ for six contacts covering $`[171/500,\allowbreak 1]`$
    after the tail, four at $`71/100`$ for seven contacts on
    $`[371/1000,\allowbreak 5/8]`$, one for eight contacts on
    $`[11/20,\allowbreak 5/8]`$, three all-contact profiles on
    $`[5/8,\allowbreak 1]`$, and one ratio and four tilted profiles for
    the lower tail up to $`m=44/125`$.

**Replay.** The verifier exits with code $`0`$ in $`40.0`$ s and prints
the certified ranges “29/40 up to 6 contacts \[0,1\]”, “71/100 up to 7
contacts \[0,1\]”, “up to 8 contacts \[0,44/125\],\[11/20,1\]” and “up
to 9 contacts \[0,44/125\],\[5/8,1\]” (log ). The line-by-line
derivation of the profile inequalities is shared with
Section <a href="#sec:qutrit-141" data-reference-type="ref"
data-reference="sec:qutrit-141">4</a>
(Lemmas <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>
and <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>); the profile-specific chains are
left to the companion volume. ◻

</div>

#### Contact-level theorems at visibility $`3/4`$

The following statements were proved on issue \#43 while the
unrestricted target $`3/4`$ was open. Each restricts the costs or
weights of a hypothetical contact system in strict failure. Each is
implied by Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> through
Remark <a href="#rem:r-converse" data-reference-type="ref"
data-reference="rem:r-converse">125</a>. All use $`d=3`$, $`n\le9`$,
$`\sum_ip_iP_i=I/3`$, $`p_i>0`$, $`A_i\succeq0`$, $`A_iP_i=0`$,
$`s_i=\mathop{\mathrm{tr}}A_i`$ and $`M=\sum_ip_is_i`$; the conclusion
is always that some labelled basis, with repeated labels allowed, has
nonnegative surplus at $`v=3/4`$, so $`\alpha=1/12`$.

<div id="thm:r-contact-34" class="theorem">

**Theorem 136** (Contact-level exclusions at $`3/4`$; computer-assisted
(exact)). *A contact system satisfying any one of the following
conditions has a labelled basis with nonnegative surplus at $`3/4`$.*

1.  *<span id="it:r-balanced" data-label="it:r-balanced"></span>
    *Balanced weights:* $`\left\lvert np_i-1\right\rvert\le\delta_n`$
    for all $`i`$, with
    $`(\delta_4,\allowbreak \dots,\allowbreak \delta_9)=(1267/5000,\allowbreak \,\allowbreak 391/2000,\allowbreak \,\allowbreak 151/1000,\allowbreak \,\allowbreak 1049/10000,\allowbreak \,\allowbreak 483/10000,\allowbreak \,\allowbreak 17/10000)`$.*

2.  *<span id="it:r-ratio" data-label="it:r-ratio"></span> *Trace
    ratio:* $`\max_is_i\le R\min_is_i`$ with $`R=33/20`$ (first proved
    for $`R=8/5`$).*

3.  *<span id="it:r-low" data-label="it:r-low"></span> *Low minimum:*
    $`13\min_is_i\le4M`$.*

4.  *<span id="it:r-marked" data-label="it:r-marked"></span> *Marked
    minimum:* some index $`0`$ with $`s_0=\min_is_i`$ has
    $`17/100\le p_0\le37/200`$ and $`3s_0\le M`$.*

5.  *<span id="it:r-high" data-label="it:r-high"></span> *High minimum:*
    $`\min_is_i\ge7M/10`$ (first proved with $`4/5`$).*

6.  *<span id="it:r-polar" data-label="it:r-polar"></span> *Polar
    triple:* $`\max_i\lambda_{\max}(A_i)\le(25/137)\,\allowbreak S_3`$,
    where $`S_3`$ is the sum of the three smallest traces.*

*In addition, at $`v=601/800`$, a contact system whose sorted traces
have two consecutive entries with ratio at least $`6`$ has a labelled
basis with nonnegative surplus.*

</div>

<div class="proof">

*Sources, proof structure and replays.* All items
except <a href="#it:r-polar" data-reference-type="ref"
data-reference="it:r-polar">[it:r-polar]</a> use the projected Gram
method: a sum over distinct triples of a matrix polynomial in the Gram
data, positive semidefinite blocks certified by integer Gram matrices, a
bounded positive correction that restores trace-one ternary effects
(Lemma <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a>), and rational Bernstein bounds
for the pair remainders. Binary failure supplies the cost windows
(Lemma <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a>; at $`3/4`$, $`s_i\le10s_j`$).

1.  , commit . ( ) checks six certificates; it exits $`0`$ in $`2.0`$ s
    and prints the radii $`1267/5000`$, $`391/2000`$, $`151/1000`$,
    $`1049/10000`$, $`483/10000`$, $`17/10000`$ (log ). The issue
    comment rounds these to
    $`25.34\%,\allowbreak \dots,\allowbreak 0.17\%`$.

2.  and , commits and . ( ) with ( ) and ( ) exits $`0`$ in $`1.0`$ s
    and $`1.6`$ s, verifying $`24`$ row and $`2599`$ pair pieces, and
    $`36`$ row and $`5301`$ pair pieces (logs , ). Replacing $`R`$ by
    $`2`$ in a copy of is rejected with exit code $`1`$ (log ).

3.  , commit . Normalize $`s_0=1`$ and write $`a=p_0`$, $`T=M`$. Binary
    failure gives $`13/4\le T\le6-9a`$ and $`a\le11/36`$; six rectangles
    in $`a`$ cover $`[0,\allowbreak 11/36]`$. ( ) with ( ) exits $`0`$
    in $`12.3`$ s and prints “PASS for all minimum weights when total
    $`>=`$ 13/4 rectangles 6 inequalities 5760” (log ).

4.  , commit . ( ) with ( ) and ( ) with ( ) exit $`0`$; the region
    check prints $`960`$ inequalities and margin
    $`\tfrac{819036173610127046961921}{3078632557772800000000000}`$
    (logs , ).

5.  , commit , and the $`4/5`$ version in , commit . ( ) with ( ) exits
    $`0`$ in $`3.4`$ s with net
    $`\tfrac{1928449420100937}{4925812092436480}`$; ( ) with ( ) exits
    $`0`$ with net $`\tfrac{3568946438936619}{4925812092436480}`$ (logs
    , ). Replacing the lower trace cutoff $`7/10`$ by $`1/2`$ in a copy
    of is rejected with exit code $`1`$.

6.  , commit ; written proof with scalar checks. For a triple with Gram
    matrix $`G`$, $`D=\det G`$, $`x`$ the sum of squared overlaps and
    $`t=\mathop{\mathrm{tr}}\sqrt G`$, the bound $`t^2\le763/100`$
    implies $`D\le167/1000+(204/1000)x`$. Independent draws give
    $`\mathbb E[D]=2/9`$ by Cauchy–Binet and an explicit expectation of
    $`x`$ on distinct draws, which contradicts the affine bound with
    surplus $`2/2025`$. Hence some distinct triple has a basis with
    total squared sine error below $`137/300`$, and the cost condition
    follows. ( ) exits $`0`$ (log ).

The $`601/800`$ statement is , commit ; it refines the fivefold argument
of (which gives $`143/200`$) with a planted qubit simulator at
$`\tfrac{81649}{100000}`$ and a polar pair estimate for high mass above
$`159/200`$. ( ) exits $`0`$ (log ). Full proofs of all items are left
to the companion volume. ◻

</div>

<div id="rem:r-contact-more" class="remark">

*Remark 137* (Further contact-level statements). The archive at contains
further contact-level results below $`19/25`$, all implied by
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>: equal-weight nine-contact
frames at $`29/40`$ and near-equal weights at $`143/200`$ ( ); the
fivefold trace gap at $`143/200`$ ( ); the scalar sufficient conditions
at $`3/4`$ of (for example $`m\le1953/10000`$); label-probability bands
such as $`31/200\le p_i\le1/5`$ at $`3/4`$ ( ); and the four-ray,
seven-ray and five-ray locks of , and . They are listed in
Table <a href="#tab:claim-ledger" data-reference-type="ref"
data-reference="tab:claim-ledger">16</a>. The seven-ray Statement 2 of
issue \#43 concerns admissible seven-ray sets that need not be contact
systems; it is not implied by
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> and remains open, but no
universal bound depends on it.

</div>

#### Restricted results above $`19/25`$

The following results are not implied by
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.

1.  Theorems <a href="#thm:r-three-outcomes" data-reference-type="ref"
    data-reference="thm:r-three-outcomes">129</a>
    and <a href="#thm:r-corank-one" data-reference-type="ref"
    data-reference="thm:r-corank-one">130</a> ($`351/400`$ and
    $`41/50`$; certificate data from the release , replayed in
    continuous integration).

2.  *Rare effects and neighbourhoods* ( ; computer-assisted; replayed
    from the release data with , which prints the radius-$`1/1000`$
    balls at $`397/500`$). A rank-one qutrit measurement with five
    outcomes, one of trace at most $`1/2500`$, has $`v^{*}\ge0.807`$;
    with six outcomes and two such traces, $`v^{*}\ge0.794`$. Every
    measurement within operator distance $`1/1000`$ per effect of two
    stored extremal frames
    $`(d,\allowbreak n)=(3,\allowbreak 5),\allowbreak (3,\allowbreak 6)`$
    has $`v^{*}\ge0.794`$.

3.  *Equal and near-equal contact weights* (contact level; ). A contact
    system with all $`p_i=1/6`$ has a nonnegative-surplus basis at
    $`23/30`$. One with all $`p_i\in[81/500,\allowbreak 87/500]`$ has
    one at $`381/500`$. and exit $`0`$ and print these lines (logs , ).

4.  *Isotropic costs* (contact level; ). For costs $`A_i=s(I-P_i)/2`$
    with a common $`s`$,
    Theorem <a href="#thm:r-contact-34" data-reference-type="ref"
    data-reference="thm:r-contact-34">136</a><a href="#it:r-polar" data-reference-type="ref"
    data-reference="it:r-polar">[it:r-polar]</a> gives a
    nonnegative-surplus basis at $`463/600`$.
    Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
    data-reference="thm:sharp-polar">113</a> supersedes this with the
    exact Hesse value.

5.  *Weyl–Heisenberg covariant measurements.* Wang (Wang 2026a) proves
    $`v^{*}(E)\ge(1+4\cos(\pi/9))/6`$ for every covariant qutrit
    measurement $`(D_g\rho D_g^*/3)_g`$, with equality at the Hesse SIC;
    the catalogue records this as replayed. The project note (archived
    at ) states the same bound by a separate box cover ($`31804`$ basis
    templates) and the flagged analogue in $`d=4`$, which 0xVora
    (<span class="nocase">0xVora</span> 2026) proves for the flagged
    covariant family. The project verifier with its data is absent from
    but present in the release (SHA-256 prefix ). In
    continuous-integration run it exits $`0`$ and prints “WH phase
    family covered continuously at both Hesse visibilities”. This
    package has not rederived the written argument of the project note.
    It lists the note as a separate certificate of a prior result, not
    as a new result.

6.  *Flagged qubit families* ( ; written proof). For a sharp qutrit flag
    beside a four-outcome qubit measurement with all qubit traces
    $`1/2`$, the minimum threshold over the class is the
    flagged-tetrahedron value in
    $`(0.79845220447136,\allowbreak 0.79845220447137)`$. Every sharp
    qubit flag has $`v^{*}\ge0.77465`$.

7.  *Near Hesse (work in progress, Part III).*
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(1) gives a neighbourhood of
    the Hesse measurement at the exact threshold.
    Theorem <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>(2) and
    Theorem <a href="#thm:polar-stability" data-reference-type="ref"
    data-reference="thm:polar-stability">120</a> concern contact rays
    and costs near Hesse configurations, not measurements. On the Hesse
    frame itself, certifies that every support of four rays fails for
    some cost at $`0.782`$, every support of five fails at $`0.792`$,
    and exactly $`72`$ of the $`84`$ six-ray supports carry strictly
    positive polar mixtures ( ).

#### Exact obstructions to specific strategies

The following results are exact. Each shows that one fixed strategy
family cannot reach a stated visibility. None is an upper bound on
$`v_3`$, and none contradicts
Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>.

<div id="prop:r-defeats" class="proposition">

**Proposition 138** (Fixed triple averages; computer-assisted (exact)).

1.  *At $`18/25`$ a rational contact system with nine Gaussian-rational
    rays defeats the fixed distinct-triple average and all $`72`$ binary
    and $`9`$ constant assignments, with cost margin above $`10^{-5}`$.
    A rational basis on labels $`6,\allowbreak 7,\allowbreak 8`$ passes
    at $`9313/10000`$, and the physical input itself is simulable at
    $`528/625`$.*

2.  *At $`3/4`$ a second rational system defeats every convex mixture of
    the arithmetic and determinant-weighted distinct-draw averages, the
    volume-weighted pair-polar law with every fixed default, and all
    binary and constant assignments. A rational basis on labels
    $`2,\allowbreak 4,\allowbreak 6`$ passes at $`4687/5000`$, and the
    physical input is simulable at $`839/1000`$.*

3.  *On the Hesse frame every globally positive ten-coefficient Gram
    conditional rule fails at $`77/100`$.*

4.  *A nine-label, full-spark, irreducible Parseval frame with
    complementary costs defeats the polar basis of each of its $`84`$
    triples at $`0.793`$, with all reassignments and binary fallbacks; a
    tilted basis passes at $`0.8016`$, and the nine-effect input is
    simulable at $`0.7984`$.*

5.  *On the isotropic Hesse contact system, the archived fixed
    distinct-triple average reaches exactly
    $`\tfrac{286391707545531}{389032572993674}\approx0.736164`$.*

</div>

<div class="proof">

*Certificates and replays.* Items 1–3: ( ), exit $`0`$ in $`2.9`$ s (log
); sources and . The primal values $`528/625`$ and $`839/1000`$ are
printed by in the archived transcript ; this package did not replay that
archive. Item 4: ( ), exit $`0`$ in $`0.05`$ s (log ); source . Item 5:
, exit $`0`$ in $`5.0`$ s (log ). ◻

</div>

<div id="rem:r-other-obstructions" class="remark">

*Remark 139* (Other exact obstructions). The ledger records further
exact obstructions with their sources: the fixed tilted-pair average of
(zero score near $`0.74459705`$ on isotropic Hesse); the fixed triple
average of (zero at
$`\tfrac{775317439533908907}{1039841411283837664}\approx0.7456112`$);
the flag-slice functional of , positive on the flag slice at
$`3001/4000`$ but strictly negative on a losing triple at $`601/800`$ (
, exit $`0`$, log ); the trace-and-volume weighted seven-ray averages of
(below $`0.747`$, and below $`0.73`$ on a second example); the
conditioning-only quartet extraction of and ; the Q-free rank-one claim
at $`4/5`$ of ; mixtures of four-label simulators at $`0.82`$ on Hesse
(capped below $`0.72963`$); and the rational Hesse regression tuple of ,
which is in strict failure at $`\tfrac{79312843}{100000000}`$ while an
explicit basis passes at the exact Hesse threshold ( , exit $`0`$, log
). The last example is a consistency test, not a counterexample.

</div>

#### Restricted ququart statements cited in issue \#89

Two restricted ququart bounds appear in the issue \#89 chain.

1.  *Jointly real ququart measurements* satisfy $`v^{*}(E)\ge61/100`$
    (Theorem <a href="#thm:ququart-real-61" data-reference-type="ref"
    data-reference="thm:ququart-real-61">78</a>; , ).

2.  *Ququart measurements with a common reducing line*, that is,
    $`E_a=E'_a\oplus f_a\,\allowbreak ee^*`$ for one unit vector $`e`$,
    satisfy $`v^{*}(E)\ge0.66361698`$ ( , last section). The proof lifts
    the qutrit part with a sharp flag by the coherent four-column lift
    of and uses the qutrit bound $`w=7/10`$
    (Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
    data-reference="thm:qutrit-70">52</a>). The returned value is
    $`(4w-h)/(4-h)`$ with $`h=(9w-4)/5-B(1-w)^2/(3A)`$, $`A=1-w+3w^2`$,
    $`B=3-4\sqrt3/5`$. At $`w=7/10`$ this is $`0.663617\ldots`$. prints
    “The sharp-flag transfer at qutrit visibility 0.70 exceeds
    0.66361698” in the archived transcript. **\[GAP: the transfer
    formula of has not been rederived for this package. The bound is
    listed as a computer-checked scalar on top of an unreviewed written
    argument.\]**

The review of issue \#89 lists the value $`0.6636`$ among the unchecked
restricted bounds; this is its source.

#### Replays

| Log | Verifier (SHA-256 prefix) | Exit | Wall (s) | Result |
|:---|:---|---:|---:|:---|
|  | ( ) | 0 | 22.7 | $`7583/10000`$, $`117123`$ boxes |
|  | ( ) | 0 | 40.0 | $`29/40`$ ($`n\le6`$), $`71/100`$ ($`n\le7`$) |
|  | ( ) | 1 | – | data file missing at ; passes inside the release verifier (CI run 48983225677) |
|  |  | 0 | 5.0 | bands, $`0.736164`$ ceiling |
|  | ( ) | 0 | 2.0 | balanced weights |
|  | ( ) | 0 | 0.02 | $`137/300`$, $`463/600`$ |
|  | \+ | 0 | 1.0 | ratio $`8/5`$ |
|  | \+ | 0 | 1.6 | ratio $`33/20`$ |
|  | ( ) | 0 | 12.3 | $`13\min s\le4M`$ |
| , | , | 0 | 2.0, 2.1 | marked minimum |
|  | \+ | 0 | 2.8 | $`\min s\ge4M/5`$ |
|  | \+ | 0 | 3.4 | $`\min s\ge7M/10`$ |
|  | ( ) | 0 | 0.02 | sixfold gap at $`601/800`$ |
|  | ( ) | 0 | 1.0 | flag slice, negative at $`601/800`$ |
|  | ( ) | 0 | 2.9 | defeats at $`18/25`$, $`3/4`$, $`77/100`$ |
|  | ( ) | 0 | 0.05 | polar defeat at $`0.793`$ |
|  |  | 0 | 0.05 | regression tuple |
|  | , $`R=2`$ | 1 | – | rejected |
|  | , cutoff $`1/2`$ | 1 | – | rejected |

Replays for this section. Each verifier was run as from a fresh empty
directory with Python 3.15.2. Verifiers outside the sparse checkout were
exported from commit with together with their sibling directories.
{#tab:restricted-replays}

Two further corruption runs changed one integer of a Gram matrix in and
in . Both verifiers accepted the changed files with a slightly different
positive net (logs , ). This is expected: a unit change of one Gram
entry leaves a valid certificate. Corruption tests must change a stated
hypothesis or a sign-critical quantity.

### The flagged Hesse measurement in dimension four

This section determines the threshold of one fixed ququart measurement,
the flagged Hesse measurement $`H`$.
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> gives
$`v^{*}(H)=t_4`$ exactly. It implies only the upper bound $`v_4\le t_4`$
(Corollary <a href="#cor:v4-upper" data-reference-type="ref"
data-reference="cor:v4-upper">142</a>). The conjecture $`v_4=t_4`$ of
Cobucci et al. (Cobucci et al. 2026) remains open.
Section <a href="#sec:four-dim" data-reference-type="ref"
data-reference="sec:four-dim">13</a> lists the other four-dimensional
results of the research snapshot, each with its scope and status.

Throughout this section a statement is labelled **written proof**,
**computer-assisted (exact)** or **floating-point only**. Paths are
relative to at commit . The source note of the threshold is (SHA-256
prefix ). Its verifier is (SHA-256 prefix ). Both files are
byte-identical at the original commit .

#### Notation

Put $`\omega=e^{2\pi i/3}`$. Index the standard basis of
$`\mathbb{C}^3`$ by $`c\in\{0,1,2\}`$ modulo $`3`$. Let
$`X e_c=e_{c+1}`$ and $`Z e_c=\omega^c e_c`$. Then $`ZX=\omega XZ`$.
Write $`\mathbb F_3=\{0,1,2\}`$. For a point $`p=(x,z)\in\mathbb F_3^2`$
put $`D_p=X^xZ^z`$ and
``` math
h_0=\tfrac{1}{\sqrt2}(0,1,-1)^{\mathsf T},\qquad h_p=D_ph_0,\qquad
  P_p=h_ph_p^{*}.
```
The archived files encode the point $`(x,z)`$ as the integer $`x+3z`$.
This section uses the same integers: label $`0`$ is $`(0,0)`$, label
$`1`$ is $`(1,0)`$, label $`3`$ is $`(0,1)`$, and so on. A set of three
points of $`\mathbb F_3^2`$ is *collinear* if it is an affine line of
$`\mathbb F_3^2`$. There are $`12`$ affine lines. Three non-collinear
points form a *triangle*.

Write $`\mathbb{C}^4=\mathbb{C}^3\oplus\mathbb{C}`$, with flag vector
$`e_{\mathrm f}=(0,0,0,1)`$. Let $`Q=I_3\oplus0`$ and $`F=0\oplus1`$.
Each $`P_p`$ is also regarded as the operator $`P_p\oplus0`$ on
$`\mathbb{C}^4`$. For every $`A\in M_3(\mathbb{C})`$ the Weyl average
satisfies $`\frac19\sum_pD_pAD_p^*=\mathop{\mathrm{tr}}(A)I_3/3`$. Hence
$`\sum_pP_p=3I_3`$.

<div id="def:flagged-hesse" class="definition">

**Definition 140** (Flagged Hesse measurement). Let
$`\Omega=\mathbb F_3^2\cup\{\mathrm f\}`$, a set of ten outcomes. The
*flagged Hesse measurement* is $`H=(H_a)_{a\in\Omega}`$ with
$`H_p=P_p/3`$ for $`p\in\mathbb F_3^2`$ and $`H_{\mathrm f}=F`$. The
archived verifier encodes $`\mathrm f`$ as the integer $`9`$.

</div>

Since $`\mathop{\mathrm{tr}}H_p=1/3`$ and
$`\mathop{\mathrm{tr}}H_{\mathrm f}=1`$, the depolarized measurement is
``` math
\begin{equation}
\label{eq:flag-target}
  D_{v}\!\left(H\right)_p=\tfrac{v}{3}P_p+\tfrac{1-v}{12}I_4,\qquad
  D_{v}\!\left(H\right)_{\mathrm f}=vF+\tfrac{1-v}{4}I_4 .
\end{equation}
```
Write $`T=[\,h_0\;h_1\;h_3\,]\in M_3(\mathbb{C})`$ for the matrix with
columns $`h_0`$, $`h_{(1,0)}`$, $`h_{(0,1)}`$. Its singular values are
denoted $`\kappa_1>\kappa_2>\kappa_3>0`$
(Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>). Put
``` math
\begin{equation}
\label{eq:flag-u}
  u=\frac{\kappa_1+\kappa_2}{3-\kappa_3},\qquad
  t_4=\frac{4u^2-1}{3},\qquad
  b=-\frac{17}{25},\qquad
  A_\star=3b+\kappa_3+(3-\kappa_3)u^2 .
\end{equation}
```
The source note writes $`h,m,d`$ for $`\kappa_1,\kappa_2,\kappa_3`$.
This section reserves $`d`$ for the dimension.

#### Statement

<div id="thm:flagged-hesse-threshold" class="theorem">

**Theorem 141** (Threshold of the flagged Hesse measurement). *Let $`H`$
be the flagged Hesse measurement of
Definition <a href="#def:flagged-hesse" data-reference-type="ref"
data-reference="def:flagged-hesse">140</a>.*

1.  *$`v^{*}(H)=t_4`$, where $`t_4=(4u^2-1)/3`$ and
    $`u=(\kappa_1+\kappa_2)/(3-\kappa_3)`$. Here
    $`\kappa_1>\kappa_2>\kappa_3`$ are the positive roots of
    $`8x^6-24x^4+18x^2-3`$, namely $`\kappa_1=\sqrt2\cos(\pi/18)`$,
    $`\kappa_2=\sqrt2\cos(5\pi/18)`$ and
    $`\kappa_3=\sqrt2\cos(7\pi/18)`$.*

2.  *$`t_4`$ is a root of
    ``` math
    \begin{multline*}
       p_4(v)=1326634929\,v^6-1571541750\,v^5+13239855\,v^4\\
       {}+342101772\,v^3-456705\,v^2-14959926\,v-384191 .
    \end{multline*}
    ```
    The polynomial $`p_4`$ is primitive and irreducible over
    $`\mathbb{Q}`$. Hence $`p_4/1326634929`$ is the minimal polynomial
    of $`t_4`$ and $`[\mathbb{Q}(t_4):\mathbb{Q}]=6`$.*

3.  *$`p_4`$ has exactly six real roots. The number $`t_4`$ is the
    largest of them and the only root of $`p_4`$ in the open interval
    ``` math
    \bigl(78233002283305\cdot10^{-14},\;78233002283306\cdot10^{-14}\bigr).
    ```
    Its decimal expansion begins $`t_4=0.78233002283305561922\ldots`$.*

4.  *$`D_{t_4}\!\left(H\right)`$ is the uniform mixture of $`432`$
    labelled-basis measurements, all images of one labelled basis
    (Proposition <a href="#prop:flagged-lower" data-reference-type="ref"
    data-reference="prop:flagged-lower">150</a>). For every $`v>t_4`$
    the linear functional of
    Definition <a href="#def:flag-witness" data-reference-type="ref"
    data-reference="def:flag-witness">152</a> separates
    $`D_{v}\!\left(H\right)`$ from $`\mathrm{Sim}_4(\Omega)`$
    (Proposition <a href="#prop:flagged-upper" data-reference-type="ref"
    data-reference="prop:flagged-upper">158</a>).*

***Status.** Items 1 and 4: written proof, with one computer-assisted
(exact) step for $`14`$ symmetry classes of label multisets
(Lemma <a href="#lem:flag-inactive" data-reference-type="ref"
data-reference="lem:flag-inactive">157</a>). Items 2 and 3:
computer-assisted (exact) polynomial arithmetic
(Lemmas <a href="#lem:flag-elimination" data-reference-type="ref"
data-reference="lem:flag-elimination">159</a>
and <a href="#lem:flag-irreducible" data-reference-type="ref"
data-reference="lem:flag-irreducible">160</a>). Verifier: (SHA-256
prefix ). Independent re-check: in
(Section <a href="#sec:flag-replay" data-reference-type="ref"
data-reference="sec:flag-replay">12.8</a>).*

</div>

<div id="cor:v4-upper" class="corollary">

**Corollary 142**. *$`v_4\le t_4`$.*

</div>

<div class="proof">

*Proof.* By definition $`v_4=\inf_Ev^{*}(E)\le v^{*}(H)=t_4`$. ◻

</div>

<div id="rem:flag-scope" class="remark">

*Remark 143* (Scope).
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> concerns one fixed
measurement. It gives the upper bound $`v_4\le t_4`$ and nothing else
about $`v_4`$. The best proved universal lower bound is $`v_4\ge3/5`$
(Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>). The conjecture $`v_4=t_4`$
requires a projective simulation at $`t_4`$ of every finite ququart
measurement. It is **open**. A refutation requires one measurement with
a certified threshold strictly below $`t_4`$. None is known.

</div>

<div id="rem:flag-credit" class="remark">

*Remark 144* (Prior work, independent confirmation, new content).
Cobucci et al. (Cobucci et al. 2026) computed the threshold of $`H`$
numerically (about $`0.782`$) and conjectured that $`H`$ minimizes
$`v^{*}`$ among ququart measurements. On 2 December 2026 the contributor
0xVora (<span class="nocase">0xVora</span> 2026) (upstream issue \#67,
manuscript frozen at commit ) derived a degree-six minimal polynomial of
$`v^{*}(H)`$. Issue \#67 states that this derivation starts from
closed-form expressions in Appendix E of Cobucci et al. The same issue
reports a computer-assisted proof that $`H`$ is optimal among flagged
Weyl–Heisenberg covariant measurements, and strict local optimality
among ten-outcome measurements within distance $`2\times10^{-8}`$. The
upstream maintainers replayed those certificates and recorded
$`v_4\le v^{*}(H)`$ as a result of \#67.
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> first appears in
the public repository at commit , with commit date 2 December 2026,
21:31 UTC$`-5`$. This is after \#67 was opened (2 December 2026, 09:36
UTC). It was submitted upstream in issue \#89 on 6 December 2026. Its
proof uses a separate route: the Gram spectrum of three Hesse rays, a
Clifford twirl, and dual certificates for all label multisets. The
upstream review of \#89 states that its root agrees with that of \#67,
and the catalogue entry states that the polynomial is the same. The
manuscript of 0xVora frozen at commit (file , Theorem 1b) prints the
minimal polynomial
$`1326634929v^6-1571541750v^5+13239855v^4+342101772v^3-456705v^2-14959926v-384191`$.
This package compared it with
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a>: all seven
coefficients agree.
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> is therefore an
independent confirmation of a prior result. This paper claims no
priority for $`t_4`$, for its minimal polynomial, or for $`v_4\le t_4`$.
The content added here is a complete proof that a referee can check from
this section and the listed finite data.

</div>

#### Hesse rays, symmetries and the Gram spectrum of a triangle

<div id="lem:flag-rays" class="lemma">

**Lemma 145** (Ray geometry).

1.  *$`\left\lvert \langle h_p,h_q\rangle\right\rvert^2=1/4`$ for
    $`p\ne q`$. The nine operators $`P_p`$ are linearly independent and
    span $`M_3(\mathbb{C})`$.*

2.  *$`h_0+h_{(1,0)}+h_{(2,0)}=0`$.*

3.  *The Gram matrix of $`(h_0,h_{(1,0)},h_{(0,1)})`$ is
    ``` math
    G=T^*T=\begin{pmatrix}1&-\tfrac12&-\tfrac12\\[2pt]-\tfrac12&1&-\tfrac{\omega^2}{2}\\[2pt]-\tfrac12&-\tfrac{\omega}{2}&1\end{pmatrix},
       \qquad \det G=\tfrac38 .
    ```*

***Status:** written proof.*

</div>

<div class="proof">

*Proof.* For $`p=(x,z)`$ the vector $`h_p`$ has entries
$`(h_p)_c=\frac1{\sqrt2}\beta_{c-x}\,\omega^{z(c-x)}`$ with
$`(\beta_0,\beta_1,\beta_2)=(0,1,-1)`$. Item 3 follows by direct
multiplication:
$`\langle h_0,h_{(1,0)}\rangle=\langle h_0,h_{(0,1)}\rangle=-\frac12`$
and $`\langle h_{(1,0)},h_{(0,1)}\rangle=-\omega^2/2`$. Expansion along
the first row gives
$`\det G=\frac34-\frac14-\frac{\omega+\omega^2}{8}-\frac14=\frac38`$.
Item 2 is the identity $`(0,1,-1)+(-1,0,1)+(1,-1,0)=0`$. For item 1,
$`\langle h_p,h_q\rangle=\langle h_0,D_p^*D_qh_0\rangle`$ and
$`D_p^*D_q`$ is a phase times $`D_{q-p}`$. A direct computation of the
eight numbers $`\langle h_0,D_rh_0\rangle`$, $`r\ne0`$, gives modulus
$`1/2`$ in each case. The Hilbert–Schmidt Gram matrix of $`(P_p)`$ is
therefore $`\frac34I_9+\frac14J_9`$, which is invertible. Nine linearly
independent operators span the nine-dimensional space
$`M_3(\mathbb{C})`$. ◻

</div>

Let $`\Phi=\frac1{\sqrt3}(\omega^{jk})_{j,k=0}^{2}`$ be the Fourier
matrix and $`S=\mathrm{diag}(1,1,\omega)`$. Let
$`\mathcal G\subset U(3)`$ be the group generated by $`X,Z,\Phi,S`$. Let
$`\mathrm{ASL}(2,3)`$ denote the group of affine maps
$`p\mapsto Mp+\tau`$ of $`\mathbb F_3^2`$ with $`\det M=1`$. It has
$`24\cdot9=216`$ elements.

<div id="lem:flag-symmetries" class="lemma">

**Lemma 146** (Symmetries). *For every $`V\in\mathcal G`$ there is a
unique $`g_V\in\mathrm{ASL}(2,3)`$ with $`VP_pV^*=P_{g_V(p)}`$ for all
$`p`$. The map $`V\mapsto g_V`$ is a homomorphism onto
$`\mathrm{ASL}(2,3)`$. Its kernel consists of the scalar matrices in
$`\mathcal G`$. The stabilizer of the point $`0`$ contains the images of
$`\Phi`$, of $`\Phi^2`$ (the transposition $`e_1\leftrightarrow e_2`$)
and of $`\mathrm{diag}(\omega,1,1)=\omega Z^2S`$. **Status:** written
proof; the image is also enumerated by the verifiers (computer-assisted,
exact).*

</div>

<div class="proof">

*Proof.* The relations $`ZX=\omega XZ`$, $`\Phi X\Phi^*=Z`$,
$`\Phi Z\Phi^*=X^{-1}`$, $`SXS^*=XZ`$ and $`SZS^*=Z`$ follow from the
action on basis vectors. Hence each generator conjugates every $`D_r`$
to a phase times $`D_{M r}`$ for a linear map $`M`$: the identity for
$`X`$ and $`Z`$, $`M_\Phi(x,z)=(-z,x)`$ and $`M_S(x,z)=(x,x+z)`$. Direct
evaluation gives $`Xh_0=h_{(1,0)}`$, $`Zh_0=h_{(0,1)}`$,
$`\Phi h_0=ih_0`$ and $`Sh_0=\bar\omega h_{(0,1)}`$. Write
$`Vh_0=\theta_V h_{\tau_V}`$ with
$`\left\lvert \theta_V\right\rvert=1`$. Then $`Vh_p=VD_pV^*\,Vh_0`$ is a
phase times $`D_{M_Vp}D_{\tau_V}h_0`$, a phase times
$`h_{M_Vp+\tau_V}`$. So every generator, and hence every element of
$`\mathcal G`$, permutes the nine projectors by an affine map of
determinant one. Uniqueness holds because the $`P_p`$ are distinct. The
image contains the translations (from $`X`$, $`Z`$) and the linear maps
$`(x,z)\mapsto(-z,x)`$ and $`(x,z)\mapsto(x,x+z)`$. Over $`\mathbb Z`$,
the matrices
$`J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$ and
$`L=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)`$ satisfy
$`J^{-1}LJ=\left(\begin{smallmatrix}1&-1\\0&1\end{smallmatrix}\right)`$,
so they generate $`\mathrm{SL}(2,\mathbb Z)`$. Reduction
$`\mathrm{SL}(2,\mathbb Z)\to\mathrm{SL}(2,\mathbb Z/3)`$ is onto. Hence
the image is all of $`\mathrm{ASL}(2,3)`$. If $`g_V`$ is the identity,
$`V`$ commutes with every $`P_p`$. By
Lemma <a href="#lem:flag-rays" data-reference-type="ref"
data-reference="lem:flag-rays">145</a> the $`P_p`$ span
$`M_3(\mathbb{C})`$, so $`V`$ is scalar. Finally $`\Phi`$ fixes $`h_0`$
up to a phase, $`\Phi^2e_c=e_{-c}`$ maps $`h_0`$ to $`-h_0`$, and
$`\mathrm{diag}(\omega,1,1)`$ fixes $`h_0`$ because its first entry is
zero. The identity $`\mathrm{diag}(\omega,1,1)=\omega Z^2S`$ is checked
entrywise. The archived verifier lists the $`216`$ maps
$`(x,z)\mapsto(ax+cz+j,\,ex+fz+k)`$ with $`af-ce\equiv1`$. The
independent checker generates the label action of
$`\langle X,Z,\Phi,S\rangle`$ by closure in exact arithmetic over
$`\mathbb{Q}(\omega)`$ and confirms that the two sets of $`216`$
permutations coincide (check E2). ◻

</div>

For each $`g\in\mathrm{ASL}(2,3)`$ fix one $`V_g\in\mathcal G`$ with
$`g_{V_g}=g`$. Extend $`g`$ to $`\Omega`$ by $`g(\mathrm f)=\mathrm f`$.

<div id="lem:flag-gram" class="lemma">

**Lemma 147** (Gram spectrum of a triangle).

1.  *The eigenvalues of $`G`$ are the roots of
    $`\det(yI-G)=y^3-3y^2+\frac94y-\frac38`$, namely
    $`2\cos^2(\pi/18)`$, $`2\cos^2(5\pi/18)`$ and $`2\cos^2(7\pi/18)`$.
    Hence the singular values of $`T`$ are
    $`\kappa_1=\sqrt2\cos(\pi/18)`$, $`\kappa_2=\sqrt2\cos(5\pi/18)`$
    and $`\kappa_3=\sqrt2\cos(7\pi/18)`$, the positive roots of
    $`8x^6-24x^4+18x^2-3`$. They satisfy
    $`\kappa_1^2+\kappa_2^2+\kappa_3^2=3`$ and
    $`\kappa_1^2\kappa_2^2\kappa_3^2=3/8`$.*

2.  *Rational enclosures: $`1.39<\kappa_1<1.40`$,
    $`0.90<\kappa_2<0.91`$, $`0.48368<\kappa_3<0.48370`$. Consequently
    $`0.908<u<1`$ and $`\kappa_2u>\kappa_3`$.*

3.  *Let $`T=LKR^*`$ be a singular value decomposition with
    $`L,R\in U(3)`$ and $`K=\mathrm{diag}(\kappa_1,\kappa_2,\kappa_3)`$.
    Then $`\left\lvert R_{jk}\right\rvert^2=1/3`$ for all $`j,k`$.*

***Status:** written proof; the enclosures in item 2 are sign checks of
a polynomial at rational points (computer-assisted, exact).*

</div>

<div class="proof">

*Proof.* Item 1. The trace of $`G`$ is $`3`$. The sum of its principal
$`2\times2`$ minors is $`3(1-\frac14)=\frac94`$. Its determinant is
$`\frac38`$ (Lemma <a href="#lem:flag-rays" data-reference-type="ref"
data-reference="lem:flag-rays">145</a>). This gives the characteristic
polynomial. The substitution $`y=1+z`$ turns $`8y^3-24y^2+18y-3`$ into
$`8z^3-6z-1`$. The equation $`4z^3-3z=\frac12`$ has the roots
$`z=\cos\theta`$ with $`\cos3\theta=\frac12`$, that is
$`\theta\in\{\pi/9,5\pi/9,7\pi/9\}`$. Then
$`y=1+\cos\theta=2\cos^2(\theta/2)`$. The eigenvalues of $`G=T^*T`$ are
the squared singular values of $`T`$. The sum and product relations are
Vieta’s formulas.

Item 2. The polynomial $`g(x)=8x^6-24x^4+18x^2-3`$ changes sign on each
of the intervals $`(0.48368,0.48370)`$, $`(0.90,0.91)`$ and
$`(1.39,1.40)`$. The verifier evaluates $`g`$ exactly at these rational
endpoints and bisects further. Then $`u>(1.39+0.90)/(3-0.48368)>0.908`$
and $`u<(1.40+0.91)/(3-0.48370)<1`$. Hence
$`\kappa_2u>0.90\cdot0.908>0.81>\kappa_3`$.

Item 3. The three eigenvalues $`\lambda_k=\kappa_k^2`$ of $`G`$ are
distinct. The spectral projector of $`\lambda_k`$ is
$`\Pi_k=Re_ke_k^*R^*=\prod_{l\ne k}(G-\lambda_lI)/(\lambda_k-\lambda_l)`$,
a polynomial of degree two in $`G`$. The diagonal entries of $`I`$,
$`G`$ and $`G^2`$ are constant: those of $`G`$ equal $`1`$ and those of
$`G^2`$ equal $`1+\frac14+\frac14=\frac32`$. Hence the diagonal of
$`\Pi_k`$ is constant. Since $`\mathop{\mathrm{tr}}\Pi_k=1`$, each
diagonal entry equals $`\frac13`$. The $`j`$th diagonal entry of
$`\Pi_k`$ is $`\left\lvert R_{jk}\right\rvert^2`$. ◻

</div>

#### The simulation at $`t_4`$

<div id="lem:flag-covariant" class="lemma">

**Lemma 148** (Covariant measurements). *Let $`N=(N_a)_{a\in\Omega}`$ be
a measurement on $`\mathbb{C}^4`$. Assume that every $`N_a`$ commutes
with $`F`$, and that $`(V\oplus1)N_a(V\oplus1)^*=N_{g_V(a)}`$ for all
$`V\in\mathcal G`$ and $`a\in\Omega`$. Then there are real numbers
$`c_P,c_\perp,c_F`$ such that, for all $`p\in\mathbb F_3^2`$,
``` math
N_p=c_PP_p+c_\perp(Q-P_p)+c_FF,\qquad
 N_{\mathrm f}=(1-3c_P-6c_\perp)Q+(1-9c_F)F .
```
Moreover $`9c_P=\sum_p\mathop{\mathrm{tr}}(P_pN_p)`$,
$`9c_F=\sum_p\mathop{\mathrm{tr}}(FN_p)`$ and
$`9(c_P+2c_\perp+c_F)=\sum_p\mathop{\mathrm{tr}}N_p`$. **Status:**
written proof.*

</div>

<div class="proof">

*Proof.* Since $`N_a`$ commutes with $`F`$, it has the block form
$`N_a=B_a\oplus\gamma_a`$ with $`B_a\in M_3(\mathbb{C})`$ Hermitian.
Covariance gives $`VB_aV^*=B_{g_V(a)}`$ and
$`\gamma_{g_V(a)}=\gamma_a`$.

First let $`a=0`$. By
Lemma <a href="#lem:flag-symmetries" data-reference-type="ref"
data-reference="lem:flag-symmetries">146</a>, $`B_0`$ commutes with
$`\mathrm{diag}(\omega,1,1)`$, with $`\Phi^2`$ and with $`\Phi`$.
Commutation with $`\mathrm{diag}(\omega,1,1)`$ makes $`B_0`$ block
diagonal for $`\mathbb{C}e_0\oplus\mathrm{span}(e_1,e_2)`$. Commutation
with the transposition $`\Phi^2`$ makes the $`2\times2`$ block equal to
$`\mu I_2+\nu J_2`$ with $`\nu`$ real, where $`J_2`$ is the
transposition matrix. Its eigenvectors are $`h_0=(e_1-e_2)/\sqrt2`$ and
$`e_+=(e_1+e_2)/\sqrt2`$. Thus
$`B_0=\rho\,e_0e_0^*+(\mu-\nu)P_0+(\mu+\nu)e_+e_+^*`$. The vector
$`\Phi e_0=(e_0+\sqrt2e_+)/\sqrt3`$ is an eigenvector of $`B_0`$ with
eigenvalue $`\rho`$, since $`B_0\Phi e_0=\Phi B_0e_0`$. Comparing
coefficients gives $`\mu+\nu=\rho`$. Hence
$`B_0=c_PP_0+c_\perp(I_3-P_0)`$ with $`c_P=\mu-\nu`$ and
$`c_\perp=\rho`$. Put $`c_F=\gamma_0`$.

For a general point $`p`$ the translation $`V=D_p`$ satisfies
$`g_V(0)=p`$ and $`VP_0V^*=P_p`$. Covariance gives
$`B_p=c_PP_p+c_\perp(I_3-P_p)`$ and $`\gamma_p=c_F`$.

The block $`B_{\mathrm f}`$ commutes with $`X`$ and $`Z`$. Commutation
with $`Z`$ makes it diagonal, and commutation with $`X`$ makes the
diagonal constant. So $`N_{\mathrm f}=c\,Q+c'F`$. Normalization and
$`\sum_pP_p=3I_3`$ give $`\sum_pN_p=(3c_P+6c_\perp)Q+9c_FF`$, which
fixes $`c`$ and $`c'`$. The three moment identities follow from
$`\mathop{\mathrm{tr}}(P_pP_p)=1`$,
$`\mathop{\mathrm{tr}}(P_p(Q-P_p))=0`$,
$`\mathop{\mathrm{tr}}(P_pF)=0`$, $`\mathop{\mathrm{tr}}(Q-P_p)=2`$ and
$`\mathop{\mathrm{tr}}F=1`$. ◻

</div>

<div id="lem:flag-twirl" class="lemma">

**Lemma 149** (Twirl). *Let $`(x,l)`$ be a labelled basis of
$`\mathbb{C}^4`$ with labels in $`\Omega`$. Define
``` math
\mathcal T(x,l)_a=\frac1{432}\sum_{g\in\mathrm{ASL}(2,3)}\ \sum_{s=\pm1}
  (V_g\oplus s)\,\Pi^{x,l}_{g^{-1}(a)}\,(V_g\oplus s)^* .
```
Then $`\mathcal T(x,l)\in\mathrm{Sim}_4(\Omega)`$, and
$`\mathcal T(x,l)`$ satisfies the hypotheses of
Lemma <a href="#lem:flag-covariant" data-reference-type="ref"
data-reference="lem:flag-covariant">148</a>. Its coefficients are
determined by
``` math
\begin{gather*}
 9c_P=\sum_{j:\,l(j)\ne\mathrm f}\left\lvert \langle h_{l(j)},x_j\rangle\right\rvert^2,\qquad
 9c_F=\sum_{j:\,l(j)\ne\mathrm f}\left\lvert \langle e_{\mathrm f},x_j\rangle\right\rvert^2,\\
 9(c_P+2c_\perp+c_F)=\#\{j:l(j)\ne\mathrm f\}.
\end{gather*}
```
**Status:** written proof.*

</div>

<div class="proof">

*Proof.* The vectors $`(V_g\oplus s)x_j`$, $`j=1,\dots,4`$, form an
orthonormal basis. The labelled basis
$`\bigl((V_g\oplus s)x,\,g\circ l\bigr)`$ has the measurement
$`(V_g\oplus s)\Pi^{x,l}_{g^{-1}(a)}(V_g\oplus s)^*`$. So
$`\mathcal T(x,l)`$ is a uniform mixture of $`432`$ labelled-basis
measurements and lies in $`\mathrm{Sim}_4(\Omega)`$.

Since $`V_g\oplus s=(V_g\oplus1)(I_3\oplus s)`$, one half of the sum
over $`s`$ equals $`(V_g\oplus1)N_b(V_g\oplus1)^*`$ with
$`N_b=Q\Pi^{x,l}_bQ+F\Pi^{x,l}_bF`$ and $`b=g^{-1}(a)`$. Hence
$`\mathcal T(x,l)_a=\frac1{216}\sum_g(V_g\oplus1)N_{g^{-1}(a)}(V_g\oplus1)^*`$.
Every $`N_b`$ commutes with $`F`$, so every $`\mathcal T(x,l)_a`$
commutes with $`F`$. For block-diagonal operators, conjugation by
$`\theta V\oplus1`$ with $`\left\lvert \theta\right\rvert=1`$ equals
conjugation by $`V\oplus1`$. Let $`V\in\mathcal G`$ and $`h=g_V`$. Then
$`VV_g`$ and $`V_{hg}`$ induce the same label map, so they differ by a
phase (Lemma <a href="#lem:flag-symmetries" data-reference-type="ref"
data-reference="lem:flag-symmetries">146</a>). Therefore
``` math
(V\oplus1)\mathcal T(x,l)_a(V\oplus1)^*
 =\frac1{216}\sum_g(V_{hg}\oplus1)N_{(hg)^{-1}(h(a))}(V_{hg}\oplus1)^*
 =\mathcal T(x,l)_{h(a)} .
```
For the moments, $`V_g^*P_pV_g=P_{g^{-1}(p)}`$, $`V_g\oplus s`$ commutes
with $`F`$, and conjugation preserves traces. Hence each of the $`432`$
terms has $`\sum_p\mathop{\mathrm{tr}}(P_p\,\cdot\,)`$,
$`\sum_p\mathop{\mathrm{tr}}(F\,\cdot\,)`$ and
$`\sum_p\mathop{\mathrm{tr}}(\cdot)`$ equal to the corresponding sums
for $`\Pi^{x,l}`$. For $`\Pi^{x,l}`$ these sums are the three right-hand
sides. Lemma <a href="#lem:flag-covariant" data-reference-type="ref"
data-reference="lem:flag-covariant">148</a> converts them into $`c_P`$,
$`c_F`$ and $`c_P+2c_\perp+c_F`$. ◻

</div>

<div id="prop:flagged-lower" class="proposition">

**Proposition 150** (Simulation at $`t_4`$). *Let $`T=LKR^*`$ be as in
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>, and put $`w=\sqrt{1-u^2}`$.
Define the unitary
``` math
U=(L\oplus1)\,
  \begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&u&-w\\0&0&w&u\end{pmatrix}
  (R^*\oplus1),
```
with columns $`x_j=Ue_j`$, and the labels $`l=(0,1,3,\mathrm f)`$, that
is $`l(1)=(0,0)`$, $`l(2)=(1,0)`$, $`l(3)=(0,1)`$, $`l(4)=\mathrm f`$.
Then $`\mathcal T(x,l)=D_{t_4}\!\left(H\right)`$. Hence
$`D_{t_4}\!\left(H\right)\in\mathrm{Sim}_4(\Omega)`$. **Status:**
written proof.*

</div>

<div class="proof">

*Proof.* The middle matrix is a real rotation in the plane of
$`e_3,e_4`$, and $`0<u<1`$ by
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>. So $`U`$ is unitary. For
$`j\le3`$ the qutrit part of $`x_j`$ is
$`L\,\mathrm{diag}(1,1,u)R^*e_j`$ and $`h_{l(j)}=Te_j=LKR^*e_j`$. Hence
``` math
\begin{align*}
 \langle h_{l(j)},x_j\rangle&=e_j^*RK\,\mathrm{diag}(1,1,u)R^*e_j
 =\sum_{k}\left\lvert R_{jk}\right\rvert^2\kappa_k\,(1,1,u)_k\\
 &=\frac{\kappa_1+\kappa_2+u\kappa_3}{3}=u ,
\end{align*}
```
by Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a> and
$`u(3-\kappa_3)=\kappa_1+\kappa_2`$. The flag entry of $`x_j`$ is
$`w\,\overline{R_{j3}}`$, so
$`\sum_{j\le3}\left\lvert \langle e_{\mathrm f},x_j\rangle\right\rvert^2=w^2\sum_j\left\lvert R_{j3}\right\rvert^2=1-u^2`$.
Three columns carry labels in $`\mathbb F_3^2`$.
Lemma <a href="#lem:flag-twirl" data-reference-type="ref"
data-reference="lem:flag-twirl">149</a> gives
``` math
c_P=\frac{u^2}{3},\qquad c_F=\frac{1-u^2}{9},\qquad
 c_\perp=\frac12\Bigl(\frac13-c_P-c_F\Bigr)=\frac{1-u^2}{9}.
```
By <a href="#eq:flag-target" data-reference-type="eqref"
data-reference="eq:flag-target">[eq:flag-target]</a> and
$`I_4=P_p+(Q-P_p)+F`$, the target $`D_{v}\!\left(H\right)_p`$ has the
form of Lemma <a href="#lem:flag-covariant" data-reference-type="ref"
data-reference="lem:flag-covariant">148</a> with $`c_P=(1+3v)/12`$ and
$`c_\perp=c_F=(1-v)/12`$. At $`v=t_4`$ one has $`1+3v=4u^2`$ and
$`1-v=\frac43(1-u^2)`$. So all three coefficients agree. Both
measurements have the same effects $`N_p`$ for $`p\in\mathbb F_3^2`$,
and both sum to $`I_4`$. Hence the flag effects agree too. ◻

</div>

<div class="remark">

*Remark 151*. The simulating basis couples the qutrit block and the
flag: the three qutrit-labelled columns carry total flag weight
$`1-u^2\approx0.1633`$. The workspace note treats strategies whose bases
respect the splitting $`\mathbb{C}^3\oplus\mathbb{C}`$. It gives the
value $`0.75802037`$ for that restricted class (**written proof**, not
re-derived for this paper). That value is not a bound on $`v^{*}(H)`$.

</div>

#### The separating witness

<div id="def:flag-witness" class="definition">

**Definition 152** (Witness). Let $`W_p=P_p+bI_4+\kappa_3F`$ for
$`p\in\mathbb F_3^2`$ and $`W_{\mathrm f}=0`$, with $`b=-17/25`$. For a
measurement $`M`$ with outcomes in $`\Omega`$ put
$`\mathcal S(M)=\sum_{a\in\Omega}\mathop{\mathrm{tr}}(W_aM_a)`$. The
*ceiling* is $`C_W=\sup\mathcal S(\Pi^{x,l})`$ over all labelled bases
$`(x,l)`$ of $`\mathbb{C}^4`$ with labels in $`\Omega`$. For a labelled
basis, $`\mathcal S(\Pi^{x,l})=\sum_{j=1}^4x_j^*W_{l(j)}x_j`$.

</div>

<div id="lem:flag-target-score" class="lemma">

**Lemma 153** (Score of the target). *For $`0\le v\le1`$,
``` math
\mathcal S(D_{v}\!\left(H\right))=3b+\frac{3+3\kappa_3+v(9-3\kappa_3)}{4}
 =A_\star+\frac{9-3\kappa_3}{4}(v-t_4).
```
**Status:** written proof.*

</div>

<div class="proof">

*Proof.* By <a href="#eq:flag-target" data-reference-type="eqref"
data-reference="eq:flag-target">[eq:flag-target]</a>,
$`\mathop{\mathrm{tr}}(W_pD_{v}\!\left(H\right)_p)=\frac v3\mathop{\mathrm{tr}}(W_pP_p)
+\frac{1-v}{12}\mathop{\mathrm{tr}}W_p`$. Here
$`\mathop{\mathrm{tr}}(W_pP_p)=1+b`$ and
$`\mathop{\mathrm{tr}}W_p=1+4b+\kappa_3`$. Summing over the nine points
gives $`3v(1+b)+\frac34(1-v)(1+4b+\kappa_3)`$, which equals the first
expression. At $`v=t_4`$ one has
$`v(9-3\kappa_3)=(4u^2-1)(3-\kappa_3)`$, and the first expression
becomes $`3b+\kappa_3+(3-\kappa_3)u^2=A_\star`$. ◻

</div>

The *label multiset* of a labelled basis $`(x,l)`$ is the function
$`r(a)=\#l^{-1}(a)`$ on $`\Omega`$, with $`\sum_ar(a)=4`$. There are
$`\binom{13}{4}=715`$ label multisets.

<div id="lem:flag-majorant" class="lemma">

**Lemma 154** (Pattern majorant). *Let $`r`$ be a label multiset.
Suppose a Hermitian $`Y`$ on $`\mathbb{C}^4`$ and reals $`t_a`$ satisfy
$`Y+t_aI_4\succeq W_a`$ for every $`a`$ with $`r(a)>0`$. Then every
labelled basis with label multiset $`r`$ has score at most
$`\mathop{\mathrm{tr}}Y+\sum_ar(a)t_a`$. **Status:** written proof.*

</div>

<div class="proof">

*Proof.*
$`\sum_jx_j^*W_{l(j)}x_j\le\sum_jx_j^*(Y+t_{l(j)}I)x_j=\mathop{\mathrm{tr}}Y+\sum_ar(a)t_a`$,
because $`(x_j)`$ is an orthonormal basis. ◻

</div>

<div id="lem:flag-classes" class="lemma">

**Lemma 155** (Reduction to $`15`$ classes). *For $`V\in\mathcal G`$ one
has $`(V\oplus1)W_a(V\oplus1)^*=W_{g_V(a)}`$. The supremum of the score
over labelled bases with label multiset $`r`$ is therefore equal to the
supremum over multiset $`r\circ g^{-1}`$, for every
$`g\in\mathrm{ASL}(2,3)`$. The $`715`$ label multisets fall into exactly
$`15`$ orbits under $`\mathrm{ASL}(2,3)`$.
Table <a href="#tab:flag-classes" data-reference-type="ref"
data-reference="tab:flag-classes">13</a> lists a representative and the
size of each orbit. **Status:** written proof of the reduction; the
orbit decomposition is a finite enumeration (computer-assisted, exact),
cross-checked by the type count below.*

</div>

<div class="proof">

*Proof.* $`V\oplus1`$ commutes with $`I_4`$ and $`F`$, and
$`VP_pV^*=P_{g_V(p)}`$. If $`(x,l)`$ has multiset $`r`$, then
$`((V\oplus1)x,\,g_V\circ l)`$ is a labelled basis with multiset
$`r\circ g_V^{-1}`$ and the same score. Both verifiers enumerate the
$`715`$ multisets and compute the lexicographically least image under
the $`216`$ maps. Both obtain exactly the $`15`$ representatives of
Table <a href="#tab:flag-classes" data-reference-type="ref"
data-reference="tab:flag-classes">13</a>. The orbit sizes agree with a
count by type. Let $`k`$ be the number of flag entries. For $`k=4,3,2`$
the types are $`\mathrm f^4`$ ($`1`$), $`a\mathrm f^3`$ ($`9`$),
$`a^2\mathrm f^2`$ ($`9`$) and $`ab\mathrm f^2`$ ($`\binom92=36`$). For
$`k=1`$ they are $`a^3\mathrm f`$ ($`9`$), $`a^2b\mathrm f`$ ($`72`$), a
line plus $`\mathrm f`$ ($`12`$) and a triangle plus $`\mathrm f`$
($`84-12=72`$). For $`k=0`$ they are $`a^4`$ ($`9`$), $`a^3b`$ ($`72`$),
$`a^2b^2`$ ($`36`$), $`a^2bc`$ with $`\{a,b,c\}`$ a line
($`9\cdot4=36`$), $`a^2bc`$ with a triangle ($`9\cdot24=216`$), four
points containing a line ($`12\cdot6=72`$) and four points with no three
collinear ($`126-72=54`$). The total is $`715`$. ◻

</div>

| Representative | Type | Orbit size | Ceiling bound $`\mathop{\mathrm{tr}}Y+\sum_ar(a)t_a`$ |
|:---|:---|---:|:---|
|  | $`a^4`$ | 9 | $`-123627/100000`$ |
|  | $`a^3b`$ | 72 | $`-740479/2000000`$ |
|  | $`a^3\mathrm f`$ | 9 | $`-695337/1250000`$ |
|  | $`a^2b^2`$ | 36 | $`-1851219/\allowbreak 5000000`$ |
|  | $`a^2bc`$, line | 36 | $`-472539/2000000`$ |
|  | $`a^2bc`$, triangle | 216 | $`3499871/\allowbreak 10000000`$ |
|  | $`a^2b\mathrm f`$ | 72 | $`1548779/\allowbreak 5000000`$ |
|  | $`a^2\mathrm f^2`$ | 9 | $`154663/1250000`$ |
|  | line $`+`$ point | 72 | $`1170199/\allowbreak 2500000`$ |
|  | line $`+\,\mathrm f`$ | 12 | $`554663/1250000`$ |
|  | no three collinear | 54 | $`54331/100000`$ |
|  | triangle $`+\,\mathrm f`$ (active) | 72 | $`A_\star`$ (Lemma <a href="#lem:flag-active" data-reference-type="ref"
data-reference="lem:flag-active">156</a>) |
|  | $`ab\mathrm f^2`$ | 36 | $`2530329/\allowbreak 5000000`$ |
|  | $`a\mathrm f^3`$ | 9 | $`800101/2500000`$ |
|  | $`\mathrm f^4`$ | 1 | $`1/25000`$ |

The $`15`$ orbits of label multisets. Digits are point labels $`x+3z`$
and $`\mathrm f`$ is the flag. Every bound except the active one is
smaller than $`A_\star>0.5492`$. The smallest margin is $`0.0058`$, for
. {#tab:flag-classes}

<div id="lem:flag-active" class="lemma">

**Lemma 156** (Active class). *Every labelled basis whose label multiset
is $`\{p_1,p_2,p_3,\mathrm f\}`$, with $`\{p_1,p_2,p_3\}`$ a triangle,
has score at most $`A_\star`$. The labelled basis of
Proposition <a href="#prop:flagged-lower" data-reference-type="ref"
data-reference="prop:flagged-lower">150</a> has score exactly
$`A_\star`$. **Status:** written proof.*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:flag-classes" data-reference-type="ref"
data-reference="lem:flag-classes">155</a> and the transitivity of
$`\mathrm{ASL}(2,3)`$ on triangles (orbit size $`72`$ in
Table <a href="#tab:flag-classes" data-reference-type="ref"
data-reference="tab:flag-classes">13</a>), it suffices to treat
$`\{0,1,3,\mathrm f\}`$. Let
``` math
\begin{gather*}
 Y=L\,\mathrm{diag}(\kappa_1u-\kappa_3,\ \kappa_2u-\kappa_3,\ 0)\,L^*\oplus0,\\
 t_p=b+\kappa_3\ \ (p\in\{0,1,3\}),\qquad t_{\mathrm f}=0 .
\end{gather*}
```
By Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>,
$`\kappa_1u>\kappa_2u>\kappa_3`$, so
$`Y\succeq0=W_{\mathrm f}-t_{\mathrm f}I`$. For $`p\in\{0,1,3\}`$,
``` math
Y+t_pI_4-W_p=\bigl(L\,\mathrm{diag}(\kappa_1u,\kappa_2u,\kappa_3)L^*-P_p\bigr)\oplus0 .
```
Write $`\Delta=\mathrm{diag}(\kappa_1u,\kappa_2u,\kappa_3)`$ and
$`y=L^*h_p`$. With $`h_p=Te_j`$ one gets $`y=KR^*e_j`$, so
$`\left\lvert y_k\right\rvert^2=\kappa_k^2/3`$ by
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>. For a positive diagonal
$`\Delta`$, $`\Delta-yy^*\succeq0`$ holds if and only if
$`y^*\Delta^{-1}y\le1`$. Here
``` math
y^*\Delta^{-1}y=\frac{\kappa_1^2}{3\kappa_1u}+\frac{\kappa_2^2}{3\kappa_2u}
 +\frac{\kappa_3^2}{3\kappa_3}=\frac{\kappa_1+\kappa_2}{3u}+\frac{\kappa_3}{3}
 =\frac{3-\kappa_3}{3}+\frac{\kappa_3}{3}=1 .
```
Lemma <a href="#lem:flag-majorant" data-reference-type="ref"
data-reference="lem:flag-majorant">154</a> bounds the score by
$`\mathop{\mathrm{tr}}Y+3(b+\kappa_3)=(\kappa_1+\kappa_2)u-2\kappa_3+3b+3\kappa_3
=3b+\kappa_3+(3-\kappa_3)u^2=A_\star`$. The seed basis has score
$`\sum_{j\le3}\bigl(\left\lvert \langle h_{l(j)},x_j\rangle\right\rvert^2+b+\kappa_3\left\lvert \langle e_{\mathrm f},x_j\rangle\right\rvert^2\bigr)
=3u^2+3b+\kappa_3(1-u^2)=A_\star`$ by the proof of
Proposition <a href="#prop:flagged-lower" data-reference-type="ref"
data-reference="prop:flagged-lower">150</a>. ◻

</div>

<div id="lem:flag-inactive" class="lemma">

**Lemma 157** (The other $`14`$ classes). *For each representative $`r`$
of Table <a href="#tab:flag-classes" data-reference-type="ref"
data-reference="tab:flag-classes">13</a> other than , the integer data
listed below define $`Y^{(r)}=Y_Q\oplus y_{\mathrm f}`$ and reals
$`t_a`$ (all in units of $`10^{-7}`$) with $`Y^{(r)}+t_aI_4\succ W_a`$
for every label $`a`$ in $`r`$. The bound
$`\mathop{\mathrm{tr}}Y^{(r)}+\sum_ar(a)t_a`$ is the value in
Table <a href="#tab:flag-classes" data-reference-type="ref"
data-reference="tab:flag-classes">13</a>. Each value is smaller than
$`A_\star`$. **Status:** computer-assisted (exact). Data: the list
embedded in (SHA-256 prefix ).*

</div>

<div class="proof">

*Proof.* Each matrix inequality is block diagonal for
$`\mathbb{C}^3\oplus\mathbb{C}`$, because $`W_a`$ and $`Y^{(r)}`$
commute with $`F`$. For a point label $`p`$ the qutrit block is
$`Y_Q+(t_p-b)I_3-P_p`$ and the flag block is
$`y_{\mathrm f}+t_p-b-\kappa_3`$. For the flag label the blocks are
$`Y_Q+t_{\mathrm f}I_3`$ and $`y_{\mathrm f}+t_{\mathrm f}`$. The
entries of $`Y_Q`$ lie in $`\mathbb{Q}(i)`$ and those of $`P_p`$ in
$`\mathbb{Q}(\omega)`$. So the leading principal minors of each qutrit
block are real numbers in $`\mathbb{Q}(\sqrt3)`$, and their signs are
decidable exactly. Two programs check the data.

- The archived verifier replaces $`\sqrt3/2`$ by $`8660254/10^7`$. Its
  entrywise error is below $`1/(2\cdot10^7)`$, so the operator-norm
  error per column is at most $`3/(2\cdot10^7)`$. It checks positive
  definiteness of $`2\cdot10^7`$ times the rounded qutrit block by
  Sylvester’s criterion in integer arithmetic. It replaces $`\kappa_3`$
  by $`48369/10^5`$ in the flag block, and
  $`\left\lvert \kappa_3-48369/10^5\right\rvert<10^{-5}`$. It then
  checks
  $`\mathop{\mathrm{tr}}Y^{(r)}+\sum_ar(a)t_a+6\cdot10^{-7}+10^{-5}`$
  against a rational lower bound of $`A_\star`$, which it shows to
  exceed $`0.5492`$. The allowance $`6\cdot10^{-7}`$ covers the error
  $`3/(2\cdot10^7)`$ for each of at most four columns. The allowance
  $`10^{-5}`$ covers the flag coefficient, because the total flag weight
  of a basis is $`1`$.

- The independent checker uses exact arithmetic in
  $`\mathbb{Q}(\sqrt3)(i)`$. It verifies that all three leading
  principal minors of each qutrit block are positive, with no rounding
  allowance. It checks each flag block against a rational upper bound of
  $`\kappa_3`$ from bisection. It compares the exact bound with a
  rational lower bound of $`A_\star`$.

Both programs pass. The bounds then follow from
Lemma <a href="#lem:flag-majorant" data-reference-type="ref"
data-reference="lem:flag-majorant">154</a>. ◻

</div>

The data of Lemma <a href="#lem:flag-inactive" data-reference-type="ref"
data-reference="lem:flag-inactive">157</a> are reproduced here from . In
units of $`10^{-7}`$,
$`Y_Q=\begin{pmatrix}Y_{11}&Y_{12}&Y_{13}\\ \bar Y_{12}&Y_{22}&Y_{23}\\ \bar Y_{13}&\bar Y_{23}&Y_{33}\end{pmatrix}`$
in the coordinates $`e_0,e_1,e_2`$, and $`y_{\mathrm f}=Y_{44}`$. A
label with no listed offset has $`t=0`$.

    0000 Y11=-6799900 Y22=-1799900 Y33=-1799900 Y44=-1963000
         Y12=0 Y13=0 Y23=-5000000
         t0=0
    0001 Y11=1337061 Y22=5537750 Y33=5937414 Y44=5312843
         Y12=-230740+4i Y13=-630384-2i Y23=-4831088-5i
         t0=-7275821 t1=0
    000f Y11=101 Y22=5000101 Y33=5000101 Y44=4837001
         Y12=0 Y13=0 Y23=-5000000
         t0=-6800000 tf=0
    0011 Y11=-1413463 Y22=-1413463 Y33=1087488 Y44=-1963000
         Y12=-1442743-3148i Y13=-3943694+3148i Y23=-3943694-3148i
         t0=0 t1=0
    0012 Y11=-133232 Y22=-133232 Y33=-133232 Y44=-1962999
         Y12=-3333333-52i Y13=-3333333+52i Y23=-3333333-52i
         t0=0 t1=0 t2=0
    0013 Y11=2549721 Y22=4435381 Y33=6476469 Y44=2484876
         Y12=-993789+45691i Y13=-3090825-130721i Y23=-2859473+879301i
         t0=-4447875 t1=-3550826 t3=0
    001f Y11=2734573 Y22=3211542 Y33=5473061 Y44=1629378
         Y12=-236477 Y13=-2497995 Y23=-2974964
         t0=-3592377 t1=-2766242 tf=0
    00ff Y11=101 Y22=4362416 Y33=4362417 Y44=3561632
         Y12=0 Y13=0 Y23=-4362315
         t0=-5524631 tf=0
    0123 Y11=3806865 Y22=4998037 Y33=4997917 Y44=1616513
         Y12=-2631375+12199i Y13=-2631404-12200i Y23=-2035929+1043951i
         t0=-3579512 t1=-3579512 t2=-3579512 t3=0
    012f Y11=5384375 Y22=5384379 Y33=5384381 Y44=2913417
         Y12=-2692140-39i Y13=-2692139+9i Y23=-2692137-24i
         t0=-4876416 t1=-4876416 t2=-4876416 tf=0
    0134 Y11=1339808 Y22=1340298 Y33=4715993 Y44=-1962999
         Y12=96723-169517i Y13=-892786-1546797i Y23=-892241+1545853i
         t0=0 t1=0 t3=0 t4=0
    01ff Y11=1959779 Y22=1959813 Y33=4459865 Y44=101
         Y12=270455+5i Y13=-2229978+5i Y23=-2230054-6i
         t0=-1659504 t1=-1659396 tf=0
    0fff Y11=101 Y22=2547471 Y33=2547469 Y44=101
         Y12=0 Y13=0 Y23=-2547369-1i
         t0=-1894738 tf=0
    ffff Y11=100 Y22=100 Y33=100 Y44=100
         Y12=0 Y13=0 Y23=0
         tf=0

<div id="prop:flagged-upper" class="proposition">

**Proposition 158** (Ceiling and separation). *$`C_W=A_\star`$. For
every $`M\in\mathrm{Sim}_4(\Omega)`$, $`\mathcal S(M)\le A_\star`$. For
every $`v>t_4`$, $`\mathcal S(D_{v}\!\left(H\right))>A_\star`$, so
$`D_{v}\!\left(H\right)\notin\mathrm{Sim}_4(\Omega)`$. **Status:**
written proof using
Lemma <a href="#lem:flag-inactive" data-reference-type="ref"
data-reference="lem:flag-inactive">157</a> (computer-assisted, exact).*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:flag-classes" data-reference-type="ref"
data-reference="lem:flag-classes">155</a> every labelled basis has the
same score as a labelled basis whose multiset is one of the $`15`$
representatives.
Lemmas <a href="#lem:flag-active" data-reference-type="ref"
data-reference="lem:flag-active">156</a>
and <a href="#lem:flag-inactive" data-reference-type="ref"
data-reference="lem:flag-inactive">157</a> bound these scores by
$`A_\star`$, with equality attained. Hence $`C_W=A_\star`$. The
functional $`\mathcal S`$ is linear, and $`\mathrm{Sim}_4(\Omega)`$ is
the convex hull of labelled-basis measurements. So
$`\mathcal S(M)\le C_W`$ on $`\mathrm{Sim}_4(\Omega)`$. By
Lemma <a href="#lem:flag-target-score" data-reference-type="ref"
data-reference="lem:flag-target-score">153</a> and $`\kappa_3<3`$, the
score of $`D_{v}\!\left(H\right)`$ is strictly increasing in $`v`$ and
equals $`A_\star`$ at $`t_4`$. ◻

</div>

#### The algebraic number $`t_4`$

<div id="lem:flag-elimination" class="lemma">

**Lemma 159** (Elimination). *Let $`g(x)=8x^6-24x^4+18x^2-3`$ and
``` math
q(x,v)=\bigl[x\bigl((1+3v)(3-x)^2-4(3-x^2)\bigr)\bigr]^2-24 .
```
Then $`q(\kappa_3,t_4)=0`$, and the resultant in $`x`$ satisfies the
identity of polynomials in $`v`$
``` math
\mathrm{Res}_x\bigl(g(x),q(x,v)\bigr)=3^{11}\,p_4(v)\,o(v),
```
where
$`o(v)=5459403v^6+2542734v^5-1416555v^4-1243068v^3-324795v^2-35634v-1349`$.
Moreover $`o(t_4)>0`$. Consequently $`p_4(t_4)=0`$. **Status:** written
proof of $`q(\kappa_3,t_4)=0`$; the resultant identity and the sign of
$`o`$ are computer-assisted (exact).*

</div>

<div class="proof">

*Proof.* By Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>,
$`\kappa_1^2+\kappa_2^2=3-\kappa_3^2`$ and
$`\kappa_1\kappa_2=\sqrt{3/8}/\kappa_3`$. Hence
$`(\kappa_1+\kappa_2)^2=3-\kappa_3^2+2\kappa_1\kappa_2=3-\kappa_3^2+\sqrt{24}/(4\kappa_3)`$.
With $`4u^2=1+3t_4`$ and $`u(3-\kappa_3)=\kappa_1+\kappa_2`$ this gives
$`(1+3t_4)(3-\kappa_3)^2=4(3-\kappa_3^2)+\sqrt{24}/\kappa_3`$. Multiply
by $`\kappa_3`$, isolate $`\sqrt{24}`$ and square:
$`q(\kappa_3,t_4)=0`$.

Since $`g`$ has the constant leading coefficient $`8`$, the Sylvester
determinant satisfies
$`\mathrm{Res}_x(g,q(\cdot,v))=8^6\prod_{g(\xi)=0}q(\xi,v)`$ for every
$`v`$, with roots counted with multiplicity. At $`v=t_4`$ the factor
with $`\xi=\kappa_3`$ vanishes, so the resultant vanishes. The resultant
is a polynomial of degree at most $`12`$ in $`v`$, since each of the six
rows of coefficients of $`q`$ has entries of degree at most $`2`$ in
$`v`$. The archived verifier computes $`\prod_\xi q(\xi,v)`$ as the
determinant of multiplication by $`q`$ in $`\mathbb{Q}[x]/(g)`$ at
$`v=0,\dots,12`$. It checks $`8^6\prod_\xi q(\xi,v)=3^{11}p_4(v)o(v)`$
at these $`13`$ points. The independent checker computes the
$`12\times12`$ Sylvester determinant at $`v=-10,\dots,10`$,
interpolates, and compares all coefficients with $`3^{11}p_4o`$.
Agreement at $`13`$ points of two polynomials of degree at most $`12`$
proves the identity. Finally, both programs bound $`o`$ from below on a
rational interval of width below $`10^{-20}`$ that contains $`t_4`$
(from the enclosures of
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>). The bound is positive. ◻

</div>

<div id="lem:flag-irreducible" class="lemma">

**Lemma 160** (Irreducibility and isolation).

1.  *The coefficients of $`p_4`$ have greatest common divisor $`1`$, and
    $`1326634929\equiv4\pmod7`$.*

2.  *The reduction $`\bar p_4\in\mathbb F_7[x]`$ satisfies
    $`\gcd(\bar p_4,x^{7^k}-x)=1`$ for $`k=1,2,3`$. Hence $`\bar p_4`$
    is irreducible of degree $`6`$, and $`p_4`$ is irreducible over
    $`\mathbb{Q}`$.*

3.  *$`p_4(78233002283305\cdot10^{-14})<0<p_4(78233002283306\cdot10^{-14})`$.
    The Sturm sequence of $`p_4`$ shows six real roots, three of them
    positive, exactly one root in this interval and no root above it.*

***Status:** computer-assisted (exact); the deductions below are a
written proof.*

</div>

<div class="proof">

*Proof.* The polynomial $`x^{7^k}-x`$ is the product of all monic
irreducible polynomials over $`\mathbb F_7`$ of degree dividing $`k`$.
So item 2 excludes every factor of degree $`1`$, $`2`$ or $`3`$. A
reducible polynomial of degree $`6`$ has such a factor. Suppose
$`p_4=fh`$ over $`\mathbb{Q}`$ with $`\deg f,\deg h\ge1`$. By Gauss’s
lemma there is such a factorization in $`\mathbb Z[x]`$ with the same
degrees. The product of the leading coefficients is
$`1326634929\not\equiv0\pmod7`$, so reduction modulo $`7`$ preserves
both degrees. This contradicts item 2. The archived verifier proves the
same exclusion by dividing by all $`7+49+343`$ monic polynomials of
degree $`1`$ to $`3`$ over $`\mathbb F_7`$. The independent checker uses
the gcd test of item 2. For item 3 the archived verifier shows that the
interval contains $`t_4`$ and that $`p_4'>0`$ on it, so $`t_4`$ is the
only root there. The independent checker evaluates $`p_4`$ at both
endpoints and the Sturm sequence at $`-\infty`$, $`0`$, both endpoints
and $`+\infty`$. ◻

</div>

#### Proof of Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a>

Item 1.
Proposition <a href="#prop:flagged-lower" data-reference-type="ref"
data-reference="prop:flagged-lower">150</a> gives
$`D_{t_4}\!\left(H\right)\in\mathrm{Sim}_4(\Omega)`$. By
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a>,
$`D_{v}\!\left(H\right)\in\mathrm{Sim}_4(\Omega)`$ for all $`v\le t_4`$.
Proposition <a href="#prop:flagged-upper" data-reference-type="ref"
data-reference="prop:flagged-upper">158</a> gives
$`D_{v}\!\left(H\right)\notin\mathrm{Sim}_4(\Omega)`$ for all $`v>t_4`$.
Hence $`v^{*}(H)=t_4`$. The closed forms of the $`\kappa_k`$ are
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a>.

Item 2. Lemma <a href="#lem:flag-elimination" data-reference-type="ref"
data-reference="lem:flag-elimination">159</a> gives $`p_4(t_4)=0`$.
Lemma <a href="#lem:flag-irreducible" data-reference-type="ref"
data-reference="lem:flag-irreducible">160</a> gives primitivity and
irreducibility. An irreducible polynomial with root $`t_4`$ is a scalar
multiple of its minimal polynomial.

Item 3. The enclosures of
Lemma <a href="#lem:flag-gram" data-reference-type="ref"
data-reference="lem:flag-gram">147</a> give rational bounds on $`u`$,
hence on $`t_4`$. Both programs confirm that this enclosure lies in the
stated interval. The independent checker narrows it to width
$`4.3\times10^{-36}`$. By
Lemma <a href="#lem:flag-irreducible" data-reference-type="ref"
data-reference="lem:flag-irreducible">160</a>, $`t_4`$ is the unique
root of $`p_4`$ in the interval and the largest real root. Exact
bisection of $`p_4`$ gives the stated digits.

Item 4 is
Propositions <a href="#prop:flagged-lower" data-reference-type="ref"
data-reference="prop:flagged-lower">150</a>
and <a href="#prop:flagged-upper" data-reference-type="ref"
data-reference="prop:flagged-upper">158</a>. $`\square`$

<div id="rem:flag-witness-scope" class="remark">

*Remark 161* (What the witness does not show). The functional
$`\mathcal S`$ separates $`D_{v}\!\left(H\right)`$ for $`v>t_4`$ only.
It gives no information on other measurements. The note contains further
statements that the proof above does not use: a nuclear-norm formula for
fixed label patterns, the optima of the rank-deficient patterns,
uniqueness of $`H`$ as maximizer of the fixed witness, a quadratic drift
bound $`\left\lVert E-H\right\rVert^2/430`$ for that witness, and an
adaptive recursion for universal bounds. These are **written**
statements in the source; they were not re-derived line by line for this
paper. The recursion bound $`v_4\ge(29+2\sqrt6)/86\approx0.3942`$ is
superseded by
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>.

</div>

#### Replay

Both programs run on the Python standard library. Commands, outputs,
times and peak memory are recorded in . Let be the directory and the
directory , both as absolute paths.

    cd "$(mktemp -d)"
    python3 -ISB "$TRY/verify_threshold.py"
    python3 -ISB "$LOG/independent_check_flagged.py" \
            "$TRY/verify_threshold.py"

On Python 3.15.2 (macOS), exits with status $`0`$ in $`0.08`$ s with
peak resident memory $`16`$ MB. It prints that all $`715`$ labelled rank
multisets are covered, that the minimal polynomial, the irreducibility
modulo $`7`$ and the isolating interval are verified, and that the
adaptive recursion is verified. The independent checker exits with
status $`0`$ in $`0.17`$ s with peak memory $`21`$ MB. Four corrupted
copies of the archived verifier were rejected with status $`1`$. The
changes were: a raised entry $`Y_{11}`$ in class (ceiling assertion),
the constant term of $`p_4`$ changed by one (resultant identity), a
wrong class key (orbit assertion), and a lowered entry $`Y_{11}`$ in
class (Sylvester test). The checker’s own mutation mode, which weakens
one entry of class , also fails as intended. The file is byte-identical
to . It is therefore not an independent check.

### Other four-dimensional results

This section lists every other four-dimensional result found in the
research snapshot , with exact hypotheses, status and source. None of
these results changes the bounds $`3/5\le v_4\le t_4`$. The universal
bound $`v_4\ge3/5`$ is
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>. The bound $`61/100`$ for jointly
real ququart measurements is
Theorem <a href="#thm:ququart-real-61" data-reference-type="ref"
data-reference="thm:ququart-real-61">78</a>. A result is *replayed* if
its verifier was run for this paper with from an empty directory and
exited with status $`0`$. The logs are in and its subdirectory . Several
verifiers or data files cited by the sources are absent from the git
tree at . The archive states that its release contains larger inputs and
standalone verifiers omitted from the browsable tree. That release was
not available for this paper. Those results are marked *not replayable
here*. For them this paper relies on the source note only. No result in
this section is proved in this paper; each entry states what its source
claims. Distances are those of the sources: “tuple Frobenius distance”
is $`(\sum_a\left\lVert E_a-E'_a\right\rVert_F^2)^{1/2}`$, and “maximum
operator distance” is
$`\max_a\left\lVert E_a-E'_a\right\rVert_{\mathrm{op}}`$.

#### Other fixed measurements

Two flags on a qubit tetrahedron.  
Four tetrahedral qubit effects $`P_i/2`$ on a plane of $`\mathbb{C}^4`$,
plus two sharp orthogonal flags (six outcomes), have threshold strictly
between $`0.78558330492978`$ and $`0.78558330492979`$. The same value
holds with the two flags merged, and for the direct sum
$`\mathrm{SIC}_2\oplus\mathrm{SIC}_2`$ of two qubit tetrahedra. This
upper bound on $`v_4`$ is weaker than $`t_4`$. Status: computer-assisted
(exact). Sources: , . Verifiers: ( , replayed) and ( , replayed).
Superseded earlier values: the bound $`0.785523`$ of and the crossing
$`0.7855227694`$ of .

Ququart Weyl–Heisenberg SIC.  
For the fiducial of footnote 2 of Cobucci et al.,
$`v^{*}\in[0.825489,0.825496]`$. Status: computer-assisted (exact), not
replayable here (the data file is absent). Source: .

Regular simplex.  
Five equiangular rank-one effects in $`\mathbb{C}^4`$ have threshold
$`(5+\sqrt5)/8`$. Status: written proof. Sources: , .

Quaternionic example.  
A regular six-outcome measurement commuting with an antiunitary $`J`$,
$`J^2=-I`$, has threshold $`3/\sqrt{10}`$. Status: written proof.
Source: .

#### Restricted classes of measurements

Each item is a lower bound on $`v^{*}(E)`$ for every finite measurement
$`E`$ in the stated class. Arbitrary ranks and outcome numbers are
allowed unless a restriction is stated.

$`d+1`$ rank-one outcomes.  
Rank-one measurements with five outcomes (unequal traces, non-extremal
frames and limits with zero effects allowed): $`v^{*}\ge4/5`$. A
higher-rank measurement is covered when it has a covered rank-one
refinement. Status: computer-assisted (exact). The verifier and are
absent from ; they are fetched from the release with digest checks
(Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a>). In continuous-integration run the
verifier exits $`0`$ and prints “Dimension 4 rank-one outcomes 5
visibility 4/5 … checked nodes 3721”. Source: .

Six rank-one outcomes, partial.  
A rank-one measurement with six outcomes, one of which has trace at most
$`1/2500`$, has $`v^{*}\ge0.783`$. Every measurement within maximum
operator distance $`1/1000`$ of an explicit integer six-outcome frame (
) has $`v^{*}\ge0.783`$, including perturbations that change ranks.
Status: computer-assisted (exact). The neighbourhood statement was
replayed (partial run of ). The full verifier from the release also
exits $`0`$ in run and prints “Flag lifting, Hesse comparisons, small
effects and volume obstruction passed”; this package did not map that
line to the rare-effect statement in detail. Source: .

Common two-dimensional reducing subspace.  
Every finite measurement with a common invariant plane (blocks $`2+2`$,
arbitrary and different qubit measurements on the two blocks) has
$`v^{*}\ge782441/1000000`$. This contains the block type $`1,1,2`$ of .
Status: computer-assisted (exact), not replayable here ( , and their
data are absent). Sources: , . The sources state that measurements with
an irreducible three-dimensional block and a flag remain open.

Quaternionic symmetry.  
Every measurement whose effects commute with one antiunitary $`J`$ with
$`J^2=-I`$ has $`v^{*}\ge98/125`$. Status: written proof with exact
scalar checks ( , , replayed). Source: .

Cyclic ternary.  
Every three-outcome measurement with $`E_i=Z^iE_0Z^{-i}`$ for a unitary
$`Z`$ with $`Z^3=I`$ has $`v^{*}\ge79/100`$. Status: computer-assisted
(exact). Verifier ( , replayed). Source: .

Reducing line with three reports.  
A measurement with a common reducing line and at most three outcomes on
the complementary qutrit has $`v^{*}\ge1053/1249`$. The proof uses the
qutrit three-outcome bound $`351/400`$. Status: computer-assisted, not
replayable here ( is absent). Source: .

Refinement family with a flag.  
The independent-refinement qutrit family of the source, extended by a
sharp orthogonal flag, has $`v^{*}\ge249/317`$. Its rank-one members
have an operator neighbourhood of radius $`1/200000`$ at $`0.782331`$.
Status: written proof (flag lift) and computer-assisted (radius), not
replayable here ( is absent). Source: .

Cyclic one-fixed-label frames.  
Six-outcome rank-one frames on which a unitary acts as a $`5`$-cycle of
labels fixing one label have $`v^{*}\ge41/50`$. Status:
computer-assisted (exact). Verifier (replayed). Source: .

Flag lift of a qutrit measurement.  
For every qutrit measurement $`E`$ with $`w=v^{*}(E)`$, the extension
$`E\oplus F`$ by a sharp orthogonal flag satisfies
$`v^{*}(E\oplus F)\ge(4w-\delta)/(4-\delta)`$ with
$`\delta=(9w-4)/5-B(1-w)^2/(3A)`$, $`A=1-w+3w^2`$, $`B=3-4\sqrt3/5`$. At
$`w=t_3`$ this equals $`0.75542514943\ldots<t_4`$. The proof uses the
universal qutrit input $`w\ge0.66`$. Status: written proof; ( ,
replayed) checks the constants. Source: . It supersedes
$`(11w+4)/(24-9w)`$ of . The implication “$`v_3\ge t_3`$ implies
$`v^{*}(E\oplus F)\ge t_4`$” remains open.

Dominant label.  
A rank-one measurement with one effect of trace at least $`1-10^{-12}`$
has $`v^{*}\ge0.62`$. The argument uses the universal qutrit input
$`0.660`$. Status: written proof; the source does not name a verifier.
Source: .

#### Symmetry-restricted family

Flagged Weyl–Heisenberg orbits.  
For every unit vector $`\varphi\in\mathbb{C}^3`$, the ten-outcome
measurement with effects $`D_p\varphi\varphi^*D_p^*/3`$
($`p\in\mathbb F_3^2`$) and $`F`$ is simulable at $`t_4`$. Mixed seeds
follow by convexity. Equality holds at $`\varphi=h_0`$. Status:
computer-assisted (exact), not replayable here: the verifier package
with its is absent. The present ( ) ran its embedded checks and then
stopped with a missing-file error. Source: . Prior work:
0xVora (<span class="nocase">0xVora</span> 2026) (issue \#67, 2
December 2026) gives a computer-assisted proof of the same statement
with equality exactly at the $`81`$ Hesse fiducials; the upstream
maintainers replayed it. The phase family of is a special case and is
superseded.

#### Local results

Ten-outcome neighbourhood.  
Every normalized ten-outcome measurement within tuple Frobenius distance
$`10^{-60}`$ of $`H`$, or of a common unitary rotation of $`H`$, is
simulable at $`t_4`$. Ranks may change. Status: computer-assisted
(exact) with a written argument. Verifier ( , replayed). Source: . Prior
work: 0xVora (<span class="nocase">0xVora</span> 2026) (issue \#67)
proves strict local optimality within distance $`2\times10^{-8}`$; the
upstream maintainers replayed it.

Label splits.  
For a fixed positive stochastic split $`q`$ of the ten labels into
$`n\le16`$ labels and $`p=\min(q)/2`$, every normalized measurement
within tuple Frobenius distance $`10^{-80}p^{24}`$ of the split
measurement is simulable at $`t_4`$. Status: computer-assisted (exact).
Verifier ( , replayed). Source: .

Coupling bridges.  
Rotate one Hesse column and the flag column by the reduced angle
$`t=\tan(\theta/2)`$. Then $`v^{*}(E_t)\ge t_4+t^2/25`$ for
$`10^{-4}\le t\le83/200`$. Every ten-outcome measurement within maximum
operator distance $`t^2/540`$ of $`E_t`$ is simulable at $`t_4`$. For
one column from each block of $`\mathrm{SIC}_2\oplus\mathrm{SIC}_2`$:
$`v^{*}\ge0.7851`$ for all angles and phases, $`v^{*}\ge
  0.78558330492978\ldots+t^2/40`$ for $`1/100\le t\le83/200`$, and a
tube of radius $`1/4000`$ at $`t_4`$. The range $`0<t<10^{-4}`$ is not
covered. Status: computer-assisted, not replayable here ( is absent).
Source: .

#### Statements about witnesses, not about classes of measurements

These results restrict the shape of a possible separating functional or
contact system. They are not lower bounds on $`v^{*}`$ for a class of
measurements.

Flagged witness family.  
For a flag line $`F`$, any rank-one projectors $`P_i`$ on the orthogonal
qutrit with $`\sum_ic_iP_i=I_3`$ for some $`c_i\ge0`$, and any reals
$`b,g`$, the witness $`W_f=0`$, $`W_i=P_i+bI_4+gF`$ cannot separate any
depolarized measurement at $`t_4`$. The flagged Hesse measurement
attains equality. Status: written proof with exact interval checks.
Verifiers ( ), ( ) and ( ), all replayed. Sources: , . The source notes
that witnesses with outcome-dependent matrices are not covered.

Rank-one costs.  
Every ququart contact system whose costs all have rank one passes at
$`2087/2500`$. Status: written proof with exact checks. Verifier ( ,
replayed). Source: . It supersedes the value $`83/100`$ of .

Fixed archived witness.  
At $`v_0=3911649/\allowbreak 5000000`$ the flagged Hesse measurement
maximizes the noisy score of the rational witness
$`W_i=P_i-\frac{17}{25}Q-\frac{19631}{100000}F`$ over all measurements,
and the projective ceiling is at most $`549207/1000000`$. A search that
keeps this witness cannot separate any measurement at $`v_0`$. Status:
computer-assisted (exact). Verifier ( , replayed). Source: .

#### Superseded and floating-point items

Earlier bracket for $`H`$.  
$`0.7823298\le v^{*}(H)\le984293/1258155`$ ( , ). It is consistent with
Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> and superseded by
it. Its verifiers need SymPy and were not replayed. The archive files
and still describe this bracket as the current state; that description
is stale.

Earlier universal bounds.  
The snapshot contains the following universal lower bounds on $`v_4`$.
All are below $`3/5`$ and superseded by
Theorem <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>. Decimals are truncated.

- $`(1+2\sqrt6)/15\approx0.39326`$: .

- $`(29+2\sqrt6)/86\approx0.39417`$: .

- $`0.43726518`$: .

- $`14253073847/\allowbreak 25600000000\approx0.55676`$: .

- $`28555848226133/\allowbreak 51200000000000\approx0.55773`$: .

- $`1047986056562837/\allowbreak 1878271621604627\approx0.55795`$: .

- $`2855584822613300000/\allowbreak 5114592644692534599\approx0.55832`$:
  .

- $`28555848226133/\allowbreak 50907059200000\approx0.56094`$: , , .

- $`40052023341/\allowbreak 71398400000\approx0.56096`$: .

- $`5669/10000`$: (verifier , , replayed).

- $`59/100`$: .

- $`(1+\sqrt2)/6\approx0.40236`$: upstream issue \#67
  (0xVora (<span class="nocase">0xVora</span> 2026)).

Other competitors.  
$`\mathrm{SIC}_2\oplus\mathrm{SIC}_2`$ is simulable at
$`3911649/\allowbreak 5000000`$ ( , replayed).
$`\mathrm{SIC}_2\otimes\mathrm{SIC}_2`$ at $`0.789`$ and
$`\mathrm{SIC}_2`$ plus a regular polygon at $`157/200`$ have SymPy
verifiers and were not replayed ( , ). All lie above $`t_4`$.

Refutation searches (floating-point only).  
Structured and unrestricted searches ($`117`$ planned evaluations and
$`176`$ parent proposals) found no ququart measurement with a certified
threshold below $`t_4`$. Two early finite basis pools gave apparent
values $`0.776252629`$ and $`0.781623207`$. Those ceilings were shown to
be violated, and refits gave values above $`t_4`$. Source: . A search
that finds nothing is not evidence of a proof.

# Part V. Formalization, reproducibility and scope

### Lean formalization

#### Project

The directory is a Lake project pinned to Lean and mathlib commit . The
file pins every dependency. Build it with

<div class="center">

</div>

The last command prints the axioms of every public theorem. Continuous
integration runs these commands from a fresh checkout on every push.

#### Formal definitions

The formal objects match
Section <a href="#sec:definitions" data-reference-type="ref"
data-reference="sec:definitions">2</a> exactly. Effects are elements of
. A measurement has positive semidefinite effects summing to the
identity, for an arbitrary finite type ; no rank or size condition is
imposed. Depolarization is . A labelled basis is a unitary matrix
together with an arbitrary map ; repeated and unused labels are allowed.
is the real convex hull of all labelled-basis measurements. The
statement $`v_d\ge v`$ is

<div class="center">

.

</div>

#### Coverage

Table <a href="#tab:lean-coverage" data-reference-type="ref"
data-reference="tab:lean-coverage">14</a> lists every paper statement
with a Lean counterpart and its status. “Proved” means that the
declaration compiles without and that reports only , and . No
declaration uses or any custom axiom.

| Paper statement | Lean declaration | File | Status |
|:---|:---|:---|:---|
| Paper statement | Lean declaration | File | Status |
| Def. <a href="#def:measurement" data-reference-type="ref"
data-reference="def:measurement">1</a>–<a href="#def:simulation" data-reference-type="ref"
data-reference="def:simulation">5</a> | , , , , |  | defined |
| Lem. <a href="#lem:compact" data-reference-type="ref"
data-reference="lem:compact">8</a> (elements are measurements) | , |  | proved |
| Lem. <a href="#lem:depol-algebra" data-reference-type="ref"
data-reference="lem:depol-algebra">3</a> (1), (3) | , |  | proved |
| Lem. <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> | , , |  | proved |
| $`v=0`$ |  |  | proved |
| Lem. <a href="#lem:compact" data-reference-type="ref"
data-reference="lem:compact">8</a> (compactness) | , , |  | proved |
| Lem. <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> | (perturbation step ) |  | proved |
| Def. <a href="#def:contact-system" data-reference-type="ref"
data-reference="def:contact-system">12</a>, <a href="#def:surplus" data-reference-type="ref"
data-reference="def:surplus">13</a> | , , , |  | defined |
| Lem. <a href="#lem:zero-cost" data-reference-type="ref"
data-reference="lem:zero-cost">17</a> |  |  | proved |
| Thm. <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a> | , |  | proved |
| Cor. <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a> | , |  | proved |
| Lem. <a href="#lem:binary-cap" data-reference-type="ref"
data-reference="lem:binary-cap">18</a> | , , | , | proved |
| Lem. <a href="#lem:zero-cost" data-reference-type="ref"
data-reference="lem:zero-cost">17</a> (matrix form) |  |  | proved |
| Lem. <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> | , |  | proved |
| Lem. <a href="#lem:sampling" data-reference-type="ref"
data-reference="lem:sampling">20</a> | , , , | , | proved |
| $`v_{\mathrm{H}}=(1+4\cos(\pi/9))/6`$ is the root of $`72x^3-36x^2-18x+1`$ in $`[1/2,\infty)`$, $`0.79312<v_{\mathrm{H}}<0.79313`$ | , , |  | proved |
| Thm. <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>, <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>, <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a> | , , | — | not formalized |

Lean coverage. “Proved” means compiled without ; axioms only , , .
{#tab:lean-coverage}

#### The formal reduction

The reduction of
Section <a href="#sec:reduction" data-reference-type="ref"
data-reference="sec:reduction">3</a> is formalized completely. The
theorem

<div class="center">

</div>

holds for every $`d`$ with $`d\ne0`$ ( ), which includes the paper’s
case $`d\ge2`$. The proof follows Steps 1–7: geometric Hahn–Banach
separation from the compact set , representation of the separating
functional by a Hermitian witness, the optimality conditions of
Lemma <a href="#lem:helstrom" data-reference-type="ref"
data-reference="lem:helstrom">14</a> (proved by the same polynomial
perturbation, without derivatives), the witness shift, spectral
splitting, Carathéodory’s theorem, and the bound $`n\le d^2`$ from
linear independence of Hermitian matrices. The hypothesis $`v\le1`$ is
not used. The corollary is
Corollary <a href="#cor:sufficient" data-reference-type="ref"
data-reference="cor:sufficient">16</a>: if every contact system with
$`n\le d^2`$, linearly independent rays and normalized costs has a
labelled basis with nonnegative surplus, then . Mathlib lacks a lemma
that the convex hull of a compact set in finite dimension is compact;
proves it from Carathéodory’s theorem.

#### What is not formalized

The three headline bounds are not formalized. The Lean statements , and
are stated in the coverage table but have no Lean proof. The missing
parts are the strategy constructions of Parts I and II, the derivation
of the polynomial inequalities from them, and verified checkers for the
certificates. Until these compile with the hypotheses above, this paper
does not claim a formal proof of any bound on $`v_3`$ or $`v_4`$.

### Certificates and reproducibility

#### Frozen inputs

All data and verifiers are files of the repository
<https://github.com/sparklesviii23/solved-conjectures> at commit , below
. The file lists the SHA-256 digests of 209 input files. Continuous
integration checks every digest before each replay. The issue #89 files
at commit are byte-identical to the corresponding files at .

A few historical verifiers and data files are absent from . They are
present in the public release of the same repository. The script reads
single members of the release archives by HTTP range requests and checks
each member against the SHA-256 manifest of that release. The script
stops if a digest differs.

#### Requirements

Every verifier needs only Python 3.10 or later and its standard library.
Run each verifier with assertions enabled (no ) from an empty directory,
with the flags , which ignore the environment, site packages and
bytecode files. A verifier exits with status 0 only if every check
passes.

#### Commands

Set to the absolute path of in a checkout of the repository. Then run
the commands of Table <a href="#tab:replays" data-reference-type="ref"
data-reference="tab:replays">15</a>, each from a fresh empty directory.

| Statement                         | Command (after ) | SHA-256 (16) | Time |    RSS |
|:----------------------------------|:-----------------|:-------------|-----:|-------:|
| $`v_3\ge141/200`$                 |                  |              | 53 s |  49 MB |
| $`v_3\ge7/10`$, $`v_4\ge3/5`$     |                  |              | 60 s |  19 MB |
| jointly real, $`d=4`$, $`61/100`$ |                  |              |  7 s |  18 MB |
| $`v_3\ge19/25`$                   |                  |              | 23 s | 100 MB |
| $`v_3\ge19/25`$, alternative      |                  |              | 25 s |  99 MB |
| $`19/25`$, first implementation   |                  |              | 56 s |  80 MB |
| $`19/25`$, negative controls      |                  |              | 21 s |  98 MB |
| $`v_3\ge3/4`$                     |                  |              | 23 s |  99 MB |
| $`v_3\ge151/200`$                 |                  |              | 17 s | 100 MB |
| sharp polar                       |                  |              |  1 s |  14 MB |
| Hesse local                       |                  |              |  1 s |  13 MB |
| polar stability                   |                  |              |  1 s |  10 MB |
| flagged Hesse $`t_4`$             |                  |              |  1 s |  11 MB |

Replay commands. Times and peak resident set sizes are from the GitHub
Actions run (Ubuntu runner, Python 3.13). The local replays with
Python 3.15.2 on macOS agree. The full list of digests is in .
{#tab:replays}

The exact outputs that matter are the final lines. For $`v_3\ge19/25`$
the primary verifier prints the net margin
$`14837787123729201/\allowbreak 19703248369745920`$, and the alternative
verifier prints $`1137500628808064973/\allowbreak 1379227385882214400`$.
For $`3/4`$ the net is
$`662726296582250139/\allowbreak 22517998136852480`$. For $`151/200`$
the net is
$`211971359341989283090371/\allowbreak 19386420135960405606400`$. The
original implementation prints the same net for $`19/25`$ as the primary
verifier. Its input is a different encoding of the same certificate: the
export script maps it byte for byte to . The agreement therefore
confirms the implementation, not a second certificate. The alternative
certificate is a second, independent set of coefficients.

#### Negative controls

A verifier that accepts everything proves nothing. Each verifier was
therefore run on deliberately corrupted inputs: a changed rational
coefficient, a changed visibility, a removed profile that opens a gap in
the interval cover, a singular or indefinite Gram block, a bad tag, and
a transfer that eliminates the cost slot. Every corrupted input was
rejected with a nonzero exit status. The logs are in . A change that
keeps a certificate valid, for example adding a small positive integer
to a diagonal Gram entry, can be accepted; such a change is not a
corruption.

#### Continuous integration

The workflow runs on every push to the branch . It checks the input
digests, runs every command of
Table <a href="#tab:replays" data-reference-type="ref"
data-reference="tab:replays">15</a> in a separate job from an empty
directory, fetches and replays the release-only verifiers, builds the
Lean project from a fresh checkout with , and runs the axiom audit. The
logs are uploaded as artifacts and copied into .

#### Building this paper

Run in . The Markdown version is generated from the same sources with
Pandoc.

### Limitations and attribution

#### Limitations

1.  *Open problems.* The conjectures $`v_3=v_{\mathrm{H}}`$ and
    $`v_4=t_4`$ are open. The universal lower bounds $`19/25`$ and
    $`3/5`$ are below the conjectured values
    $`v_{\mathrm{H}}\approx0.79313`$ and $`t_4\approx0.78233`$.

2.  *Polar and local results are not universal bounds.*
    Theorem <a href="#thm:sharp-polar" data-reference-type="ref"
    data-reference="thm:sharp-polar">113</a> concerns the polar
    objective, which restricts the strategies to polar bases of triples.
    Theorems <a href="#thm:hesse-local" data-reference-type="ref"
    data-reference="thm:hesse-local">117</a>
    and <a href="#thm:polar-stability" data-reference-type="ref"
    data-reference="thm:polar-stability">120</a> concern neighbourhoods
    of Hesse configurations. None of them implies
    $`v_3=v_{\mathrm{H}}`$.

3.  *Fixed-measurement thresholds.*
    Theorem <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
    data-reference="thm:flagged-hesse-threshold">141</a> determines
    $`v^{*}`$ of one measurement. It gives an upper bound on $`v_4`$,
    not a lower bound.

4.  *Computer assistance.* The universal bounds depend on finite exact
    certificates. The certificates are checked by stand-alone Python
    programs in rational and integer arithmetic. A referee who accepts
    the written reductions must also accept that the programs implement
    the stated checks.
    Section <a href="#sec:repro" data-reference-type="ref"
    data-reference="sec:repro">15</a> describes each check, and the
    verifiers are short enough to read. The Lean project
    (Section <a href="#sec:lean" data-reference-type="ref"
    data-reference="sec:lean">14</a>) does not yet check these
    certificates.

5.  *Partial formalization.* The Lean project covers the definitions and
    the parts listed in
    Table <a href="#tab:lean-coverage" data-reference-type="ref"
    data-reference="tab:lean-coverage">14</a>. No headline bound of this
    paper is formalized end to end.

6.  *Missing data in the snapshot.* Some historical restricted results
    use data files that are absent from commit but present in the public
    release . Section <a href="#sec:repro" data-reference-type="ref"
    data-reference="sec:repro">15</a> explains how the replay fetches
    them and checks their digests. All of these results lie at or below
    $`19/25`$ and follow from
    Theorem <a href="#thm:qutrit-1925" data-reference-type="ref"
    data-reference="thm:qutrit-1925">82</a>.

7.  *No peer review.* This paper has not been peer reviewed.

#### Attribution

The problem and the conjectured values are due to Cobucci et
al. (Cobucci et al. 2026). The simulation framework is due to Oszmaniec
et al. (Oszmaniec et al. 2017) and Guerini et al. (Guerini et al. 2017).
The qubit value is credited to Hirsch et al. (Hirsch et al. 2017). The
dimension-independent bounds are due to Kotowski and Oszmaniec (Kotowski
and Oszmaniec 2025) and Wang (Wang 2026b). The bound
$`v_d\ge2/d-(2-\sqrt2)/(2(d-1))`$, the exact sextic for the flagged
Hesse measurement, and the flagged Weyl–Heisenberg results are due to
0xVora (<span class="nocase">0xVora</span> 2026). The Weyl–Heisenberg
qutrit result and the rigorous upper bound $`v_3\le v_{\mathrm{H}}`$
recorded by the catalogue are due to Wang (Wang 2026a). The derivation
of the flagged Hesse threshold in
Section <a href="#sec:flagged-hesse" data-reference-type="ref"
data-reference="sec:flagged-hesse">12</a> is independent
of (<span class="nocase">0xVora</span> 2026) and reaches the same
polynomial; it is a confirmation, not a priority claim.

All other results in this paper are from the research archive of the
GitHub user . The ledger in
Section <a href="#sec:ledger" data-reference-type="ref"
data-reference="sec:ledger">17</a> gives the date and source of each
result. The catalogue maintainer’s review of issue #89 is cited for its
factual content only. It is not an endorsement of this paper.

### Claim ledger

Table <a href="#tab:claim-ledger" data-reference-type="ref"
data-reference="tab:claim-ledger">16</a> lists every N22 claim of the
project through commit , with the relevant prior work. Paths are
relative to at . Commit is the archive of 2026-12-02; the entry
“$`\le`$<!-- -->2026-12-02 (ed298cb)” means that the claim was archived
there and that git records no earlier date. Issue comments are numbered
from $`0`$ in the order of the saved issue export. Replay logs are in ,
and replays by other section agents are cited by section. A restricted
or contact-level row marked “superseded by A26” follows from the
universal bound $`v_3\ge19/25`$ by
Lemma <a href="#lem:mono" data-reference-type="ref"
data-reference="lem:mono">9</a> and
Remark <a href="#rem:r-converse" data-reference-type="ref"
data-reference="rem:r-converse">125</a>; this does not mean that its
original proof is wrong. Rows marked “companion volume” have full proofs
outside the main text. The four-dimensional flagged-Hesse rows are kept
in a separate list (Section J).

| **ID** | **Statement** | **Scope** | **Status** | **Date** | **Source** | **Verifier and replay** | **Deps.** | **Attribution** |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **ID** | **Statement** | **Scope** | **Status** | **Date** | **Source** | **Verifier and replay** | **Deps.** | **Attribution** |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| A01 | $`v_d\ge 0.02`$ for every $`d`$ | universal (all $`d`$) | written proof (prior work; catalogue records it as proved) | -01-16 (arXiv v1) | (Kotowski and Oszmaniec 2025) | none | Marcus–Spielman–Srivastava partition theorem | prior work: Kotowski, Oszmaniec |
| A02 | $`v_d\ge 1/15`$ for every $`d`$; $`\liminf_d v_d\ge\tfrac{17500}{259863}`$ | universal (all $`d`$) | written proof (prior work; catalogue: 1/15 rederived) | -12-10 (upstream \#115) | (Wang 2026b) | none | A01 construction | prior work: Wang |
| A03 | $`v_3\ge(2+3\sqrt2)/12\approx0.5202`$ (from $`v_d\ge 2/d-(2-\sqrt2)/(2(d-1))`$) | universal | written proof (prior work; catalogue: rederived by hand); superseded by A04 | -12-02 (upstream \#67) | (<span class="nocase">0xVora</span> 2026) | none | none | prior work: 0xVora |
| A04 | $`v_3\ge659/1000`$ (with $`v_4\ge556/1000`$), used as inputs $`u`$ | universal | computer-assisted (exact) per source; superseded by A05 | $`\le`$<!-- -->2026-12-02 (ed298cb) | (section Checking a corner) | ; not replayable: , absent at a8257b9 | contact reduction | this project |
| A05 | $`v_3\ge\tfrac{74377460209}{112500000000}\approx0.66113`$ (seven-coefficient construction) | universal | stated in source; verifier not located; superseded by A06 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not identified; not replayed | seven-test construction | this project |
| A06 | $`v_3\ge2703/4000=0.67575`$ (centered-star ternary simulator, STAR) | universal | computer-assisted (exact); superseded by A07 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (not replayed as such); the same bound is re-checked inside : exit 0, log | Lem. <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>, Lem. <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> | this project |
| A07 | $`v_3\ge691/1000`$ (oriented collisions; also $`7/10`$ for $`\le7`$ rays, $`139/200`$ for $`\le8`$ rays) | universal | computer-assisted (exact); superseded by A08 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | : exit 0, 5.0 s, log | A06 | this project |
| A08 | $`v_3\ge7/10`$ | universal | computer-assisted (exact); superseded by A09; used as Thm. <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a> in the ququart proof | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; re-certified inside (ququart35 agent) | A06, Lem. <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a> | this project |
| A09 | $`v_3\ge351/500=0.702`$ | universal | computer-assisted (exact); superseded by A10 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed here (archived transcript reports pass) | A08 | this project |
| A10 | $`v_3\ge141/200=0.705`$ (bound recorded by the catalogue) | universal | computer-assisted (exact); Thm. <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>; superseded by A11 | $`\le`$<!-- -->2026-12-02 (ed298cb); upstream \#89 filed and accepted 2026-12-06 |  | (qutrit-141 agent) | A06, A09 profiles on $`[11/20,\allowbreak 1]`$, Lem. <a href="#lem:normal-mean" data-reference-type="ref"
data-reference="lem:normal-mean">26</a> | this project |
| A11 | $`v_3\ge707/1000`$ (pair strategies only) | universal | computer-assisted (exact); superseded by A12 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed | A10 | this project |
| A12 | $`v_3\ge177/250=0.708`$ | universal | computer-assisted (exact); superseded by A13 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed | A11, planted-qubit branch | this project |
| A13 | $`v_3\ge\tfrac{35401}{50000}=0.70802`$ | universal | computer-assisted (exact); superseded by A14. Present at ed298cb before \#89 was filed; not claimed in \#89 | $`\le`$<!-- -->2026-12-02 (ed298cb); cited on \#43 2026-12-03 |  | ; not replayed | A12 | this project |
| A14 | $`v_3\ge143/200=0.715`$ | universal | computer-assisted (exact) per issue comment; source absent from snapshot; superseded by A15 | -12-11 (#43 comment 14) | (not in a8257b9; local, never committed) | not replayable (folder absent) | outer intervals of , degree-2 STAR | this project |
| A15 | $`v_3\ge18/25`$ | universal | computer-assisted (exact); superseded by A16 | -12-12 (2bdfe29) |  | ; not replayed here | degree-2 three-draw simulator (545 Gram-SOS blocks) | this project |
| A16 | $`v_3\ge29/40`$ | universal | computer-assisted (exact); superseded by A17 | -12-12 (e4fc5b6) |  | ; not replayed here | A15 tables | this project |
| A17 | $`v_3\ge73/100`$ | universal | computer-assisted (exact); superseded by A18 | -12-12 (208d576) |  | ; not replayed here | three-weight centring | this project |
| A18 | $`v_3\ge2929/4000=0.73225`$ | universal | computer-assisted (exact); superseded by A19 | -12-12 (208d576) |  | ; not replayed here | A17 | this project |
| A19 | $`v_3\ge147/200`$ | universal | computer-assisted (exact); superseded by A20 | -12-12 (65b87f7) |  | ; not replayed here | A18 | this project |
| A20 | $`v_3\ge737/1000`$ | universal | computer-assisted (exact); superseded by A21 | -12-12 (daa7679) |  | ; not replayed here | A19, four-contact Gram tests | this project |
| A21 | $`v_3\ge59/80=0.7375`$ | universal | computer-assisted (exact); superseded by A22 | -12-12 (daa7679) |  | ; not replayed here | A20 | this project |
| A22 | $`v_3\ge37/50`$ | universal | computer-assisted (exact); superseded by A23 | -12-12 (d8f6e2a) |  | ; not replayed here | A21 | this project |
| A23 | $`v_3\ge149/200`$ | universal | computer-assisted (exact); superseded by A24 | -12-12 (e9c4c97) |  | (19/25 agent) | conditional squares | this project |
| A24 | $`v_3\ge3/4`$ (catalogue sub-target) | universal | computer-assisted (exact); Thm. <a href="#thm:qutrit-34" data-reference-type="ref"
data-reference="thm:qutrit-34">83</a>; superseded by A25 | -12-12 (2e4e8a2) |  | (19/25 agent) | Lem. <a href="#lem:cond-squares" data-reference-type="ref"
data-reference="lem:cond-squares">96</a>, Lem. <a href="#lem:adjugate-identity" data-reference-type="ref"
data-reference="lem:adjugate-identity">92</a> | this project |
| A25 | $`v_3\ge151/200`$ | universal | computer-assisted (exact); Thm. <a href="#thm:qutrit-151" data-reference-type="ref"
data-reference="thm:qutrit-151">84</a>; superseded by A26 | -12-12 (d649dab) |  | (19/25 agent) | A24 method | this project |
| A26 | $`v_3\ge19/25`$ (best bound in the snapshot) | universal | computer-assisted (exact); Thm. <a href="#thm:qutrit-1925" data-reference-type="ref"
data-reference="thm:qutrit-1925">82</a>; current | -12-12 (bdc4fbe) |  | ; (19/25 agent) | A24 method | this project |
| A27 | $`v_3\le(1+4\cos(\pi/9))/6`$ (Hesse SIC threshold; rigorous upper bound) | fixed measurement | written proof plus certificate (prior work; catalogue: rigorous since Wang) | -11-27 (upstream \#29) | (Wang 2026a); simulation side (Cobucci et al. 2026) | none here | none | prior work: Cobucci et al. (simulation, numerical upper bound); Wang (rigorous upper bound) |
| A28 | $`v_3=(1+4\cos(\pi/9))/6`$, attained by the Hesse SIC | conjecture | open | -02-09 (arXiv v2) | (Cobucci et al. 2026) | none | none | conjecture of Cobucci et al. |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| B01 | $`v_4\ge(1+\sqrt2)/6\approx0.4024`$ | universal | written proof (prior work); superseded by B02 | -12-02 (upstream \#67) | (<span class="nocase">0xVora</span> 2026) | none | none | prior work: 0xVora |
| B02 | $`v_4\ge556/1000`$ | universal | computer-assisted (exact) per source; superseded by B03 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayable (data absent) | contact reduction | this project |
| B03 | $`v_4\ge\tfrac{28555848226133}{51200000000000}\approx0.55773`$ | universal | stated in source; verifier not located; superseded by B04 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not identified | seven-test construction | this project |
| B04 | $`v_4\ge5669/10000`$ | universal | computer-assisted (exact); superseded by B05 | $`\le`$<!-- -->2026-12-02 (ed298cb) | ( initial ququart estimate”) | printed by and (archived transcript) | none | this project |
| B05 | $`v_4\ge59/100`$ | universal | computer-assisted (exact); superseded by B06 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (ququart35 agent) | adaptive spare label | this project |
| B06 | $`v_4\ge3/5`$ (bound recorded by the catalogue; best in the snapshot) | universal | computer-assisted (exact); Thm. <a href="#thm:ququart-35" data-reference-type="ref"
data-reference="thm:ququart-35">61</a>; current | $`\le`$<!-- -->2026-12-02 (ed298cb); upstream \#89 2026-12-06 |  | (ququart35 agent) | A08 (qutrit $`7/10`$), Lem. <a href="#lem:transfer" data-reference-type="ref"
data-reference="lem:transfer">64</a> | this project |
| B07 | Jointly real ququart measurements: $`v^{*}\ge61/100`$ | restricted (jointly real, $`d=4`$) | computer-assisted (exact); Thm. <a href="#thm:ququart-real-61" data-reference-type="ref"
data-reference="thm:ququart-real-61">78</a>; companion volume | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ( at most 10 rays pass at 61/100”; ququart35 agent) | real contact reduction (10 = dim of real symmetric $`4\times4`$) | this project |
| B08 | Ququart contact systems: $`\le6`$ rays at $`131/200`$, $`\le8`$ at $`5/8`$, $`\le12`$ at $`3/5`$ | restricted (contact count, $`d=4`$) | computer-assisted (exact); superseded in scope by B06 for $`v\le3/5`$ | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (archived transcript) | none | this project |
| B09 | Ququart measurements with a common reducing line: $`v^{*}\ge0.66361698`$ | restricted (block form $`E_a=E'_a\oplus f_a ee^*`$) | scalar computer-checked; transfer argument not rederived here (GAP in Sec. <a href="#sec:restricted" data-reference-type="ref"
data-reference="sec:restricted">11</a>) | $`\le`$<!-- -->2026-12-02 (ed298cb) | (last section); | prints the scalar (archived transcript) | A08, coherent four-column lift | this project |
| B10 | Rank-one ququart measurements with five outcomes: $`v^{*}\ge4/5`$; regular simplex threshold $`(5+\sqrt5)/8`$ | restricted (rank one, $`d+1`$ outcomes) | computer-assisted (exact); not replayable (data absent) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; data absent | B02 | this project |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| C01 | At most three outcomes, arbitrary ranks: $`v^{*}\ge351/400`$ | restricted ($`\le3`$ outcomes) | computer-assisted (exact); Thm. <a href="#thm:r-three-outcomes" data-reference-type="ref"
data-reference="thm:r-three-outcomes">129</a>; not replayable | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (45d2af7802b4f863): exit 1, absent; log | Lem. <a href="#lem:r-extremal-ranks" data-reference-type="ref"
data-reference="lem:r-extremal-ranks">126</a> | this project; compare C15 |
| C02 | Rank-one, at most four outcomes: $`v^{*}\ge41/50`$; regular simplex threshold $`8/9`$ | restricted (rank one, $`\le4`$ outcomes) | computer-assisted (exact) + written proof (simplex); Thm. <a href="#thm:r-corank-one" data-reference-type="ref"
data-reference="thm:r-corank-one">130</a>; not replayable | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (dfa99bfaaec23b4a); absent | A04 input $`u`$ | this project; compare C15 |
| C03 | At most four outcomes, arbitrary ranks: $`v^{*}\ge\tfrac{14557}{20000}`$ | restricted ($`\le4`$ outcomes) | computer-assisted (exact); superseded by C04 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | inside : exit 0, log | C02, Lem. <a href="#lem:r-whitening" data-reference-type="ref"
data-reference="lem:r-whitening">132</a> | this project |
| C04 | At most four outcomes, arbitrary ranks: $`v^{*}\ge7583/10000`$ | restricted ($`\le4`$ outcomes) | computer-assisted (exact); Thm. <a href="#thm:r-four-outcomes" data-reference-type="ref"
data-reference="thm:r-four-outcomes">133</a>; superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb); upstream \#89 (unchecked) |  | in (e5d9f40cd5817a43): exit 0, 22.7 s, 117123 boxes, log | C01, C02 (both not replayable), Lem. <a href="#lem:r-whitening" data-reference-type="ref"
data-reference="lem:r-whitening">132</a> | this project |
| C05 | Contact systems with $`\le6`$ rays pass at $`29/40`$; hence $`\le5`$ outcomes and jointly real inputs: $`v^{*}\ge29/40`$ | restricted ($`\le5`$ outcomes; jointly real) | computer-assisted (exact); Thm. <a href="#thm:r-few-contacts" data-reference-type="ref"
data-reference="thm:r-few-contacts">134</a>, Cor. <a href="#cor:r-five-seven" data-reference-type="ref"
data-reference="cor:r-five-seven">135</a>; superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb); upstream \#89 (unchecked) |  | (19e65630a9ab775e): exit 0, 40.0 s, log | Lem. <a href="#lem:r-reduction" data-reference-type="ref"
data-reference="lem:r-reduction">127</a>, Lem. <a href="#lem:polar-pair" data-reference-type="ref"
data-reference="lem:polar-pair">25</a>, Lem. <a href="#lem:pair-caps" data-reference-type="ref"
data-reference="lem:pair-caps">23</a>, Lem. <a href="#lem:bernstein" data-reference-type="ref"
data-reference="lem:bernstein">36</a>; companion volume | this project |
| C06 | Contact systems with $`\le7`$ rays pass at $`71/100`$; hence $`\le7`$ outcomes: $`v^{*}\ge71/100`$ | restricted ($`\le7`$ outcomes) | computer-assisted (exact); Thm. <a href="#thm:r-few-contacts" data-reference-type="ref"
data-reference="thm:r-few-contacts">134</a>; superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb); upstream \#89 review (unchecked) |  | as C05 | as C05 | this project |
| C07 | contacts at $`71/100`$ if $`m\le44/125`$ or $`m\ge11/20`$; 9 contacts if $`m\le44/125`$ or $`m\ge5/8`$ | restricted (contact count and trace) | computer-assisted (exact); superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | as C05 | as C05 | this project |
| C08 | Contact systems: $`\le6`$ rays at $`141/200`$, $`\le7`$ at $`7/10`$, $`\le8`$ at $`139/200`$; $`\le7`$ outcomes at $`7/10`$ | restricted (contact count) | computer-assisted (exact); superseded | $`\le`$<!-- -->2026-12-02 (ed298cb) | ; | : exit 0, log | A07 | this project |
| C09 | Five rank-one outcomes with one trace $`\le1/2500`$: $`v^{*}\ge0.807`$; six outcomes with two such traces: $`0.794`$ | restricted (rare effects) | computer-assisted (exact); not replayable | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | data absent | C02 | this project |
| C10 | Operator balls of radius $`1/1000`$ per effect around stored extremal frames $`(3,\allowbreak 5)`$, $`(3,\allowbreak 6)`$: $`v^{*}\ge0.794`$ | restricted (neighbourhood) | computer-assisted (exact); not replayed | $`\le`$<!-- -->2026-12-02 (ed298cb) | ; | ; data absent | A04 | this project |
| C11 | Sharp qutrit flag plus four-outcome qubit measurement with qubit traces $`1/2`$: minimum threshold equals the flagged-tetrahedron value $`\in(0.79845220447136,\allowbreak 0.79845220447137)`$ | restricted (symmetric family) | written proof | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not in snapshot ( present); not replayed | qubit bounds | this project |
| C12 | Every sharp qubit flag in $`d=3`$: $`v^{*}\ge0.77465`$; planar qubit measurements simulate at $`\sqrt3/2`$; universal qubit bound $`\sqrt{2/3}`$ reproved | restricted (flagged qubit) | written proof | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | none | none | this project; the qubit value $`\sqrt{2/3}`$ is due to Hirsch et al. (Hirsch et al. 2017) |
| C13 | Weyl–Heisenberg covariant qutrit measurements: $`v^{*}\ge(1+4\cos(\pi/9))/6`$, equality at Hesse | restricted (WH covariant) | computer-assisted (prior work; catalogue: replayed) | -11-27 (upstream \#29) | (Wang 2026a) | none here | none | prior work: Wang |
| C14 | Same statement as C13 (and the flagged $`d=4`$ analogue) by a separate box cover with 31804 templates | restricted (WH covariant) | computer-assisted (exact) per source; not replayable | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | and absent; present without data | Milestone 1 threshold data | this project; separate certificate of C13 and of 0xVora’s flagged result; independence not established |
| C15 | Rank-one four-outcome and three-outcome qutrit measurements: $`v^{*}\ge(16+18\sqrt2)/49\approx0.8460`$ | restricted | stated in upstream \#67; not recorded by the catalogue; not checked here | -12-02 (upstream \#67) | (<span class="nocase">0xVora</span> 2026) (Theorem 7) | none | none | prior work (claimed): 0xVora |
| C16 | Five rank-one outcomes with all traces in $`[0.58,\allowbreak 0.62]`$: $`v^{*}\ge0.75003`$; at $`3/4`$ the band $`[0.57992,\allowbreak 0.62008]`$ | restricted (five outcomes, traces) | computer-assisted (exact); superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayed | five-ray map | this project |
| C17 | Near-flag five-ray case 63: simulable at $`\tfrac{79837}{100000}`$; $`1/60`$ relative neighbourhood at $`3/4`$; an interior two-angle family at $`79/100`$ | fixed measurement + neighbourhood | computer-assisted (exact) from a float fit | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayed | A12 ($`u=177/250`$) | this project |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| D01 | Balanced weights: $`\left\lvert np_i-1\right\rvert\le\delta_n`$, $`\delta_4..\delta_9=1267/5000,\allowbreak 391/2000,\allowbreak 151/1000,\allowbreak 1049/10000,\allowbreak 483/10000,\allowbreak 17/10000`$, at $`3/4`$ | contact level (weights) | computer-assisted (exact); Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(1); superseded by A26 | -12-12 (a199846) |  | (4026b0cf1626adb6): exit 0, 2.0 s, log | A15 separation, Lem. <a href="#lem:trace-one" data-reference-type="ref"
data-reference="lem:trace-one">19</a> | this project |
| D02 | Some distinct triple has a basis with squared sine error $`<137/300`$; costs with $`\max\lambda_{\max}(A_i)\le(25/137)S_3`$ pass at $`3/4`$; equal isotropic costs pass at $`463/600`$ | contact level (cost shape) | written proof + scalar checks; Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(6); isotropic part superseded by Thm. <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a> | -12-12 (13b2c48) |  | (af2f8da45ffdccdb): exit 0, log | Cauchy–Binet | this project |
| D03 | Trace ratio $`\max s_i\le(8/5)\min s_i`$ at $`3/4`$ | contact level (traces) | computer-assisted (exact); superseded by D04 | -12-12 (034cccf) |  | (9f524527a02d2388, 948964a1da0882b1): exit 0, log ; corrupted $`R=2`$ rejected | D01 machinery | this project |
| D04 | Trace ratio $`\max s_i\le(33/20)\min s_i`$ at $`3/4`$ | contact level (traces) | computer-assisted (exact); Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(2); superseded by A26 | -12-12 (6d0b81e) |  | (206f487ad0df87db): exit 0, log | D03 | this project |
| D05 | Marked minimum: $`17/100\le p_0\le37/200`$ and $`3s_0\le M`$ at $`3/4`$; fixed point $`p_0=17/100`$, $`M=5s_0/2`$ at $`37/50`$ and $`73/100`$ | contact level (weights, traces) | computer-assisted (exact); Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(4); superseded by A26 | -12-12 (2c055ba) |  | , : exit 0, logs , ; fixed-point files , not replayed | D01 machinery | this project |
| D06 | Low minimum: $`13\min s_i\le4M`$ at $`3/4`$ | contact level (traces) | computer-assisted (exact); Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(3); superseded by A26 | -12-12 (ccc753a) |  | (18d215a161093003), : exit 0, 12.3 s, 5760 inequalities, log | D05 | this project |
| D07 | High minimum: $`\min s_i\ge4M/5`$ at $`3/4`$ | contact level (traces) | computer-assisted (exact); superseded by D08 | -12-12 (208d576) |  | (eaa291605c8e4d7a): exit 0, log | A18 machinery | this project |
| D08 | High minimum: $`\min s_i\ge7M/10`$ at $`3/4`$ | contact level (traces) | computer-assisted (exact); Thm. <a href="#thm:r-contact-34" data-reference-type="ref"
data-reference="thm:r-contact-34">136</a>(5); superseded by A26 | -12-12 (d69f576) |  | (217020d7c60e9c35, abadf62777dd74c0): exit 0, log ; corrupted cutoff rejected | A19 machinery | this project |
| D09 | Sixfold gap between consecutive sorted traces at $`601/800`$ | contact level (traces) | computer-assisted (exact); superseded by A26 | -12-12 (bfddbe1) |  | (71f66f0bd383a46f): exit 0, log | D10 | this project |
| D10 | Fivefold gap between consecutive sorted traces at $`143/200`$; physical high-group overlap cut | contact level (traces) | computer-assisted (exact); superseded | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed | planted qubit | this project |
| D11 | Equal-weight nine-contact frames ($`c_i\in[991/3000,\allowbreak 1009/3000]`$) at $`29/40`$; $`c_i\in[437/1500,\allowbreak 563/1500]`$ at $`143/200`$ | contact level (weights) | computer-assisted (exact); superseded | $`\le`$<!-- -->2026-12-02 (ed298cb) | (MASTER log section 3 item 2) | not replayed | pair LP tables | this project |
| D12 | Weight bands: all $`p_i\in[l,\allowbreak h]`$ pass at $`v`$ for $`([93/1000,\allowbreak 32/125],\allowbreak 7/10)`$, $`([9/100,\allowbreak 11/50],\allowbreak 7/10)`$, $`([31/200,\allowbreak 1/5],\allowbreak 3/4)`$, $`([1/9,\allowbreak 1/9],\allowbreak 29/40)`$, $`([1/8,\allowbreak 1/8],\allowbreak 47/64)`$, $`([1/7,\allowbreak 1/7],\allowbreak 749/1000)`$, and the ladder bands at $`363/500,\allowbreak \dots,\allowbreak 373/500`$ | contact level (weights) | computer-assisted (exact); superseded by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb) | ; | , : exit 0 | A07 | this project |
| D13 | Weight bands above $`19/25`$: all $`p_i=1/6`$ at $`23/30`$; all $`p_i\in[81/500,\allowbreak 87/500]`$ at $`381/500`$ | contact level (weights) | computer-assisted (exact); not implied by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb) | ; | , : exit 0, logs , | A07 | this project |
| D14 | Scalar conditions at $`3/4`$: $`\max e_i\le0.04474984`$, $`\max a_i\le1/24`$, $`\sum p_is_ia_i\le77/2423`$, $`m\le1953/10000`$, joint conditions, rotated-Hesse neighbourhood $`599/33047`$ | contact level (cost spectra) | computer-assisted (exact); superseded | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | not replayed | none | this project |
| D15 | A triple with maximal pairwise overlap amplitude $`t\le(\sqrt{88}-1)/24`$ passes at $`3/4`$ for all costs; $`t\le1/3`$ passes at $`7/9`$ | contact level (geometry) | computer-assisted (exact); $`3/4`$ part superseded; $`7/9`$ part not implied by A26 | $`\le`$<!-- -->2026-12-02 (ed298cb) | (MASTER log section 3 item 4) | ; not replayed | none | this project |
| D16 | Rank-one dual pair lemmas: some pair overlap $`\le9/25`$ gives the rank-one statement at $`4/5`$; $`\le7/16`$ at $`3/4`$ | contact level (rank-one costs) | computer-assisted (exact) + written proof | -12-03 (25390ce) |  | ; not replayed | none | this project |
| D17 | Necessary conditions at the universal endpoint: $`\mathop{\mathrm{tr}}[(C_j-C_i)^2S_i]\le v^2(s_j+2\max_ks_k)\mathop{\mathrm{tr}}(A_jP_i)`$ and the swapped-column variant | contact level (necessary condition) | written proof | -12-12 (b0bb2e3, 87ad23d) | , | none | none | this project |
| D18 | Two-ray normal bound $`G\le cL/w^2`$ ($`c\ge0`$), $`G\le cm/w`$ ($`c<0`$) | contact level (inequality) | written proof | -12-12 (ec2a6c2) |  | none | none | this project |
| D19 | Sharp polar triple inequality with Hesse equality; equal isotropic costs excluded at $`t_3`$ | contact level | written proof; Thm. <a href="#thm:sharp-polar" data-reference-type="ref"
data-reference="thm:sharp-polar">113</a> (Polar/Hesse agent) | -12-12 (ff395ab) |  | (Polar/Hesse agent) | none | this project |
| D20 | Hesse neighbourhoods at $`t_3`$: POVMs within $`1/270`$; dual costs on rays within $`1/50`$ | fixed measurement + neighbourhood | computer-assisted (exact); Thm. <a href="#thm:hesse-local" data-reference-type="ref"
data-reference="thm:hesse-local">117</a> (Polar/Hesse agent) | -12-12 (0144495) |  | (Polar/Hesse agent) | none | this project |
| D21 | Polar stability; separator at $`t_3`$ excluded when $`6L\le(1+8\cdot10^{-9})s`$ | contact level (cost shape) | written proof + D20; Thm. <a href="#thm:polar-stability" data-reference-type="ref"
data-reference="thm:polar-stability">120</a> (Polar/Hesse agent) | -12-12 (a8257b9) |  | (Polar/Hesse agent) | D19, D20 | this project |
| D22 | Spectral sparsification, $`k=7`$: some pair has $`\lambda_{\max}(A_i+A_j)\le1/2`$ for $`\sum A_i=I_3`$, $`A_i`$ rank one ($`\kappa\le2`$ for the remaining seven) | structural lemma | written proof + exact check | $`\le`$<!-- -->2026-12-02 (ed298cb) | (MASTER log section 3 item 11) | ; not replayed | none | this project |
| D23 | $`k=6`$ sparsification with $`\kappa\le2.753`$ | structural lemma | conditional on a complex extension of MSS Interlacing Families III, Theorems 5.4/2.7 (unproved here) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed | MSS (complex extension) | this project |
| D24 | Seven-ray Statement 2: every admissible seven-ray set locks at $`3/4`$ for every cost | conjecture (seven-ray reduction) | open; not implied by A26 (admissible sets need not be contact systems); no longer needed | -12-02 (#43 comment 0) | , | none | D22 | this project |
| D25 | Seven-ray partial results: equal isotropic costs on admissible sets up to $`0.7501`$; all 36 Hesse seven-subsets have sharp lock $`v_H`$; 37 finalist geometries certified for all costs | restricted (seven-ray lock) | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | , ; not replayed | D22 | this project |
| D26 | Four labels suffice on the archived triple obstruction at $`4/5`$ (and $`3/4`$ with $`3/100`$ ray movement); a five-ray boundary family at $`3/4`$ | restricted (fixed geometries) | computer-assisted (exact) per issue; folder absent from snapshot | -12-03 (#43 comment 4; commit 381d3b0, not in snapshot history) | (absent) | not replayable | none | this project |
| D27 | Hesse four-label lock on $`\{0,3,5,8\}`$ at $`39/50`$ with a $`1/200`$ ball; exact three-label impossibility on Hesse | fixed measurement | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | ; not replayed | none | this project |
| D28 | Hesse support classification: every four-support fails at $`0.782`$, every five-support at $`0.792`$; exactly 72 of 84 six-supports carry positive polar mixtures | fixed measurement | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | : exit 0, log | none | this project |
| D29 | Core-4 inequality for every four-ray Parseval frame at $`3/4`$; ray-splitting invariance; named extremals (flagged tetrahedron $`(8+3\sqrt6)/20`$, flagged trine $`(11+6\sqrt3)/26`$) | method inequality | computer-assisted (exact) / written proof | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | , ; not replayed | none | this project |
| D30 | Gurvits partition bound $`\sum_\pi\prod_{T\in\pi}D_T\ge4096/729`$; reducible matching collapse | method lemma | written proof + exact check | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | ; not replayed | Gurvits’ theorem | this project |
| D31 | Phased nine-ray SIC family: exact 84-clock curve with minimum $`t_3`$ and a $`1/12000`$ tube at $`3/4`$ | restricted (phased SICs) | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | ; not replayed | none | this project |
| D32 | Pair-plus-one family threshold $`63-3t_0=(8+12\sqrt{33})\sqrt{1-t_0^2}`$ | fixed family | computer-assisted (exact lower bound) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayed | none | this project |
| D33 | Six equal weights with squared coherence $`\le27/100`$, $`\le1/4`$, $`\le1/5`$ pass at $`7/10`$, $`89/125`$, $`743/1000`$; frames with all effect traces $`\ge147/625`$ pass at $`0.70`$ | contact level | computer-assisted (exact); superseded | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | : exit 0 | none | this project |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| E01 | At $`18/25`$ a rational nine-ray contact system defeats the fixed distinct-triple average and all binary and constant assignments; a rational basis passes at $`9313/10000`$; the input is simulable at $`528/625`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | (1a6f9eec69d791fe): exit 0, log ; primal value from archived transcript | none | this project |
| E02 | At $`3/4`$ a rational contact system defeats all mixtures of the arithmetic and determinant-weighted averages, the volume-weighted pair-polar law with every fixed default, and all binary and constant assignments; a basis passes at $`4687/5000`$; input simulable at $`839/1000`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | as E01 | as E01 | none | this project |
| E03 | On Hesse every globally positive ten-coefficient Gram conditional rule fails at $`77/100`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | as E01 | none | this project |
| E04 | A nine-label full-spark irreducible Parseval frame defeats all 84 triple polars at $`0.793`$; a tilted basis passes at $`0.8016`$; the input is simulable at $`0.7984`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | (58c3d66f8b0b14c3): exit 0, log | none | this project |
| E05 | Archived fixed distinct-triple average on isotropic Hesse equals $`\tfrac{286391707545531}{389032572993674}\approx0.736164`$; normal-column bases on Hesse score at most $`(1+\sqrt3)/4`$ | method obstruction | computer-assisted (exact) + written proof | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | : exit 0, log | none | this project |
| E06 | Mixtures of four-label simulators at $`0.82`$ on Hesse have effective visibility $`<0.72963`$; Hesse triples fail free-mass compression at $`5/8`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | : exit 0 | none | this project |
| E07 | Fixed tilted-pair distinct-triple average on isotropic Hesse: zero score near $`0.74459705`$, negative at $`3/4`$ | method obstruction | computer-assisted (exact) | -12-12 (2bdfe29) |  | not replayed | none | this project |
| E08 | Fixed triple average of the 29/40 proof: zero at $`\tfrac{775317439533908907}{1039841411283837664}\approx0.7456112`$; stored Gram matrices fail direct substitution at $`3/4`$ | method obstruction | computer-assisted (exact) | -12-12 (e4fc5b6, 73bff0b) | , | not replayed | none | this project |
| E09 | Flag-slice functional: positive on the flag slice at $`3001/4000`$; strictly negative on a losing triple at $`601/800`$ | method component / obstruction | computer-assisted (exact) | -12-12 (bfddbe1) |  | (50d96d45c6e0ecc9): exit 0, log | none | this project |
| E10 | Seven-ray weighted averages: a rational example defeats the trace-and-volume average (rule C $`<0.747`$); on a second example both averages are $`<0.73`$ for every admissible conditioning witness | method obstruction | computer-assisted (exact) | -12-02 (#43 comment 0) |  | , ; not replayed | none | this project |
| E11 | Two-axis seven-ray proof by averaging with arbitrary admissible conditioning weights is refuted on one geometry | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayed | none | this project |
| E12 | No conditioning-only quartet extraction rule: all 126 Hesse quartets have $`\kappa^*\ge3.73205`$, while $`R(0.46)`$ has $`\kappa^*\le338/125`$ and fails the four-label lock at $`3/4`$ | method obstruction | computer-assisted (exact) | -12-03 (25390ce) |  | (69680bc261adbcf4 per issue); not replayed | none | this project |
| E13 | No monotone $`(\kappa^*,\allowbreak \min D_T)`$ four-ray extraction rule: a failing quartet has all $`D_T\ge3/8`$ and $`\kappa^*\le3701/1000`$ | method obstruction | computer-assisted (exact) | -12-03 (25390ce) |  | ; not replayed | none | this project |
| E14 | The Q-free rank-one claim at $`4/5`$ is false (coplanar triple at Bloch height $`3/5`$) | refutation of a proposed lemma | computer-assisted (exact) + written proof | -12-03 (25390ce) |  | ; not replayed | none | this project |
| E15 | Refuted mechanisms: fixed positive $`\mathbb{C}P^2`$ harmonic kernel ($`\le5/12`$), hyperplane polarization, naive $`d=3`$ NPA; $`D_T^2`$-weighted partitions ($`\le0.623243`$) | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | , ; not replayed | none | this project |
| E16 | Rational Hesse regression tuple: strict failure at $`\tfrac{79312843}{100000000}`$ with margin $`\tfrac{14643}{500000000000}`$; an explicit basis passes at the exact Hesse threshold | fixed contact system (consistency test) | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | : exit 0, log | none | this project |
| E17 | Gated arsenal LP: exact certificates on stored binary64 rows give $`\tau\in[0.0874,\allowbreak 0.0949]`$ for multipliers with $`\max\left\lvert x\right\rvert\le10^4`$ | method obstruction (on float rows) | exact on stored float data | -12-03 (#43 comment 3) | (absent from snapshot) | not replayable | none | this project |
| E18 | Pair-estimate extension at the flag boundary: four rational directions make both pair tests miss at $`0.79312`$ | method obstruction | computer-assisted (exact) | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | not replayed | none | this project |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| F01 | Disproof searches: $`d=3`$, 16 CMA-ES SDP searches and 821 census solves, no threshold below Hesse; $`d=4`$, 293 starts, none below flagged Hesse | search | floating-point only | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | none | none | this project |
| F02 | Atlas of 10,515 nine-ray frames: minimum observed threshold $`0.793317`$; four labels pass $`3/4`$ on all | search | floating-point only | $`\le`$<!-- -->2026-12-02 (ed298cb) | , | none | none | this project |
| F03 | Seven-ray polar-plus-anchored library: lowest visibility $`0.76884034`$ in 41 searches | search | floating-point only | -12-02 (#43 comment 0) |  | none | none | this project |
| F04 | Whole-frame mixture at $`3/4`$: smallest margin $`+0.01147349`$ on 631 frames; explicit row rule failed on 200/631 | search | floating-point only | -12-03 (#43 comment 5) | (absent) | none | none | this project |
| F05 | Quartet polynomial at $`0.71,\allowbreak 0.72,\allowbreak 0.73`$: survives” (later withdrawn, G01); PSD blocks exact | search | floating-point only (retracted) | -12-10 (#43 comment 10) | (absent) | none | none | this project |
| F06 | Two-point PSD lift: $`v_{\mathrm{iso}}`$ from $`0.721443`$ to $`0.724276`$; Gate 2a capped at $`0.7200`$ | search | floating-point only | -12-10 (#43 comment 10) | , | none | none | this project |
| F07 | Degree-2 three-draw simulator closes the $`143/200`$ table LP (float); ceiling of the exact degree-2 STAR engine at $`0.720`$–$`0.735`$ | search | floating-point only | -12-11 (#43 comments 13, 15) | , (absent) | none | none | this project |
| F08 | Rank-one visibility minimum $`0.79335`$; $`\tau=1/12`$ margin $`\ge+0.00742`$ on 72 GPU finalists | search | floating-point only | -12-04 (#43 comment 8) |  | none | none | this project |
| F09 | Universal four-subset conjecture: floors $`+0.003723`$ and $`+0.007871`$; quartet lock fails for $`\kappa>2.5791`$ | search | floating-point only | -12-03 (#43 comment 7) |  | none | none | this project |
| F10 | Fits at $`3/4`$ after 29/40 and 147/200 (trace classes, heavy contact, conditional squares, global moments, quartic sweeps, degree-12 local search): no certificate | search | floating-point only (negative) | -12-12 (#43 comments 21–35) | , , , and others | none | none | this project |
| F11 | Regularized distinct-triple functional positive on 1,500 sampled triples at $`0.75025`$ (minimum $`\approx+0.000459`$) | search | floating-point only | -12-12 (bfddbe1) |  | none | none | this project |
| F12 | Five-ray case 63: full SDP threshold $`\approx0.7984587`$ | fixed measurement | floating-point only | $`\le`$<!-- -->2026-12-02 (ed298cb) |  | none | none | this project |
|  |  |  |  |  |  |  |  |  |
| G01 | Float survives” status of the quartet formulas at $`0.71`$, $`0.72`$, $`0.73`$ withdrawn: an $`R(h)`$-seeded adversary finds non-locking quartets with $`g`$ above $`\lambda`$ | correction | retracted | -12-11 (#43 comment 11) | (absent) | none | F05 | this project |
| G02 | Bridge note $`\delta=3/8`$: no failure found” corrected by the exact failing quartet of E13 | correction | superseded by E13 | -12-04 (#43 comment 8) |  | none | E12 | this project |
| G03 | Previously stated minimum-trace cut $`\tfrac{19539}{300000}`$ not supported by the archive; certified cut is $`651/10000`$ at $`S=1`$ | correction | retracted | -12-03 (#43 comment 3) | (absent) | none | none | this project |
| G04 | Earlier observation random $`\kappa\le3`$ sets pass” was a sampling artefact | correction | retracted | -12-03 (#43 comment 7) |  | none | none | this project |
| G05 | Exploration sampler in missed polygon vertices; positive fits relying on it are unreliable (no exact result used it) | correction | retracted (float evidence) | -12-12 (6d0b81e) |  | none | none | this project |
| G06 | Anchor-cover: the original last interval had exact margin below $`-741`$ after removing reference-total slacks; refitted and re-verified | correction | superseded by D06 | -12-12 (ccc753a) |  | not replayed | D05 | this project |
| G07 | A positive $`0.7325`$ cubic fit failed exact replay; a smaller $`59/80`$ trial failed exact replay | negative result | rejected certificates | -12-12 (65b87f7, daa7679) | , | not replayed | none | this project |
| G08 | Pinch 1 alone cannot reach $`4/5`$ (claim (1) of the rank-one target theorem is false) | refutation | refuted | -12-04 (#43 comment 8) |  | see E14 | none | this project |
| G09 | Upstream \#89 claimed $`141/200`$ although $`\tfrac{35401}{50000}`$ (A13) was in the same commit; no retraction, but the catalogue bound is not the best bound at ed298cb | record | note | -12-06 | upstream \#89; | none | A10, A13 | this project |
| G10 | Stale headings and scoreboards (MASTER log scoreboard $`177/250`$; issue \#43 body universal claim remains open”) | record | see | -12-12 | , issue \#43 | none | none | this project |
|  |  |  |  |  |  |  |  |  |
| H01 | $`v_3=t_3=(1+4\cos(\pi/9))/6`$ | conjecture | open; best bounds $`19/25\le v_3\le t_3`$ | -12-12 | A26, A27 | none | none | conjecture of Cobucci et al. |
| H02 | $`v_4=t_4`$ (flagged Hesse) | conjecture | open; best bounds $`3/5\le v_4\le t_4`$; details in | -12-12 | B06; reserved 4D rows | none | none | conjecture of Cobucci et al. |
| H03 | Every rank-one nine-outcome qutrit measurement has $`v^{*}\ge t_3`$ (catalogue sub-target) | conjecture | open (proved near Hesse: D20, D21) | -12-10 (catalogue) | catalogue entry N22 | none | none | catalogue sub-target |
| H04 | Five-outcome qutrit measurements of arbitrary rank at the Hesse value | conjecture | open; six-coordinate outstanding volume positive | $`\le`$<!-- -->2026-12-02 | , | none | none | this project |
| H05 | Claim (2) of the rank-one dual target (G\* margin at $`3/4`$) | conjecture | open | -12-04 |  | none | none | this project |
| H06 | Four-label lock conjecture and analytic proof of Core-4 | conjecture | open | $`\le`$<!-- -->2026-12-02 | section 6 | none | none | this project |
| H07 | Certificate data for C01, C02, C09, C10, C14, A04, B02, B10 to be recovered from the December 2 release | unresolved step | open (data absent at a8257b9) | -12-12 | release | none | none | this package |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| J01 | Exact threshold $`t_4`$ of flagged Hesse (sextic), simulation and witness | fixed measurement | see ; Thm. <a href="#thm:flagged-hesse-threshold" data-reference-type="ref"
data-reference="thm:flagged-hesse-threshold">141</a> | see ledger-4d |  | see ledger-4d | see ledger-4d | see ledger-4d (prior: 0xVora \#67, Cobucci et al.) |
| J02 | Flagged WH covariant family in $`d=4`$; local optimality; roof certificates; issue \#44 items | restricted / fixed measurement | see | see ledger-4d | issue \#44; | see ledger-4d | see ledger-4d | see ledger-4d |

Claim ledger. {#tab:claim-ledger}

#### Replay update for rows marked as missing data

Row H07 lists certificate data absent from commit . The release contains
these files. Section <a href="#sec:repro" data-reference-type="ref"
data-reference="sec:repro">15</a> describes the digest-checked fetch. In
continuous-integration run the following verifiers exit $`0`$: the
combined verifier (rows C01 and C04, through its bundled ternary and
four-report checkers), (rows A05, B03, B10, C02, C09, C10) and (row
C14). This update supersedes the entries “not replayable” and “verifier
not located” in those rows, and it resolves H07. Row A04 is unchanged,
because the replayed verifiers do not print its values.

### Stale titles in the issue \#89 working notes

The working notes linked from issue #89 carry their original headings.
Several headings state numbers that are no longer the statement that the
\#89 argument uses. This paper does not depend on those notes.
Table <a href="#tab:stale-titles" data-reference-type="ref"
data-reference="tab:stale-titles">17</a> records, for each note in the
chain, what the note actually proves and how Part I uses it. Paths are
relative to at commit ; the tree is byte-identical at .

| Note | Heading as written | What the note proves; use in Part I |
|:---|:---|:---|
| Note | Heading as written | What the note proves; use in Part I |
|  | “…simulable at visibility 0.59” | $`v_4\ge59/100`$ by the spare-label simulator (superseded by $`3/5`$); the restricted bounds $`61/100`$ (jointly real ququart inputs) and $`0.66361698`$ (common reducing line). Part I uses the spare-column strategy and Theorem <a href="#thm:ququart-real-61" data-reference-type="ref"
data-reference="thm:ququart-real-61">78</a>. |
|  | “…at visibility 0.702” | $`v_3\ge351/500`$ (superseded). Part I uses only its three $`141/200`$ profiles on $`m\in[11/20,1]`$. |
|  | “Unrestricted qutrit visibility of at least 7/10” | $`v_3\ge7/10`$ (superseded as a universal bound). Part I uses its row and pair potentials; the ququart proof re-certifies $`7/10`$ (Theorem <a href="#thm:qutrit-70" data-reference-type="ref"
data-reference="thm:qutrit-70">52</a>). |
|  | “…at 0.705” | $`v_3\ge141/200`$ (Theorem <a href="#thm:qutrit-141" data-reference-type="ref"
data-reference="thm:qutrit-141">21</a>). Heading correct. |
|  | “A joint contradiction for general qutrit costs below the Hesse threshold” | $`v_3\ge2703/4000`$ (superseded). Part I uses only the STAR ternary simulator (Lemma <a href="#lem:star" data-reference-type="ref"
data-reference="lem:star">34</a>). |
|  | “A shared-cost qutrit lower bound from oriented collisions” | $`v_3\ge691/1000`$ (superseded) and contact-count and weight-band certificates. |
|  | “A strict counterexample has rational data on a full contact simplex” | The contact reduction (Theorem <a href="#thm:contact-reduction" data-reference-type="ref"
data-reference="thm:contact-reduction">15</a>) and a rational Hesse regression tuple. It asserts no counterexample to N22. |
|  | “Unrestricted projective simulation in dimensions three and four” | $`v_3\ge141/200`$, $`v_4\ge3/5`$. Its sentence on “previous” bounds omits the intermediate values $`691/1000`$, $`7/10`$, $`351/500`$ and $`59/100`$. |
|  | (ququart note) | The $`0.79145`$ whitened flagged-Hesse frame; not the $`59/100`$ material, which is in . |

Headings of the \#89 chain and the statements they should carry.
{#tab:stale-titles}

The full list, including later research notes whose headings state
superseded milestones, is .

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-Vora2026" class="csl-entry">

<span class="nocase">0xVora</span>. 2026. *Global and Unrestricted Local
Optimality of Flagged SIC-POVMs, Exact All-Dimension Phase Transitions,
Collinearity Barriers, and Universal Projective Simulability Bounds*.
GitHub manuscript, frozen at commit 1cc66a5, release v1.1.0, 2 December
2026; not peer reviewed.
<https://github.com/0xVora/nonprojective-povm-d4/blob/1cc66a5da656191053c1256cd521adf6f415e640/paper/manuscript.pdf>.

</div>

<div id="ref-Cobucci2026" class="csl-entry">

Cobucci, Brinster, Khandelwal, et al. 2026. “Maximally Non-Projective
Measurements Are Not Always Symmetric Informationally Complete.” *Phys.
Rev. Lett.* 136: 060201. <https://arxiv.org/abs/2508.03652>.

</div>

<div id="ref-Guerini2017" class="csl-entry">

Guerini, Bavaresco, Terra Cunha, and Acı́n. 2017. “Operational Framework
for Quantum Measurement Simulability.” *J. Math. Phys.* 58: 092102.
<https://arxiv.org/abs/1705.06343>.

</div>

<div id="ref-Hirsch2017" class="csl-entry">

Hirsch, Quintino, Vértesi, Navascués, and Brunner. 2017. “Better Local
Hidden Variable Models for Two-Qubit Werner States and an Upper Bound on
the Grothendieck Constant $`K_G(3)`$.” *Quantum* 1: 3.
<https://arxiv.org/abs/1609.06114>.

</div>

<div id="ref-Kotowski2025" class="csl-entry">

Kotowski, and Oszmaniec. 2025. *Pretty-Good Simulation of All Quantum
Measurements by Projective Measurements*.
<https://arxiv.org/abs/2501.09339>.

</div>

<div id="ref-Oszmaniec2017" class="csl-entry">

Oszmaniec, Guerini, Wittek, and Acı́n. 2017. “Simulating
Positive-Operator-Valued Measures with Projective Measurements.” *Phys.
Rev. Lett.* 119: 190501. <https://arxiv.org/abs/1609.06139>.

</div>

<div id="ref-Wang2026WH" class="csl-entry">

Wang. 2026a. *Analytical Projective Simulability Bounds, Weyl-Heisenberg
Global Certification, and Lean 4 Formalization for Open Quantum Problems
N22*. Zenodo v1.4.0, 27 November 2026; not peer reviewed.
<https://doi.org/10.5281/zenodo.24594294>.

</div>

<div id="ref-Wang2026Quarter" class="csl-entry">

Wang. 2026b. *The Sharp Quarter Threshold for Highly Flagged Quantum
Measurements*. GitHub manuscripts, release v1.2.0, commit 0d75a46, 8
December 2026; with companion notes “A 1/15 visibility guarantee for
native projective simulation” and “Exact projective-simulation
visibility of diffuse Gaussian measurements”; not peer reviewed.
<https://github.com/vexpaer/justsomepaper/tree/0d75a46bc54141a8e841d7c96d2c110a1c689f08/papers/flagged-povm-quarter-threshold>.

</div>

</div>

[^1]: GitHub user . Repository
    <https://github.com/sparklesviii23/solved-conjectures>, branch .
