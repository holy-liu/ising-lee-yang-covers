# Rooted Ising comparisons on trees of networks joined by parallel edges

*Research manuscript · 30 December 2026 · Preliminary*

A star with zero field at its centre inherits a coefficientwise lower bound from its neighbours, even if they are dependent. This gives two all-orders comparisons at **every lift** over an arbitrary tree whose edges have been replaced by bundles of parallel edges with unrelated matchings. The vertices of the tree may also be replaced by arbitrary networks with trivial restricted covers. The proof works one edge at a time.

## 1. Statement

Take a finite tree $T$. At each node put a nonempty finite connected loopless network. The networks are vertex-disjoint. For each edge of $T$ choose one vertex of each of its two endpoint networks and join the chosen pair by one or more parallel edges. Different tree edges can use different attachment sites. The resulting graph is $G$. Take positive finite ferromagnetic Ising couplings.

Let $\pi:H\to G$ be any finite cover with pulled-back couplings which is trivial on each network. The parallel edges may carry arbitrary permutations. This includes **every cover of a loopless multigraph whose underlying simple graph is a tree**.

**Theorem 1.** At any lift $x$ of any $b$, the rooted magnetizations satisfy both of the following.

* With fields $n_v h$ for nonnegative integers $n_v$ and their pullbacks, at $w=\operatorname{sech}^2 h=0$,
  $$
                       m_{H,x}/\tanh h \succeq m_{G,b}/\tanh h .      \tag{1}
  $$
* At $y=0$, with independent angular variables on $G$,
  $$
                         -i m_{H,x}(i\pi^*y)\succeq-i m_{G,b}(iy).   \tag{2}
  $$

The inequalities are coefficientwise. In common field $n_v=1$, the gap in (1) is strictly positive at **every** degree at or above the smallest number of vertices in a connected obstruction through $x$ and zero below that degree. An obstruction is a connected subgraph containing $b$ on which there is no edge-respecting choice of one lift per vertex taking $b$ to $x$. If there is none the gap is identically zero.

