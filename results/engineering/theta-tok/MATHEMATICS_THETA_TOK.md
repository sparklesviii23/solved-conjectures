(c) 2026 Vlad-Andrei Pomirleanu

# Θ-Tok | Mathematical specification

The representation has two outputs. A short sequence of coarse descriptors feeds a numerical operator. A separate tape carries the information needed for exact inversion. Their sizes answer different questions. A factor of eight in the number of rows does not imply a factor of eight in file size.

## Scope of the five statements

| Statement | Established property | Limitation |
|---|---|---|
| I. Modular lifting | An explicit inverse on every fixed partition, with a self-delimiting partition in the tape | Finite codes cannot shorten every input. An integer quantizer has no useful ordinary derivative. |
| II. Cuts and leaves | Exact composition of the causal boundary machine across chunks | Bounded gaps and universal equivariance under one-site translations are incompatible. |
| III. Residues | Unique recovery on any specified interval of length at most $P$. Linear addition in the product group. | Order, digit carries and arbitrary 24-digit products require additional operations. |
| IV. Motifs | A quotient chain map and a proper rigid-frame transport law for nondegenerate frames | Quantization retains the local integer coordinates. Physical reconstruction has additional sources of error. |
| V. Prefix operator | Closed-prefix features, tiled conditional likelihood, full recomputation and reverse accumulation | The eight labels summarize a span. They do not replace the exact tape. |

## I. A finite lifting transform

### Ring and coordinates

Write $R=\mathbb Z/2^{32}\mathbb Z$. This is a finite ring with zero divisors. No field operation or division by an even residue is needed. The Galois–Feistel name denotes the prescribed modular lifting construction. Write $a$ for the first site in a span, $b_j$ for its remaining sites, and $P_j,U$ for deterministic maps with the indicated shapes. Channels are independent in the byte and word tape.

$$
 r_j=b_j-P_j(a),\qquad s=a+U(r).
$$

For every fixed span the inverse is
$$
 a=s-U(r),\qquad b_j=r_j+P_j(a).
$$

Substitution cancels the same modular increments in reverse order. Each shear is a translation on one factor conditional on the other. It permutes that factor, even if its increment map is constant or many-to-one. The compositions on disjoint spans commute. Recording span lengths in order makes the inverse independent of a second routing decision. This proves losslessness on the image of the encoder, including an empty stream and a one-site tail.

The native implementation uses unsigned wraparound. It sign-extends 16-bit waveform samples and views floating words through their bit patterns. A signed zero, a subnormal and a nonfinite payload can therefore be tested without evaluating their floating values. The standalone container records the site schema. A low-level tape is decoded with the caller's original scalar type.

### Integer contractions

Let $H_{ij}=(-1)^{\operatorname{popcount}(i\mathbin{\&}j)}$ for $0\le i,j<64$. Then $HH^\top=64I$. Let $B(u)$ be the signed interpretation of the low byte, $L(u)$ the unsigned interpretation, and $D(x)=\max(-127,\min(127,x))$. Right shift of a signed integer here means floor division by a power of two.

$$
 z_k(b)=B((2k+1)b+17k+31),\quad
 w_{tj}=\left\lfloor B(23j+41t+7tj+13)/4\right\rfloor,
$$
$$
 C_{bt}=\sum_{j=0}^{63} w_{tj}\,
 D\!\left(\left\lfloor((Hz(b))_j+4)/8\right\rfloor\right).
$$

The transform has magnitude at most $64\cdot128$. The final sum has magnitude at most $64\cdot127\cdot32$, safely inside signed 32 bits. All 8,192 combinations fit in a small precomputed table. The Metal implementation evaluates the same bank by two 32-lane butterflies, their cross-group sum and difference, and an integer reduction. The SM75 source evaluates four signed products per integer dot instruction.

For phase $j>0$, $P_j(a)$ adds the bounded offset $\operatorname{clip}_{[-8,8]}\lfloor(C_{L(a),j}+4096)/8192\rfloor$ to $a$. The update sums the bounded responses $\operatorname{clip}_{[-31,31]}\lfloor(C_{L(r_j),0}+1024)/2048\rfloor$ with response zero for low byte zero. The lookup is fixed for the tape format. The differentiable descriptor experiment below has its own fitted coefficients.

### Tape and rate

For a residual word $r$, the unsigned zigzag value is $(r\ll1)\mathbin{\oplus}(-(r\gg31))$ in $R$. Each span has five bits for length minus one, five bits for the Rice order and 32 bits per coarse channel. For a nonempty residual array the order is the bit width of the floored mean zigzag magnitude, capped at 31. The empty order is zero.

