# Comparing two copies along a branch of an Ising cover

*Research manuscript · 30 December 2026 · Preliminary*

We prove the rooted moment and signed cumulant comparisons at every vertex of **every regular finite cover of a cactus**, with no bound on the degree of the cover or the number, sizes or nesting depth of the cycles. A local version allows some nonregular covers and more general blocks. The proof uses two copies of a network coupled at corresponding vertices. A difference of two correlations records propagation through those copies.

## 1. Main result

Take a finite connected loopless graph $G$ with finite positive ferromagnetic Ising couplings. Let $\pi:H\to G$ be a finite cover with pulled-back couplings and let $x$ lie over $b$. Use $m_v=\langle\sigma_v\rangle$. Write $\succeq$ for coefficientwise order, including constant terms.

**Theorem 1.** If $G$ is a cactus and the deck group acts transitively on each fibre, then
$$
 \begin{aligned}
      g_{H,x}:=m_{H,x}/\tanh h &\succeq m_{G,b}/\tanh h=:g_{G,b},
            && w=\operatorname{sech}^2 h\ \text{at }0,\\
     -i m_{H,x}(i\pi^*y)&\succeq-i m_{G,b}(iy),
            && y\ \text{at }0.
 \end{aligned}                                                       \tag{1}
$$
The first line permits arbitrary nonnegative integer field multiples $n_vh$ pulled back from $G$. The second permits independent angular variables at the base sites. We include cycles of length two formed by parallel edges. A cactus has only bridges and cycles as blocks.

In common field $n_v=1$, the first gap is strictly positive at **every** degree starting at $r$, where $r$ is the least number of vertices of a connected subgraph containing $b$ with no section through $x$. A section is a consistent choice of one lift of every vertex, respecting every edge matching and choosing $x$ at $b$. The gap vanishes at every degree below $r$, with $r=\infty$ if there is no obstruction.

These are [Watanabe's Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542) on the indicated class, with repeated marks as in Remark 12.7. The partition-ratio assertion for **all** finite covers of cacti was obtained separately in [CycleRatio.md](CycleRatio.md). A partition-ratio sign does not by itself yield (1).

We use $g$ for the indicated normalization of the magnetization in either line of (1), $C_{uv}=\langle\sigma_u\sigma_v\rangle$ and $\chi_{uv}=C_{uv}-m_um_v$. In both expansions $g$, $\chi$ and $1-C$ have nonnegative coefficients. Increasing couplings can only increase $g$ coefficientwise. A ratio of partitions before and after increasing couplings has nonnegative coefficients when the field inventory is kept the same. These facts follow from [HighField.md, Theorem 1 and Section 3a](HighField.md) and [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542), as detailed in [StarGroups.md, Section 2](StarGroups.md). In particular one can split a vertex into two vertices with its field divided between them, or release a zero-field attachment, to obtain a lower bound. Use a tying edge of coupling tending to infinity in the unsplit graph and cancel the common agreement weight. Normalized coefficients converge by finite summation with nonzero limiting constant denominator.

## 2. Two copies with symmetric boundary weights

Let $D$ be a finite network, called the spine. Take two copies, giving spins $\sigma_i,\tau_i$ at site $i$. For each $i$ take an arbitrary ferromagnetic graph $B_i$ with two distinct sites. Identify those sites with the two copies of $i$. Allow disconnected $B_i$. All $B_i$ are mutually disjoint before identification, with the fields at the sites included in $B_i$. Spine edges are the same in both copies. Call the resulting graph $Y$.

The sole symmetry hypothesis is equality of the two single-site magnetizations in each isolated $B_i$ under the fields used in the series. Equivalently its unnormalized boundary matrix $T_i$ satisfies $T_i(+,-)=T_i(-,+)$, since the difference of the two magnetizations is twice the difference of those entries divided by $Z_{B_i}$. Hence the spin law on the two spines after summing out the other spins is invariant under simultaneous interchange. No automorphism exchanging both sites within every $B_i$ is required.

**Lemma 2.** For arbitrary sites $a,b$, including $a=b$,
$$
         \langle\sigma_a\sigma_b\rangle_Y-
               \langle\sigma_a\tau_b\rangle_Y\succeq0 .              \tag{2}
$$

**Proof.** Set $p_i=(\sigma_i+\tau_i)/2$, $q_i=(\sigma_i-\tau_i)/2$. By exchange symmetry (2) is $2\langle q_a q_b\rangle_Y$. Expand only the $q$ terms of
$$
        \prod_{ij\in E(D)}\exp(2J_{ij}(p_i p_j+q_i q_j)).
$$
Keep the occupied component of $a$, including it even if isolated. At a selected vertex $q_i=\pm1$ and $p_i=0$. Either sign contributes the same weight
$$
              T_i(+,-)=Z_{B_i}(1-C_{B_i})/4,                       \tag{3}
$$
where $C_{B_i}$ refers to the two sites. Parity requires $b$ to be in the component, since otherwise the sum of degrees there would be odd. Each surviving assignment of edge multiplicities has odd-degree set $\{a\}\mathbin{\triangle}\{b\}$. Sum the selected signs. Crossing spine edges contribute one, and all unrestricted factors resum to the spin sum without the selected pairs. Thus the left side of (2) equals
$$
 \sum_{U\supseteq\{a,b\}} 2^{|U|+1}
   \left(\sum_{n}\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}\right)
   \frac{Z_{Y[U^c]}\prod_{i\in U}Z_{B_i}}{Z_Y}
   \prod_{i\in U}\frac{1-C_{B_i}}{4}.                              \tag{4}
