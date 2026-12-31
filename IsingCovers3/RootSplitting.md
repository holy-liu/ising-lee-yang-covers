# Two local comparison rules for rooted Lee–Yang moments

*29 December 2026 · Analytic research note*

All graphs are finite, with nonnegative ferromagnetic couplings and nonnegative integer multiples of $h$ at the vertices. Use $\lambda=\tanh h$, $w=1-\lambda^2$, $g_x=\langle\sigma_x\rangle/\lambda$, $C_{uv}=\langle\sigma_u\sigma_v\rangle$, $\chi_{uv}=C_{uv}-\lambda^2g_u g_v$, and $L(x;u,v)=\partial_{J_{uv}}g_x$. The order $\succeq$ is coefficientwise at $w=0$. We use the connected-component identities, coupling comparisons and normalization of [HighField.md](HighField.md).

When restoring an edge of reduced coupling $t=\tanh J$ at $u,v$, the normalizing factor after removing $\cosh J$ is $1+tC_{uv}$. Its inverse has nonnegative coefficients, as it is a positive constant times a normalized deletion ratio. This also applies to two or more restored edges with their joint normalizing factor. In particular if $a,b$ are rooted series of independent graphs, $(1+t\lambda^2 ab)^{-1}\succeq0$ and $1-\lambda^2ab\succeq0$.

## 1. Splitting an edge at the marked vertex

Let $X$ be a graph with vertices $u,v$. Compare the result of adding $uv$ at coupling $J$ to the following alternative: take an independent copy of $X-u$ and connect $u$ instead to its copy of $v$, with the same coupling. Denote the new graphs by $G,Y$ respectively.

**Proposition 1.** $g_{Y,u}\succeq g_{G,u}$. In the independent graph one may replace the copy of $X-u$ by **any** graph having a marked vertex with rooted series at least $g_{X-u,v}$.

**Proof.** Write $a=g_{X,u}$, $b=g_{X,v}$, $c=g_{X-u,v}$, $C=C_{X;uv}$ and $L=L_X(u;u,v)=b-aC$. Restoration gives the values
$$
 g_{G,u}=\frac{a+t b}{1+t C},\qquad
 g_{Y,u}=\frac{a+t c}{1+t\lambda^2 a c}.
$$
The numerator after subtraction over the two denominators equals
$$
       t\big(\chi_{uu}c-L+t c\,\chi_{uv}\big).
 \tag{1}
$$
In [HighField.md, (5)](HighField.md), the second sum vanishes for $x=u$. Every term of the first sum contains a rooted series $g_{X-U,v}\preceq c$ because $u\in U$. Dropping the exclusion and applying the covariance formula shows $L\preceq\chi_{uu} c$. This proves the comparison. The same reasoning applies to any larger $c$. $\square$

More generally attaching an independent graph with rooted series $b$ to one with rooted series $a$ gives the operation
$$
             F_t(a,b)=\frac{a+t b}{1+t\lambda^2 ab}.
$$
It is increasing in each argument on these realizable series. The respective numerators of the two differences after clearing both denominators are
$$
 (a'-a)(1-t^2\lambda^2 b^2),\qquad t(b'-b)(1-\lambda^2 a^2).
$$
Use $\chi_{bb}=1-\lambda^2 b^2$ in the first factor, where the double subscript denotes the spin with series $b$. The same identities hold for $t=1$ by identifying the two vertices, adding their field units. The denominator has positive constant term, and convergence of coefficients follows by the finite activity-polynomial argument.

## 2. Free paths and a criterion for a lifted star

For a graph $G$ rooted at $u$, let $T(G,u)$ be the tree of vertex-simple paths starting at $u$, with inherited fields and edge couplings as in [PathTree.md](PathTree.md).

**Theorem 2.** $g_{T(G,u),u}\succeq g_{G,u}$ at every order. Consequently if the lifted simple paths from $x$ have distinct endpoints then (LT) of [W, Section 12.3](https://arxiv.org/pdf/2612.02542) holds at $x$.

**Proof.** Apply Proposition 1 at $u$ to the incident edges, one at a time. At each step the new branch at the far end $v$ need only be a copy of $G-u$ with root $v$. Deleting $u$ at that step separates all previously detached copies and leaves the original $G-u$ intact. Hence their presence does not change the needed far-end series. Once all edges have detached, discard any disconnected components. Induct on the number of vertices in each remaining branch, using monotonicity of $F_t$ to replace each copy by its free tree. These are exactly the subtrees of $T(G,u)$. If the endpoints of the lifted paths are distinct, the tree embeds as a rooted subgraph of the lift. Apply coupling monotonicity. $\square$

There is a more local consequence. Suppose a lift $x$ of $u$ has the following property. In $H-\pi^{-1}(u)$, each of its incident edges goes into a separate component isomorphic, as a labelled covering, to the corresponding component of $G-u$, except that **one group of edges** may go into the same such copy. Then (LT) holds at $x$. Indeed detach every edge outside that group by Proposition 1, retaining the group in the original graph. The resulting rooted graph embeds in $H$ after irrelevant components are discarded. If $G-u$ has several components one may retain one group **per component** by the same argument. In particular for degree at most three at $u$, triviality of the cover restricted to $G-u$ suffices. Every partition of at most three edges has at most one nonsingleton part.

This local criterion does not require triviality on all the fibres. For example a root joined to distinct copies may use a nontrivial lifted component for a singleton edge if that component's rooted comparison is known independently, by the last part of Proposition 1.

## 3. Replacing a single bond by two bonds to an arbitrary exterior

Let $X$ have distinct $u,v$ and an arbitrary mark $x$. Let $E$ be a disjoint graph with distinct $u',v'$, possibly in different components. Use the abbreviations
$$
 a=g_{X,u},\quad b=g_{X,v},\quad a'=g_{E,u'},\quad b'=g_{E,v'},\qquad
 C=C_{X;uv},\quad B=C_{E;u'v'},\quad
 \chi=C-\lambda^2ab,\quad \psi=B-\lambda^2 a'b'.
