# Pinned phases across two attachment vertices

*Research note · 30 December 2026 · Preliminary*

This note extends the double-cover result of [PinnedPhase.md](PinnedPhase.md) on [Watanabe's Conjecture 12.1](https://arxiv.org/pdf/2612.02542). The main step allows two different vertices of a part with trivial transport to carry arbitrary admissible branches, including branches that have already passed a lifted zero. The step can be iterated at arbitrary depth. A seven-vertex example in Section 5 separates the new test from the three previous ones.

## 1. Statement

All graphs are finite and loopless with positive ferromagnetic couplings. The base $G$ is connected, $H$ is a double cover and $v$ is a vertex of $G$. For the common angle $t$ write $F_X(t)=Z_X(i t\mathbf1)$ and let $t_X$ be the first positive zero. Write $\psi_{G,v}(t)$ for the continuous argument, starting at zero, of the partition sum with the spin at $v$ fixed to $+1$. Write $\Psi_{H,v}(t)$ for the corresponding phase with **both** lifts of $v$ fixed to $+1$. A negative cycle exchanges sheets.

Call a marked graph with its double cover admissible if the following rule succeeds. For each connected component $B$ of $G-v$, at least one of the following tests must succeed. All covers of subgraphs are restrictions, indicated by hats.

1. No two negative cycles of $B$ are vertex-disjoint.
2. $t_{\widehat B}\ge t_G$.
3. All edges from $v$ into $B$ end at one vertex $b$ of $B$, and the marked graph $(B,b)$ is admissible.
4. There is a connected subgraph $D$ of $B$ containing **all** the endpoints in $B$ of edges from $v$. Its restricted cover is trivial. The rest of $B$ consists of connected graphs $A_j$ attached to $D$ at distinct vertices $r_j$, with at most two such vertices. Each $A_j$ meets $D$ only at $r_j$, the $A_j$ are mutually disjoint, and these graphs and $D$ account for every edge with no overlap. Each $(A_j,r_j)$ is admissible.

Use the single-vertex case as the start of the recursion. Graphs with trivial cover are admissible. Tests 1–3 occur in [PinnedPhase.md](PinnedPhase.md). Test 4 is new here. There is no restriction on the edges within $D$ other than triviality of the restricted cover. Several branches at a single site may be grouped together.

**Theorem 1.** For an admissible marked graph and $0<t\le t_G$,
$$
                  \Psi_{H,v}(t)\ge 2\psi_{G,v}(t).
                  \tag{1}
$$
This is strict throughout that interval exactly when the cover over $G-v$ is nontrivial. In particular, for a connected nontrivial cover and either lift $x$ of $v$,
$$
        \psi_{H,x}(t_G)\ge\pi,\qquad
        \psi_{H,x}(t_G)=\pi\quad\Longleftrightarrow\quad
                   H\text{ is trivial over }G-v .
                  \tag{2}
$$

There is no bound on the number of disjoint negative cycles allowed by this rule, even within a single component of $G-v$. For instance start with negative triangles at the leaves of a binary tree. At each internal node form a triangle whose two other vertices are the roots of its two child graphs. Use trivial transport on the new triangle. Mark the root at the top. The two child roots and their joining edge form $D$ at each test 4.

## 2. A phase inequality on two independent copies

Let $D$ be connected, $h\ge0$ nonzero, and $Y>0$ coordinatewise inside the first region $K_D$, so $Z_D(i sY)>0$ for $0\le s\le1$. Define
$$
 Z_T(z)=\sum_{\sigma}\left(\prod_{j\in T}\sigma_j\right)
        \exp\left(\sum_{ij}J_{ij}\sigma_i\sigma_j+\sum_j z_j\sigma_j\right),
 \qquad
 \theta_T(h;Y)=\arg Z_T(h+iY).
$$
Here $Z_\varnothing=Z_D$, and the arguments are continued from zero angles. For any $T$ the insertion is equivalent to shifting the angles in $T$ by $\pi/2$ and multiplying by $i^{-|T|}$. The boundary Lee–Yang theorem gives nonvanishing for all real angles. At zero angles $Z_T(h)>0$ by the ferromagnetic expansion, using connectivity and at least one positive field. Each $\theta_T$ is nondecreasing in the angles by the same shifted representation and the real part of the one-site magnetization.

**Lemma 2.** For $1\le |T|\le2$,
$$
                        \theta_T(h;Y)>\theta_\varnothing(h;Y). \tag{3}
$$

**Proof.** We check that $\operatorname{Im}(Z_T/Z_D)>0$ along the ray except at its start. For a single spin $j$, duplicate the partition with its complex conjugate, writing the conjugate after spin reversal. The sum spin $p=(\sigma+\tau)/2$ carries the imaginary fields and the difference spin $q=(\sigma-\tau)/2$ carries the real fields. Inserting $p_j$ gives $i|Z_D|^2\operatorname{Im}m_j$ before normalization. Expanding the $q$-interactions and real fields exactly as in [W, (7.3)–(7.5)](https://arxiv.org/pdf/2612.02542) gives
$$
 |Z_D(h+iY)|^2\operatorname{Im}m_j
    =\sum_{U:\,j\notin U} c_\varnothing(U)
                F_{D-U}(Y)^2 M_{D-U,j}(Y).
$$
Here $F_X(Y)=Z_X(iY)$ on restricted coordinates, $M_{X,j}=-i\langle\sigma_j\rangle_{X,iY}$, and the current coefficients are nonnegative with $c_\varnothing(\varnothing)=1$. The empty term is strictly positive. Every term is nonnegative since vertex deletion preserves the first region.

For distinct $j,k$ use [W, Lemma 7.5](https://arxiv.org/pdf/2612.02542). The imaginary part of the two-spin moment is a nonnegative sum. Choose a shortest path from the positive support of $h$ to $\{j,k\}$, ending at $j$ after relabelling. Its vertex set $U$ avoids $k$. The term with one real-field insertion and one copy of each edge of this path gives positive weight to $F_{D-U}(Y)^2 M_{D-U,k}(Y)$. This is positive, also for a path of length zero. These arguments hold with $sY$ for every $0<s\le1$. The ratio starts positive real, so its continuous argument lies in $(0,\pi)$ at the endpoint. This proves (3). $\square$

For a set of vertices $R\subseteq V(D)$, take two copies of $D$ with identical fields $h+iY$. Multiply their joint weight at every $j\in R$ by $1$ when the two spins agree and by $b_j\in[-1,1]$ when they disagree. Denote the resulting sum by $L(b,h;Y)$ and its continuous argument by $\ell(b,h;Y)$.

**Lemma 3 (corner reduction).** For any finite $R$, any real angles $Y$ and the stated real fields,
$$
              \ell(b,h;Y)\ \ge\
                2\min_{T\subseteq R}\theta_T(h;Y). \tag{4}
$$
In particular for $Y>0$ in $K_D$ and $|R|\le2$,
$$
              \ell(b,h;Y)\ge 2\theta_\varnothing(h;Y),              \tag{5}
$$
with strict inequality if any $b_j<1$.

**Proof.** For two spins of product $p$, the multiplier is $((1+b)+(1-b)p)/2$. Hence
$$
 L(b,h;Y)=2^{-|R|}\sum_{T\subseteq R}
           \prod_{j\in T}(1-b_j)\prod_{j\in R\setminus T}(1+b_j)
                         Z_T(h+iY)^2 .
 \tag{6}
$$
At $Y=0$ this is strictly positive, including on the boundary of the parameter cube.

For every real $Y$ the sum is nonzero. For $0<b_j\le1$ a link is a ferromagnetic edge of coupling $-\tfrac12\log b_j$, up to a positive factor. A zero factor for disagreement identifies the two vertices. A negative $b_j$ gives the link with parameter $|b_j|$ times the product of the two spins, hence shifts the two angles by $\pi/2$ up to a constant phase. After these operations each component carries some positive real field. Apply the boundary Lee–Yang theorem. In particular the argument $\ell$ is defined jointly on the whole parameter cube and all angles, continuously from zero angles. It is nondecreasing in every angle at fixed $b$, again by the real parts of the magnetizations, allowing the fixed shifts and identifications.

Fix all coordinates of $b$ except one. Its variation traces a segment $A+sB$ missing zero. The derivative of the unwrapped argument has numerator $\operatorname{Im}(\bar A B)$ and denominator $|A+sB|^2$. Its sign cannot change. Thus a minimum over the cube occurs at a corner. At a corner with negative coordinates $T$ equation (6) gives precisely $Z_T^2$. Continuation from zero angles gives the factor two in (4) without a choice of branch.

Equation (5) follows by Lemma 2. If an interior value of one coordinate occurs at a global minimum, the phase is constant on that coordinate segment. Thus if some $b_j<1$ attained equality one could take $b_j=-1$ and then successively take all other parameters to minimizing endpoints. The resulting nonempty corner would attain equality, contradicting Lemma 2. $\square$

The proof uses the continuous phase on a segment missing the origin. There is no claim that squaring all the marked moments preserves the sign of their imaginary parts relative to $Z_D^2$.

## 3. Compressing an attached graph

Use $0<t\le t_G$. For each attachment $A_j$ in test 4 put
$$
    \beta_j=\psi_{A_j,r_j}(t),\qquad
    \gamma_j=\Psi_{\widehat A_j,r_j}(t).
$$
Put the full field of $r_j$ on the attached side. With the spin at $r_j$ prescribed, the two weights on the base are proportional to $e^{i\beta_j}$ and $e^{-i\beta_j}$ with the same positive modulus. With the two lifted spins prescribed, the table of the restricted cover is a positive multiple of
$$
             \begin{pmatrix} e^{i\gamma_j} & b_j\\
                                b_j & e^{-i\gamma_j}
             \end{pmatrix},\qquad -1\le b_j\le1 .                 \tag{7}
$$
Indeed the sheet swap and spin reversal give a real off-diagonal entry. The determinant is nonnegative by the sum of squares in [PinnedPhase.md, Section 5](PinnedPhase.md), or [W, Corollary 7.6](https://arxiv.org/pdf/2612.02542) with the denominator cleared. If the restricted cover is connected the spanning current gives strictly positive determinant, hence $|b_j|<1$. In a trivial restriction $b_j=1$ and $\gamma_j=2\beta_j$. The diagonal entries never vanish by the pinned Lee–Yang theorem.

Each $A_j$ is a proper connected subgraph of $G$ and has $t_{A_j}>t_G$ by strict deletion (one may first pass to the induced graph). By induction $\gamma_j\ge2\beta_j$. Write $Y$ for the angles on $D$ obtained by putting $\beta_j$ at $r_j$ and $t$ elsewhere. Write $Y'$ for the vector with $\gamma_j/2$ in place of $\beta_j$, so $Y'\ge Y>0$. The product of the single-spin tables gives $F_B(t)$ as a positive multiple of $F_D(Y)$. The same holds along the entire increasing path from zero to $t$. Since $t<t_B$, this path stays in the first region, by [W, Lemma 7.2](https://arxiv.org/pdf/2612.02542). Thus $Y\in K_D$.

Pinning $v$ to plus induces nonnegative real fields $h_u=\sum_{e:vu}J_e$ on $D$, not all zero. Pinning both lifts of $v$ to plus induces their pullback. Since the restricted cover of $D$ is trivial, the phases contributed by $B$ and $\widehat B$ to the respective pinned sums are exactly
$$
                 \theta_\varnothing(h;Y),\qquad \ell(b,h;Y').
$$
The equalities are for the continuous phases since all suppressed moduli are positive and (6) is nonzero throughout the continuous change of the parameters. Even if a branch table has passed a zero of its unpinned partition, (7) still applies. By monotonicity and (5),
$$
              \ell(b,h;Y')\ge\ell(b,h;Y)
                                \ge2\theta_\varnothing(h;Y).
                  \tag{8}
$$
If the cover of $B$ is nontrivial, one of the attachments has nontrivial restriction, since a simple cycle cannot traverse two pieces joined at an articulation vertex. Then one $|b_j|<1$, giving strictness.

## 4. Completion of the induction

The single-vertex case is immediate. In tests 1 and 2 the phase comparison for a component is exactly Section 3 of [PinnedPhase.md](PinnedPhase.md). In test 3 its Section 4 uses only the inductive two-plus comparison at $b$, so the same argument applies with our enlarged class. Test 4 follows from (8). The unrestricted arguments add over components. The direct field at the mark contributes $t$ on the base and $2t$ in the lifted sum. This proves (1), with strictness as claimed. If the cover over $G-v$ is trivial, the two-plus partition is exactly the square of the pinned base partition.

For (2), the imaginary part of the single-plus sum at $x$ is the same as that of the two-plus sum since the mixed entry is real. Both arguments increase strictly, starting from zero. Their first positive multiples of $\pi$ therefore occur at the same $t$. Since $\psi_{G,v}(t_G)=\pi/2$, equation (1) gives (2) including the equality criterion. $\square$

## 5. A seven-vertex example and checks

Take a triangle on $v,0,1$ with a triangle attached at $0$ and one at $1$. Use a negative cycle on each attached triangle and trivial transport on the first triangle. Set $e^{2J}=16$ on all edges. There is one component $B$ after deleting $v$. The first test fails since the two negative triangles are disjoint. The third fails since $v$ has two neighbours. For the second test, put $u=\arctan(1/6)$. Every spin configuration on $G$ has positive real angular factor up to $u$ since $7u<\pi/2$, so $t_G>u$. On the twelve-vertex $\widehat B$ the integer sum
$$
    \sum_{\sigma}16^{\#\text{ agreeing edges}}
                 \prod_j(6+i\sigma_j)
      =-143469208983572142517187694
$$
is strictly negative. It is a positive multiple of $F_{\widehat B}(u)$, so $t_{\widehat B}<u$. Thus test 2 also fails. Test 4 works with the edge $01$ as $D$. In particular (2) is strict at the lifts of $v$.

[JunctionsCheck.py](JunctionsCheck.py) enumerates the example, checks 180 rotated moment signs and 360 duplicated-spin identities with exact integer arithmetic. See the [output](JunctionsCheck.log). [Junctions.lean](Junctions.lean) proves the link algebra, the orientation identity for a segment, and the finite-dimensional endpoint reduction given the coordinatewise bound. See its [compiler report](Junctions.log) and [kernel replay](Junctions.replay). The analytic phase and graph arguments are not formalized.

Equation (4) has no bound on $|R|$. Extending (3) to arbitrary nonempty $T$ would remove the two-vertex limit from test 4. This note does not assume that extension or prove the unrestricted double-cover phase conjecture.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
