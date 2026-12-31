# Reconnecting two or three copies of a two-terminal Ising network

*29 December 2026 · Analytic research note · Preliminary*

This is an application of the high-field coefficient inequalities in [HighField.md](HighField.md). It allows many nonidentity edge matchings, even if the underlying graph has arbitrary cycle rank. The two-terminal network may meet both terminals in arbitrarily many edges. All couplings are finite and nonnegative.

## 1. Local operation

Take a finite graph $O$ with distinct specified vertices $v_1,\ldots,v_\ell$, and a finite graph $D$ with two distinct terminals $l,r$. Use $\ell$ disjoint copies of $D$, in addition to $O$. Define two graphs as follows.

* In $X$, identify both terminals of copy $i$ with $v_i$.
* In $Y$, identify its left terminal with $v_i$ and its right terminal with $v_{i+1}$, with cyclic indices.

Any resulting loop has constant energy and is kept as a constant factor in unnormalized partition functions. Put common field $h$ on any chosen subset of vertices of $O$ and on corresponding internal vertices in every copy of $D$. The terminals of $D$ itself carry no field, so no field is counted twice. One may more generally use nonnegative integer multiples of $h$ as in Section 3a of [HighField.md](HighField.md). Write $g=m/\tanh h$ and $P$ for the series normalized to have constant term one, as in that note. For a vertex of $D$ called internal we mean any vertex other than the terminals.

**Theorem.** If $\ell=2$ or $3$ then, coefficientwise in $w=\operatorname{sech}^2 h$ at $w=0$,
$$
 P_X/P_Y\succeq 1,\qquad
 g_{Y,x}\succeq g_{X,x}\ \ (x\in O),\qquad
 \sum_{i=1}^\ell g_{Y,b_i}\succeq\sum_{i=1}^\ell g_{X,b_i}\ \ (b\text{ internal to }D).
 \tag{1}
$$
Here $b_i$ is the copy of $b$ in network $i$. No symmetry of $O$ or of the two terminals is required. In the last comparison we take the sum, since different copies need not have the same environment.

## 2. A determinant and a splitting identity

Let $T_{st}$ be the partition function of $D$ with its terminal spins fixed to $s,t\in\{\pm1\}$. Put $\Delta=\det T$ and $\Sigma=\sum T_{st}=Z_D$. By expanding a two-spin covariance into four probabilities,
$$
 4\Delta=Z_D^2\chi_{D;lr}.
$$
By the connected-component calculation in [HighField.md, Lemma 4](HighField.md), before normalization this gives
$$
 \Delta=\sum_{U\supseteq\{l,r\}}d_U Z_{D-U}^2,\qquad
 d_U=2^{|U|-1}\sum_n\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}\ge0 .
 \tag{2}
$$
The sum on $n$ is over connected currents spanning $U$ with odd vertices $l,r$. This identity is valid with arbitrary fields at the internal vertices. Its coefficients do not depend on those fields.

We will need the following comparison. Let $B$ denote $O$ with one copy attached as a loop at $v_k$, meaning both terminals are identified with $v_k$. Let $F$ denote $O$ with two copies, one attached only at its left terminal to $v_k$ and one only at its right terminal to $v_k$, with the two unattached terminals free at zero field. Then
$$
 P_B P_D/P_F\succeq1.
 \tag{3}
$$
Indeed for each sign $s$ one has
$$
 T_{ss}\Sigma-\left(\sum_tT_{st}\right)\left(\sum_tT_{ts}\right)=\Delta .
$$
Consequently $Z_B Z_D-Z_F=\Delta Z_O$. By (2), the ratio $Z_B Z_D/Z_F$ is one plus a nonnegative combination of $Z_O Z_{D-U}^2/Z_F$. The latter numerator is the partition function of a subgraph of $F$: remove the noncore vertices of $U$ in both arms and cut their incident interactions, including any remaining interactions from the attached vertex to the two arms. The surviving factors are independent. In particular no interaction among vertices of $O$ is removed.

We make explicit a normalization convention used several times below. Let $Z_A$ be the unnormalized partition of a subgraph obtained by reducing couplings and discarding isolated vertices of a graph $B$. Put $N_B=\sum_{v\in B}n_v$, the number of field units. The ratio $Z_A/Z_B$ is a positive constant times
$$
 (2\cosh h)^{N_A-N_B}\, P_A/P_B .