$$
Let $G$ be $X$ with $uv$ added, and $Y$ be $X\sqcup E$ with $uv'$ and $vu'$ added, all with the same reduced coupling $t$.

**Theorem 3.** If $a'\succeq a$ and $b'\succeq b$, then
$$
                            g_{Y,x}\succeq g_{G,x}.\tag{2}
$$
The hypothesis makes no comparison of $C$ and $B$, and $E$ need not be made of copies of $X$.

**Proof.** Denote $g=g_{X,x}$, $L=L_X(x;u,v)$,
$$
 P=1+tC,\quad W=1+t\lambda^2(ab'+ba')+t^2CB,\qquad
 A=\chi_{X;xu}b'+\chi_{X;xv}a'.
$$
Direct multiplication of the edge factors, using independence of $X,E$, gives
$$
 g_{G,x}=g+\frac{tL}{P},\qquad
 g_{Y,x}=g+\frac{t A+t^2 B L}{W}.
$$
After subtraction the numerator over $PW$ is
$$
 t\big[P(A-L)+t L\big(\chi+\psi+\lambda^2(a'-a)(b'-b)\big)\big].
 \tag{3}
$$
The factor $\lambda^2=1-w$ in the last term precludes a direct coefficient argument.

Pair the $u$ part of the covariance expansion of $A$ with the $u$ part of the response expansion of $L$. In the notation of [HighField.md, (4)–(5)](HighField.md), for $U\ni x,u$ the summands are $T_X(U;x,u)b'$ and $T_X(U;x,u)k$ respectively, with $k=g_{X-U,v}$ if $v\notin U$ and $k=0$ otherwise. Thus $b\succeq k$. The contribution to the bracket in (3), apart from the common factor $T_X(U;x,u)$, has the following identity:
$$
\begin{aligned}
 &P(b'-k)+t k\big(\chi+\psi+\lambda^2(a'-a)(b'-b)\big)\\
 &\qquad=(b-k)(1+t\lambda^2ab')+
 (b'-b)(1+t\lambda^2 k a')+t b'\chi+t k\psi .
\end{aligned}\tag{4}
$$
For the first term, $(1+t\lambda^2ab')/W$ is a positive constant times the ratio obtained by removing $vu'$ from $Y$. For the second term we need
$$
 T_X(U;x,u)\frac{1+t\lambda^2 k a'}{W}\succeq0 .\tag{5}
$$
If $k=0$ this follows from positivity of the two factors. Otherwise $v\notin U$. Up to a nonnegative constant the expression in (5) is exactly
$$
 \frac{Z_{X-U}}{Z_X}\ 
 \frac{Z_{(X-U)\sqcup E+vu'}}{Z_Y}.
$$
These two deletion ratios in product have nonnegative coefficients: after normalization the field losses match, so their elementary factors multiply to $(w/4)^{\sum_{i\in U}n_i}$. This proves (5). The last two terms of (4) have the required sign since $1/W\succeq0$ and both spin covariances have nonnegative coefficients. Finally $1/P\succeq0$. Interchanging $u,v$ and the corresponding primed vertices proves the identical conclusion for the other part of the sum. This proves (2). $\square$

## 4. A cover with a trivial component after one matching is removed

Remove one edge $uv$ from the base and the corresponding matching from $H$. Suppose the marked component of the resulting cover maps isomorphically onto the remaining connected base $X$. If the restored matching joins its own endpoints it already gives the base comparison with equality. Otherwise the two matching edges incident with that component go to lifted vertices $v',u'$ outside. If (LT) holds there for the cover of $X$, Theorem 3 applies, after which the rest of the matching can be restored by coupling monotonicity.

For example it is enough that $X$ be unicyclic. Every cover of a unicyclic graph becomes trivial off one edge after a relabelling along a spanning tree, so [Kazeshima, one exceptional matching](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) supplies both exterior inequalities. In particular consider a theta graph of three internally disjoint paths between two vertices, with trees allowed at its vertices. If two of the lifted paths from a given pole end at the same opposite pole, then every vertex of those two paths, and every internal vertex of the third path incident at that lift of the first pole, satisfies (LT). To see this for a vertex internal to the third path, cut its last edge at the far pole, retaining the mark on the near side. The two coincident path matchings give a trivial component of the remaining unicyclic cover. For a mark on either of the two coincident paths, cut any edge of the third. The same applies to the trees attached to the retained copies. For a mark at either pole, the degree-three star criterion applies even when all three neighbours are in different copies after deletion of the pole and its incident edges, using the undecorated pole as the root and attaching the pendant trees by $F_t$.

[RootSplitting.lean](RootSplitting.lean) verifies (1), the two monotonicity numerators, (3), (4), and the nonnegative contribution of (4) given the stated sign inputs. See the [compiler log](RootSplitting.log) and [kernel replay](RootSplitting.replay). The graph identities and the interpretation of (5) are analytic arguments here.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
