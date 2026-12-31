# Open chains and a depth bound for arbitrary cactus covers

*Research manuscript · 30 December 2026 · Preliminary*

The number of sheets in a cover can be much larger than the number of lifts needed in a comparison at a particular vertex. We track the latter number. A permutation cycle can have **any** length if even one of its joints is unused. This removes the restriction on the degrees of covers for a class of cacti defined by the base graph alone.

## 1. Result

Use a finite connected cactus $G$ with finite positive ferromagnetic Ising couplings. Bridges and simple cycles are its blocks. We allow two-edge cycles made of parallel edges. Let $H\to G$ be any finite cover with pulled-back couplings and fields. Fix $x$ over $b$.

Root the incidence tree of vertices and blocks at $b$. The **cycle depth** of a block is the number of cycle blocks on the path to it, counting itself when it is a cycle. Bridges do not count. In particular, many cycles at a common vertex may all have depth one.

**Theorem 1.** If every cycle has depth at most three, then for every lift $x$ over the specified root,
$$
       g_{H,x}\succeq g_{G,b}                                      \tag{1}
$$
in each of the following coefficient orders.

* With fields $n_v h$ for arbitrary nonnegative integers $n_v$, put $g=m/\tanh h$ and expand at $w=\operatorname{sech}^2h=0$.
* With imaginary fields $iy_v$, put $g=-i m$ and expand in independent $y_v$ at the origin.

