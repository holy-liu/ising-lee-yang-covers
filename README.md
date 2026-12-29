# Lee–Yang zeros and rooted moments of Ising graph covers

**Research notes by [holy-liu](https://github.com/holy-liu), developed with OpenAI Codex · 29–30 December 2026 · Preliminary and open to independent review**

Does a finite graph cover move the first Lee–Yang zero of a ferromagnetic Ising model closer to the positive real axis? Yusuke Watanabe's [covering conjecture](https://arxiv.org/abs/2612.02542) asks for the comparison in every nonnegative field direction, with equality only for trivial covers. This repository studies specific cases and several stronger coefficient questions. **The general covering conjecture and the general pointwise moment conjecture remain open in this work.**

## Spin insertions on arbitrary graphs

[Spin insertions move the first Lee–Yang zero toward the origin](IsingCovers3/SpinInsertion.md) proves a comparison on **every finite connected graph** with positive ferromagnetic couplings, in every nonzero nonnegative field direction. Inserting any even product of spins cannot delay the first zero. For a nonempty insertion and a fully positive direction the inequality is strict. For directions with zero coordinates, a blockwise parity criterion classifies equality. The proof uses an equation on the ordinary first-zero surface. It also removes the attachment count in the recursive double-cover test below. This single-graph theorem supersedes the size bounds in the earlier insertion notes.

## First zeros

The [main manuscript](IsingCovers2/K34.md) gives a computer-assisted proof for every **three-sheeted cover of $K_{3,4}$**, for twelve independently variable positive edge couplings and every nonzero nonnegative field direction. The first zero decreases strictly for every nontrivial cover.

The proof reduces the continuous problem to signs of integer coefficients. The [audit](IsingCovers2/audit.log) covers 112 connected representatives and twelve choices of root and lift per representative. The direct expansion counts 45,712,429,056 transformed coefficient positions, all nonnegative. A second program verifies the sign condition recursively and agrees on the raw counts and minima. See the [reproduction guide](IsingCovers2/README.md) and the [direct spin check](IsingCovers2/spin_check.log). The construction builds on Watanabe's reduction and Scott Schubr's [five-parameter result and related families](https://research.luminaryoddities.org/LO-2026-0437/v/3/files/first_lee_yang_zeros_three_sheeted_covers_k34_ed3.pdf).

A [path-tree bound](IsingCovers3/PathTree.md) gives a different sufficient condition for arbitrary finite covers. A [deletion criterion](IsingCovers2/Deletion.md) deals with certain covers of $K_{3,4}$ at any degree. The [five-vertex reduction](IsingCovers3/FiveVertices.md) isolates a remaining hypothesis for the unrestricted degree problem. Its general hypothesis is unproved.

## Pinned phases

[The pinned phase comparison](IsingCovers3/PinnedPhase.md) addresses Watanabe's Conjecture 12.1. It proves the half-turn bound with an equality criterion for double covers satisfying component tests at the mark. For cyclic repetitions of a single vertex cut it counts all zeros up to the first base zero and gives an exact phase formula. This part applies to every repetition length.

[Two attachment vertices](IsingCovers3/Junctions.md) extends the half-turn and equality tests recursively to graphs with two branches attached at distinct vertices of a region with trivial transport. A seven-vertex example has two disjoint negative cycles and an earlier zero in the restricted cover.

[Even spin insertions](IsingCovers3/TwistDescent.md) proves that inserting an even product of spins cannot delay the first zero if each block has cycle rank at most two or at most five vertices. An application gives the pinned half-turn bound and equality criterion for **all connected double covers of cactus graphs**. The comparison with insertions is on one graph and the application uses a covering map.

[A four-replica inequality](IsingCovers3/FourReplicas.md) compares coefficients of squared partition moduli in a complex field sector, including a fourth-cumulant comparison with an even spin insertion. This extends the insertion result to **five active field sites on arbitrary graphs** and to **blocks of up to seven vertices** in arbitrary directions.

## Weak coupling at all orders, fourth cumulants and shifted zeros

[The first discrepancy on double covers](IsingCovers3/CriticalDouble.md) proves the strict **mixed fourth cumulant** comparison for all double covers and their towers with sufficiently small independent positive couplings and connected nontrivial lift. It identifies the first nonzero term of the gap for double covers, even if the two cumulants agree to leading order.

[The leading term at every even order](IsingCovers3/MinimalCumulants.md) compares each rooted signed cumulant for every finite cover at weak coupling, allowing repeated marks and arbitrary positive edge costs. It characterizes equality of the leading coefficients and gives a strict test at the first possible later discrepancy.

[Connected currents in arbitrary finite covers](IsingCovers3/ConnectedCurrents.md) gives a rooted lift inequality with a sharp equality test for every even positive number of marks. It compares the leading term of the negative mixed fourth cumulant in every finite cover at weak coupling.

[Directional fourth cumulants](IsingCovers3/Mixtures.md) compares the negative fourth cumulant in any nonnegative direction for **all double covers and towers of double covers**. A sum of squares and a coefficientwise nonnegative polynomial give the gap. The comparison extends to shifted reciprocal fourth powers of the directional zeros. Separate mixed labels remain open in general.

## High-field series

Let $x$ lie above $a$ under $H\to G$. Write $g_{X,v}=\langle\sigma_v\rangle/\tanh h$ in a common field $h$ and expand at $w=\operatorname{sech}^2h=0$. Watanabe's Conjecture 12.11 asks if every coefficient of $g_{H,x}-g_{G,a}$ is nonnegative.

* [Coefficientwise coupling monotonicity](IsingCovers3/HighField.md) gives the current expansion used in these notes. It also proves the rooted comparison for one arbitrary exceptional matching, and the normalized partition-ratio comparison for every double cover.
* [Moment sums](IsingCovers3/MomentSums.md) proves that $(g_{H,x}-g_{G,a})/(1-w)^r$ has nonnegative coefficients for every finite cover, where $r$ is the cycle rank of the connected base minus one, truncated below at zero. In rank two this controls every partial sum. It also gives an individual coefficient range.
* [The first two unequal moments](IsingCovers3/RootedSeries.md) gives exact leading formulas for arbitrary covers.
* [Double covers and blocks](IsingCovers3/BlockCovers.md) proves the individual rooted comparison at every order if each block has no two vertex-disjoint cycles that switch sheets. The note also gives the strictness threshold.
* [Root splitting](IsingCovers3/RootSplitting.md) proves two local operations and a coefficientwise path-tree comparison.
* [Two or three reconnections](IsingCovers3/Reconnection.md) compares core magnetizations and internal sums at all orders. It includes a counterexample to a pointwise strengthening outside the covering setting.
* [Theta graphs and two joined cycles](IsingCovers3/Theta.md) proves the all-orders rooted moment comparison for every finite cover of a minimum-degree-two base of cycle rank two, with arbitrary path lengths. This includes a figure eight and a barbell.
* [Tree attachments](IsingCovers3/Decorated.md) extends the rank-two theorem using a local polynomial test. In common field it allows any number of direct leaves and unrestricted trees at the junctions.
* [Arbitrary groups at the root](IsingCovers3/StarGroups.md) proves the rooted high-field and signed cumulant comparisons at every lift of a vertex whose deletion trivializes the cover. The number of sheets, landing groups and edges per group are arbitrary.
* [Interior roots with two boundary vertices](IsingCovers3/TwoTargets.md) gives both rooted comparisons for all lifts when the cover becomes trivial on deleting a fibre and each remaining copy touches at most two vertices of that fibre. In common field all coefficients from the first obstruction onward are strictly larger.
* [Three-sheeted covers trivial off a vertex](IsingCovers3/ThreeSheets.md) removes the two-neighbour condition at degree three. This proves both rooted comparisons at every vertex, for example on all three-sheeted covers of any base with a feedback vertex. A four-sheeted example disproves the termwise sign of the same expansion.
* [Trees of networks joined by parallel edges](IsingCovers3/BundleTrees.md) proves both rooted comparisons and the exact high-field threshold at every lift, including every finite cover of a multigraph whose underlying simple graph is a tree.
* [Paired branches](IsingCovers3/PairedBranches.md) proves both rooted comparisons at all orders with the exact high-field threshold for **every regular finite cover of a cactus**, without restrictions on the number or nesting of cycles. A local condition includes additional nonregular covers.
* [Four cyclically reconnected networks](IsingCovers3/FourPorts.md) proves both comparisons at every core site, and the exact common-field threshold for **all cactus covers whose individual cycle permutations have periods at most four**, including every cover of degree at most four.
* [Two arms and five cyclic links](IsingCovers3/FivePorts.md) proves an unconditional two-arm inequality and a five-port criterion. It applies to any bare path in the high-field expansion. At six ports a negative individual term shows why this expansion needs further work.
* [Joining unequal rings](IsingCovers3/RingSplitting.md) gives the rooted comparison for two exterior contacts at arbitrary ring lengths and **removes the five-port hypothesis**. Both comparisons and the precise common-field threshold now hold for **all cactus covers with individual periods at most five**, including every degree up to five.
* [Open chains and cycle depth](IsingCovers3/OpenChains.md) proves both rooted comparisons and the exact common-field threshold for **arbitrary finite covers of cacti with at most three cycle blocks along any incidence-tree path**. An individual-lift test also applies at arbitrary depth whenever no orbit of length above five is fully active.
* [Two marked spins on a lifted cycle](IsingCovers3/CycleSpins.md) proves a two-point estimate and the rooted moment comparison for every finite cover of $K_{2,3}$. The [opposite boundary inequality](IsingCovers3/OppositePins.md) is the path input.
* [Cyclic reconnection](IsingCovers3/CycleRatio.md) gives a partition-ratio result at arbitrary permutation lengths, including all finite covers of cactus graphs.

## Zero-field cumulants

[The triangle comparison](IsingCovers3/Triangle.md) is a two-fixed-spin covariance inequality with fibre sums. [Rooted cumulants](IsingCovers3/Rooted.md) applies it to all simple bases on at most four vertices and gives a reduction from repeated marks to distinct labels.

## Verification and scope

The proofs are in English. **Lean checks selected lemmas.** The graph-theoretic reductions, analytic proofs and the full computer-assisted theorem have not been formalized end to end. Exact finite checks support the manuscripts and are distinguished from proofs valid in all cases. No peer review or endorsement by the authors of the cited works is implied.

The [analytic verification guide](IsingCovers3/README.md) lists the checks and software versions. SHA256SUMS at the repository root covers the distributed files other than itself. Comments, corrections and independent replications are welcome.

