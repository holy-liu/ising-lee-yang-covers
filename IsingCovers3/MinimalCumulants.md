# Minimal connected currents and rooted cumulants of every even order

*Research manuscript · 30 December 2026 · Preliminary, for independent review*

For every finite cover we compare the first nonzero weak-coupling term of **each rooted signed cumulant**. The result allows repeated marks and a separate positive cost on each edge. We determine equality and also give a test for strict comparison at a later order. The proof applies to individual labelled coefficients, even with different matchings on different occurrences of the same edge.

## 1. Statement

Let $G$ be a finite connected loopless multigraph, $H\to G$ a finite cover, and $J_e=j_e t^{\lambda_e}$ with $j_e,\lambda_e>0$. Use zero field and the pulled-back couplings on $H$. For a list $M=(a_1,\ldots,a_{2k})$, $k\ge1$, set
$$
 \begin{aligned}
    c_G(M)&=(-1)^{k-1}\kappa_G(\sigma_{a_1},\ldots,\sigma_{a_{2k}}),\\
    c_{H,x}(M)&=(-1)^{k-1}\kappa_H(\sigma_x,S_{a_2},\ldots,S_{a_{2k}}),
         \qquad S_a=\sum_{\pi(z)=a}\sigma_z,\quad \pi(x)=a_1 .
 \end{aligned}
$$
The positions of the list are distinguishable. Each sum is taken separately.

A current $n$ assigns nonnegative integer multiplicities to the edges. Make its occurrences distinguishable, and put one labelled stub at the vertex of each mark. Its support $D$ consists of the ordinary edges with their endpoints and all marked vertices. Call it feasible if $D$ is connected and every degree, including stubs, is even. The stubs have no other endpoints and do not connect different vertices. A single marked vertex with no edges is allowed. Put
$$
               L=\min_{n\ {\rm feasible}}\sum_e\lambda_e n_e.
$$
The minimum exists by joining pairs of marks along paths and adding doubled paths for connectivity. A **section through $x$** on a support chooses a site over each of its vertices, beginning with $x$ over $a_1$, so that every occurrence joins the chosen sites under its matching.

**Theorem 1.** As $t\downarrow0$,
$$
     c_G(M)=A_Gt^L+o(t^L),\qquad
     c_{H,x}(M)=A_{H,x}t^L+o(t^L),\qquad
     A_{H,x}\ge A_G>0.
$$
Equality holds precisely when every minimizing current admits a section through $x$. If one minimizer lacks such a section, the signed cumulant comparison is strict for all sufficiently small positive $t$.