$$
Here $n$ ranges over the specified parities with connected support spanning $U$. The graph $Y[U^c]$ retains the two spines over $U^c$ and all their attached graphs. The ratio cuts just the spine edges incident to $U$ on both copies, retaining every field. This proves the sign. $\square$

If one common field unit is placed at each of the two sites of $B_i$, with all other vertices also in common field, $1-C_{B_i}$ has a strictly positive coefficient at degree one. This follows from a single minus spin at either site and $e^{-2h}=w/4+O(w^2)$. If instead the sites are two isolated zero-field spins, $1-C_{B_i}=1$. In particular a simple spine path from $a$ to $b$ with the latter type at its endpoints and the former type at its $k$ internal sites contributes strictly at degree $k$ in (4). Put multiplicity one along the path.

## 3. Switching two terminal identifications

Take two distinct vertices $l,r$ of the spine, each with two isolated zero-field spins as its $B_i$. Write $d=\langle\sigma_l\sigma_r\rangle_Y$, $c=\langle\sigma_l\tau_r\rangle_Y$. Compare the two ways of making a new root by identifying sites. In the first graph identify $l$ of the first copy with $r$ of the first copy. In the second identify it with $r$ of the second copy. Leave the other two terminals free.

The normalized magnetization at the identified site is obtained by conditioning on agreement. The $r$ sites have equal means in $Y$, so the second value minus the first is
$$
                    \frac{(g_l+g_r)(d-c)}{(1+d)(1+c)}\succeq0.      \tag{5}
$$
In this formula $g_l,g_r$ are the values in the first copy in $Y$. Both reciprocals have nonnegative coefficients by the tying-edge comparison or by expansion using $1-C$. Apply Lemma 2. After the first identification one may remove all spine edges of the second copy to give a further lower bound. Now each $B_i$ touches the surviving spine in just one site.

For common field on the real vertices, suppose $l$ and $r$ each have at least one incident edge, all their neighbours in the spine are real vertices, and all real vertices and auxiliary graphs away from the terminals carry common field. Then $g_l+g_r$ has positive constant term. Also $1/(1+c)$ has strictly positive coefficients at every degree. Indeed conditioned on all the real spins, the two terminals used in $c$ are independent and each has mean equal to the hyperbolic tangent of its weighted neighbour sum. At the all-plus configuration both means are positive. A single minus spin at any one neighbour strictly reduces the product, since the two neighbour lists are disjoint. Other single flips do not increase it. Thus $[w]c<0$, and expansion of the reciprocal proves the assertion. A path as in Section 2 therefore gives a strictly positive gap in (5) at every degree starting at $k$.

