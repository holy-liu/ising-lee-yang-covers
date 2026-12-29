# Spin insertions move the first Lee–Yang zero toward the origin

*Research manuscript · 30 December 2026 · Preliminary, for independent review*

We prove a comparison on a single graph for an arbitrary even product of spins. We also determine all equality cases, including directions supported on very few vertices. The proof uses a differential equation on the ordinary first-zero surface. An application removes the bound on the number of attachment sites in a recursive test for double covers.

## 1. Statement

Let $X$ be a finite connected loopless graph with couplings $0<J_e<\infty$. Parallel edges may be combined. For even $S\subseteq V(X)$ put
$$
 F_S(y)=\sum_{\sigma\in\{-1,1\}^{V(X)}} \sigma_S
   \exp\left(\sum_{uv\in E(X)}J_{uv}\sigma_u\sigma_v
                         +i\sum_v y_v\sigma_v\right),
 \qquad \sigma_S=\prod_{v\in S}\sigma_v .
$$
Write $F=F_\varnothing$. For $0\ne\lambda\ge0$ write $t_S(\lambda)$ for the first positive zero of $t\mapsto F_S(t\lambda)$ and let
$$
 K_S=\{y\ge0:F_S(sy)>0\text{ for }0\le s\le1\},\qquad K=K_\varnothing .
$$
The inserted weights can have either sign. Spin reversal makes $F_S$ real and the high-temperature expansion gives $F_S(0)>0$. Indeed a collection of paths pairing the vertices of $S$, counted modulo two, supplies a positive term.

Use the usual decomposition into blocks, with bridges counted as two-vertex blocks. For a block $B$ let $\rho_B$ fix $V(B)$ and send every outside vertex to the unique vertex through which it reaches $B$. Define
$$
 S_B=\{u\in B: |S\cap\rho_B^{-1}(u)|\text{ is odd}\},\qquad
 W_B=\rho_B(\operatorname{supp}\lambda).
$$
The projection counts marked spins by parity and active sites by presence.

**Theorem 1.** For every such $X,J,S,\lambda$,
$$
                    t_S(\lambda)\le t_\varnothing(\lambda),
             \qquad K_S\subseteq K.                              \tag{1}
$$
Equality of the two first zeros holds if and only if
$$
         S_B=\varnothing\quad\text{for every block }B
                                  \text{ with }|W_B|\ge2.        \tag{2}
$$
In particular the inequality is strict for every nonempty even $S$ if all coordinates of $\lambda$ are positive. With just one active vertex there is always equality.

The graph and the field support are unrestricted. This settles the single-graph comparison left open in [TwistDescent.md](TwistDescent.md) and [FourReplicas.md](FourReplicas.md). The proof below is independent of their special cases. The comparison of first zeros under general graph coverings is a separate question.

## 2. First regions and pinned arguments

Let $P_j^S$ be the subsum fixing $\sigma_j=+1$ and $\psi_j^S$ its continuous argument with $\psi_j^S(0)=0$. Since
$$
 F_S(y)=i^{-|S|} F(y+(\pi/2)\mathbf1_S),
