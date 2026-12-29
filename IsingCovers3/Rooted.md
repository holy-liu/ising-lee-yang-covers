# Rooted Ising cumulants for every finite cover of a simple four-vertex graph

*29 December 2026 · Research note · Preliminary*

For the zero-field ferromagnetic Ising model on finite graphs, we prove the rooted coefficient comparison of [W, Conjecture 12.5](https://arxiv.org/pdf/2612.02542) on every simple base on at most four vertices, at every covering degree. We also prove the version with repeated marks in [W, Remark 12.7] on the same bases. The principal input beyond the two-point comparison is the two-fixed-spin covariance inequality in [Triangle.md](Triangle.md). The first-zero comparison on small simple graphs is already known from [W]. The statement studied here compares the individual rooted Taylor coefficients.

## 1. Definitions and the reduction for repeated marks

All couplings are finite and nonnegative. A finite cover $\pi:H\to G$ lifts each edge to a matching with the same coupling. Parallel edges may have different matchings. Write $S_b=\sum_{\pi(w)=b}\sigma_w$. For $2n$ spin variables or linear combinations of spins put
$$
 c_X(X_1,\ldots,X_{2n})=(-1)^{n-1}\kappa_{X,0}(X_1,\ldots,X_{2n})
$$
where $\kappa$ is the joint cumulant in the zero-field model. Write a vertex in an argument for its spin. The comparison to prove is
$$
 c_H(x,S_{b_2},\ldots,S_{b_{2n}})\ \ge\ c_G(a,b_2,\ldots,b_{2n}),\qquad \pi(x)=a .
 \tag{R}
$$
A spin is singled out in the first slot. The remaining slots use independently summed lifts, even when several have the same base label. The sign and coupling monotonicity of individual signed cumulants are [W, Theorem 2.10]. The pair case of (R) is [W, Theorem 6.7]. Zero couplings follow by continuity and distinct components by independence.

**Lemma 1.** For any fixed cover, (R) for all even lists with distinct labels implies (R) for all even lists. The same holds up to any given order. A strict pair and distinct-label comparison for every choice of root in a connected covering component of degree greater than one implies strict comparison for the repeated lists there, provided the base is connected by positive edges and the lower signed cumulants on the base are positive.

**Proof.** Use the formal Taylor series
$$
 M_{X,v}(y)=-\partial_{y_v}\log Z_X(iy)=-i\langle\sigma_v\rangle_{iy}.
$$
A derivative in an odd list $L$ at the origin gives $c_X(v,L)$. Since $\sigma_v^2=1$, $\partial_{y_v}M_{X,v}=1+M_{X,v}^2$. For a nonempty even list $L$ this gives
$$
 c_X(v,v,L)=
 \sum_{\substack{P\sqcup Q=L\\ |P|,|Q|\ \mathrm{odd}}}
 c_X(v,P)c_X(v,Q).
 \tag{1}
$$
Use ordered partitions of labelled positions, so empty or repeated vertex names cause no multiplicity ambiguities.

Induct on order. In a list with repetitions choose a pair of equal labels, including the root if it is repeated. Expand the fibre sums. Keep only terms in which the two selected positions use the same lift $w$ of their common label $v$. All omitted terms are nonnegative. Use (1) on the retained terms. Both factors have smaller even order.

If the selected pair includes the root, $w=x$. For each partition the two sums over the other marks factor, and induction with root $w$ gives the desired product. Otherwise the fixed root $x$ lies in exactly one part, say $P$. For each $w$, bound the $Q$ factor by induction with root $w$. Its lower bound now does not depend on $w$. Sum over $w$ in the other factor and use induction with root $x$. This proves the product bound for every partition, and (1) on the base finishes the proof. For strictness one can work throughout in the component of the root and use the strict lower-order bounds with positive base factors. $\square$

In particular there is no separate infinite family of additional tests for [W, Remark 12.7] once [W, Conjecture 12.5] holds at every root. On three or fewer vertices, including multigraphs, the pair theorem already suffices.

## 2. Restoring a single edge at a marked star

**Lemma 2.** Let $a,i,j,k$ be the vertices of the base. Suppose $a$ has one edge to each of $i,j,k$ and no other incident edge. Allow arbitrary edges with multiplicities between the other three vertices. Then
$$
 c_H(r,S_i,S_j,S_k)\ge c_G(a,i,j,k)
 \qquad(\pi(r)=a).
 \tag{2}
$$

**Proof.** Remove $ai$ in the base and its whole matching in the lift, using a minus subscript for these models. Let $rx$ be the removed edge at $r$. Variables $y_i,y_j,y_k$ are independent, with zero angle at $a$, and are pulled back to $H$. We work at the origin with real formal series. Use $C_{X;uv}(y)=\langle\sigma_u\sigma_v\rangle_{iy}$.

In both minus models sum out the spin at $a$ or its whole fibre. With $p=\tanh J_{aj}$ and $q=\tanh J_{ak}$ this creates an edge $jk$ of coupling $\operatorname{atanh}(pq)$, with the inherited matching in the cover. The conditional mean at $a$ is
$$
 \beta_j\sigma_j+\beta_k\sigma_k,\qquad
 \beta_j=\frac{p(1-q^2)}{1-p^2q^2},\quad
 \beta_k=\frac{q(1-p^2)}{1-p^2q^2}.
$$
At $r$ the corresponding vertices are its actual neighbours $j',k'$. Both coefficients are nonnegative. The remaining graph is a three-vertex multigraph in the base and a cover of it in the lift.

By Lemma 1 and the pair theorem, applied after elimination, we have coefficientwise
$$
 M_{H_-,r}\succeq M_{G_-,a},\qquad M_{H_-,x}\succeq M_{G_-,i}.
 \tag{3}
$$
Indeed the first series is a nonnegative linear combination of the series at $j',k'$, and the second is a series at a single surviving lift. These series have nonnegative coefficients.

The pair expectations $C_{H_-;rx}$ and $C_{G_-;ai}$ are the same combinations with coefficients $\beta_j,\beta_k$ of the pair expectations at $x,j'$ and $x,k'$, or $i,j$ and $i,k$. The constant and quadratic terms of any such pair expectation in a model $X$ are
$$
 C_{X;uv}(0)-\frac12\sum_{\ell,m\in\{i,j,k\}}
 \operatorname{Cov}_{X,0}(\sigma_u\sigma_v,S_\ell S_m)y_\ell y_m.
$$
Here $S_\ell=\sigma_\ell$ on the base. This follows by differentiating the numerator and denominator, whose first derivatives vanish at zero. [Theorem 1 of Triangle.md](Triangle.md) applies to both pairs in the eliminated graph. It shows that in the lift the constant term is no larger, and every quadratic coefficient is no larger, than in the base. This includes the diagonal quadratic terms. All these quadratic coefficients are nonpositive.

Restore only the edge $rx$ to $H_-$, giving $H'$, and set $s=\tanh J_{ai}$. Direct multiplication of the spin weight by $1+s\sigma_r\sigma_x$ gives
$$
 M_{H',r}=\frac{M_{H_-,r}+sM_{H_-,x}}{1+sC_{H_-;rx}},\qquad
 M_{G,a}=\frac{M_{G_-,a}+sM_{G_-,i}}{1+sC_{G_-;ai}}.
 \tag{4}
$$
For a denominator $d-E_2+O(|y|^4)$ with $d>0$ and $E_2$ a coefficientwise nonnegative quadratic form, the reciprocal starts with $1/d+E_2/d^2$. In (4) the lift has the smaller $d$ and larger $E_2$, weakly in both cases. Thus (3) implies comparison of every cubic coefficient. Restoring all other lifts of $ai$ cannot decrease these coefficients by signed cumulant monotonicity. Taking the coefficient of $y_i y_j y_k$ proves (2). $\square$

**Strictness for positive $K_4$.** Suppose every edge of the simple complete graph has positive coupling and the component of $r$ has at least two sheets. Work in that component. If the component of $r$ in $H_-$ has at least two sheets, the same holds after eliminating its degree-two vertices over $a$. The pair comparison in it is strict by [W, Theorem 6.7]. The repeated comparison from Lemma 1 gives strictness in the cubic coefficient of $M_{H_-,r}$, since the two possible base lists each have a repeated vertex and all base pair correlations are positive. If that component has one sheet, $x$ must lie outside it, or the single copy would already be a component of $H$. Then $C_{H_-;rx}(0)=0<C_{G_-;ai}(0)$ and the constant reciprocal comparison in (4) is strict. The base cubic coefficient in its numerator is positive by (1). Both cases give strictness.

## 3. All orders and degree-two reductions

**Theorem 3.** Every finite cover of a simple graph on at most four vertices satisfies (R) at every order. On $K_4$ with positive couplings the comparison is strict when the root component has more than one sheet.

**Proof.** For four vertices, add any missing edges with coupling zero and arbitrary lifted matchings. Apply Lemma 2 with each possible root. These are all distinct-label comparisons beyond order two. Apply Lemma 1. For the strict version the base fourth cumulant with the chosen sign is positive by the numerator calculation in (4). All higher even base cumulants are positive by (1) and induction. $\square$

**Proposition 4.** The weak all-orders comparison is preserved when reversing the following reductions on a loopless multigraph. Count degrees with multiplicities.

* Delete a vertex of degree zero or one.
* Suppress a degree-two vertex. If its neighbours are distinct, add the induced edge, retaining any parallel edge already present. If its two neighbours coincide, add nothing.

Thus Theorem 3 applies also to subdivisions of simple four-vertex graphs with trees attached, and more generally to any graph reducible by these operations to a simple graph on at most four vertices or a multigraph on at most three vertices.

**Proof.** It suffices by Lemma 1 to compare distinct labels before one reduction. The vertex removed is marked at most once. At zero field, summation at the whole fibre gives the induced matching as in Lemma 2. For degree one the conditional mean is $\tanh(J)$ times the adjacent spin, and for degree zero it is zero. For degree two use the linear conditional mean in Lemma 2. These formulas apply even when the two neighbours coincide. In a cumulant with just one occurrence, every term of the moment-cumulant formula has exactly one factor containing that occurrence. The conditional mean can therefore replace the marked variable in that cumulant.

If the removed mark is the fixed root, this gives a nonnegative linear combination with one specified neighbour lift as the new root in each term. For a summed mark each incident matching transports its full sum to the corresponding full neighbour sum. A repeated label in the reduced list is allowed by the all-orders hypothesis. If the removed vertex is unmarked, only its induced interaction matters. Finally when its two edges have the same base neighbour, the induced edge is constant on the base but may couple two different lifts of that neighbour. Deleting all these extra ferromagnetic interactions in the lift gives a lower bound by signed cumulant monotonicity. What remains is a cover of the reduced graph. This proves (R) for distinct labels and finishes the reduction. $\square$

## Scope

The results above compare Taylor coefficients. The argument for Lemma 2 requires a **single** link from the root to each other type. It does not establish (R) for an arbitrary root of a four-vertex multigraph by merging lifted parallel edges. Nor does the theorem address every simple five-vertex graph. The analytic arguments use [W, Theorems 2.10 and 6.7]. The Lean files verify specified algebraic steps, not the full Ising assertions.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.