For $k<31$, write $z=2^k q+\ell$. A short code stores $q$ zeros, a one and $k$ remainder bits. If $q\ge31$, a prefix of 31 zeros and a one precedes the complete 32-bit word. Order 31 stores the word directly. The reader checks the bit count, order, span bounds, padding and checksum. The last eight guard bytes support a bounded unaligned read. A frame adds 32 header bytes and 12 trailer bytes. Each span can be inverted when its residuals arrive. The implementation also scans the frame for integrity.

For the optional byte rANS profile, $L(s)$ and $L(r_j)$ suffice. The update depends only on low bytes, so it first recovers $L(a)$. An original byte lies in $[0,255]$, which selects its unique representative. The same argument recovers each $b_j$. Full 32-bit residuals could then be regenerated by the encoder. This reduction is restricted to byte input.

The range state starts at $2^{23}$. Frequencies sum to $2^{12}$ in each occupied model. Two distributions describe span length and coarse byte. Sixty-four further contexts use a four-value bucket of the preceding residual, initialized to zero per span. For cumulative count $c$, frequency $f$ and normalized state $x$ the forward update is
$$
 x'=\lfloor x/f\rfloor\,2^{12}+(x\bmod f)+c.
$$
The low 12 bits identify the interval $[c,c+f)$. Subtracting $c$ and multiplying the high part by $f$ recovers $x$. Bytes removed during renormalization are consumed in reverse order. The measured size includes all nonzero frequencies and the closure word. A uniform source can expand under either format by the counting bound for injective codes.

### Descriptor cotangent

Two $64\times64$ signed-word leaves represent real arrays in units of $2^{-14}$. Quantize the input to signed bytes at scale 64 and apply $H/8$, rounding and clipping the transformed coefficients to signed bytes. Write $Z$ for this integer array and $V=D(\operatorname{round}(256W))$ for the weight array. The integer product $ZV$ is the displacement in word units. Its magnitude is at most $64\cdot127^2<2^{24}$. An FP32 accumulation of the exact integer products can therefore also be used for this check.

The straight-through convention assigns identity derivative to quantization in the scaled real variables, including its saturation. For incoming cotangents $(\bar s,\bar r)$, first reconstruct $a=s-U(r)$. Then
$$
 \bar b=\bar r+J_U(r)^\top\bar s,\qquad
 \bar a=\bar s-J_P(a)^\top\bar b.
$$
The two parameter covectors pair $U$ with $\bar s$ and $P$ with $-\bar b$. Reconstruct $b=r+P(a)$ before reversing the preceding layer. Only the two output words and the parameters are needed at entry to the pullback. Recomputed bases and matrix tiles are transient.

For a real matrix $A$, form $A_0=\operatorname{half}(A)$ and $A_1=\operatorname{half}(A-A_0)$. The split product accumulates the four $A_i B_j$ terms into FP32. Relative error in parts per million is $10^6\lVert u-v\rVert_F/\max(\lVert v\rVert_F,10^{-30})$. The initial and 160-step tests use independent differentiation in two CPU array systems. This is a numerical test of a specified surrogate. The discrete forward map itself is locally constant away from its thresholds.

## II. Cut selection and the finite-horizon obstruction

### A counterexample on every sufficiently long constant stream

Suppose a deterministic rule returns a cut set $A(x)$ on a circular word. Let $T$ rotate by one site. For a constant word, $Tx=x$. If $A(Tx)=TA(x)$, then $A(x)=TA(x)$. The orbit of any site under $T$ is the whole circle. An invariant subset is empty or the whole circle. The first violates a finite maximum gap and the second violates a minimum gap of two.

The same contradiction holds away from the boundary. If the asserted equality holds at each interior position for a one-site shift, consecutive indicators agree throughout that interior. Take the word long enough to contain more than one maximum gap there. A constant run of zeros or ones violates one bound. For causal prefix insertion use a prefix of the same symbol. The causal machine sees identical samples at identical absolute indices and hence the demanded aligned equality again forces consecutive interior indicators to agree. No larger fixed horizon removes this obstruction.

For the actual causal rule, an all-zero word has forced cuts every 16 sites. After rotation by one, the input is unchanged and the aligned cut sets are disjoint. The finite trial is a witness. The orbit argument establishes the impossibility independently of implementation.

### The implemented rule