Here $m$ denotes the spin mean. This gives the corresponding cases of [Watanabe's Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542). In particular the comparisons hold at **every vertex of every finite cover** when no simple path in the incidence tree goes through more than three cycle blocks. There is no bound on the total number of cycles, the branching at a vertex or the degree of the cover. Regularity is not assumed.

For common field $n_v=1$ and positive couplings the coefficient gap is positive exactly at degrees at least the first obstruction size. This size is the minimum number of vertices in a connected subgraph containing $b$ which admits no consistent section through $x$. It is infinite if there is no such subgraph.

A more general criterion in Section 3 applies at arbitrary depth. For instance, at a cycle of depth $j$ it suffices that no permutation cycle there has length in the interval
$$
                          [\,6,\ 2^{j-1}\,].                        \tag{2}
$$
The interval is empty through depth three. The actual test uses the set of lifts and can also succeed when this interval contains a period.

## 2. The local open-chain comparison

Let $O$ be an arbitrary exterior graph with distinct sites $u_1,\ldots,u_s$. Let $D$ be a two-terminal network with distinct zero-field terminals and identical data on all copies. Use $s+1$ copies in the following two graphs.

* Start with a loop at each $u_i$ and one detached copy with free terminals. Each loop means identifying both ends of a copy at the indicated site.
* Finish with a free left end, the $s$ successive contacts $u_1,\ldots,u_s$, and a free right end. Each gap is one copy of $D$ oriented from left to right. The two free ends are distinct zero-field spins.

**Lemma 2.** Every $g_x$ for $x\in O$ can only increase from start to finish. For every internal vertex of $D$ the sum of $g$ over its $s+1$ copies can only increase as well. The initial partition divided by the final one is coefficientwise at least one. These assertions hold in both orders of Theorem 1.

Write $T_{ij}=Z_D(l=i,r=j)$, with $i,j$ spin signs. Put $\Sigma=Z_D$, $\delta=\det T$, $R_i=\sum_jT_{ij}$ and $C_j=\sum_iT_{ij}$. Write $d_i=T_{ii}$. We use the moves of [CycleRatio.md, Section 3](CycleRatio.md). First open the loop at $u_1$ with the detached copy. Then extend the chain one site at a time. The relevant differences for fixed spins are
$$
 \begin{aligned}
      \Sigma d_i-C_i R_i&=\delta,\\
      R_i d_j-T_{ij}R_j&=\delta\,\mathbf1_{i\ne j},\\
      d_i C_j-C_iT_{ij}&=\delta\,\mathbf1_{i\ne j}.                \tag{3}
 \end{aligned}
$$
The last identity allows extension to the left. Direct expansion proves all three.

**Proof of the signs.** In a single move denote the earlier and later graphs by $X,Y$ and the unchanged exterior by $E$. Write $Z$ for raw partitions. In (3) take $D_E=1$ for opening and $D_E=(1-\langle\sigma_i\sigma_j\rangle_E)/2$ for extension, where the subscripts now designate the two sites. Then
$$
                            Z_X-Z_Y=\delta Z_E D_E .              \tag{4}
$$
The determinant is a nonnegative combination of squared partitions
$\delta=\sum_U c_U Z_{D-U}^2$ with field-independent coefficients. Each $U$ contains both terminals. See [Reconnection.md, (2)](Reconnection.md) for the connected-current expansion. It is valid with imaginary as well as real fields.

For either allowed mark let $g_A$ denote the normalized single insertion in $A$ or the sum of the corresponding internal insertions, taking zero at a discarded site. Set $E_U=E\sqcup(D-U)\sqcup(D-U)$. In (4) insert that mark in all factors by differentiating the appropriate field. In the angular case differentiate first in the actual spin field and divide by $i$. Subtracting the marked equation from (4) times $g_X$ gives
$$
    g_Y-g_X=\sum_U c_U\frac{Z_{E_U}}{Z_Y}
           \big[(g_X-g_{E_U})D_E+L_E\big].                        \tag{5}
$$
Here $L_E=0$ for opening and $L_E=\tfrac12\partial_{J_{ij}}g_E$ on extension, using an extra edge at zero coupling.

For each term one obtains $E_U$ by cuts and deletions in either $X$ or $Y$. The two changed copies lose the same internal fields. All exterior fields remain, even at the contacts. In high field the loss of $2a$ field units in the raw ratio gives a factor $(w/4)^a$ in addition to normalized cutting ratios and positive constants. In the angular order deleting isolated spins gives secant factors. All factors in (5) have nonnegative coefficients by [HighField.md, Theorem 1 and Section 3a](HighField.md) and [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542), as explained in [StarGroups.md](StarGroups.md). The same ratios give the partition sign by (4). Sum the marked comparisons and multiply the partition ratios over the moves. $\square$

Only the exterior assertion is needed below. An internal sum has to include the detached network on the initial side.

## 3. A test using the individual lifts

Mark the single lift $x$ active at $b$. Traverse the base incidence tree away from $b$. Every block has an entrance $o$ and a set $S$ of active lifts there.

* On a bridge, propagate $S$ by its matching.
* On a cycle, choose an orientation beginning at $o$. The lift of one full turn is a permutation $\pi$ of the entrance fibre. Each $i$ in that fibre starts a copy of the path obtained by splitting $o$, ending at $\pi(i)$. Retain copies starting in
  $$
                          A=S\cup\pi^{-1}(S).                      \tag{6}
  $$
  At every internal vertex of the base path, declare the vertices of these copies active. All child blocks there use this same set.

Both rules refer to actual lifted vertices, independently of any choice of labels. Reversing the orientation selects the same lifted paths.

**Theorem 3.** The conclusions of Theorem 1 hold for the specified $x$ if, at every cycle, each orbit of $\pi$ **contained in $S$** has size at most five. Orbits meeting $S$ in a proper subset can have any length.

**Proof.** First make a smaller graph upstairs. At inactive vertices separate incident blocks and fields as needed, by releasing identifications of zero-field terminals. On an inactive lift of a cycle entrance, separate the end of the incoming path from the start of the outgoing path as well. Discard the paths and bridge edges that were not retained. All inactive fields may be kept on isolated spins. This can only decrease $g_x$ by coupling monotonicity. For the release operation, introduce a tying edge and let its coupling tend to infinity, cancelling the agreement weight. The resulting normalized coefficients converge by finite spin summation. It is important that the two free ends at a single omitted joint are separated, even if both incident paths were retained.

Work back from the leaves. After the child blocks have been treated, every retained path of the present block consists of the same two-terminal network $D$. It includes copies of the straightened descendants at its internal vertices. The endpoints carry none of the entrance fields, which belong to the exterior. The root mark stays in this exterior. A retained bridge simply gives one base branch at each active entrance.

On a cycle, consider one orbit of $\pi$.

1. If the orbit lies in $S$, the hypothesis makes its size at most five. Replace the ring by loops using [FourPorts.md](FourPorts.md) and [RingSplitting.md, Theorem 2](RingSplitting.md). Size one already is a loop.
2. If the orbit meets $S$ in a nonempty proper subset, its active sites break into maximal consecutive runs. A run of length $s$ uses precisely $s+1$ retained paths. Its first path enters from a free end and its last exits to a free end. Consecutive runs separated by one inactive position have distinct free ends because of the initial split. Apply Lemma 2 to replace the open chain by $s$ loops and a detached copy. The detached copy does not affect the marked magnetization.
3. An orbit disjoint from $S$ has no retained path.

These replacements can only decrease $g_x$. In each step the exterior may include every other branch still to be processed. At the end each active vertex has one ordinary base branch for each child block. The component of $x$ is a copy of the base, giving (1).

For the numerical bound, if $a=|S|$ and $b'=|S\cap\pi^{-1}(S)|$, then $|A|=2a-b'\le2a$. Along a single branch only cycles cause growth. At depth $j$ there are at most $2^{j-1}$ active entrance sites. A full orbit cannot exceed this size. This proves the sufficiency of (2) and the weak assertion of Theorem 1. $\square$

## 4. Exact start of the strict inequality

We give the common-field argument for Theorem 3, which includes Theorem 1. Vanishing before the first obstruction size follows from [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). Suppose this size is finite. In a cactus choose a shortest witness consisting of a simple path of length $d$ from $b$ to the entrance $o$ of a cycle of length $c$, followed by the cycle. Its size is $d+c$. Indeed a section propagates along bridges and across cycles until a traversal returns to a different lift. In any obstruction, choose a first such conflict, shortening the route within the obstruction to a simple path. The path need not use complete preceding cycles. An earlier cycle on the route may itself move its lift but be longer than the chosen witness.

The proof works for these routes too. The lifted witness path survives the initial cuts. At every preceding cycle the path takes one of the two arcs from its entrance, and both incident paths are retained at that lift. Thus the selected lift of $o$ is active. At the stage when its cycle is treated, the simple path of length $d$ still lies in the exterior $O$ of that cycle. Choose this orbit before any other orbit of the same block.

If the orbit is full, the one-selected-port strict term of [FourPorts.md, Section 6](FourPorts.md) applies, including length five by [RingSplitting.md](RingSplitting.md). The component there is the lifted path, meeting the orbit only at its end. Unused free terminals in the exterior of this calculation are zero-field leaves and can be dropped, contributing constants. All other real sites have common field.

If the orbit is partial, consider the run containing the selected lift. In reversing the comparison of Lemma 2 one may open the initial loop **at any chosen site of the run** and extend to the left and right until the run is complete. Start the forward comparison at the selected lift. All the other loops in that run are part of the unchanged graph $E$ at this step. The detached copy has no exterior mark. With $X$ the initial graph and $Y$ the opened graph, (4) gives exactly
$$
     g_{Y,x}-g_{X,x}
       =\frac{\delta}{\Sigma^2}
        \frac{\Sigma^2 Z_E}{Z_Y}\,(g_{X,x}-g_{E,x}).               \tag{7}
$$
The following three facts give strictness.

* $4\delta/\Sigma^2$ is the terminal covariance in $D$. Its connected-current expansion has a positive coefficient at degree $c-1$. Take the split cycle path with unit multiplicities. The internal path has $c-1$ field units and the terminals have none.
* $\Sigma^2 Z_E/Z_Y$ has positive coefficients at all degrees. After dropping the unused free leaves this ratio cuts a positive edge between the entrance and a real neighbour on an arm. Use [HighField.md, Theorem 1](HighField.md).
* Let $f$ be the value at the zero-field entrance of the loop. By the single-contact rule,
  $$
            g_{X,x}-g_{E,x}
          =\frac{f\,\chi_{E;xo}}{1+(1-w) f g_{E,o}} .
  $$
  Here $o$ designates the selected lift. The factor $f$ and the reciprocal have positive constant terms. The covariance has a positive coefficient at degree $d+1$ by taking the lifted path, including its two ends, in the current expansion. For $d=0$ use the singleton.

Thus (7) is strictly positive at every degree from $d+c$ on. All other comparisons have the weak sign. This proves the stated threshold. $\square$

## 5. Six sheets on a chain of triangles

Take three triangles on successive joints $a_0,\ldots,a_3$, with one private site $b_j$ between $a_{j-1}$ and $a_j$ in the $j$th triangle. Give the edges $a_{j-1}a_j$, $a_j b_j$, $b_j a_{j-1}$ weights $e^{2J}=2,3,5$, respectively. Use six sheets. Only $b_j a_{j-1}$ has nonidentity matching, with permutations in cycle notation
$$
           (0\,1\,2\,3\,4\,5),\qquad
           (0\,2\,4\,1\,5\,3),\qquad
           (0\,4\,3\,5\,2\,1).
$$
The first is transitive and the second does not commute with it. Any deck action on the entrance fibre must commute with both. The centralizer of the first cycle is its cyclic group, so the common centralizer is a proper subgroup of that group and is intransitive. The connected cover is nonregular.

At lift $0$ of $a_0$ the entrance sizes are $1,2,4$. No six-cycle is full at its entrance. All six lifts of that root pass the test. If one appends a fourth triangle with the first permutation, a full six-cycle occurs at the last stage for lifts $0,3,5$. The test is then inconclusive for those lifts. This is a limitation of the sufficient condition.

[OpenChainsCheck.py](OpenChainsCheck.py) computes the common-field example by eliminating the private spins and summing over one fibre at a time. Its [output](OpenChainsCheck.log) gives six gaps starting at degree three and positive through degree 20. It also checks local open-chain steps, including internal sums, and mixed angular coefficients.

[OpenChains.lean](OpenChains.lean) imports [FourPorts.lean](FourPorts.lean). It checks (3), the abstract marked subtraction and sign implication, telescoping, and the arithmetic of the contact bounds. See the [compiler log](OpenChains.log) and [kernel replay](OpenChains.replay). The graph argument and analytic sign inputs are not formalized end to end.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