This gives the leading comparison in [Watanabe's Conjecture 12.5 and Remark 12.7](https://arxiv.org/pdf/2612.02542) at every fixed order. [ConnectedCurrents.md](ConnectedCurrents.md) gives another proof for four distinct marks and a separate lift inequality for the binary cycle count on arbitrary connected supports. At higher orders that cycle count alone need not be the cumulant coefficient.

## 2. Coefficients with labelled occurrences

At independent uniform spins on the vertices of $D$, let
$$
 W(D,M)=(-1)^{k-1}\kappa_0
     \big((\sigma_{a_i})_{i=1}^{2k},(\sigma_u\sigma_v)_{e=uv\in E(D)}\big).
                                                                    \tag{1}
$$
The sign depends on the number of stubs alone. This is the coefficient of the current in the basis $\prod J_e^{n_e}/n_e!$ in the Taylor expansion of $c_G(M)$. Indeed take the indicated derivatives of the log moment generating function with separate variables on all occurrences and marks. If the parity test fails, spin reversal at one vertex gives zero. If the connectivity test fails, independence gives zero.

For a lift, assign each occurrence to one matched edge and each stub to one site, fixing the first stub at $x$. By multilinearity the lifted coefficient $\widehat W_x(D,M)$ is the sum of (1) for these placements. Only feasible lifted supports contribute. Every feasible lifted support has a feasible projection.

A feasible support is **minimal** if no proper subset of its labelled ordinary edges gives a feasible support with all its marks. Isolated unmarked vertices are always dropped. Feasibility of a subset requires its complement to have even ordinary degrees. Every cost minimizer is minimal. Every feasible placement of a minimal support is itself minimal by projection.

**Theorem 2.** On each minimal support, with arbitrary matchings on its occurrences,
$$
                  \widehat W_x(D,M)\ \ge\ W(D,M)>0,                 \tag{2}
$$
with equality precisely for a section through $x$.

We prove this theorem before returning to the expansion.

## 3. Three reductions

**A removable cycle.** A finite connected loopless multigraph of minimum degree at least three contains a cycle whose **edge** deletion leaves a connected spanning graph. A pair of parallel edges can be a cycle.

Choose a cycle $C$ maximizing the vertex count of a largest component $A$ after its edges are deleted. If there is another component $P$, it cannot contain a cycle. Deleting that cycle instead would keep $A$ and all of $C$ connected, a strict improvement since each component meets $C$. Thus $P$ is a tree, with at least two vertices by the degree assumption. Its leaves lie on $C$. Join two such leaves by the tree path. Complete a new cycle with the arc of $C$ avoiding a fixed vertex of $A$ on $C$. Deleting the new cycle edges leaves $A$ intact and joins it to the two leaves by the other arc, again a contradiction.

In particular a minimal support with edges has an ordinary vertex of degree at most two. A minimal support cannot contain a loop since that loop can be removed.

**Contraction.** Suppose marks are all distinct. A vertex of ordinary degree one has one stub, and a vertex of ordinary degree two has none. In either case contract its two incidences. Move the stub to the neighbour in the first case, and replace the two edges by a single edge in the second case. The two neighbours in the second case are distinct, since otherwise the two parallel edges can be removed together with their unmarked endpoint. Transport a root site along the matching when its stub moves, and compose matchings for a new edge.

In the moment-partition formula for (1) the two variables meeting the eliminated spin must be in the same block in every nonzero term. Replacing them by their product preserves both the block count and the moment. Thus $W$ is unchanged. At the eliminated fibre parity forces the two incidences to use the same site, giving the same reduction for $\widehat W_x$. Minimality is preserved since a smaller support expands back to a smaller one. Sections correspond by transport. Repeated marks are allowed after the reduction.

**Splitting two marks at one vertex.** If two specified stubs lie at $v$ and the remaining positions form a nonempty list $N$, use
$$
 c_G(v,v,N)=
      \sum_{\substack{I\sqcup J=N\\ |I|,|J|\ {\rm odd}}}
                   c_G(v,I)c_G(v,J).                              \tag{3}
$$
The two parts are ordered. This follows by differentiating the magnetization at $v$ in the real field there, which gives one minus its square. Differentiate in the remaining fields at zero and insert the signs. See also [Rooted.md, Lemma 1](Rooted.md). Extracting a labelled coefficient allocates each ordinary edge occurrence to exactly one of the two factors. A contributing split has two feasible supports $D_1,D_2$ sharing $v$, one with each specified stub. Both must be minimal if $D$ is minimal, since a reduction in either one preserves the connection through $v$.

There is always at least one feasible split when $2k\ge4$. Decompose the edges into trails between stubs by adjoining a common auxiliary endpoint to the stubs, taking an Euler circuit and cutting there. A trail with no ordinary edges is allowed. The intersection graph of the trails at ordinary vertices is connected. If both specified stubs are on one trail, exchange tails at a meeting with another trail so that they are on separate trails. This operation preserves the union and hence connectivity of the intersection graph. Partition its vertices into two connected sets, one containing each selected trail, by cutting an edge on the path between them in a spanning tree. Each set supplies a connected even support with a positive even number of stubs and exactly one of the two specified stubs. These are the required factors.

## 4. Proof of the minimal coefficient theorem

First prove $W>0$ on **all** minimal supports, by induction on the sum of the number of ordinary occurrences and the number of stubs. Two coincident stubs alone give $W=1$ and minimality then prohibits any edges. For distinct marks with edges, the cycle argument and contraction reduce the induction parameter. For repeated marks at order at least four, (3) and the existence of a feasible split give positivity by induction. This argument includes the single vertex with many marks.

We will use the following observation. A feasible support admits a feasible lift using a prescribed site at any one chosen ordinary vertex, even if that vertex has no stub. Take the trail decomposition above. Start a trail visiting that vertex at the prescribed visit and lift it in both directions. Then lift the remaining trails along a spanning tree of their intersections, prescribing a common site at one meeting with the parent. The union is connected and all lifted degrees, with stubs, are even. For a prescribed stub start with that stub. This is the existence argument of [ConnectedCurrents.md, Section 3](ConnectedCurrents.md), allowing repeated marks.

Now prove the lift comparison and equality in (2) by a second induction with the same parameter. A section through $x$ forces every feasible placement into that section by connectivity and the matching condition, giving equality. Contraction deals with distinct marks as before. For the remaining case select two stubs at $v$. Separate their lifts according to whether they use the same site. Every feasible placement with different sites contributes **strictly positively** by minimality of the lift and the first induction.

On the same-site terms apply (3) on the cover for each possible common site. For each feasible split on the base, name the factor with the root stub $D_1$ and the other $D_2$, retaining the multiplicities of the ordered sum. Write $a,b$ for their base coefficients. For a site $z$ over $v$, let $p_z$ be the sum for $D_1$ with root $x$ and its selected stub at $z$, and $b_z$ the coefficient of $D_2$ rooted at its selected stub at $z$. If the root is itself selected, $p_z=0$ for $z\ne x$. With these conventions the contribution of this split is
$$
                   \sum_z p_z b_z
                  \ \ge\ b\sum_z p_z
                  \ \ge\ ab.                                      \tag{4}
$$
Indeed $p_z\ge0$ by the first induction and $b_z\ge b$, $\sum_z p_z\ge a$ by the second induction. A split with infeasible projection contributes zero. This proves (2).

Suppose there is equality. Take any feasible split. Its two inequalities (4) are equalities. By induction $D_1$ has a section through $x$, which determines a site $z$ over $v$. It contributes $p_z=a>0$. The second factor has a section through $z$ by equality for $b_z$. If these two sections agree everywhere on the overlap, they combine to give a section of $D$.

Otherwise take a shared vertex $w$ at which they disagree. Keep the first section. Lift the second factor so as to use the **first** section's site at $w$, possible by the observation above. This lift is connected and must avoid the second section entirely, since every matching preserves the section and its complement. In particular its selected stub at $v$ misses $z$. The two lifted supports meet at $w$, so their union is a feasible lift with the two selected stubs at different sites. Its strict positivity contradicts equality. This proves Theorem 2. $\square$

**Proof of Theorem 1.** Independence and parity exclude all smaller costs from either Taylor series. At cost $L$ the coefficients are
$$
       A_G=\sum_{n\ {\rm minimizing}} W(D(n),M)
                            \prod_e\frac{j_e^{n_e}}{n_e!},
       \qquad
       A_{H,x}=\sum_{n\ {\rm minimizing}} \widehat W_x(D(n),M)
                            \prod_e\frac{j_e^{n_e}}{n_e!}.
$$
For repeated occurrences of a base edge take the same matching on each. There are finitely many costs below any bound, and the log partition is analytic near zero couplings. Absolute convergence at a sufficiently small fixed positive $t$ justifies the leading expansion also for real positive costs. Theorem 2 gives the result. $\square$

## 5. The first possible discrepancy

For $D$ feasible without a section through $x$, call it critical if every proper feasible subset of occurrences admits such a section. Cost minimizers among the supports **without** a section are critical. All coefficients of smaller cost in $c_{H,x}-c_G$ vanish by the section argument. We give two tests for the critical supports.

**Cotree test.** For every spanning tree $T$ of a critical support, the multigraph on the remaining edges has binary cycle rank at most one, summed over components. Transport from $x$ on $T$ determines sites. Some off-tree edge $e$ violates them. If the remaining edges outside $T\cup\{e\}$ contained a cycle, deleting its edges would keep a connected support with the same parity and the same violation. Thus deleting $e$ from the cotree leaves a forest.

**One exceptional occurrence.** Suppose $D$ is critical and there is an occurrence $e=uv$ such that $B=D-e$ is connected and its restricted cover is trivial, a disjoint union of sections. Then
$$
       \widehat W_x(D,M)-W(D,M)=W(B,M\sqcup\{u,v\})>0.             \tag{5}
$$
The list on the right has two extra positions. To prove this, differentiate a signed cumulant in the interaction on $e$ at zero interaction there. Before coefficient extraction, this gives
$$
    -c_B(M,u,v)+
      \sum_{\substack{I\sqcup J=M\\|I|,|J|\ {\rm odd}}}
             c_B(I,u)c_B(J,v).                                   \tag{6}
$$
Indeed the interaction derivative of the log partition is the expectation of the product of the two endpoint spins. This is the connected two-point function plus the product of the means. Field differentiation gives (6) with the displayed signs. Take each remaining occurrence once.

In the lifted derivative sum over the matched edges. The connected term vanishes because the matching misses the root section at the corresponding pair of endpoints. In every product term the factor with the root fixes its endpoint in the root section and hence determines the matched edge. The other factor uses the copy containing the opposite endpoint. All the free marks in each factor sum over that copy, so the product terms exactly match the base. This proves the identity. The augmented list makes $B$ feasible. Any proper feasible subset there, after restoring $e$, would still connect both endpoints to the root in its section of $B$ and would violate the matching of $e$. Criticality rules this out. Thus $B$ with the augmented list is minimal, giving positivity by Theorem 2.

For example take three labelled parallel occurrences on two vertices, two identity matchings and one transposition on two sheets. With three marks at the first vertex and one at the other, each one-edge feasible support has a section. On the full three-edge support the base coefficient is $-4$, the rooted coefficient is $28$, and (5) gives the difference $32$. These are labelled Taylor coefficients. Signed cumulants at positive coupling can have some negative interaction coefficients.

Consequently if every least-cost feasible obstruction is either minimal or passes the one-occurrence test, the comparison is strict at sufficiently small positive $t$, even when the two ordinary leading terms agree. Critical supports outside these tests and the general comparison at arbitrary positive coupling remain open here.

## 6. Checks

[MinimalCumulants.lean](MinimalCumulants.lean) verifies the finite-sum comparison (4), propagation of equality over the supported sites, positivity and the contribution from separated stubs, under the stated numerical hypotheses. See the [compiler log](MinimalCumulants.log) and [kernel replay](MinimalCumulants.replay). The graph reductions, cumulant identities and analytic passage are proved in the text.

[MinimalCumulantsCheck.py](MinimalCumulantsCheck.py) computes joint cumulants in (1) by multiplying Walsh characters at independent spins and using moment-cumulant inversion. It tests minimality by subsets, sections by direct site assignments and the lift sum directly on the fibre observables. The [output](MinimalCumulantsCheck.log) includes orders two through ten, repeated marks, noncommuting matching choices, and the exceptional-edge identity at three orders.