An eight-byte window is padded with zeros on the left. Its two little-endian 32-bit halves are combined by an exclusive-or, a 13-bit rotation, a fixed offset and a fixed integer mixing polynomial with bit shifts. The score $\phi_i$ and its predecessor depend on samples $[i-8,i]$ only. The first site is an anchor. Thereafter cut at age 16 or, at age at least two, when $\phi_i<\phi_{i-1}$ and $\phi_i<2^{29}$. This is a one-sided local comparison. A terminal partial span can contain one site.

The symmetric rule uses offsets one and two. For opposite bond vectors $u,v$ let $a=u\cdot u$, $b=v\cdot v$, $c=u\cdot v$. Combine $a+b$, $ab$ and $c$ at both radii. These scalars are invariant under exchange of the two ends and under a common proper rotation and translation. Neighboring scores must both exceed the candidate. The gap cap is 32 for waveforms and 16 for three-dimensional sites. Endpoints clamp to the nearest observed site.

For already quantized lattice inputs, integral dot products are recovered after continuous rotation whenever the absolute scalar-product error is below $1/2$. This gives a clear sufficient condition for the continuous-rotation test. Rounding each rotated Cartesian coordinate *before* evaluating the products can destroy the invariants. The qualification contains a separate example of that effect.

### Exact parallel composition

An incoming state $s\in\{1,\ldots,16\}$ is the age since the last anchor. Each chunk $B$ has a 16-entry table $T_B(s)=(c,t)$ giving its emitted count and outgoing state. If $T_C(t)=(d,u)$, the concatenation has $T_{BC}(s)=(c+d,u)$. Composition is associative by substitution and associativity of addition. The exclusive prefix for a chunk therefore gives both its correct initial age and its unique output offset. No assumption of convergence of different incoming ages is needed.

The Metal scan combines tables for 64 input sites at a time, carrying the exact age and eight preceding bytes across larger launches. The integer gather writes contiguous 64-byte descriptors, zero-padding only the final 64-row tile. A pair of 16 MiB persistent arenas holds the scan and matrix workspaces. The padded rows carry no loss. The reference CPU path visits sites sequentially.

For an aligned comparison keep only intervals $[a,b)$ with $a\ge h$ and $b\le N-h$. The primary fraction counts original intervals for which **both** endpoints recur after removing the prefix offset. The stored Jaccard index also charges new intervals. The exclusion width is 40 sites for the causal and coordinate tests, and 72 for waveforms. The observed word, its seed, and the set of tested shifts are part of every empirical result.
 
## III. Residue channels and exact arithmetic

The moduli $p_i$ are $97,101,103,107,127,131,251,256$. They are pairwise coprime. The last is a prime power. Their product is
$$
 P=115\,425\,778\,890\,936\,064.
$$
After a decimal digit $d$, update $r_i\gets(10r_i+d)\bmod p_i$. A nondigit clears the span. Induction on the number of digits proves that each channel is exact. Eight fixed updates give constant work per byte. Bytes 16 through 23 of the 64-byte germ store the residues. The next four bytes store span length, and four more store an approximate base-ten logarithm computed from up to eight significant leading digits. The logarithm is descriptive. Reconstruction uses only the integer channels.

For $P_i=P/p_i$ let $u_i$ be the inverse of $P_i$ modulo $p_i$. Then
$$
 x=\left(\sum_i r_i P_i u_i\right)\bmod P.
$$
Reduction modulo any one $p_j$ kills every term except the $j$th, which reduces to $r_j$. If two lifts agree, their difference is divisible by every $p_j$, hence by $P$. This proves uniqueness in $[0,P)$ and in any externally specified interval of that length after choosing the appropriate representative.

Channel addition and subtraction are group operations. Residues of an unchanged digit span are independent of subword boundaries. Inserting a preceding digit with no delimiter can change the number. Ordinary global order is not translation invariant on a nontrivial finite cyclic group. If $0<1$ and all translations preserved it, adding one repeatedly would imply $0<1<\cdots<P-1<0$. A bounded comparison must choose a representative or additional range information.

### Two-limb product

A 12-digit number fits in the interval. Its product with another 12-digit number generally does not. Write $x=aB+b$ and $y=cB+d$ with $B=10^6$ and each limb in $[0,B)$. Compute $ac$, $ad+bc$ and $bd$ in the residue channels. The largest possible coefficient is at most $2(B-1)^2<P$, so each lifts uniquely. Euclidean division first carries $bd$ into the middle coefficient, then carries that result into $ac$. These are explicit nonlinear carry steps. The deterministic control and the learned next-byte predictor are scored independently, including the final newline for a learned answer.

## IV. Graph restriction and local frames

### Distances and cycles

