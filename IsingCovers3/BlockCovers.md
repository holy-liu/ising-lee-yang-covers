# Rooted Lee–Yang moments for double covers with intersecting negative cycles in each block

*29 December 2026 · Analytic research note*

## 1. The comparison

A two-sheeted cover has a sign on each edge, negative for a crossing matching in a given sheet labelling and positive for an identity matching. A simple cycle is **negative** when its sign product is negative. This is independent of labelling. We work with loopless finite connected graphs, allowing parallel edges and cycles of length two.

Use finite positive Ising couplings pulled back to the cover, and field $n_a h$ at vertex $a$ and its lifts, for nonnegative integers $n_a$. Let $g_{X,x}=\langle\sigma_x\rangle/\tanh h$, and write $\succeq$ for coefficientwise order at $w=\operatorname{sech}^2 h=0$. The normalization of $P$ and the underlying monotonicity results are in [HighField.md](HighField.md).

**Theorem 1.** Suppose no block of $G$ contains two vertex-disjoint negative cycles. Then for every lift $x$ of every $a$,
$$
                         g_{H,x}\succeq g_{G,a}. \tag{1}
$$
In the common field $n_a=1$, let $r_x$ be the minimum number of vertices in a connected subgraph containing $a$ and a negative cycle. The gap in (1) is zero below $r_x$ and strictly positive at every order starting with $r_x$. If there is no negative cycle, use $r_x=\infty$ and the gap vanishes identically.

Thus [W, Conjecture 12.11](https://arxiv.org/pdf/2612.02542) holds on this class. Examples include arbitrary double covers of simple graphs whose blocks all have at most five vertices, and of $K_{3,n}$ for every $n$. For the latter, each cycle uses at least two vertices on the side of size three. Negative cycles in different blocks need not intersect. The comparison composes along towers, by applying it at the successive images of a given root, provided the hypothesis holds at each step.

## 2. A branch attached at one vertex

Let $D$ be a connected graph with a distinguished vertex $b$. Put zero field at $b$ in $D$. Let $O$ be an arbitrary core containing two distinct vertices $b_0,b_1$. It includes their fields. Take two copies of $D$ with their distinguished vertices attached at $b_0,b_1$. Call the result $X$. For $Y$, use instead a specified double cover of $D$ with the same attachments. Suppose **within $D$** any two negative cycles intersect. No assumption is imposed on $O$.

For a nonempty vertex set $U\subseteq V(D)$ define
$$
 d(U)=2^{|U|+1}\sum_n\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}.
$$
The sum runs over connected even currents on $D[U]$ spanning $U$, with negative sign product $\prod_e\epsilon_e^{n_e}=-1$. It is absolutely convergent. Such a current contains a negative simple cycle, by decomposing its even multigraph into cycles. If $b\notin U$, let $X_U$ be $X$ after deleting both copies of $U$. Use
$$
 D_O=1-\langle\sigma_{b_0}\sigma_{b_1}\rangle_O.
$$
Then
$$
 Z_X-Z_Y=
 \sum_{b\notin U} d(U) Z_{X_U}
 +\frac14\sum_{b\in U}d(U) Z_{D-U}^2 Z_O D_O. \tag{2}
$$

**Proof.** Keep the core spins fixed. At each vertex of $D$ write $p=(\sigma+\tau)/2$ and $q=(\sigma-\tau)/2$ for the two lifted spins, including the two prescribed spins at $b$. The edge energy in the exponent is $2J_e(p_i p_j+\epsilon_e q_iq_j)$, with all signs positive in $X$. The common internal fields couple only to $p$. Expand only the $q$ interactions. All occupied vertices have $p=0$, and summing signs requires even degree at every occupied vertex other than $b$. The degree at $b$ is even as well by the handshaking identity.

In every surviving term there is at most one connected occupied component of negative sign, since two would give vertex-disjoint negative cycles. Terms with none cancel. A negative component of vertex set $U$ contributes twice its positive weight. If $b\notin U$, summation on its vertices contributes $2^{|U|}$. The rest resums without signs on the complement, giving the first sum in (2). If $b\in U$, the two prescribed spins must disagree. There are $2^{|U|-1}$ choices on $U$, with even power of the fixed $q_b$. The exterior is then $O$ with this disagreement restriction, times the two free copies of $D-U$. The restriction sums to $Z_O D_O/2$. The two factors of one half, from fixing the boundary sign and from the disagreement probability, give the factor $1/4$ in the second sum. $\square$

