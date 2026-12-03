# Track 2 · Hyperplane polarization

**Gate 0 fails on nine distinct, equal-weight qutrit rays.** A subset reflection changes the unrestricted visibility from \(1\) to at most \(622/625\), and applying the same reflection again increases it. Three acceptance rules that strictly improve a designated pair overlap, three overlaps, or the Bargmann invariant also admit both signs of change. The obstruction holds with identity Parseval retractions and isotropic contact costs.

## Exact reflection and visibility bounds

Set \(a=3/5\), \(b=4/5\) and use the columns
\[
   A=(a,0,b),\qquad B=(0,1,0),\qquad C=(-b,0,a).
\]
For \(j=0,1,2\), rotate all three columns through \(2\pi j/3\) about the third coordinate. Number the nine labels from zero, in the order \(A_0,B_0,C_0,A_1,\ldots,C_2\). The effects of \(E_+\) are \(P_i/3\). The three triples are orthonormal bases, so their uniform mixture gives \(v^*(E_+)=1\).

Reflect labels \(0,3,6\) in the complex hyperplane orthogonal to \(e_3\), using \(J=I-2e_3e_3^\dagger=\operatorname{diag}(1,1,-1)\). The sum of the three affected projectors commutes with \(J\), since their horizontal components sum to zero. The resulting \(E_-\) is already Parseval and keeps all weights at \(1/3\). The inverse uses the same move and identity retraction. The construction uses real coordinates inside \(\mathbb C^3\) and the following inequalities apply to every complex projective basis.

If two orthogonal unit vectors \(u,w\) receive labels \(i,j\), their total projector score obeys
\[
  \langle u,P_i u\rangle+\langle w,P_jw\rangle
    \le 1+\lambda_{\max}(P_i-P_j)
    =1+\sqrt{1-|\langle\psi_i,\psi_j\rangle|^2}.
\]
The bound uses \(ww^\dagger\preceq I-uu^\dagger\) and applies also to repeated labels. A labeled triple with any pair squared overlap at least \(q\) has total projector score at most \(3-q/2\). The exact Gram check over all multisets of three labels of \(E_-\) gives
\[
 \min_{i,j,k}\max\{|\langle\psi_i,\psi_j\rangle|^2,
                   |\langle\psi_j,\psi_k\rangle|^2,
                   |\langle\psi_k,\psi_i\rangle|^2\}=\frac1{625}.
\]
With label \(0\) required the minimum is \(36/625\). Use the witness \(W_i=P_i+\delta\,\mathbf1_{i=0}I\) on \(E_-\), with \(\delta=18/625\). A basis with exactly one occurrence of label \(0\) gives total witness score at most \(3-18/625+\delta=3\). A basis with at least two occurrences has a repeated-label pair and scores at most \(2+3\delta<3\). Without label \(0\) the score is at most \(3\). Therefore every mixture of projective measurements and their classical postprocessings has witness score at most \(3\). The noisy effects \(E_{-,i}(v)=\frac13(vP_i+(1-v)I/3)\) score \(1+2v+\delta/3\), so
\[
                       v^*(E_-)\le \frac{622}{625}.
\]

## Direct contact minimax obstruction

With \(s_i=\operatorname{tr}(A_i)\), define the contact minimax by
\[
 C_v(E)=\min_{\substack{A_i\succeq0,\ A_iP_i=0\\ \sum_i c_i s_i=3}}
 \max_{\substack{U\in U(3)\\ i_1,i_2,i_3}}
 \sum_{r=1}^3\left(\frac{1-v}{3}s_{i_r}
                  -\langle u_r,A_{i_r}u_r\rangle\right).
\]
On \(E_+\), the three defining bases have zero labeled costs for every admissible tuple. Their average score is \(1-v\), hence \(C_v(E_+)\ge1-v\). Isotropic costs \(A_i=(I-P_i)/2\) attain equality since \(s_i=1\) and each projective cost is nonnegative. On \(E_-\), the same isotropic prescription gives total cost at least \(1/2500\) on every labeled basis by the Gram inequality. Transport preserves the labelwise traces and spectra of these costs, regardless of the complementary-plane rotation. Thus for every \(v\in[0,1]\),
\[
        C_v(E_-)\le 1-v-\frac1{2500}<C_v(E_+).
\]
The first contact threshold is \(1\), and the reflected contact threshold is at most \(2499/2500\), witnessed directly by the isotropic tuple.

## Pair, triple and Bargmann target rules

Each rule chooses between leaving the frame fixed and the stated subset reflection, taking the candidate only on strict improvement of the designated score. The pair score is \(\left||g_{ij}|^2-\frac14\right|\). The triple score sums the squares of the three pair scores. The Bargmann score is \(\min_{\sigma=\pm1}|g_{ij}g_{jk}g_{ki}-\sigma/8|^2\), with \(g_{ij}=\langle\psi_i,\psi_j\rangle\).

| Designated score | Labels | At \(E_+\) | At \(E_-\) | Accepted move |
|---|---|---:|---:|---|
| Pair | \(0,5\) | \(671/2500\) | \(481/2500\) | \(E_+\to E_-\), visibility decreases |
| Pair | \(0,2\) | \(1/4\) | \(1679/2500\) | \(E_-\to E_+\), visibility increases |
| Triple | \(2,5,6\) | \(1286123/6250000\) | \(848363/6250000\) | \(E_+\to E_-\), visibility decreases |
| Triple | \(6,7,8\) | \(3/16\) | \(3600291/6250000\) | \(E_-\to E_+\), visibility increases |
| Bargmann | \(2,4,6\) | \(450241/25000000\) | \(37249/25000000\) | \(E_+\to E_-\), visibility decreases |
| Bargmann | \(4,6,8\) | \(1/64\) | \(1216609/25000000\) | \(E_-\to E_+\), visibility increases |