Let $g$ send site $i$ to its motif. Orient a fine edge $i\to j$. Its image is $g(i)\to g(j)$, or zero when both endpoints have the same image. The endpoint difference after mapping equals the mapped endpoint difference. Thus $\partial_1 g_1=g_0\partial_1$ and every closed fine walk maps to a cycle or zero. For a face $(i,j,k)$, the signed endpoint contributions of $(i,j),(j,k),(k,i)$ cancel even if two images coincide. The scan records the number of retained and collapsed faces and checks every mapped incidence. Collapsing a cycle can remove its homology class. No claim of topological invertibility is needed for coordinate inversion.

For all edges between the same two coarse vertices let $w_e$ be the mass and $d_e$ the measured length. With $W=\sum w_e$, $D=\sum w_e d_e/W$ and arbitrary coarse separation $z$,
$$
 \sum_e w_e(z-d_e)^2=W(z-D)^2+
       \sum_e w_e d_e^2-WD^2.
$$
This is obtained by expanding the squares. A within-group edge has $z=0$ and contributes a constant. The restriction preserves this quadratic energy for group-constant positions. It does not imply equality of the optimal unconstrained fine stress and optimal coarse stress.

The assembly map uses the owner of each heavy site. On the surface a bounded breadth-first search follows only observed mesh edges. On four-symbol inputs, opposite sites are grouped before short runs are combined. The assembly and surface charts retain four reciprocal neighbors and the frozen Schur pivot layout. The chart evaluator records its pivot trace and negative spectral mass. The predecessor's metric initialization uses centered squared-distance coordinates and signed spectral diagnostics. For a distance matrix $D$ and centering projection $J=I-\mathbf1\mathbf1^\top/n$, the associated Gram matrix is $-JD^{\circ2}J/2$. Negative eigenvalues quantify a departure from an exact Euclidean distance table. The sparse stress iterations act on observed lengths.

### Frame transport

Use column vectors here. A group has centroid $c_a$ and a right-handed frame $R_a$. Choose two nonparallel incident directions in deterministic index order. Normalize the first, normalize its cross product with the second, and obtain the remaining axis by a cross product. For $Q\in SO(3)$ and displacement $t$, the transformed centroid is $Qc_a+t$ and the new frame is $QR_a$, because $Q(u\times v)=Qu\times Qv$. This requires rank two and stable direction choices. The implementation counts degeneracies and uses an identity frame there. At such a stabilizer a distinguished equivariant orientation need not exist.

Quantize $u_i=R_{g(i)}^\top(x_i-c_{g(i)})$ in units $h$ and store $q_i=\operatorname{round}(u_i/h)$ through the exact integer tape. The regular frame map makes $q_i$ invariant under a common proper motion whenever roundoff does not cross a quantizer threshold. For updated centers and recomputed frames,
$$
 \widehat x_i=c'_{g(i)}+hR'_{g(i)}q_i.
$$
This commutes with the common motion. If the coarse geometry is unchanged, the Euclidean quantization error per point is at most $\sqrt3 h/2$ before floating roundoff. In the reconstruction experiment the tape describes the **observation-derived initial estimate**. No target coordinate is passed into motif restriction. The bound does not cover the error of that estimate, the learned displacement, the stress iterations or orientation selection. The complete fitted operator need not be exactly covariant merely because this transport is.

The assembly and scan paths use the released v4 geometry, coefficients and refinement rules. The four-symbol path restricts the v3 live pair features by ordered owner pair, applies its existing trunk to a masked 64-row block, then pulls back the site and pair fields to the original support. Both candidate initial frames are quantized and restored before evaluation of the fine geometric operator. The finite scalar control uses 15 signed levels per local axis packed two per byte. On v3 it also quantizes the pooled feature channels. The EGNN comparison uses the frozen v4 family, which has a different observation map on the four-symbol tasks.

### Metric conventions

For centered predicted and target row arrays $X,Y$, take $X^\top Y=U\Sigma V^\top$. The proper alignment is $U\operatorname{diag}(1,1,\det(UV^\top))V^\top$. Translation restores the reference centroid. Report the square root of the mean squared Euclidean error per site. The orientation flag records whether the unconstrained orthogonal fit preferred a reflection. The edge error averages absolute differences of corresponding Euclidean lengths. Physical scan coordinates remain in their native units.

An assembly contact joins different chains at distance below 8 Å. A four-symbol contact also uses 8 Å and requires sequence separation at least 12. Identical observed words form one cluster. The reference contacts are unioned over its associated coordinate records, and each prediction is counted once. Report micro recall $H/T$, precision $H/C$ and F1 $2H/(T+C)$ with counts of hits, true contacts and calls. An empty denominator contributes zero. RMSD, reflection preference and edge error are averaged over individual records.