## 3. Coefficientwise consequences of the branch identity

Define a deletion graph $B_U$ to be $X_U$ when $b\notin U$, and $O$ with two independent copies of $D-U$ when $b\in U$. It is obtained by cuts and vertex removals in $X$. For the second case retain both core vertices and cut all their interactions with the interiors of the two copies. Set
$$
 c_U=\begin{cases}d(U)& b\notin U,\\ d(U)/4& b\in U,\end{cases}
 \qquad
 E_U=\begin{cases}1& b\notin U,\\D_O& b\in U.\end{cases}
$$
By the coupling monotonicity and normalization in [HighField.md, Sections 1 and 3a](HighField.md),
$$
 R_U=\frac{Z_{B_U}}{Z_X}\succeq0,\qquad E_U\succeq0.
$$
Indeed deleted field units come in pairs, contributing a power of $w/4$ times a positive constant. Thus
$$
 A=1-Z_Y/Z_X=\sum_U c_U R_U E_U\succeq0,\qquad
 Z_X/Z_Y=\frac{1}{1-A}\succeq0. \tag{3}
$$
The latter conclusion uses $A(0)<1$, since both graphs have the same total field count and strictly positive leading constants. One can expand in $A-A(0)$.

Take a field derivative $\partial$ either at one core vertex or simultaneously at the two copies of one internal vertex of $D$. It is taken before restricting to the field direction. For any of the graphs let $G_B=(\partial\log Z_B)/\tanh h$, omitting marks that do not survive. Write $L_U=-(\partial E_U)/\tanh h$. It vanishes unless $b\in U$ and the derivative is at a core vertex $x$, in which case it equals the coupling derivative $\partial_{J_{b_0 b_1}}g_{O,x}\succeq0$. A new edge at zero coupling is allowed. Differentiating (3) yields
$$
 G_Y-G_X=\frac{Z_X}{Z_Y}
 \sum_U c_U R_U\big[(G_X-G_{B_U})E_U+L_U\big]\succeq0 . \tag{4}
$$
Indeed $G_X\succeq G_{B_U}$ by the same coupling monotonicity and nonnegativity of each missing rooted series. No symmetry of the core was needed. This proves the branch comparison, including the stronger sign of $1-Z_Y/Z_X$ in this local step. That stronger sign is not asserted for a product of steps.

## 4. Passage to blocks

Root the block tree at the base vertex $a$. Regard an edge that is a bridge as a one-edge block. In sheet coordinates make all bridge matchings trivial. Start at the trivial double cover and install the prescribed matchings block by block, parents before children. At each stage the graph is a double cover. When installing a block, take as $D$ that block together with all its descendants, meeting the exterior at the parent vertex $b$. All descendants still have trivial matchings. Consequently every negative simple cycle in $D$ is contained in the current block. Two of them cannot be vertex-disjoint by hypothesis. The marked lift $x$ of $a$ belongs to the exterior $O$, including when $a=b$. Equation (4) proves (1) by summing the successive gaps. One may repeat the construction with any desired root. The cases of a single vertex and of a graph with no negative cycle are immediate, using the trivialization along a spanning tree in the latter case. $\square$

## 5. Strictness and a finite-order assertion without the intersection assumption

