# Analytic notes and verification

Read the [repository overview](../README.md) for the statements and dependencies. The term "positive" in the series comparisons refers to nonnegative Taylor coefficients, with strictness specified separately. A partition ratio, its logarithm, a sum of rooted moments and a single rooted moment are different assertions.

## Exact checks

Run the programs individually in this directory with Python 3.11 or later, with assertions enabled. They use the standard library. Some import helpers from other files in this directory. The corresponding logs contain the expected summaries.

| Program | Check |
| --- | --- |
| [TriangleCertificate.py](TriangleCertificate.py) | Integer polynomial certificates for the triangle inequality |
| [RootedSeries.py](RootedSeries.py) | Exact leading gaps and counts of lifted sections |
| [HighFieldCheck.py](HighFieldCheck.py) | Spin polynomials, duplicated currents and the field derivative |
| [ReconnectionCheck.py](ReconnectionCheck.py) | Two and three copies, including the asymmetric counterexample |
| [ThetaCheck.py](ThetaCheck.py) | Rooted moments for all three shapes of the rank-two core |
| [DecoratedCheck.py](DecoratedCheck.py) | Paths carrying trees and polynomial multipliers for rooted branches |
| [PinnedPhaseCheck.py](PinnedPhaseCheck.py) | Double-cover angles and cyclic marked derivatives modulo the base polynomial |
| [JunctionsCheck.py](JunctionsCheck.py) | Integer spin sums for a seven-vertex example and two attachment vertices |
| [TwistDescentCheck.py](TwistDescentCheck.py) | Even spin insertions at exact first-zero boundaries and split identities |
| [FourReplicaChecks.py](FourReplicaChecks.py) | Sixteen states, mixed expansion coefficients, fourth cumulants and five active angles |
| [SpinInsertionCheck.py](SpinInsertionCheck.py) | Exact signs and equality by block projections for 97,920 spin insertions |
| [StarGroupsCheck.py](StarGroupsCheck.py) | Three-replica polynomial identity, positive weights and grouped star coefficients |
| [TwoTargetsCheck.py](TwoTargetsCheck.py) | Internal roots in copies with one or two boundary vertices, full polynomial numerator checks |
| [ThreeSheetsCheck.py](ThreeSheetsCheck.py) | Three-sheeted numerator identities, pinning and a four-sheeted negative summand |
| [BundleTreesCheck.py](BundleTreesCheck.py) | Parallel bundles and nontrivial permutations, exact high-field gaps and mixed cumulants through order six |
| [PairedBranchesCheck.py](PairedBranchesCheck.py) | Paired correlation identities, cactus covers and an intermediate negative gap |
| [FourPortsCheck.py](FourPortsCheck.py) | Spin enumeration, paired-component expansions and rooted coefficients for up to four cyclic links |
| [FivePortsCheck.py](FivePortsCheck.py) | Exterior marks on two arms, five-link expansions and a six-port negative term |
| [RingSplittingCheck.py](RingSplittingCheck.py) | One or two contacts at unequal lengths and mixed angular tests at two and five contacts |
| [OpenChainsCheck.py](OpenChainsCheck.py) | Open chains including internal sums and a nonregular six-sheeted cover of a chain of triangles |
| [MixturesCheck.py](MixturesCheck.py) | Exact probability weights, fourth cumulants and the convolution of spectral counts |
| [ConnectedCurrentsCheck.py](ConnectedCurrentsCheck.py) | Euler tours and connected lifts, equality tests and an independent mixed fourth cumulant expansion |
| [MinimalCumulantsCheck.py](MinimalCumulantsCheck.py) | Independent Walsh moment inversion at orders two through ten and a later discrepancy test |
| [CriticalDoubleCheck.py](CriticalDoubleCheck.py) | Critical supports on double covers, ordered increments and independent lifted site parity inversion |
| [PoleCheck.py](PoleCheck.py) | Opposite endpoint probabilities on paths and two-pole transfer identities |
| [CycleIdentity.py](CycleIdentity.py) | Cyclic transfer recursion and expansion |
| [BlockCheck.py](BlockCheck.py) | Fixed attachment spins, signed and inverse branch expansions |
| [ExplorationCheck.py](ExplorationCheck.py) | Full polynomial numerator after paired-spin exploration |