## 4. Local version and induction

Root the block decomposition of $G$ at $b$. Enter each block $B$ at the vertex $o$ closest to the root in the block tree. Its **branch** consists of $B$ together with everything below it. Give $o$ zero field in this branch. At other vertices of $B$ include the original fields once. Child branches meet the block at their own zero-field entrance vertices.

**Theorem 3.** For the specified root, (1) and the same strictness statement hold under the following two hypotheses.

* For each block $B$, the restriction over $B-o$ is trivial. Label its copies. The edges from $o$ into $B$ use at most two distinct bijections from the fibre over $o$ to these copies. In particular a bridge qualifies.
* For any child branch of any such block, consider the restricted cover of the child branch, with zero field at its entrance fibre. Two lifts of the entrance in the **same connected component** have equal magnetizations there, for the fields in question.

The second condition is needed only for branches used to compare a pair of distinct copies in their parent block. One can ask for it separately in the two expansions.

A deck group transitive on fibres preserves every restricted cover and makes the second property automatic. Every block of a cactus satisfies the first condition for every root since removing the entrance of a cycle leaves a path. Thus Theorem 3 implies Theorem 1. The criterion also works for arbitrary covers of a cactus at a root where each direct child branch of each cycle contains at most one further cycle in total. In fact a connected component over a unicyclic graph is a periodic repetition of the cycle with identical trees attached, so all lifts of the entrance there are equivalent. The permutations of different cycles need not generate a regular action.

**Gluing rule.** In either expansion let $z=\tanh^2 h$ or $-1$, respectively. For any graph $P$ with a site $v$ and a marked site $u$, write $p=g_{P,u},q=g_{P,v}$. Identifying a rooted branch with $P$ at $v$ adds its field at the point of identification. Replacing a branch with normalized root value $f$ by another with value $f'$ changes the value at $u$ by
$$
           \frac{(f'-f)\chi_{P;uv}}{(1+zq f')(1+zq f)}.              \tag{6}
$$
See [BundleTrees.md, Section 3](BundleTrees.md). Both reciprocals have nonnegative coefficients. In particular, an inequality between two branch values passes through arbitrary surroundings if each branch meets them at just one site.

**Proof of the weak inequalities.** We induct from the leaves, comparing at an individual lift of the entrance $o$ of a branch. For the moment all lifts of $o$ in that branch have zero field. If all edges at the chosen lift go to one copy of $B-o$, keep that copy, the chosen entrance and its edges, and the entire lifted child branches. Delete all other block edges. At every unused lift of a vertex of $B-o$, separate the child branches from each other and from the local field by releasing their zero-field entrances. Each child branch now touches the retained block at a single vertex. The inductive comparison and (6) apply one child at a time. This covers the leaf case as well.

Otherwise the two groups of edges lead to different copies. Split $o$ into $l,r$ in the base block, one terminal for each group, giving the spine $D$. Retain the two copies reached at the chosen entrance. Make just the identification of $l$ on copy one with $r$ on copy two. The other two terminals are free. This graph with all the child covers retained gives a lower bound. Indeed, at every other lift of $o$ release the identification between its two groups. The bijection assumption guarantees a complete terminal for each group on each copy. Delete the block edges on unused copies. At every lift over $B-o$ outside the two retained copies, again separate the child branches at zero-field entrances. Retain each entire child cover with zero field at all its entrances. Include the common site weights at the two retained lifts. Parts that no longer meet the two chosen copies can be discarded.

At an internal site $i$ of $D$ the two lifts of $i$ are joined to the restricted covers of the child branches there. In a given child cover they may belong to different components. In that case each component meets the retained graph at a single site, so use the induction hypothesis and (6) to replace the two by independent copies of the base child branch. If they belong to one component, keep it. By the second hypothesis its two-site matrix is symmetric. Multiplying the resulting boundary matrices and the equal site field weights gives precisely a symmetric $B_i$ of Section 2. Here each vertex field is included only once. The $B_i$ are disjoint across different $i$.