Take the common field at every vertex from now on. For a negative cycle $C$ let $|C|$ denote its number of vertices. Define
$$
 r_x=\min_C\big(|C|+\operatorname{dist}_G(a,C)\big),\qquad
 s_x=\min_{C,C'}\big(|C|+|C'|+\operatorname{dist}_G(a,C\cup C')\big),
 \tag{5}
$$
where the second minimum is over **vertex-disjoint negative cycles in one block**. Use infinity for an empty minimum. The first expression agrees with Section 1.

**Theorem 2.** For an arbitrary double cover, the gap in (1) vanishes below $r_x$ and is strictly positive at all orders $r_x\le k<s_x$. In particular this gives the strictness in Theorem 1.

**Proof.** Equality below $r_x$ is the support argument of [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). A connected subgraph obstructs a section through a given sheet exactly when it contains a negative cycle. We give the sign argument including the finite cutoff.

In each step of Section 4, without the intersection hypothesis, replace the singleton $U$ in (2) by a nonempty unordered family $\mathcal F$ of disjoint negative component sets. Write $S=\bigcup\mathcal F$, $d_{\mathcal F}=\prod_{U\in\mathcal F}d(U)$ and take the same deletions and disagreement rule as before using $S$ in place of $U$. The scalar $d(U)$ in (2) must be replaced by $(-1)^{|\mathcal F|-1}d_{\mathcal F}$. Indeed for each negative component replace its sign by $1-2$, and expand the product. If the boundary lies in a selected component the same factor $1/4$ applies, just once. All unselected components resum in the trivial cover. Thus (4) still holds as an identity with these signed coefficients.

The prefactor $Z_X/Z_Y$ in (4) has nonnegative coefficients even in this setting. Expand each positive component weight as its signed weight plus twice the unsigned weight when negative, as in [HighField.md, Section 4](HighField.md). The selected components now have positive weights $d_{\mathcal F}$, and the unselected part resums in $Y$ with the corresponding vertices removed. Again, for $b\in S$ keep the core, cut the incident branch links, and include $D_O/4$ along with the partition function of the restricted double cover of $D-S$. After division by $Z_Y$ every deletion ratio is nonnegative by coupling monotonicity. The empty selection gives one.

Consider the derivative at the core vertex $x$. For $b\notin S$ the deletion ratio $R_S$ starts in degree $|S|$, and $G_X-G_{B_S}$ starts no earlier than degree $\operatorname{dist}_G(a,S)$. To see the latter, reduce all edges incident to the deleted vertices to zero. In the component formula for each edge response [HighField.md, (5)](HighField.md), a connected component must include $x$ and reach an endpoint of a reduced edge. It therefore contains at least $\operatorname{dist}_G(a,S)$ vertices by projection. Integrate the coefficient statement. For $b\in S$ the ratio starts at $|S|-1$, $D_O$ starts at degree one, and $L_S$ starts no earlier than $\operatorname{dist}_G(a,b)+1$ by the same component formula. Here $G_X-G_{B_S}$ starts no earlier than $\operatorname{dist}_G(a,b)$ since all changed edges are in the branch. In both cases the bracket times the ratio starts no earlier than $|S|+\operatorname{dist}_G(a,S)$.

If $|\mathcal F|\ge2$, this order is at least $s_x$. Indeed take a negative cycle in a component set closest to $a$, and one in a different component set. The first is reachable from the nearest point of $S$ inside its own component using at most the number of vertices of that component outside its cycle. Both cycles must be in the current block. This proves the bound by (5).

It remains to exhibit strictness from the positive singleton terms. Choose a minimizing $C$ for $r_x$, and the step installing its block. Take $U$ consisting of $C$ and a shortest path inside that block from its parent vertex $b$ to $C$. A current using each cycle edge once and each path edge twice gives $d(U)>0$. A shortest path from $a$ to $b$ lifts from $x$ in $O$ to one of $b_0,b_1$, without passing the other. Write $d=\operatorname{dist}_G(a,b)$. In the component formula for $L_U$, this path with unit edge multiplicities gives a strictly positive term at degree $d+1$, including the singleton path when $d=0$. The other endpoint has rooted series with constant term one on the complement. Now $R_U$ is a positive constant times $(w/4)^{|U|-1}$ times a normalized deletion ratio. The latter has positive coefficients at every degree by [HighField.md, Theorem 1](HighField.md), since a positive edge is cut. Thus $R_U L_U$ contributes strictly at every degree at least $|U|+d=r_x$. The prefactor has positive constant term. No negative family contributes before $s_x$. Summing the steps finishes the proof. $\square$

The doubling expansion originates in [W, Section 4](https://arxiv.org/pdf/2612.02542). The version with a fixed pair of attachment spins allows independent changes in different blocks. When a block contains disjoint negative cycles the signed terms in (4) have not been controlled here at and above $s_x$.

[BlockCheck.py](BlockCheck.py) verifies both directions of the branch expansion against direct spin enumeration, with the two attachment spins kept fixed. The [log](BlockCheck.log) gives 496 exact identities including examples with up to three disjoint negative components.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