## V. Causal restriction, replay and gradients

### Prefix argument

Number the spans from zero. The end of span $j$ is recognized when the first byte of span $j+1$ has arrived. A predictor of span $t$ can therefore use complete descriptors through $t-2$ at the entrance to $t-1$. There is a one-span gap. The first two predictions have zero prior descriptors. The prefix pyramid uses exactly $\lfloor\max(0,t-1)/64\rfloor$ completed leaves. Neither the length nor the first symbol of the target span enters its feature row. Appending a suffix cannot affect a previously emitted prediction.

The next-byte experiment is separate. Its row at time $t$ is built before consuming byte $x_t$. The subword models re-segment the last at most 32 observed bytes. The causal alternatives update their partially observed span. A complete offline BPE segmentation would allow the decision that a token ends now to depend on a future byte. Re-segmentation of the observed prefix removes that dependency.

### Four anchors per leaf

A leaf holds 64 germs. Assign row $i$ to port $i\bmod4$. For each of the 16 vectors $g_i$ on one port, introduce a latent $z_i$ and a common anchor $a$. Minimize
$$
 \frac12\sum_i(\lVert z_i-g_i\rVert^2+\lVert z_i-a\rVert^2).
$$
Eliminating $z_i=(g_i+a)/2$ leaves $\tfrac14\sum_i\lVert g_i-a\rVert^2$, whose minimizer is the mean. This diagonal Schur restriction is followed by $H/8$, rounding to signed bytes and saturation. Equivalently the code transforms the sum and divides by 128. This produces four 64-byte anchors.

For one-based leaf index $i$, add its word vector to parent $i+\operatorname{lowbit}(i)$ when the parent exists. The operation is invertible with the child retained. Visit indices in descending order and subtract each still-aggregated child from its parent. The implementation checks every restored leaf against its byte anchors. Prefix queries repeatedly subtract the low bit, reading only disjoint completed intervals. Each interval contributes its arithmetic-shifted mean with equal weight per occupied scale.

The fixed integer coupling sends two signed byte halves $(a,b)$ to $u=a+c_1+3b$ and $v=b+c_2+5u$ in the word ring, using the selected prefix context. Its inverse computes $b=v-c_2-5u$ and then $a=u-c_1-3b$. Features use signed $u/256$ and $v/1024$. All these operations precede the trainable section.

### Eight categorical factors

A target contains the low coarse byte, span length and six folded innovation bytes. Each is a separate 256-way conditional factor. With $h=\tanh(XW)$, head $j$ has logits $hV_j+b_j$. For $m$ spans, the average loss is
$$
 L=\frac{1}{8m}\sum_{i,j}\left(\log\sum_v\exp z_{ijv}-z_{ij,y_{ij}}\right).
$$
The implementation subtracts each row maximum. It reuses one $512\times256$ FP32 tile for one head at a time, independent of total stream length. There are $64^2+8(64\cdot256+256)=137\,216$ trainable scalars. The tape is indispensable because a summary has at most 64 bits, whereas a length-16 span of arbitrary bytes has 128 bits.

In the reverse pass, let $E_j=(\operatorname{softmax}(z_j)-Y_j)/(8m)$. Then
$$
 \nabla V_j=h^\top E_j,\qquad \nabla b_j=\mathbf1^\top E_j,
 \qquad \nabla W=X^\top\left[(1-h^2)\odot\sum_j E_j V_j^\top\right].
$$
The chronological forward sweep finishes before the reverse sweep begins. The latter regenerates its input rows and hidden values in reverse block order, without retaining layer activations across blocks. Contributions move from FP32 tiles to FP64 accumulation every 32 blocks. One bias-corrected Adam update uses $\beta_1=0.9$, $\beta_2=0.999$, step size $10^{-3}$ and $\epsilon=10^{-8}$ with zero initial moments. All trainable parameters receive their analytical gradients. Discrete cuts and fixed prefix descriptors are outside this derivative. Floating roundoff is measured against a double-precision reference.

### Storage accounting

The input, cut positions, per-leaf decimal checkpoint, byte anchors and aggregated word vectors scale linearly with the number of input or coarse rows. Scratch logits and hidden tiles have fixed capacity. This is a bounded working tile with linear input and index storage. Device allocations are added to resident host pages even when the underlying physical memory is unified. Growth in the desktop file cache outside the processes is outside the measurement.

See [the numerical record](RESULTS_THETA_TOK.md), [the qualification](results/phase1/qualification.json) and [the measurement roster](results/theta_tok_code_lock/sha256_before_runs.txt).