Apply (5) and remove the other spine edges as there. At the now unused sites of the discarded spine, separate the child branches from each other and from the local field by releasing their zero-field entrances. At each site of the surviving copy, a retained child component now meets it only once. Its normalized root value dominates the corresponding base value by induction. Replace all these components by their base versions using (6). The result is exactly the original base branch. This proves the induction. At $b$ glue the branches to a single spin with the original field. For a lower bound in the cover split the other lifts of $b$ into independent zero-field entrances, detaching their original fields as separate spins. At the chosen lift the branches now meet only there. Apply (6) once for each branch. $\square$

## 5. Strictness

In common field count the size of an obstruction in a branch excluding its zero-field entrance. We show by the same induction that such an obstruction of size $s$ gives a gap strictly positive at every degree from $s$ on at that entrance. We need only the lower bound. Vanishing before the first obstruction in the full graph is [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses).

In (6) a simple path in $P$ from $u$ to $v$ with $k$ common-field sites and the rest zero-field gives a strictly positive coefficient at degree $k$ in $\chi_{P;uv}$. Use the connected-current expansion of [HighField.md, (4) and Section 3a](HighField.md), with one unit of multiplicity along the path and none elsewhere. This includes a singleton when $u=v$. The reciprocal factors in (6) have positive constant terms.

Consider the part of a connected obstruction in its first block $B$, retaining the entrance. It is connected since every descendant part meets $B$ at just one site. There are two possibilities.

1. The part in $B$ is itself obstructed. The two groups must then reach different copies. In some connected portion off $o$ there are contacts from both groups, since otherwise a section is obtained by following the one chosen copy in each such portion. Joining these contacts gives an $l$ to $r$ path in the split spine with $k\le s$ internal sites. Sections 2 and 3 give the required strictness from $k$. All branch replacements used in making symmetric boundary matrices keep a common field at each real site of each pair. The free terminals have zero field.
2. The part in $B$ admits a section. Some child part through a vertex $v$ must obstruct a section through the forced lift there, or the sections could be combined. Take a simple path in the block part from $o$ to $v$. Let $k$ count its vertices excluding $o$. If the child obstruction has size $s'$ excluding $v$, then $k+s'\le s$. A single retained copy contains the path whenever the first step has only one target. In the two-copy case choose the copy containing that path for the same-copy identification in (5). Either choice is possible by exchange symmetry. If the child at $v$ is replaced before (5) because its two contacts are in different components, the original crossed graph already contains the path from its identified terminal to that contact. If it is replaced after (5), the retained copy contains it. In each case use the child gap from $s'$ and the path in (6) to obtain strictness from $k+s'$.

All intermediate differences have nonnegative coefficients. At the original root $b$ an obstruction must occur in one of its branches. Formula (6) with $u=v=b$ adds one common-field site to the count. This proves the strictness assertions. $\square$

## 6. Checks and scope

[PairedBranches.lean](PairedBranches.lean) verifies the two-site symmetry algebra, the paired product, the parity sum, the numerator in (5) and its coefficient-cone implication. See the [compiler report](PairedBranches.log) and [kernel replay](PairedBranches.replay). The graph arguments and analytic inputs are not formalized.

[PairedBranchesCheck.py](PairedBranchesCheck.py) checks (4) as a polynomial identity by separate spin and occupied-component calculations in 136 cases. It also checks 1,848 high-field coefficients and 10,116 mixed signed cumulants over 66 marked lifts, including a nonregular example. See the [output](PairedBranchesCheck.log).

A tempting alternative induction would lengthen a cycle one site at a time. Its intermediate comparison can fail. Take sites $0,1,2,3$ and a leaf at $2$ with $e^{2J}=8$ on the leaf edge. Attach links of $e^{2J}=2$ first as four loops, then as the cycle $(0,2,3)$ with a loop at $1$, then as $(0,1,2,3)$. In common field the second-order coefficient of $g_0$ increases by $27/128$ from the first to the last graph but **decreases** by $21/1024$ in the last step. These exact numbers follow from the spin sums in the program. They concern an intermediate operation, not a violation of (1).

If two lifts in a connected child cover have different magnetizations, the opposite assignments in (3) can have different weights. The unrestricted cover comparison is left open here.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