In each score family the two label choices contain the same number of reflected labels. Permuting labels within the reflected subset and its complement transfers both examples to a single fixed designation. The counterexamples apply to these specified reflection-based acceptance rules. They leave open operations that choose moves using additional global information about the frame or visibility.

The [standalone checker](verify_polarization.py) reconstructs the Gram matrices and checks tightness in \(\mathbb Q(\sqrt3)\). The inequalities above turn its rational Gram and score checks into certificates without a basis covering.

## Benchmark and 208-frame numerical panel

Both endpoints were evaluated for each of six benchmark tuples and 208 generated nine-ray frames, with 52 each from complex Gaussian, three-cluster, jointly real, and perturbed Hesse starts. The candidate reflects the same three labels as above and whitens the reflected weighted rows by their frame operator. The generic whitening can change the outcome weights. Given costs first follow the reflection on affected labels, then the unitary polar factor of the direct rotation from each reflected ray to its whitened ray. For the two unrestricted contact minimax calculations all costs are optimized afresh.

The primal LP maximizes \(v\) over a growing pool of genuinely projective labeled strategies in \(\mathbb C^3\), including label repetitions. At each visibility target the contact SOCP uses four real Pauli coordinates on each complementary plane and hence allows every PSD cost on that plane. It minimizes a common upper bound on the contact score over the current pool. Both problems use numerical U(3) separation, with exact spectral formulas for binary assignments evaluated in floating point and multiple complex plane-rotation starts for ternary assignments. The logs retain the restricted values, the largest scores reached during separation, analytic support majorants evaluated in floating point, and primal residuals. The finite-basis contact optima are sampled lower estimates of \(C_v\). The given-cost scores evaluate the archived or generated fixed tuple directly. These numerical entries give diagnostics alongside the exact obstruction.

Each benchmark entry below lists original \(\to\) reflected. B1 and B2 use the same original effects with different witnesses. B2 uses the \(79/200,121/200\) complementary spectrum and one rank-one cost per label on its missing coordinate. B4 uses the archived Weyl fiducial and the rational center from the squared-law certificate. Their fixed-partition thresholds are different optimization problems from the unrestricted primal in this table.

| Benchmark | Restricted primal \(v\) | Contact SOCP at \(3/4\) | Contact SOCP at \(t_3\) | Given-cost score at \(3/4\) | Given-cost score at \(t_3\) |
|---|---:|---:|---:|---:|---:|
| B1 isotropic Hesse | .793128 → .840554 | .043128 → .121332 | .000000 → .082129 | .043128 → .154647 | .000000 → .111519 |
| B2 mixed Hesse | .793128 → .841142 | .043128 → .121320 | .000000 → .082109 | .061038 → .146726 | .017909 → .103597 |
| B2 rank-one Hesse | .793128 → .840878 | .043128 → .121332 | .000000 → .082110 | .250000 → .250000 | .206872 → .206872 |
| B3 \(m=63/100\) | .808452 → .838564 | .062549 → .119945 | .020826 → .080069 | .079888 → .173677 | .040762 → .134943 |
| B4 Gurvits example | .813878 → .842892 | .067507 → .122598 | .024379 → .082779 | .070066 → .171488 | .026937 → .128360 |
| B4 squared-law example | .860959 → .861872 | .193518 → .158407 | .148788 → .115849 | .235267 → .206296 | .192138 → .163168 |

For the randomized panel, each cell counts increases/decreases exceeding \(10^{-3}\) in magnitude. The smaller changes account for the balance. The pair, triple and Bargmann selectors fixed their designated labels to \((0,2)\), \((6,7,8)\) and \((4,6,8)\), respectively, and accepted only strict improvement of the associated score.

| Frames accepting candidate | Count | Restricted primal \(v\) | Contact SOCP at \(3/4\) | Contact SOCP at \(t_3\) |
|---|---:|---:|---:|---:|
| All complex Gaussian | 52 | 32/17 | 35/15 | 33/16 |
| All clustered | 52 | 16/34 | 10/38 | 10/40 |
| All real | 52 | 31/19 | 21/28 | 22/28 |
| All near Hesse | 52 | 52/0 | 52/0 | 52/0 |
| All reflections | 208 | 131/70 | 118/81 | 117/84 |
| Pair improves | 98 | 41/53 | 26/65 | 27/66 |
| Triple improves | 118 | 57/55 | 51/59 | 51/62 |
| Bargmann improves | 90 | 51/37 | 44/43 | 41/45 |

The smallest restricted-primal estimates were \(0.793142\) before reflection and \(0.800591\) afterward. The generated-frame solves reached the eight-round primal cap, with a largest equality residual of \(1.1\times10^{-10}\). Some search gaps were large, particularly on clustered and real data, so the sign counts characterize the truncated optimizations. The unrestricted ordering is certified by the exact nine-ray example above. The original Hesse primal value and its isotropic contact zero at \(t_3\) provide a benchmark against the archived exact threshold. [Hesse isotropic threshold](../../global-door/Sharp-qutrit-isotropic.md)

[Scout code](polarization_scout.py) · [214 paired records](scout.jsonl)
