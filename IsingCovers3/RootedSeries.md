# The first two unequal moments of a rooted Lee–Yang zero measure under a graph cover

*29 December 2026 · Research note · Preliminary*

Let $\pi:H\to G$ be a finite graph cover with finite positive ferromagnetic Ising couplings pulled back from the base. The base is connected and loopless. Edges in a parallel family are distinguished, including in the covering data. Fix $x\in H$ and $a=\pi(x)$.

We use the coefficients of [W, Conjecture 12.11](https://arxiv.org/pdf/2612.02542). In the common field $h$, set $w=\operatorname{sech}^2h$. The series
$$
 \frac{\langle\sigma_v\rangle_{X,h}}{\tanh h}
 = g_{X,v}(w)=\sum_{k\ge0} q_k(X,v)w^k
$$
is taken at $w=0$ (infinite field). Its coefficients are moments of the rooted measure on Lee–Yang zeros in the variable $\cos^2(\arg\zeta/2)$ by [W, Lemma 12.9 and (12.7)]. The conjecture asks for $q_k(H,x)\ge q_k(G,a)$ for every $k$.

A **section through $x$** of a connected subgraph $L$ containing $a$ assigns to every vertex of $L$ one lift, assigning $x$ to $a$, such that each edge of $L$ transports the chosen lifts to one another. Such a section, if it exists, is unique by propagation along paths. Call $L$ obstructed if it has no such section. Put
$$
 g=\min\{|V(L)|: L\text{ connected, containing }a,\text{ and obstructed}\},
$$
with minimum of the empty family taken as infinity. One can use induced subgraphs in this minimum, but the sum below uses all edge subgraphs. Define
$$
 b_v=\exp\left(-2\sum_{e\ni v}J_e\right),\qquad f_e=e^{4J_e}-1,\qquad
 W(L)=\prod_{v\in V(L)}b_v\prod_{e\in E(L)} f_e.
$$

**Theorem 1.** If the component of $x$ is one-sheeted, $g=\infty$ and all coefficients agree. Otherwise $2\le g\le |V(G)|$. Writing $\delta_k=q_k(H,x)-q_k(G,a)$, we have
$$
 \delta_k=0\quad(0\le k<g),\qquad
 \boxed{\displaystyle\delta_g=\frac{2}{4^g}\sum_{L:\,|V(L)|=g} W(L)>0},
 \qquad \boxed{\delta_{g+1}>0}.
 \tag{1}
$$
The sum is over connected obstructed edge subgraphs containing $a$. In particular the rooted comparison holds for every graph and cover through order three. It holds through order four on every simple base, and through order $d+1$ on every base of girth $d$.

A section of all of $G$ is precisely a one-sheeted component through $x$, because the chosen lifts have no unused incident edges. Obstruction requires a cycle. This gives the assertions about $g$ and girth. For comparison, [W, Lemma B.8] gives equality of the unrooted sums after scaling below the girth. The parameter here can be larger than the girth and can vary with the lift. The assertion about order $g+1$ requires controlling negative terms, not just locating the first cycle.

## 1. Activity and connected diagrams

Use minority activity $z=e^{-2h}$, so $w=4z/(1+z)^2$. For a finite graph $X$ define
$$
 Z_X^*(z)=\sum_{U\subseteq V(X)} z^{|U|}\prod_{v\in U}b_v
                  \prod_{e\subseteq U}(1+f_e).
$$
Here and below $e\subseteq U$ means both ends belong to $U$. This polynomial divides the Ising partition function by the weight of the all-plus configuration. Indeed the weight of $U$ apart from activity is $\exp(-2\sum_{e\in\partial U} J_e)$. Let $p_{X,v}(z)$ be the probability that $v$ is in $U$, and write
$$
 D(z)=p_{G,a}(z)-p_{H,x}(z)=\sum_{j\ge1}D_jz^j .
$$
The magnetization is $1-2p_{X,v}$. Since $dw/w=(1-z)\,dz/[(1+z)z]$, formal change of variables in coefficient extraction gives
$$
 \delta_k=\frac{2}{4^k}[z^k]\,(1+z)^{2k}D(z).
 \tag{2}
$$
The factor $(1+z)/(1-z)$ from dividing the magnetization difference by $\tanh h$ cancels the derivative factor.

For completeness we describe the connected expansion underlying the proof. Take $j$ labelled positions with the first assigned to the root. Assign each position $i$ a vertex $v_i$ of $X$. For positions assigned to the same vertex one may draw an equality edge of weight $-1$. Between positions assigned to distinct vertices one may independently draw any subset of the actual edges between these vertices, using each edge at most once for that pair of positions, with weights $f_e$. A diagram has weight the product of its drawn edge weights times $\prod_i b_{v_i}$.

The coefficient $[z^j]p_{X,v}$ is the sum over **connected** diagrams with first vertex $v$, divided by $(j-1)!$. In fact, before imposing connectivity, the sum divided by $j!$ with unrestricted first position gives the coefficient of $Z_X^*$. An equal pair cancels by $1-1=0$, and distinct pairs give exactly the interaction factors. Decomposition into connected components gives the exponential formula, so the logarithm keeps connected diagrams. Marking one occurrence of $v$ by logarithmically differentiating in its individual activity and then setting all activities equal gives the stated coefficient for $p_{X,v}$.

Project every lifted diagram onto $G$, keeping every edge label. For each connected base diagram, propagate the specified root lift $x$ along its edges, requiring equal lifts across equality edges. It has either one lift or none. This test is on **positions**. Two positions at the same base vertex without an equality edge are free to acquire different lifts. Local bijectivity preserves every $b_v$ and every edge weight. It follows that $D_j$ is the signed weight of connected base diagrams which have no lift, divided by $(j-1)!$.

A failed diagram must project to an obstructed edge subgraph, since a section would give a lift of the diagram. Thus $D_j=0$ for $j<g$. At order $g$ all the assigned vertices must be distinct. Each obstructed subgraph on $g$ vertices occurs $(g-1)!$ times and all weights are positive, giving
$$
 D_g=\sum_{L:\,|V(L)|=g} W(L).
$$
This proves the first two assertions about $\delta_k$ using (2).

## 2. The exact contribution from one repeated vertex

Let $\mathcal L_j$ be the family of obstructed connected edge subgraphs on $j$ vertices containing $a$. Consider $L\in\mathcal L_g$. Split a vertex $v$ into two **ordered** copies, distributing each incident edge to exactly one of them. If $v=a$ the first copy carries the root. Let $N_v(L)$ count the distributions for which the split graph is disconnected **or** is connected and admits a section on its vertices through the prescribed root lift. The two copies may use different lifts. We claim that
$$
 D_{g+1}=\sum_{L\in\mathcal L_{g+1}}W(L)-
 \sum_{L\in\mathcal L_g} W(L)\sum_{v\in V(L)}
                   \frac{1+\mathbf1_{v=a}}2 b_v N_v(L).
 \tag{3}
$$

Indeed a contributing diagram has either all distinct labels, yielding the first sum, or precisely one vertex $v$ represented twice. In the latter case, fix all positive edges on the positions. With the equality edge between the copies included, the resulting connected diagram cannot lift if the projected $L$ is obstructed. Without the equality edge, the positive diagram cancels this negative term precisely if it is connected and still cannot lift. Moreover, if some edge of $L$ was drawn at **both** copies, they are already connected through their common neighbour and any lifted assignment forces the two copies to be equal by bijectivity. In that case cancellation is automatic. All surviving terms therefore distribute each edge of $L$ exactly once. The extra vertex weight is $b_v$. There is a factor $1/2$ when the two positions are unrooted, since the two orders are indistinguishable in the labelled sum divided by $g!$. If one is the fixed root there is no such factor. This proves (3).

## 3. Controlling the number of splittings

Each $L\in\mathcal L_g$ contains a spanning subgraph $Q$ consisting of a simple path from $a$ to a simple cycle, meeting the cycle only at its last vertex, with the cycle not closing at the lift reached by the path. The path may have length zero. A pair of parallel edges can be the cycle.

To see this, propagate lifts along a spanning tree from $a$. Some edge violates the propagated assignment. Add that edge to the union of the two tree paths to its ends. The result has exactly the given shape and is obstructed, hence uses all $g$ vertices by minimality. Fix a total order on all such possible $Q$ and choose the first one contained in $L$. Denote by $d_v$ the degree in $Q$ and by $r_v$ the number of incident edges in $L\setminus Q$.

**Splitting lemma.**
$$
 N_v(L)\le 2^{d_v}\left(1+\frac{r_v}{2}\right).
 \tag{4}
$$

**Proof.** The graph $L-v$ has at most two components, since $Q-v$ does. We use repeatedly the fact that in a connected graph specifying the lift at one vertex fixes every lift, if a consistent assignment exists. For a connected split counted by $N_v(L)$, the two copies necessarily have distinct lifts, since otherwise $L$ would admit a section.

*Case 1. The split vertex is $a$.* The graph $L-a$ is connected. There are just two disconnected distributions, putting all edges on one side. In a connected distribution admitting a section, an edge assigned to the first copy fixes the lift of its neighbour and therefore of all of $L-a$. This fixes the entire distribution: every edge incident with $a$ now determines a lift of $a$ by backward transport and must go to the first copy exactly when this lift is $x$. Thus the nonempty sets of edges assigned to the first copy are disjoint across distinct successful connected distributions. There are at most $d_a+r_a$ such distributions. If $d_a=1$ the unique edge of $Q$ at $a$ cannot be assigned to the first copy, since that alone would require a section of $Q$ through $x$. In that case there are at most $r_a$ successful connected distributions. This gives $N_a\le 2+r_a$ for $d_a=1$ and $N_a\le4+r_a$ for $d_a=2$, as required.

*Case 2. The split vertex is not $a$ and $L-v$ is connected.* There are two disconnected distributions. The lifted assignment on $L-v$ in a successful connected distribution is fixed by $x$. All incident edges must then require exactly two distinct lifts of $v$, with only two ways of naming these lifts. Hence $N_v\le4$ and $d_v\ge2$.

*Case 3. The split vertex is not $a$ and $L-v$ has two components.* Call them $R$ containing $a$ and $D$ not containing $a$. The induced subgraph of $L$ on $R\cup\{v\}$ is connected and smaller than $g$, so it has a section through $x$. This forces all edges from $R$ to $v$ to require the same lift $p$ of $v$. There are four disconnected distributions: all attachments from each component must go to just one copy, chosen independently for each component.

In a successful connected distribution the $R$ attachments must all go to one copy, chosen in two ways. For a fixed choice the $D$ attachments must meet both copies. The nonempty sets of $D$ attachments sent to the copy carrying $p$ are disjoint across distinct successful distributions, by the same propagation argument as in Case 1. If $d_v=2$, the vertex lies strictly inside the path to the cycle. The unique edge of $Q$ from $v$ to $D$ cannot be sent to the copy carrying $p$, since that would lift the remaining path and cycle of $Q$ from their forced starting point. Thus there are at most $r_v$ successful choices for the $D$ attachments per naming of the copies. If $d_v=3$, the vertex is the junction and there are at most $2+r_v$ choices, since $Q$ has only two edges from $v$ to $D$. We get respectively $4+2r_v$ and $8+2r_v$ as upper bounds. Both imply (4). $\square$

## 4. Paying for the extra edges

Group the graphs $L\in\mathcal L_g$ by their selected $Q$. Within a group the vertex set is fixed. For any edge $e$ outside $Q$ occurring in $L$, deletion of $e$ stays in the group: $Q$ is still present and no earlier choice can be created. For fixed $e$ this deletion is injective, and $W(L)=f_e W(L-e)$. Under probabilities proportional to $W$ in the group,
$$
 \Pr(e\in L)\le\frac{f_e}{1+f_e}.
$$
For each vertex $v$ this yields
$$
 \mathbb E\,r_v\le \sum_{e\ni v}\frac{f_e}{1+f_e}
 \le\sum_{e\ni v}\log(1+f_e)=-2\log b_v.
$$
In particular $b_v(1+\mathbb E\,r_v/2)\le b_v(1-\log b_v)<1$ since $0<b_v<1$. Applying (4) in each group gives
$$
 \mathbb E\sum_v \frac{1+\mathbf1_{v=a}}2 b_v N_v(L)
 <\sum_v(1+\mathbf1_{v=a})2^{d_v-1}=2(g+1).
$$
For the last equality, a cycle through the root has all degrees two. For a nonempty path, the root has degree one and the junction has degree three, and their changes from degree two cancel in this weighted sum.

Consequently the negative sum in (3), taken in absolute value, is strictly less than $2(g+1)D_g$. By (2)
$$
 \delta_{g+1}=\frac{2}{4^{g+1}}\big[D_{g+1}+2(g+1)D_g\big]>0.
$$
This finishes the proof of Theorem 1. $\square$

## 5. Total moments and a check

For a simple base and a nontrivial cover of degree $m$, let $d$ be the shortest length of a cycle with nonidentity transport on its fibre. Let $s_k(X)$ be the sum of the $k$-th powers of the values $\cos^2(\arg\zeta/2)$ over all zeros with multiplicity. Then
$$
 s_k(H)=m s_k(G)\quad(k<d),\qquad
 s_d(H)-m s_d(G)=\frac{2d}{4^d}\sum_{C:\,|C|=d}
        \operatorname{mov}(C) W(C),\qquad s_{d+1}(H)>m s_{d+1}(G).
$$
Here each unoriented cycle appears once and $\operatorname{mov}(C)$ is the number of sheets moved by its transport, independent of starting point or orientation. Indeed $s_k$ is the sum of $q_k$ over roots by [W, Lemma 12.9]. Every obstructed graph on $d$ vertices must contain a nontrivial cycle of length $d$. This cycle is chordless: a chord would split it into two shorter cycles with identity transport, forcing identity on the original cycle. Thus only these cycles contribute to the first difference. At the next index all rooted gaps are nonnegative, and those already positive remain positive by (1).

[RootedSeries.py](RootedSeries.py) independently constructs activity polynomials by exact spin enumeration and checks the two leading coefficient formulas against the graph and split counts. [RootedSeries.log](RootedSeries.log) includes 442 instances with $e^{2J_e}$ integral. These checks are supplementary. The proof above is independent of the instances and of the number of sheets.

For orders beyond $g+1$ the expansion can involve several repeated vertices or three or more copies of one vertex. The one-split argument alone gives no sign for their total contribution.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.

