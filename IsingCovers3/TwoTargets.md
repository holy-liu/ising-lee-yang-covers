# Rooted comparisons inside a copy with two boundary vertices

*Research manuscript · 30 December 2026 · Preliminary*

The [arbitrary star grouping theorem](StarGroups.md) compares a root where the cover becomes trivial after deleting the root fibre. Here we move the root to the interior of a remaining copy. It suffices that this **one copy** be adjacent to at most two distinct lifts of the deleted vertex. There may be many edges to each lift. This proves both rooted moment and rooted cumulant comparisons on a family with unbounded covering degree, and gives the exact onset of strictness for the moments.

## 1. Statement

Use a connected finite loopless base graph $G$, finite positive edge couplings and a finite cover $H\to G$ with pulled-back couplings. Suppose its restriction to $G-a$ is trivial. Each component of $G-a$ therefore has disjoint copies. For one such copy $D'$ of $D$, let $I(D')$ be the set of lifts of $a$ adjacent to $D'$.

**Theorem 1.** Fix $x$ over $b$. Assume either $b=a$ or $x\in D'$ with $|I(D')|\le 2$. With magnetizations $m$ we have both of the following.

* For arbitrary nonnegative integer field multiples $n_vh$ pulled back to the cover, the series at $w=\operatorname{sech}^2h=0$ satisfies
  $$
               g_{H,x}:=\frac{m_{H,x}}{\tanh h}
                      \succeq \frac{m_{G,b}}{\tanh h}=:g_{G,b}.       \tag{1}
  $$
* In imaginary fields $iy$ with independent variables on the base and their pullbacks to the cover, the multivariate series at the origin satisfies
  $$
            -i m_{H,x}(i\pi^*y)\succeq -i m_{G,b}(iy).                \tag{2}
  $$

The symbol $\succeq$ indicates a coefficientwise inequality. For common field $n_v=1$ let $r$ be the smallest number of vertices of a connected subgraph of $G$ containing $b$ with no section through $x$. A section chooses one lift of each of its vertices, beginning at $x$, respecting every edge matching. If no obstruction exists take $r=\infty$. The difference in (1) is zero below degree $r$ and strictly positive at every degree $k\ge r$.