## Lean

The checks used Lean 4.33.1. For files with Mathlib imports the local Mathlib revision was [0df444a360eaa60ab8c11dca51a86af692955474](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). These are standalone modules. Their statements record exactly which hypotheses they use.

| Module | Scope |
| --- | --- |
| [HighField.lean](HighField.lean) | Abstract induction from the coefficient identities and sign-preserving integration hypotheses |
| [Matching.lean](Matching.lean) | One exceptional matching, the algebraic comparison and its cone implication |
| [Theta.lean](Theta.lean) | Bridge motion, conditional row identities and the two restoration numerators |
| [Decorated.lean](Decorated.lean) | Spectral comparison with a nonnegative polynomial of arbitrary degree |
| [PinnedPhase.lean](PinnedPhase.lean) | Trace and differentiated recurrences at a zero of the base |
| [Junctions.lean](Junctions.lean) | Spin-product factors, orientation of a segment and endpoint selection in arbitrary dimension |
| [TwistDescent.lean](TwistDescent.lean) | Simultaneous zero algebra, weight deficit, two-edge bounds and obstruction counts |
| [FourReplicas.lean](FourReplicas.lean) | Finite character sum with a quadratic sign on any translation-invariant list |
| [SpinInsertion.lean](SpinInsertion.lean) | Implicit first-zero equation, maximum sign test, determinant and contact multiplicity |
| [StarGroups.lean](StarGroups.lean) | Three-replica numerator, odd projection and the gluing and field identities |
| [TwoTargets.lean](TwoTargets.lean) | Contact multiplicities, two boundary signs and the cone implication |
| [ThreeSheets.lean](ThreeSheets.lean) | Full fibre projection, pin algebra, abstract induction and the negative coefficient calculation |
| [BundleTrees.lean](BundleTrees.lean) | The edge update, comparison at a zero-field centre and the branch attachment identity |
| [PairedBranches.lean](PairedBranches.lean) | Two-site symmetry, parity over the occupied component and identification of opposite terminals |
| [FourPorts.lean](FourPorts.lean) | Run transfers at all odd parities through four ports and release of an endpoint mark |
| [FivePorts.lean](FivePorts.lean) | Two-arm calculation, sign implication and the transfer reductions for five ports, importing FourPorts |
| [RingSplitting.lean](RingSplitting.lean) | Ring splitting, a fixed-total induction, marked subtraction and a three-ring identity, importing FourPorts |
| [OpenChains.lean](OpenChains.lean) | Opening and extending a chain, the abstract marked inequality and the contact bounds, importing FourPorts |
| [Mixtures.lean](Mixtures.lean) | Finite mixtures, the signs under explicit assumptions and the second logarithmic derivative |
| [ConnectedCurrents.lean](ConnectedCurrents.lean) | Finite double counting, equality algebra and the product of merge factors under the graph count hypotheses |
| [MinimalCumulants.lean](MinimalCumulants.lean) | Two-factor induction with separate site weights, positivity and equality under the graph hypotheses |
| [CriticalDouble.lean](CriticalDouble.lean) | Square-zero update, order and sign algebra, and telescoping of positive increments given the component bounds |
| [CycleSpins.lean](CycleSpins.lean) | Matching recurrences and the two-pole transfer numerator |
| [CycleTransfer.lean](CycleTransfer.lean) | General transfer recursion for finite words |
| [RootSplitting.lean](RootSplitting.lean) | Restoration identities and the contribution of a single current component |
| [Triangle.lean](Triangle.lean) | Polynomial inequality in the triangle proof |
| [PathTree.lean](PathTree.lean) | Scalar and combinatorial steps of the free tree argument |
| [FiveVertices.lean](FiveVertices.lean) | Intermediate steps of the conditional reduction |

For example, with this directory on LEAN_PATH, run `lean -j 1 -o CycleTransfer.olean CycleTransfer.lean`, then `leanchecker --verbose CycleTransfer`. For Mathlib modules use the corresponding Lake environment and include the module directory on LEAN_PATH. The .log files record the compiler output and the .replay files record successful checker runs. No compiled binaries are distributed.

See [the three-sheeted calculation](../IsingCovers2/README.md) for the independent C programs and three further Lean files used in that part of the project.

