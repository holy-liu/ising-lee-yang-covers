# The first discrepancy for four marked spins on double covers

*Research manuscript · 30 December 2026 · Preliminary, for independent review*

We prove the strict rooted signed fourth cumulant comparison on **every nontrivial double cover at sufficiently small independent couplings**. Even if the two cumulants agree to leading order, we identify the first order of their difference and prove that each minimal obstruction has a strictly positive coefficient. The proof changes the weights of unmarked current components in an order determined by the positions of the marks.

## 1. Results

Let $G$ be a finite connected loopless multigraph with a double cover $H$. A sheet labelling gives each edge sign $+1$ for a straight matching and $-1$ for a switch. Couplings $J_e$ are pulled back to the cover. Work at zero field. For two or four marked positions $M=(a_1,\ldots,a_{2k})$, repetitions allowed, use
$$
  c_G(M)=(-1)^{k-1}\kappa_G(\sigma_{a_1},\ldots,\sigma_{a_{2k}}),\qquad
  c_{H,x}(M)=(-1)^{k-1}\kappa_H(\sigma_x,S_{a_2},\ldots,S_{a_{2k}}),
  \qquad S_a=\sum_{\pi(w)=a}\sigma_w,
$$
where $\pi(x)=a_1$. Put $\Delta=c_{H,x}(M)-c_G(M)$.

A current $n$ gives each edge a nonnegative integer multiplicity. Make the occurrences distinguishable. Add one stub at each mark, retaining the separate positions. The support $D$ consists of the ordinary occurrences with their endpoints and all marked vertices. A support is **feasible** if it is connected and has even degrees counting the stubs. The stubs do not join vertices. A cycle is negative if its sign product is $-1$. A connected support has a section through either prescribed site exactly when it contains no negative cycle, by transport along a spanning tree.

A feasible support containing a negative cycle is an obstruction. It is **critical** if no proper subset of its ordinary occurrences, keeping all marks and discarding isolated unmarked vertices, is an obstruction.

**Theorem 1.** In the interaction Taylor expansion
$$
                 \Delta=\sum_n D_n\prod_e J_e^{n_e}/n_e!,
$$
$D_n=0$ unless $n$ is an obstruction, and **$D_n>0$ on every critical obstruction**. This holds also for independent signs on distinguishable occurrences in the corresponding multilinear statement.

**Theorem 2.** There is an $\varepsilon>0$ such that for $0\le J_e\le\varepsilon$ independently, for all the lists and roots above,
$$
      \Delta\ \ge\ \tfrac12\sum_{n\ {\rm critical}}D_n
                         \prod_e J_e^{n_e}/n_e! .                  \tag{1}
$$
Equality with zero holds exactly when there is no obstruction on positive edges. In particular the comparison is strict on a connected double cover if all couplings are positive in this range. The comparison and strictness in the connected case pass to each fixed finite tower of double covers, with the range chosen for that tower.

If $J_e=j_et^{\lambda_e}$ with $j_e,\lambda_e>0$ and the cover connected, the first term in the difference has exponent
$$
      \mu=\min_{n\ {\rm obstruction}}\sum_e \lambda_e n_e
$$
and coefficient $\sum_{n:\,{\rm obstruction},\,\lambda\cdot n=\mu}
 D_n\prod_e j_e^{n_e}/n_e!>0$.