If the two-neighbour hypothesis holds for every copy, the theorem proves [Watanabe's Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542) for the entire cover, including repeated marks as in Remark 12.7. For example, split the incident edges of a vertex into two groups and connect each copy of the remaining network to the centre on its own sheet and to the centre on the next sheet, cyclically. The groups and the network are arbitrary. Different components may use different permutations, and the theorem also allows arrangements not defined by a single pair of permutations.

## 2. A deletion observation

The case $b=a$ is [StarGroups.md, Corollary 2](StarGroups.md). Otherwise identify $D'$ with $D$ by projection. For $U\subseteq V(D)$ write $U'$ for its copy, $X=G-U$ and $Y=H-U'$. Only the chosen copy loses these vertices.

For every lift $s$ of $a$ we have the two normalized magnetization comparisons from $a$ in $X$ to $s$ in $Y$. In fact delete the other copies of $U$ from $Y$ to obtain a cover of $X$, trivial off $a$. Apply the star grouping theorem and restore the deleted spins by coupling monotonicity. Disconnected parts of $X$ outside the component at $a$ are immaterial. In common field an obstruction of size $k$ in $X$ through $s$ therefore makes this difference strictly positive at every degree at least $k$.

We use the same coefficient facts as in [StarGroups.md, Section 2](StarGroups.md). Write $L$ for the normalization $m\mapsto m/\tanh h$ in (1) or $m\mapsto-i m$ in (2). Besides $L(m)\succeq0$ and deletion monotonicity, for distinct vertices $s,r$ in $Y$ we will need
$$
                1-C_{sr}\succeq0,\qquad
                  C_{sr}=\langle\sigma_s\sigma_r\rangle_Y .          \tag{3}
$$
In (1) this is [HighField.md, Theorem 1 and Section 3a](HighField.md). In (2) note that $C_{sr}$ is the derivative of $\log Z_Y$ with respect to a new coupling between $s$ and $r$. All its nonconstant coefficients are nonpositive by signed cumulant monotonicity [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542), and its constant is at most one.

## 3. One occupied component

Use independent spins $\sigma$ on $H$ and $\tau$ on $G$. Before applying $L$, multiply $m_{H,x}-m_{G,b}$ by $Z_H Z_G$. In the copy $D'$ and its base $D$ use paired variables
$$
                p_i=(\sigma_{i'}+\tau_i)/2,\qquad
                q_i=(\sigma_{i'}-\tau_i)/2 .
$$
The insertion is $2q_b$. Edges internal to $D$ give $2J_{ij}(p_ip_j+q_iq_j)$ in the exponent. Paired fields involve $p$ alone. A boundary edge going from $i'$ to a lift $s$ of $a$ and its counterpart $ia$ give
$$
                 J_e[p_i(\sigma_s+\tau_a)+q_i(\sigma_s-\tau_a)].
$$

Expand the terms in the exponential containing $q$ into integer multiplicities. Keep the internal occupied component of $b$, including $b$ even when isolated. Let its vertex set be $U$. Also keep every boundary multiplicity at its vertices. Boundary edges are not used to form the internal component. Each selected vertex has $q_i=\pm1$ and $p_i=0$. An internal edge crossing out of $U$ has zero $q$ multiplicity and its $p$ term is zero. All unrestricted factors outside the component resum to the product measure on $Y$ and $X$ of Section 2.

After summing the selected signs, every vertex must have even total incidence including the mark at $b$. Thus the total boundary multiplicity $N$ is odd. If $I$ denotes the nonempty set of contacted lifts and $n_s$ their positive multiplicities, the remaining insertion is
$$
                 \prod_{s\in I}(\sigma_s-\tau_a)^{n_s},
                         \qquad N=\sum_{s\in I}n_s.                  \tag{4}
$$
All scalar coefficients are nonnegative, with the sign sum contributing $2^{|U|+1}$. This expansion is absolutely convergent. Conversely for any connected $U$ containing $b$ and any nonempty subset of its boundary targets, positive weight is possible. Use one boundary copy at a chosen target and two at each of the others. Put odd multiplicity on the path in a spanning tree from $b$ to the vertex of the single contact and even positive multiplicities on the remaining tree edges.

The following identity for signs is the point of keeping the boundary multiplicities together. Write $t=\tau_a$ and use $s,r$ also for the corresponding spins. For odd $N$,
$$
 \prod_{s\in I}(s-t)^{n_s}
     =
   \begin{cases}
       2^{N-1}(s-t),& I=\{s\},\\
       2^{N-2}\big[(s-t)+(r-t)+(1-sr)t\big],& I=\{s,r\}.
   \end{cases}                                                       \tag{5}
$$
Indeed if a contacted spin agrees with $t$ then both sides vanish. Otherwise every contacted spin is $-t$ and both sides equal $-2^N t$.

By independence between $Y$ and $X$, the normalized expectation of the bracket in the second line of (5) is exactly
$$
       [L(m_{Y,s})-L(m_{X,a})]+[L(m_{Y,r})-L(m_{X,a})]
                              +(1-C_{sr})L(m_{X,a}).                 \tag{6}
$$
Each term is coefficientwise nonnegative by Section 2. No independence between the two spins in $Y$ is used. The first line gives just one difference. To recover the original normalized gap multiply by the scalar coefficients and by
$$
                              \frac{Z_Y Z_X}{Z_H Z_G}.              \tag{7}
$$
The two deletion ratios have nonnegative coefficients in product. In (1) the field losses are paired, giving a factor $(w/4)^{\sum_{i\in U} n_i}$ times nonnegative normalized ratios and a positive constant. In (2) use the angular deletion ratio comparison of [StarGroups.md, Section 2](StarGroups.md). All series manipulations can be made after summing the field-independent weights for each of the finitely many pairs $(U,I)$. This proves (1)–(2).

## 4. The first strict order

Vanishing below the first obstruction size follows from [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). Suppose $r<\infty$ and choose a smallest obstructed connected subgraph $K$ through $b$. It contains $a$ since the restriction off $a$ is trivial. Let $U$ be the vertices in the component of $b$ in $K-a$. All are in $D$, and their lifts are forced into the chosen copy by connectivity.

If the edges of $K$ from $U$ to $a$ reach two different targets $s,r'$ there, select them both in (5). In common field $1-C_{sr'}$ has a strictly positive linear coefficient. Indeed a configuration with exactly one minus spin at either of the two vertices gives a positive first-order disagreement weight in $e^{-2h}=w/4+O(w^2)$. Also $g_{X,a}(0)=1$. In (7) after removing $w^{|U|}$ at least one normalized deletion ratio is strictly positive at every degree since at least one positive edge is cut. This uses [HighField.md, Theorem 1](HighField.md) in common field. Thus the last term of (6) gives strict positivity at every order starting at $|U|+1\le r$.

If these edges all reach one target $s$, select this singleton in (5). Some other component of $K-a$ with its incident edges to $a$ must obstruct a section through $s$. Otherwise the sections fit together with the forced choice on $U$ to give a section on $K$. This gives an obstruction in $G-U$ of size at most $r-|U|$. By Section 2 the singleton difference is strictly positive at every degree at least $r-|U|$. Multiplication by (7) now gives the assertion at every degree at least $r$. This proves the theorem. $\square$

## 5. Checks and boundary of the method

[TwoTargets.lean](TwoTargets.lean) verifies sign reductions and the scalar cone implication used in (5)–(6). See the [compiler report](TwoTargets.log) and [kernel replay](TwoTargets.replay). [TwoTargetsCheck.py](TwoTargetsCheck.py) independently compares direct spin polynomials and the complete occupied-component expansion on 28 weighted examples with two to five sheets, testing 156 singleton contributions and 68 two-target contributions. It also checks 532 rooted coefficients. See the [output](TwoTargetsCheck.log). The graph and series arguments above have not been formalized end to end.

For a larger target set the normalized expectation in (4), up to a positive factor, becomes
$$
 L\left(\sum_{B\subseteq I,\ |B|\ {\rm odd}}\langle\sigma_B\rangle_Y
      -m_{X,a}\sum_{B\subseteq I,\ |B|\ {\rm even}}\langle\sigma_B\rangle_Y\right).
$$
The new difficulty at three targets is a triple moment. Single-site domination alone does not control its coefficients. The unrestricted covering comparisons remain open in this note.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