$$
When $N_B-N_A$ is a nonnegative even number the first factor is a nonnegative power of $w/4$, and the second has nonnegative coefficients by [HighField.md, Theorem 1 and Section 3a](HighField.md). In the comparison for (3), discarded field units occur in pairs. Hence $Z_B Z_D/Z_F$ has nonnegative coefficients. Its total field count agrees between numerator and denominator, so dividing by the positive constant term proves (3).

A graph comparison obtained by releasing an identification at a terminal with zero field can also be used with normalized ratios. To see this, separate that terminal as its own spin of zero field and add a coupling $J$ to the vertex previously identified with it. A free terminal corresponds to $J=0$, and $J\to\infty$ recovers identification after removing the factor $e^J$. All normalized coefficients converge by the activity-polynomial argument of Section 3a of [HighField.md](HighField.md). Thus freeing such terminals is a coupling reduction in the sense needed for the coefficient comparisons.

## 3. Expansion of the difference

For $\ell=2$ and a fixed core spin configuration $\sigma$, the difference of the two products of terminal weights is $\Delta\,\mathbf1_{\sigma_1\ne\sigma_2}$, writing $\sigma_i=\sigma_{v_i}$. For $\ell=3$ it is
$$
 \prod_i T_{\sigma_i\sigma_i}-\prod_i T_{\sigma_i\sigma_{i+1}}
 =\frac{\Delta}{2}\sum_{i<j}\mathbf1_{\sigma_i\ne\sigma_j}T_{\sigma_k\sigma_k},
 \qquad \{k\}=\{1,2,3\}\setminus\{i,j\}
 \tag{4}
$$
where $k$ depends on the summand. If all spins agree both sides vanish. Otherwise there are two unequal pairs and the remaining spin in each case has the majority sign, proving (4).

For a pair $i,j$, let $B_{ij}$ be the subgraph of $X$ obtained by discarding the two attached networks at $i,j$ while retaining all of $O$. For length two this is $O$, and for length three it has just the remaining loop at $k$. Write $D_{B_{ij};ij}=1-C_{B_{ij};v_i v_j}$. After summing the fixed-spin identity and using (2),
$$
 Z_X-Z_Y=\sum_{i<j,U}\alpha_\ell d_U
       Z_{D-U}^2 Z_{B_{ij}}D_{B_{ij};ij},\qquad
 \alpha_2=1/2,\quad \alpha_3=1/4.
 \tag{5}
$$
This is an identity with arbitrary core fields and common corresponding internal fields across copies.

For every term,
$$
 R_{ij,U}=\frac{Z_{D-U}^2 Z_{B_{ij}}}{Z_Y}\succeq0 .
 \tag{6}
$$
For length two this follows by cutting the two networks away from $O$ and retaining their copies of $D-U$, with the normalization convention of Section 2. For length three release all terminal attachments of $Y$ except those at $v_k$. The result is $F$ together with an independent $D$. The normalized part of (6) factors as
$$
 \frac{P_{D-U}^2 P_{B_{ij}}}{P_Y}
 =
 \left(\frac{P_{D-U}}{P_D}\right)^2
 \frac{P_{B_{ij}}P_D}{P_F}
 \frac{P_F P_D}{P_Y}.
$$
Each factor is coefficientwise nonnegative by coupling monotonicity or (3). The discarded field units again occur in pairs, proving (6). Now divide (5) by $Z_Y$, use $D_{B_{ij};ij}\succeq0$, and divide by the constant term to obtain the partition assertion of (1).

## 4. Magnetizations

Take a field derivative $\partial$ at one core site $x$ or simultaneously at the copies of one internal vertex $b$, before putting the fields on the chosen ray. For any graph $A$ write $G_A=(\partial\log Z_A)/\lambda$ where $\lambda=\tanh h$. In the two copies of $D-U$ this convention uses the corresponding internal mark only when it survives. At a core derivative $G_{D-U}=0$. The field derivative of $D_{B_{ij};ij}$ divided by $\lambda$ is the negative of the sum $L_{B_{ij}}$ of the responses (5) of [HighField.md](HighField.md) at all surviving differentiated sites, by commutation of the field and coupling derivatives. Thus $L_{B_{ij}}\succeq0$.