The two-point comparison at all couplings is [Watanabe's Theorem 6.7](https://arxiv.org/pdf/2612.02542). The four-point result here addresses Conjecture 12.5 and Remark 12.7 near zero coupling, with no assumption on distances between negative cycles. See [MinimalCumulants.md](MinimalCumulants.md) for the two **individual** leading terms at every even order on arbitrary finite covers. The first term of their difference can be later than both. [Mixtures.md](Mixtures.md) gives a common-direction fourth comparison without a smallness assumption.

## 2. A sign with one required vertex

For a feasible support $A$ with a nonempty even list $N$ write
$$
 W(A,N)=(-1)^{|N|/2-1}
 \kappa_0\big((\sigma_a)_{a\in N},\,(\sigma_u\sigma_v)_{uv\in E(A)}\big)
$$
at independent uniform spins. As in [MinimalCumulants.md, Section 2](MinimalCumulants.md), this is the signed coefficient with labelled occurrences. Independence and parity give zero for infeasible configurations. A feasible configuration minimal among all feasible subsets has $W>0$ by Theorem 2 there.

**Lemma 3.** Fix a vertex $v$ of $A$. If no proper feasible subset of $A$ with the same marks still contains $v$, then $W(A,N)\ge0$.

**Proof.** The case of a marked $v$ follows from ordinary minimality. Otherwise apply induction on the number of edges plus stubs. For two coincident stubs the cumulant at any coupling is one, so positive-order interaction coefficients are zero. For two specified stubs at a common vertex and at least four stubs in all, use the identity
$$
 c(w,w,L)=\sum_{I\sqcup J=L,\ |I|,|J|\ {\rm odd}} c(w,I)c(w,J)
$$
over ordered parts of the positions. It follows by differentiating the identity for the response of a spin to its own field, one minus the square of its mean. Each feasible allocation of the edges gives two supports sharing $w$. If one contains $v$, it is minimal subject to containing $v$, and the other is ordinarily minimal. Any replacement by a smaller feasible subset with the indicated property would contradict the hypothesis on $A$. This proves the sign by induction.

For distinct marks use the contractions of [MinimalCumulants.md, Section 3](MinimalCumulants.md) at vertices other than $v$. Contract a marked leaf onto its neighbour or suppress an unmarked vertex of degree two. In both cases the two variables meeting that spin must be in the same block of every nonzero moment partition, so the coefficient is preserved. The required vertex survives, and minimality with that requirement is inherited. A removable loop or an unmarked degree-two vertex other than $v$ joined twice to a single neighbour is impossible.

It remains to see why a contraction is always available if edges remain. Suppose every vertex other than $v$ has degree at least three. If $v$ does also, use the removable cycle lemma in [MinimalCumulants.md](MinimalCumulants.md). Otherwise $v$ has degree two. There is a cycle avoiding $v$, since after deleting $v$ all degrees are at least two except possibly a single vertex of degree at least one. A nonempty forest cannot have these degrees.

Among cycles avoiding $v$, delete the edges of one maximizing the size of the remaining component of $v$. If another component exists it is a tree, since deleting a cycle in it instead would preserve the first cycle and enlarge the component of $v$. The tree has at least two vertices by the degree assumption, and its leaves lie on the deleted cycle. Join two leaves by their tree path and close it with an arc of the cycle avoiding a fixed vertex on the cycle in the component of $v$. Deleting this new cycle preserves that component and joins it to the two leaves by the complementary arc. This is a contradiction. The chosen cycle is therefore removable, contradicting the required minimality. $\square$

## 3. Changing one connected component weight at a time

Work in a commutative ring with a separate square-zero variable $z_e$ for every labelled ordinary occurrence and $y_i$ for every stub. For instance the normalized partition for $H$ is
$$
 P_H=\mathbb E_0
  \exp\left(\sum_e z_e\sum_{f\mapsto e}\sigma_{f_-}\sigma_{f_+}
       +i\sum_j y_j S_{a_j}\right).
$$
Use the same convention for $X=G\sqcup G$. An occurrence contributes exactly one matched edge, a stub one site. The coefficient of the full monomial in $-\log P_H+\log P_X$ is $2D_n$ by the deck involution, multilinearity and $i^{2k}=(-1)^k$. Labelled coefficients correspond to the factorial convention of Theorem 1. We may restrict to critical $D$. Indeed infeasible supports give zero by independence or parity and supports with a section give zero by connectivity of each contributing lift.

For any subset of variables, its partition coefficient is zero unless degrees with stubs are even. Otherwise multiply the following weights over its nonempty connected components $C$, counting a vertex with stubs alone as a component. Let $s$ be its stub count and $\beta$ its ordinary cycle rank.
* For $s>0$ both models give $i^s 2^{\beta+s-1}$.
* For $s=0$ the weight in $X$ is $2^\beta$. In $H$ it is the same for positive total sign and zero for negative total sign.

Indeed choose a bit for the sheet at one end of each occurrence. The other sheet bit differs by its switch bit. Each stub supplies its own free bit. Requiring even degree on each site amounts to one binary equation per vertex. The ordinary incidence matrix has rank $|V(C)|-1$ by a spanning tree, and one stub raises the rank to $|V(C)|$. Without stubs the consistency condition is even total switch parity. This proves the rule.

Call a nonempty connected set $U$ of ordinary occurrences with even degrees and negative total sign a **negative component candidate**. This is a set of occurrences, so two candidates may have the same vertex set. Starting from $P_X$, activate the candidates one by one, setting their unmarked component weights to zero. The final polynomial is $P_H$. Intermediate polynomials factor on vertex-disjoint inputs by construction.

For an activation write $P$ for the current polynomial and $P_{-U}$ for its restriction deleting the vertices of $U$, including all incident occurrences and stubs. The change in the polynomial and its logarithm is
$$
 P_{\rm next}=P-2^{\beta(U)} z_U P_{-U},\qquad
 -\log P_{\rm next}+\log P
                 =2^{\beta(U)}z_U P_{-U}/P,\qquad z_U=\prod_{e\in U}z_e.
                                                                    \tag{2}
$$
In fact $U$ must be an entire unmarked component in any affected term, and $z_U^2=0$. Constant terms are one throughout. The question is the sign of the remaining coefficient of the quotient.

## 4. The order for two or four marks

Delete the **edges** of $U$ and keep all stubs. Drop unmarked isolated vertices. Every remaining component $T$ meets $V(U)$ since $D$ was connected. Each has even stub count and each has at least two stubs. Otherwise removing its edges would preserve feasibility, connectivity through $U$, and a negative cycle. Here and below negative total sign of an even subgraph guarantees a negative cycle by cycle decomposition.

Thus there is either one residual component or two components with two marks each. Fix one stub as anchor and call the number of ordinary edges in its component $r(U)$. Activate candidates in order of **increasing** $r(U)$, breaking ties arbitrarily. The anchor used for sorting can be any stub since the full coefficient uses all fibre sums.

If there is just one component, it contains no negative cycle by criticality. Its current polynomial is that of $X$. If there are two, write $T_1$ for the component of the anchor and $T_2$ for the other. At the step for $U$ the restrictions of $P$ to $T_1,T_2$ are respectively those of **$H$ and $X$**.

To verify this, let $V$ be any candidate edge-disjoint from $U$. It is contained in one of the two residual components. After deleting $V$ the residual graph must again split into two marked pairs, since it still contains $U$. If $V\subseteq T_1$, the component containing $U$ also contains all of $T_2$, hence neither mark of $T_1$. The new anchor component is contained in $T_1$ minus $V$. Thus $r(V)<r(U)$. If $V\subseteq T_2$, the new anchor component contains all of $T_1$ and $U$, so $r(V)>r(U)$. This proves the assertion, including for candidates sharing vertices with $U$.

In (2), $z_U$ permits setting its variables to zero in the quotient. Consequently the contribution of $U$ to the full coefficient is
$$
              2^{\beta(U)}\prod_T
       [z_{E(T)} y_{M(T)}]\ \frac{P_{B(T)-S_T}}{P_{B(T)}},
       \qquad S_T=V(T)\cap V(U),                                  \tag{3}
$$
where $B(T)$ is the indicated genuine double cover or trivial double of $T$, and deletion of $S_T$ removes both sites at each of its vertices.

## 5. Nonnegativity of each factor

Write the quotient in (3) as the exponential of $\log P_{B-S_T}-\log P_B$. A nonzero coefficient of the logarithmic difference must touch $S_T$ and have connected feasible projection, by the ordinary cumulant interpretation. A factor with at least one stub has a nonempty even list and its coefficient is a sum of $W$ over connected feasible placements touching the deleted fibres. The sign follows from the imaginary fields. A factor without stubs does not have this sign rule.

In a nonzero contribution to the stated coefficient of the exponential there can be **no factor without stubs**. Removing all such factors would preserve the marked pieces. Every remaining piece meets $U$, so restoring $U$ and all other residual components gives a smaller obstruction. This contradicts criticality.

For each placed marked piece choose one occupied site above $S_T$. The piece is minimal subject to retaining that site. A smaller feasible subset retaining it would again yield a smaller obstruction by projection and attachment to $U$, keeping all other pieces. Lemma 3 now gives a nonnegative coefficient for each piece. This proves nonnegativity in (3).

We will also use a sufficient condition for strict positivity of one factor. If the whole $T$ has a feasible connected placement in $B(T)$ which is ordinarily minimal in the lifted graph, the single logarithmic term gives a strictly positive contribution by [MinimalCumulants.md, Theorem 2](MinimalCumulants.md). Its support necessarily meets the deleted fibres. All other contributions are nonnegative.

## 6. A strictly positive step

Choose any candidate $U$, for example a negative cycle. If its residual support $T$ is connected, it is balanced as seen in Section 4. Take a minimal feasible subset $A$ of $T$ with all the marks. If $A=T$, the trivial double supplies an ordinarily minimal placement. Otherwise $A$ cannot meet $U$, since $A\cup U$ would be a smaller obstruction. The remaining edges $T\setminus A$ are even. Each of their nonempty components meets $A$ by connectivity, and at least one joins $A$ to $U$. Just that component together with $A$ and $U$ suffices for an obstruction. Criticality forces it to be all of $T\setminus A$. It has positive sign since $T$ is balanced. Absorb it into $U$. This gives another candidate whose residual support is $A$, with a strictly positive contribution to (3).

Now suppose there are two residual components. Each carries two stubs. Its support is minimal among feasible subsets that keep those two stubs and meet $V(U)$. Otherwise the smaller support, $U$ and the other component would contradict criticality.

Here is the structure of such a component $T$. Choose $v\in V(T)\cap V(U)$ and take an Euler trail between the two marks, closed if the marks coincide. If there are no edges use a trivial path. Cut the trail at a visit to $v$ and direct both pieces from their marks toward $v$. Each piece is simple, since a closed segment could be removed while keeping both paths connected to $v$. The common vertices of the two paths occur in the same order. For if $p,q$ occur in opposite order, one can follow the first path up to $p$ and then the second from $p$ to $v$, and follow the second up to $q$ and then the first from $q$ to $v$. The two omitted segments together are even and nonempty, a contradiction.

It follows that $T$ consists of a simple path $P$ between its marks, possibly a single vertex, followed from their first common vertex by a chain of simple cycles ending at $v$. Each cycle is formed by the two segments between consecutive common vertices. Consecutive cycles meet at one vertex, there are no other intersections, and the chain meets $P$ only at its start. This description also covers an empty chain.

Write $P_1,P_2$ and $L_1,L_2$ for the paths and chains. If the connected even set
$$
                          F=U\cup L_1\cup L_2
$$
has negative sign, use $F$ as the candidate. The two remaining marked paths each have a simple lift, hence both factors in (3) are positive.

If $F$ is positive, exactly one chain has negative sign, say $L_1$. Choose the sorting anchor to be a mark of $P_1$. Retain on this side the initial part $Q$ of $L_1$ through its **first negative cycle**, starting from $P_1$. Use the other edges of $F$ as candidate. They are connected, even and negative, since $Q$ is negative and each remaining terminal chain segment meets $U$. The two residual components are $P_1\cup Q$ and $P_2$, with actual cover $H$ on the first side by the sorting rule.

There is a simple lifted path using all of $P_1\cup Q$. Follow the first marked arm and take one arc of each positive cycle to the final negative cycle. Traverse that cycle once, reaching the opposite site over its starting vertex. Return by the other arcs of the positive cycles, and follow the second marked arm. A positive cycle has identical transport on its two arcs, so each shared vertex on the return uses the other site. The disjointness just proved rules out all other repetitions. Even if $P_1$ is a single vertex, its two stubs have distinct sites. This lifted path is ordinarily minimal. The second side has its simple path as before. Thus (3) is strictly positive for this choice of order and candidate.

The sum in (2) is independent of the sorting anchor. All steps in the chosen order are nonnegative, and one is strictly positive. This proves Theorem 1. $\square$

## 7. Uniformity in independent couplings

By the cotree test of [MinimalCumulants.md, Section 5](MinimalCumulants.md), each critical current has at most $2|V(G)|-1$ occurrences. Indeed for a spanning tree of its support some edge violates the transported sites. Outside the tree and that edge there can be no cycle, since deleting it would preserve the violation. Hence the set of critical currents is finite.

Every nonzero monomial of the gap is divisible by a critical monomial. Assign it to one such divisor, assigning each critical monomial to itself. In a small polydisc of absolute convergence this gives
$$
               \Delta=\sum_{n\ {\rm critical}}
        \left(\prod_e J_e^{n_e}/n_e!\right) f_n(J),\qquad
                             f_n(0)=D_n>0.
$$
The finitely many remaining series are continuous and at least half their constant terms on a sufficiently small nonnegative box. This proves (1). A section on the positive component containing all marks gives equality, as does separation of the marks among components. Conversely if that component contains a negative cycle, take a feasible support there by joining pairs of marks and doubling connecting paths. Attach the cycle and a doubled path to it if needed. This is an obstruction, so (1) is strict. For a fixed graph take the minimum range over the finitely many lists, roots and double covers. The cost statement follows by positive costs and absolute convergence.

For a tower, expand the free fibre sums one level at a time. At a step, apply the rooted comparison on each list of sites at the preceding level, with the root fixed. The sum of the resulting base terms is the preceding rooted expression by multilinearity. Use the minimum of the finitely many ranges. Lists in different components have zero cumulant. In the connected nontrivial case at least one step within the root component is a connected double, and positive couplings give strictness. $\square$

## 8. Checks and limitations

[CriticalDoubleCheck.py](CriticalDoubleCheck.py) computes the logarithmic increments by moment inversion with component weights. It checks them against an independent rooted computation by binary elimination on the lifted site incidences. It also uses direct Walsh multiplication for the smaller instances. The [output](CriticalDoubleCheck.log) covers 275 critical instances. On three successive negative pairs of parallel edges with doubled marks at the ends, the sorted increments in rooted units are $(0,16,0,0)$. Starting with the two end pairs gives $(0,-16)$ in the first two steps. Thus a change of order can spoil termwise positivity.

[CriticalDouble.lean](CriticalDouble.lean) verifies the square-zero update algebra, the order inequalities given the graph size bounds, the sign of the remaining segment and the telescoping positive sum. The [compiler log](CriticalDouble.log) and [kernel replay](CriticalDouble.replay) record the checks. The graph arguments and the analytic conclusion are outside the Lean formalization.

This proof uses the fact that at most two marked components can remain. It gives no sign for every noncritical interaction coefficient or for the mixed fourth cumulant gap at arbitrarily large coupling.
