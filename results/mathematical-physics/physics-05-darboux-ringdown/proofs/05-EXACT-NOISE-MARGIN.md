# Exact noise margin for a network of ringdown residues

This extends the bounded-error result in 05-DARBOUX-MINIMALITY-AND-STABILITY.md. For two fixed candidate wave models, all compared residue entries are nonzero and pole labels are matched. Detector gains are unknown but constant across poles, and excitations are unknown but common across detectors at each pole. The calibrated case is obtained by fixing the corresponding vertex potentials. No claim about extracting residues from real time-series data is made.

## Exact cycle algorithm including phase wraps

For each measured detector-pole edge e, let q_e be the candidate mode ratio. Let b_e=log|q_e|, and let θ_e be its principal phase in (−π,π]. Orient all edges from detectors to poles. Writing the product of unknown vertex factors as an oriented potential difference uses a sign change at detector vertices. Angular potentials are modulo 2π. The companion proof showed that the candidates are robustly separated at per-entry log-metric error ε exactly when their gain-orbit distance Δ is greater than 2ε.

For a real edge array x on the undirected graph with a chosen orientation, define
    Q(x)=max over simple cycles C of |Σ_e∈C σ_C,e x_e| / |C|,
with Q=0 for a forest. This is exactly min over real vertex potentials u of max_e |x_e−(u_head−u_tail)|. Indeed residual ≤t requires the pair of difference constraints
    u_head ≤ u_tail + x_e+t,    u_tail ≤ u_head−x_e+t.
Feasibility is equivalent to the absence of a negative directed cycle: necessity by summation, sufficiency by shortest-path distances from a common super-source. A length-two backtrack has nonnegative cost 2t. The two traversals of any simple cycle give the inequalities t≥|Σσ x|/|C|, and all other closed walks decompose into such traversals. Thus log-amplitude margin is exactly Q(b).

Choose a spanning forest F. The exact angular margin is
    min Q(θ+2πk),
where k_e=0 on F and the integers k_e on chords need only be enumerated in [−n,n], with n the number of detector and pole vertices. To see this, the distance can always be kept at most π by choosing zero potentials and principal phases. At any feasible unwrapped residual of size ≤π, integer shifts of the vertex potentials remove all lifts on F. Thereafter along each tree edge the absolute difference of the potentials is ≤2π, so between the endpoints of any chord it is ≤2π(n−1). Using the chord residual and |θ_e|≤π bounds |k_e|≤n. Conversely each finite lift considered is an allowed choice and the real minimax potential can be converted back to angular gains. This proves exactness without an unbounded integer search. Log magnitudes and angles of gains can be chosen independently, so Δ is the maximum of Q(b) and this angular margin. The algorithm is finite but can grow exponentially in the number of chords; it is not an efficiency claim.

## Why checking each wrapped cycle separately can give the wrong answer

Use two detectors and three poles (K_2,3), and let the phase sums along the three two-edge paths between the detectors be 0, 2π/3, −2π/3 modulo 2π. All simple cycles are made of two paths. The largest principal phase around a cycle divided by its length is therefore (2π/3)/4=π/6, but the true angular margin is π/3. In any simultaneous real lift the three path sums must occupy a real interval of length at least 4π/3 (three equally spaced circle points; the largest empty arc is 2π/3). A lift of that range exists, and Q for the lifted edge array is precisely the range divided by four. Individual wrapped cycles cannot choose their lift independently. With unit magnitudes, this is a factor-two error in the candidate's predicted tolerable-noise threshold.

## Interpretation

For one four-cycle the earlier simple ratio-of-ratios margin is already exact. For larger networks use the full cycle algorithm: the pairwise worst-case per-entry error threshold is Δ/2 (strictly below for guaranteed separation). For multiple candidates use their smallest pairwise margin; zero means an exact ambiguity. Input phases/log-moduli from analytic residues can be enclosed rigorously using intervals; the rational replay examples below use units of one full phase turn. A lower constraint on nonzero residues remains necessary to translate this relative/logarithmic error result to uniform absolute-amplitude noise. It does not include modeling uncertainty, missing peaks or detector placement constraints.