$$
the nonvanishing of the pinned sum at all real angles follows from the boundary Lee–Yang theorem. In detail, pinning supplies a nonzero nonnegative real field on every remaining component, and the same shift works for the pinned sum. The two pin values are complex conjugates, so $F_S=2\operatorname{Re}P_j^S$. At every real zero of $F_S$ all partial angular derivatives are nonzero and have the same sign by the shift and [Watanabe, Lemma 2.14](https://arxiv.org/pdf/2612.02542).

The derivative of $\psi_j^S$ in $y_j$ is one. Each other derivative is independent of $y_j$ and is strictly positive. To see this, vary $y_j$ until $F_S=0$. At that point
$$
            \partial_k\psi_j^S=\partial_k F_S/\partial_j F_S>0 .
$$
This proves strict coordinate monotonicity everywhere. Along every nonzero nonnegative ray the first zero exists, is simple and occurs at phase $\pi/2$. In particular
$$
 K_S=\{\psi_j^S<\pi/2\},\qquad
 \overline K_S=\{\psi_j^S\le\pi/2\}                               \tag{3}
$$
in the nonnegative orthant. Every coordinate is at most $\pi/2$ on the closed region and strictly less if there is another positive coordinate. A genuine coordinate decrease from a first zero puts us in the open region. The regions and first zeros vary continuously with the couplings while the positive edges keep the graph connected. For example the pinned phase is continuous by continuation along each radial segment and remains well defined when a nonbridge is deleted.

For later use, along a nonnegative ray a point $y$ belongs to $\overline K_S$ exactly when $F_S(sy)\ge0$ for $0\le s\le1$. An earlier zero would be simple and change sign. Consequently both closed-region membership and the ordinary first-zero condition pass to limits under uniform convergence along the segments, provided the limiting functions are again of this type and the limiting direction is nonzero in the first-zero case.

If (1) holds for all directions on $X$, it implies
$$
 \psi_j^S(y)\ge\psi_j^\varnothing(y)\quad(y\in\overline K),
 \qquad -\partial_j\log F_S(y)\ge-\partial_j\log F(y)\quad(y\in K_S).
                                                                    \tag{4}
$$
Indeed increase $y_j$ by $\pi/2-\psi_j^\varnothing(y)$ to reach an ordinary first zero. The inserted phase there is at least $\pi/2$, and both phases increase by the same amount. For the second claim use $-\partial_j\log F_S=\tan\psi_j^S$. In the first claim equality is equivalent to equality of first zeros at the completed vector.

**Splitting at a cut vertex.** Let $X=X_1\cup X_2$ with connected pieces meeting just at $j$. Split $S$ between them away from $j$ and include $j$ in each part as needed to make its size even. The resulting $S_i$ have symmetric difference $S$. Assign the full angle at $j$ to one piece. The pinned sums multiply, so the phases add, for both models. At an ordinary first zero the two ordinary phases are nonnegative and sum to $\pi/2$. Each piece therefore lies in its ordinary closed first region. If (1) is known for both pieces in all directions, (4) adds to give (1) on $X$.

For equality, complete each piece to its ordinary first zero at $j$ by adding the other piece's ordinary phase. Equality on $X$ holds precisely when both completed pieces have equality, by the last sentence after (4). The other piece contributes a positive angle exactly when its assigned vector is nonzero. Thus completion projects active sites onto each piece by presence. The adjustment to $S_i$ projects the marks by parity. Composing these projections gives exactly $W_B,S_B$ on the blocks of each piece. Consequently (2) also passes through every such split.

## 3. An equation on the first-zero surface

Vary one edge strength $J=J_{ki}$ and its endpoint angles $a=y_k$, $z=y_i$, fixing everything else. Write $U=F_S$. Close to any ordinary first zero use $a=\phi(J,z)$ to solve $F=0$, possible because $F_a\ne0$. Nearby nonnegative points of this surface are still first zeros by simplicity and positivity before the endpoint. At a point with $a>0$,
$$
                              \phi_J\le0 .                           \tag{5}
$$
In fact weakening the coupling preserves ordinary first-region membership by [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). Hence the critical angle with the other angles fixed cannot decrease on weakening. This input applies to the ordinary model only.

Termwise differentiation gives, for **both** $L=F,U$,
$$
                L_{JJ}=L,\quad L_{aa}=-L,\quad L_{Ja}=L_z .        \tag{6}
$$
Here the subscripts on $L$ are partial derivatives with all other arguments fixed. The last identity uses $(\sigma_k\sigma_i)i\sigma_k=i\sigma_i$. Differentiating the implicit equation once in $z$ and twice in $J$ gives
$$
     F_z+\phi_z F_a=0,\qquad 2\phi_J F_z+\phi_{JJ}F_a=0,
             \qquad \phi_{JJ}=2\phi_J\phi_z .
$$
Consequently $f(J,z)=U(J,\phi(J,z),z)$ satisfies
$$
                  f_{JJ}=(1-\phi_J^2)f+2\phi_J f_z .
$$
When both angles are below $\pi/2$, let $n=\cos\phi\cos z$ and $Q=f/n$. There is no coupling normalization. We have
$$
 \frac{n_z}{n}=-\tan\phi\,\phi_z-\tan z,\qquad
 \frac{n_J}{n}=-\tan\phi\,\phi_J,\qquad
 \frac{n_{JJ}}n=-\phi_J^2-2\tan\phi\,\phi_J\phi_z .
$$
Substitution gives the key equation
$$
 \boxed{\quad Q_{JJ}-2\tan\phi\,\phi_J Q_J
             =(1-2\phi_J\tan z)Q+2\phi_J Q_z .\quad}               \tag{7}
$$

At a local maximum with $J>0$, $a>0$, $z\ge0$ and $Q\ge0$ we have $Q_J=0$, $Q_{JJ}\le0$, $Q_z\le0$. The last inequality includes a right derivative when $z=0$. By (5) and (7),
$$
                         0\ge Q_{JJ}\ge Q\ge0.                    \tag{8}
$$
This excludes a positive maximum. At a zero maximum it forces second-order contact in the edge parameter.

## 4. Excluding a counterexample

Suppose there is a failure of (1). Take an ordinary first-zero vector $y$ still in $K_S$. Among all such examples minimize, in order, the number of vertices, the number of edges after merging parallels and the number of positive angles. There is no cut vertex by Section 2.

There must be at least three positive angles. With just one, the two normalized functions are the same cosine. With two, say $a,z$ at $k,i$, the inserted function divided by $U(0)\cos a\cos z$ is
$$
              1-\frac{\langle\sigma_S\sigma_k\sigma_i\rangle_0}
                       {\langle\sigma_S\rangle_0}\tan a\tan z .
$$
The ordinary two-point expectation is no greater than the fraction by the second Griffiths inequality, so the expression is nonpositive at an ordinary first zero. The brackets here are ordinary expectations at zero field.

Choose an edge incident with a positive angle. Deleting it leaves a connected graph. Vary its strength $0\le J<\infty$ and the two angles $0\le a,z\le\pi/2$ as in Section 3. At least one fixed angle remains positive. Consider the set where the vector is an ordinary first zero and lies in $\overline K_S$ for the current couplings. It is compact on each bounded closed interval of $J$ by Section 2. Both angles are below $\pi/2$ there. The continuous quantity
$$
                         \frac{U}{\cos a\cos z}                     \tag{9}
$$
is positive somewhere.

**The end at infinity.** Along every sequence in this set with $J\to\infty$, take a subsequence on which the angles converge. For either function we have the exact formula
$$
 e^{-J}L(J,a,z)=L^{=}(a+z)+e^{-2J}L^{\ne}(a-z).
                                                                    \tag{10}
$$
The remaining angles are suppressed. The first term is the contracted partition, with marks combined modulo two, and the second is a uniformly bounded finite sum over opposite endpoint spins. The formula applies along the radial segments as well, scaling all angles together. The contracted graph is connected. The limiting vector with merged angle $b_*=\lim(a+z)$ is an ordinary first zero and lies in the inserted closed first region on that graph, by the uniform convergence criterion in Section 2. In particular $b_*<\pi/2$ since a fixed angle remains positive. By minimality on vertices,
$$
                      F^{=}(b_*)=U^{=}(b_*)=0 .
$$
All other angles are fixed at the endpoints of the segments. The derivative of $F^{=}$ in the merged angle is nonzero at $b_*$. Since the full ordinary function vanishes, (10) and the mean value theorem give $a+z-b_*=O(e^{-2J})$. It follows that $U^{=}(a+z)=O(e^{-2J})$, so $U=O(e^{-J})$. Both cosines in (9) stay bounded away from zero. Thus (9) tends to zero. This argument applies to a convergent subsequence of every proposed violating sequence.

There is therefore a positive maximum at finite $J$. The edge cannot have $J=0$ by minimality on edges. The two variable angles cannot both be zero by minimality on positive angles. Exchange the endpoints if necessary so $a>0$. At this maximum the point is in $K_S$ since its inserted endpoint is positive. This condition is open, so the maximum restricts to a local maximum in the coordinates of Section 3, including the possible boundary $z=0$. Equation (8) is a contradiction. This proves (1) and hence (4).

## 5. Propagation of equality

Suppose $F$ and $U$ have their first zeros at the same vector, with at least two active sites. For any nonbridge edge incident with an active vertex $k$, keep all angles except $a=y_k$ fixed.

**Lemma 2.** We may weaken this edge all the way to deletion, increasing $a$ as necessary to stay at the ordinary first zero. Equality of first zeros persists throughout.

**Proof.** At the initial point, $Q$ of Section 3 has a local maximum of zero on the ordinary surface in the nonnegative orthant. Indeed the inserted pinned phase there is $\pi/2$, is continuous nearby and is at least $\pi/2$ along the nearby ordinary first-zero surface by (1). Thus $U\le0$ on that part of the surface. By (8),
$$
                           Q=Q_J=Q_{JJ}=0 .
$$
Fix $z$. For each $L=F,U$ write
$$
                   L=A_L(J)\cos a+B_L(J)\sin a ,
$$
where the coefficients are linear combinations of $e^J,e^{-J}$. On the ordinary zero surface, $B_F=F_a\cos a\ne0$ and
$$
                Q=\frac{A_U B_F-B_U A_F}{B_F\cos z}.
$$
The numerator has a zero with its first two derivatives zero. It is a linear combination of $e^{2J},1,e^{-2J}$ and therefore vanishes identically. Equivalently, multiplication by $e^{2J}$ gives a quadratic in $e^{2J}$ with a triple root.

To continue down to $J=0$, note that setting $a=0$ gives an interior ordinary point, which remains interior under weakening. The ordinary critical angle is $\pi/2$ minus the pinned phase at $a=0$. It varies continuously, remains positive and is strictly below $\pi/2$ because another active site remains and the graph stays connected. The determinant identity now gives $U=0$ at each of these ordinary zeros. The inserted pinned phase there is continuous with values in $\pi/2+\pi\mathbb Z$, so it stays at $\pi/2$. This proves the lemma. $\square$

## 6. Classifying equality

Proceed by induction on the number of vertices. The one-site case is immediate. Section 2 handles cut vertices, so consider a single block with at least two active sites $k,l$. We show that $S\ne\varnothing$ precludes equality. This includes a bridge.

Suppose equality holds. The graph $Y=X-k$ is connected. For **any** chosen neighbour $r$ of $k$, use Lemma 2 successively to delete all other edges at $k$. Each deletion preserves connectivity. Only the angle $a$ at $k$ is changed, and it stays in $(0,\pi/2)$. With $x=\tanh J_{kr}$ the sum over the resulting leaf $k$ transmits to $r$ the additional ordinary angle
$$
                   \eta=\arctan(x\tan a).
$$
When $k\notin S$ the same transmission applies to $U$. When $k\in S$ the inserted leaf contributes a factor $\sigma_r$ and the additional angle
$$
                   \eta'=\arctan(\tan a/x)>\eta .
$$
Indeed after removing $2\cosh J_{kr}$ the two leaf sums are $\cos a+i\sigma_r x\sin a$ and $\sigma_r(x\cos a+i\sigma_r\sin a)$ respectively, with the displayed spin factor extracted in the second case. The moduli removed are positive. The new mark set is $S$ if $k$ is unmarked and $(S\setminus\{k\})\triangle\{r\}$ otherwise.

These transmissions take first zeros to first zeros on $Y$. To verify this along the original ray, scale $a$ and all other angles together from zero to their final values. Each resulting vector on $Y$ increases continuously from zero, and the partition stays positive before its endpoint. The pinned phase therefore reaches $\pi/2$ for the first time there, as required by (3).

If $k\in S$, the inserted first-zero vector on $Y$ strictly dominates the ordinary one at $r$ and agrees elsewhere. By (3) the ordinary vector would lie in the inserted open region, contradicting (1). Thus $k\notin S$. Now for **every** choice of $r$ the graph $Y$ has equality with the same nonempty even set $S$ and active sites including $r$ and $l$.

Some block $B$ of $Y$ has nonempty projected mark set. Otherwise successive cut-vertex splitting, in which the two mark sets have symmetric difference the parent set, would give $S=\varnothing$. In particular $Y$ has at least two vertices. Put $w=\rho_B(l)$ in $Y$. There is a neighbour $r$ of $k$ with $\rho_B(r)\ne w$. Indeed if all neighbours projected to $w$, deleting $w$ from $X$ would separate $k$ from $B\setminus\{w\}$. This contradicts the absence of a cut vertex. For this choice of $r$ there are at least two distinct projected active sites on $B$ and a nonempty projected mark set, contradicting the inductive equality criterion on $Y$. This proves necessity. Sufficiency on a single block follows from $S=\varnothing$ or a single active angle, completing the induction. $\square$

For example, a pair of marks on a branch joined to the active part at a single articulation can disappear by parity. On a two-connected graph two active sites anywhere already force strictness for every nonempty even insertion.

## 7. An application to double covers

On a connected graph $D$ let $Z_T(h+iY)$ denote the partition sum with the product of spins in $T$ inserted, now allowing either parity. Assume $h\ge0$ is nonzero. Write $\theta_T(h;Y)$ for its continuous argument starting at $Y=0$. At zero angles the partition is positive by the high-temperature expansion including the external field, and nonvanishing at all real angles follows from the shifted Lee–Yang theorem.

**Corollary 3.** If $Y\ge0$ and $\theta_\varnothing(h;Y)\le\pi/2$, then
$$
                        \theta_T(h;Y)\ge\theta_\varnothing(h;Y)
                                      \quad\text{for every }T.     \tag{11}
$$
This is strict for nonempty $T$ when $Y>0$ coordinatewise and $\theta_\varnothing(h;Y)<\pi/2$.

Add a vertex $v$ joined to each $u$ with $h_u>0$ by an edge of coupling $h_u$. Use zero angle at $v$ and take the even set $S=T$ or $T\cup\{v\}$ according to parity. Pinning $v$ to plus identifies the two phases with those of (4) on the augmented graph. By (3) the point is in the ordinary closed region. Apply (4). Under the strictness assumptions completion at $v$ gives a fully positive ordinary first-zero vector, so Theorem 1 excludes equality.

**Corollary 4.** In test 4 of [Junctions.md, Section 1](Junctions.md), remove the restriction on the number of distinct attachment sites at every stage of the recursion. Both the two-plus comparison and its equality criterion still hold. In particular for every connected double cover satisfying these tests at $v$ and either lift $x$,
$$
           \psi_{H,x}(t_G)\ge\pi,\qquad
           \psi_{H,x}(t_G)=\pi\ \Longleftrightarrow\
                    H\text{ is trivial over }G-v .
$$
Here $t_G$ is the ordinary first zero of the base in a common field and the phases have no spin insertions.

Indeed at $0<t\le t_G$ the compression in [Junctions.md, Section 3](Junctions.md) gives $Y>0$ on a connected piece with trivial restricted cover. Its ordinary phase $\theta_\varnothing(h;Y)$ is at most $\pi/2-t$, since the base pinned phase is at most $\pi/2$, includes the direct angle $t$ and has nonnegative component contributions. Thus (11) applies to *every* corner of the parameter cube in Lemma 3 of that note, strictly at each nonempty corner. That lemma and the induction in Sections 3–4 there give the claims. Trivial transport on the central piece remains a hypothesis of this test. The general pinned phase question [W, Conjecture 12.1](https://arxiv.org/pdf/2612.02542) is left open here.

## 8. Independent checks and scope

[SpinInsertion.lean](SpinInsertion.lean) verifies the scalar algebra in the implicit differentiation, numerator equation, division by the two cosines, maximum sign test, determinant and triple-root argument, and leaf tangent comparison. See the [compiler report](SpinInsertion.log) and [kernel replay](SpinInsertion.replay). The analytic and graph-theoretic proof is given above, without an end-to-end formalization.

[SpinInsertionCheck.py](SpinInsertionCheck.py) uses integer spin sums on 17 graphs, including dense blocks, bipartite graphs and graphs with several cut vertices. The [output](SpinInsertionCheck.log) records 288 ordinary boundary points, 97,920 even insertion tests, 18,167 equalities and 79,753 strict inequalities. The predicted equality sets are computed from block projections independently of the spin sums.

The test increases one angle at a time. Prior to the last step their sum is below $5/4$, so the ordinary partition is positive by inspection of the spin sum. The last tangent is chosen exactly to reach an ordinary zero, allowing a right angle for a single active site. A coordinate step of length at most $\pi/2$ from a positive value can cross at most one zero since the dependence is sinusoidal. A nonpositive inserted value at a proper prefix rules out equality by strict phase monotonicity. Otherwise the last sign distinguishes strict inequality from equality. These finite checks support the proof and are not used as assumptions.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