Differentiate (5) and subtract the resulting identity from (5) multiplied by $\lambda G_X$. Divide by $\lambda Z_Y$ to get
$$
 G_Y-G_X=\sum_{i<j,U}\alpha_\ell d_U R_{ij,U}
 \left[(G_X-G_{B_{ij}}-2G_{D-U})D_{B_{ij};ij}+L_{B_{ij}}\right].
 \tag{7}
$$
The difference $G_X-G_{B_{ij}}-2G_{D-U}$ is coefficientwise nonnegative by coupling monotonicity, because $B_{ij}$ with two independent copies of $D-U$ is obtained by cuts and deletions in $X$. This works for each of the two allowed field derivatives. Equations (6) and (7) prove the remaining assertions of (1). $\square$

## 5. Covering consequence

Suppose a graph $G$ consists of a core $G_0$ and finitely many branches, each meeting the core at a single vertex, with disjoint interiors. Each branch is obtained by identifying the two terminals of a network. Consider a cover whose restriction to $G_0$ is arbitrary. For each branch suppose its lifted copies of the split network run from the lifts of its attachment vertex to the same fibre by a permutation, as in [W, Definition 3.2](https://arxiv.org/pdf/2612.02542). Suppose all cycles of every such permutation have length at most three.

Let $H_0$ be the graph before these reconnections, with identical copies of each branch attached individually at all lifts. Apply (1) one permutation cycle at a time, regarding every unaffected part as core. We obtain $P_{H_0}/P_H\succeq1$ and the comparison of the fibre sum of $g$ at every base vertex. For vertices in the original lifted core the comparison is pointwise.

In particular if the core cover is trivial, the conditions (LT-avg) and (LT′) of [W, Section 12.3] hold against the base. In the two-sheeted case the sheet involution makes the two rooted series in each fibre equal, so the full single-lift comparison (LT) holds. The same inference applies to any fibre on which deck transformations act transitively.

The first-zero comparison for split branches at arbitrary permutation lengths is already in [W, Lemmas 3.6 and 3.8]. This note treats the power series. For arbitrary lengths a different argument, using open chains, gives (LT′) in [CycleRatio.md](CycleRatio.md).


## 6. Why the internal sum is necessary

The pointwise analogue at every internal vertex in (1) would be false even for two copies. Take two core vertices $v_1,v_2$ and a leaf attached to $v_1$ by one edge with $e^{2J}=8$. Use a two-edge path as $D$, with $e^{2J}=2$ on both edges. Use common field at all five resulting vertices. In $X$ the internal vertices $b_1,b_2$ each have two parallel edges to their own core vertex. In $Y$ each has one edge to each core vertex.

For any graph put $b_v=\prod_{e\ni v}e^{-2J_e}$ and let $J_{vu}$ denote the sum over a parallel family. The coefficient of $z^2$ in the minority probability at $v$, for $z=e^{-2h}$, is
$$
 -b_v^2+b_v\sum_{u\ne v} b_u(e^{4J_{vu}}-1).
$$
This follows by retaining the terms with one or two minus spins and dividing by the partition function. The $b_v$ are unchanged in this instance. The difference $[w^2]\,(g_{Y,v}-g_{X,v})$ is one eighth of the displayed coefficient for $X$ minus one eighth of that for $Y$, using $w=4z/(1+z)^2$ and $\tanh h=(1-z)/(1+z)$ with identical linear terms in the two probabilities. Substitution gives
$$
 [w^2]\,(g_{Y,b_1}-g_{X,b_1})=-3/256,\qquad
 [w^2]\,(g_{Y,b_2}-g_{X,b_2})=93/1024 .
$$
The sum is positive. The two core vertices have different environments, so this operation is not a comparison of a cover with its base. The negative term does not refute [W, Conjecture 12.11].

[ReconnectionCheck.py](ReconnectionCheck.py) checks this example and the inequalities of (1) through order 18 by rational arithmetic on 32 instances. The [output](ReconnectionCheck.log) concerns only the finite checks. The analytic proof establishes (1) at all orders.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