These give [Watanabe's Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542) on the stated family. The angular series allows repeated labels as in Remark 12.7. The graph may contain many disjoint cycles with nontrivial transport. In general there is no vertex whose deletion trivializes the cover.

## 2. A zero-field centre with dependent neighbours

Write $g$ for the normalized magnetization in either (1) or (2), $m$ for the actual spin expectation, $C_{uv}=\langle\sigma_u\sigma_v\rangle$ and $\chi_{uv}=C_{uv}-m_um_v$. We use the following ordinary Ising facts.

* The series $g,\chi$ have nonnegative coefficients, and $g$ is coefficientwise nondecreasing under addition of ferromagnetic couplings.
* All positive-degree coefficients of $C_{uv}$ are nonpositive.

For (1) see [HighField.md, Theorem 1 and Section 3a](HighField.md). For (2) see [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). Indeed $\chi_{uv}=\partial_{y_v}(-i m_u)$ before any identification of variables, and $C_{uv}$ is a coupling derivative of $\log Z(iy)$. One can introduce an edge with zero initial coupling. For $u=v$ use $C_{uu}=1$.

**Lemma 2.** In a network $Y$ choose vertices $v_j$ with possible repetitions. Suppose $g_{Y,v_j}\succeq f\succeq0$ for all $j$. Introduce a new vertex $o$ of zero field and edges $ov_j$ of couplings $J_j\ge0$, forming $Y^+$. Then
$$
                        g_{Y^+,o}\succeq
                            \tanh\left(\sum_j J_j\right) f .         \tag{3}
$$

**Proof.** Add the edges in any order. At an intermediate step let $x$ be the hyperbolic tangent of the total already added and let $p$ be the current $g_o$. For the next edge let $v$ be its other endpoint, $t$ the hyperbolic tangent of its coupling, $b$ the current $g_v$, $c=C_{ov}$ before addition, and $y=(x+t)/(1+tx)$.

We have $b\succeq f$ and
$$
                               x-c\succeq0.                         \tag{4}
$$
For the constant term note that conditional on all old spins the mean at $o$ is $\tanh(\sum_{\rm old}J_j\sigma_{v_j})$. Its product with $\sigma_v$ is at most $x$ for real fields. At zero field or in the positive infinite-field limit this gives the desired bound. For all other coefficients use the second ordinary fact above. Also $1/(1+tc)\succeq0$, either by deletion or by taking the geometric expansion about its strictly positive constant denominator.

The update of the centre is $p'=(p+tb)/(1+tc)$. The following identity retains the coefficient signs:
$$
         p'-yf=\frac{(p-xf)+t(b-f)+t(x-c)yf}{1+tc} .                \tag{5}
$$
Initially $p=x=0$. Equation (5) proves (3) by induction. $\square$

If there is just one distinct neighbour, the left side is exactly $x_{\rm final}g_{Y,v}$. In the high-field comparison suppose every vertex of $Y$ has field $h$ and $f(0)>0$. If two neighbours are distinct, put two edges with distinct endpoints $u,v$ first. Just before the second one, $c=x C_{Y;uv}$. In $1-C_{Y;uv}$ the constant term is zero and the linear coefficient is strictly positive, by the one-minus-spin configurations at $u$ and $v$ and $e^{-2h}=w/4+O(w^2)$. Hence the last term of (5) has strictly positive coefficients at every degree from one on. In fact the geometric expansion of the reciprocal denominator now has a strictly positive linear generator. Further updates preserve these strict coefficients.

## 3. Passing a comparison through a network

Let $P$ be any network, let $u,b\in P$ be possibly equal, and let a branch be identified with $P$ at $u$ only. Use the branch's own field contribution at its root, adding it to that of $u$ on identification. Denote its normalized magnetization before gluing by $f$. Set $z=\tanh^2h$ for (1) and $z=-1$ for (2), so products of ordinary magnetizations equal $z$ times the products of the normalized ones. Write $p=g_{P,b}$, $q=g_{P,u}$ and $c=C_{P;bu}$.

Conditioning two independent spins to agree shows that after gluing, the normalized magnetization at $b$ is $(p+cf)/(1+zq f)$. Replacing the branch value $f$ by another realizable value $f'$ changes this by
$$
                       \frac{(f'-f)\chi_{P;bu}}
                                 {(1+zq f')(1+zq f)}.              \tag{6}
$$
Both reciprocals have nonnegative coefficients. In (2) use the geometric series. In (1) the reciprocal is one half the ratio of the disjoint partition function to the identified one. Use a coupling tending to infinity as in [StarGroups.md, equation (3)](StarGroups.md). The two branches do not need to have the same number of spins.

In common field on every vertex of $P$ the covariance has a positive coefficient at degree $\operatorname{dist}_P(b,u)+1$. Indeed [HighField.md, equation (4)](HighField.md) is a sum of nonnegative series over connected occupied sets containing $b,u$, each starting at its size. A shortest path with unit multiplicities supplies a positive summand. For $b=u$ use the singleton. Thus strictness from some order in the incoming difference propagates through (6) with an increase of at most this distance plus one.

## 4. Induction on the tree

Root the tree at the network $P$ containing $b$. Keep just the copy of $P$ containing $x$, deleting the other copies of that network and their incident edges. In particular all lifted subtrees on the child side are retained, with arbitrary cover structure there. We may restore the deleted spins and edges at the end by monotonicity.

For a child subtree let $B$ be its entire base graph, $u$ the joining site on $P$ and $v$ that on $B$. To analyze its contribution at $u$, take a separate zero-field centre $o$. In the base join it to $v$ with the given parallel edges. In the lift join it to the endpoints over $v$ reached from the retained copy of $u$. Different child branches are disjoint before identification with $P$. In the base the normalized branch magnetization at $o$ is $\tanh(\sum J_j)g_{B,v}$. In the lift every endpoint over $v$ has normalized magnetization at least $g_{B,v}$ before these edges are added, by induction. Apply Lemma 2 to the entire lifted child side. This proves the comparison at $o$ without having to separate its neighbours in the lifted graph.

Glue the branches to the retained copy of $P$, replacing the base branches one by one by their lifted versions. Formula (6) passes each comparison to $x$. A tree with a single network gives equality at this step. This proves (1)–(2) by induction.

**Strictness.** In the retained copy the sheet choices are forced on all paths in $P$ from $b$. At a child bundle let $d=\operatorname{dist}_P(b,u)$. If the edges from the retained $u$ reach different lifts of $v$, a shortest path to $u$ and two such edges give an obstruction of size $d+2$. If all the edges reach one lift $v'$, an obstruction of least size $r'$ through $v'$ in the child gives an obstruction of size $d+1+r'$, interpreting absence as infinity.

The minimum of these sizes over the children is the first obstruction size. Indeed a connected subgraph through $b$ enters and leaves a child only through the indicated pair of sites. Its part on $P$ is connected and has an automatic section there. On each used bundle the selected edges must either force incompatible lifts, or force a single lift at the child site. If the latter choices all extend to sections on the used child parts then these sections fit together. This proves the minimum assertion.

In the first alternative the strictness after (5) applies from degree one at $o$. In the second, single-neighbour equality after (5) transfers the child gap from degree $r'$. Formula (6) transfers these gaps from degrees $d+2$ and $d+1+r'$ respectively. Its unchanged graph carries field $h$ at every vertex, as the auxiliary zero-field centres of already attached branches are identified with sites of $P$. All comparators in the telescoping sum have nonnegative gaps. Restoring the other copies is also nondecreasing. Vanishing before the first obstruction follows from [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). This completes the proof. $\square$

The induction has a local consequence. For a specified root it suffices to have a trivial cover over its own network and a rooted comparison at the contacted vertices of each lifted child side. The child sides may then be treated by any independent theorem giving those comparisons. No assumption of this kind is made about arbitrary graph covers in the proof above.

## 5. Checks

[BundleTrees.lean](BundleTrees.lean) checks the edge update, its cone implication, the second-neighbour specialization, the gluing numerator and the shift in the order bound. See its [compiler report](BundleTrees.log) and [kernel replay](BundleTrees.replay). The component expansion and tree induction are not formalized.

[BundleTreesCheck.py](BundleTreesCheck.py) compares exact spin sums over five weighted covers with 63 marked lifts. Its [output](BundleTreesCheck.log) records 1,764 high-field coefficients through order 13 and 11,394 mixed signed cumulants at orders two, four and six. The checks include repeated marks and direct searches for the first obstruction.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
