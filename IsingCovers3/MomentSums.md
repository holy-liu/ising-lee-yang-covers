# Rooted moment sums for covers of unrestricted degree

*29 December 2026 · Analytic research note*

## 1. Results for arbitrary covers

Let $H\to G$ be a finite cover of a finite connected loopless graph, with parallel edges allowed and positive finite couplings pulled back from $G$. Mark $x\in H$ over $a\in G$. For a common field $h$ write
$$
 \lambda=\tanh h,\quad w=1-\lambda^2,\qquad
 g_{X,v}=\frac{\langle\sigma_v\rangle_{X,h}}{\lambda}
    =\sum_{k\ge0}q_k(X,v)w^k,\qquad
 \delta_k=q_k(H,x)-q_k(G,a).
$$
Write $f\succeq0$ when its Taylor coefficients at zero are nonnegative. The series $q_k$ are the rooted moments in [W, Section 12.3](https://arxiv.org/pdf/2612.02542). Put $\beta=|E(G)|-|V(G)|+1$ and $r=\max(0,\beta-1)$.

**Theorem 1.** With no restriction on the permutations or on the number of sheets,
$$
 \frac{g_{H,x}-g_{G,a}}{(1-w)^r}\succeq0 .\tag{1}
$$
Thus for $\beta=2$ all partial sums $\sum_{j=0}^k\delta_j$ are nonnegative. For $r\ge1$ in general the inequalities are
$$
                 \sum_{j=0}^k\binom{r+k-j-1}{r-1}\delta_j\ \ge 0 .
$$
For a nontrivial component of the root the coefficients in (1) are strictly positive from the first obstructed support size onward. The weak assertion (1) also holds for fields $n_b h$ with arbitrary nonnegative integer weights pulled back from the base, normalizing every magnetization by $\lambda$.

The next statement often reduces the exponent and gives a range of individual coefficients without summation. For a connected vertex set $S$ containing $a$, choose a section $s:S\to V(H)$ through $x$ such that the **matched edges** form a connected spanning graph on $S$. A base edge $uv$ in $S$ is matched if $s(u)$ and $s(v)$ are paired by its lifting matching. Each unmatched edge inside $S$ gives two outside endpoints, the neighbour of $s(u)$ above $v$ and the neighbour of $s(v)$ above $u$, both outside $s(S)$. Let $b(S,s)$ be the number of **distinct** such outside endpoints. Write
$$
 b_*=\max_{S,s} b(S,s),\qquad
 d_j=\min_{S,s:\ b(S,s)\ge j}|S|,
$$
with an empty minimum equal to infinity. These quantities refer only to the chosen root and cover.

**Theorem 2.** The exponent in (1) may be reduced to $\max(0,\lfloor(b_*-1)/2\rfloor)$. For common field,
$$
 \delta_k=0 \quad(k<d_1),\qquad
 \delta_k>0 \quad(d_1\le k\le d_3,\ k<\infty).
 \tag{2}
$$
In particular $b_*\le2$ gives the full comparison (LT) at the specified root. One can replace $d_3$ in (2) by the size of a smallest connected vertex set containing $a$ that induces cycle rank at least two, a possibly smaller cutoff. The parameter $d_1$ agrees with the minimum size of a connected obstruction in [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). Indeed lift a spanning tree uniquely through $x$. Its section extends to every edge in that support precisely when all the remaining edges match.

The exponent in (1) matters. When it is positive this assertion alone does not give the moment-by-moment comparison of [W, Conjecture 12.11]. In particular the factor may have a pole at $w=1$, before the Lee–Yang poles of interest.

## 2. Finite spin moments

We use the coupling and deletion comparisons of [HighField.md, Theorem 1 and Section 3a](HighField.md). For a graph $R$ with nonnegative integer field multiples, and $B\subseteq V(R)$, put $m_R(B)=\langle\prod_{i\in B}\sigma_i\rangle$. Then
$$
 m_R(B)=\sum_{\substack{0\le j\le |B|\\j\equiv |B|\pmod2}}
          \lambda^j A_{R,B,j}(w),\qquad A_{R,B,j}\succeq0 . \tag{3}
$$
In particular this is a positive representation **before** substituting $\lambda^2=1-w$.

**Proof.** The empty product is one. For $u\in B$ use two independent replicas $\sigma,\tau$ and $q=(\sigma-\tau)/2$. Then
$$
 m_R(B)-m_R(\{u\})m_R(B\setminus\{u\})
       =2\,\mathbb E[q_u\prod_{i\in B\setminus\{u\}}\sigma_i].
$$
As in [HighField.md, Lemma 4](HighField.md), expand only the $q$ currents and retain the occupied component $U$ of $u$. Every spin of this component has $\sigma_i=q_i$ and $\tau_i=-q_i$. The current parity set is $U\cap B$, so this set has even cardinality at least two. The component contributes
$$
 2^{1+|U|}\left(\sum_{\substack{\operatorname{supp} n\text{ connected on }U\\
                 \partial n=U\cap B}}\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}\right)
 \frac{Z_{R-U}^2}{Z_R^2}\,m_{R-U}(B\setminus U).
$$
Only edges in $U$ enter the sum, and the connected support spans $U$. All other spins have been resummed. The squared deletion ratio has nonnegative coefficients because the missing field units occur twice. The product term uses $m_R(\{u\})=\lambda g_{R,u}$ with $g_{R,u}\succeq0$. Induct on $|B|$ to prove (3). $\square$

## 3. An exploration with paired spins

Use a spin $\sigma$ on $H$ and an independent spin configuration $\tau$ on $G$. Compute
$$
 Z_H Z_G\,(\langle\sigma_x\rangle_H-\langle\tau_a\rangle_G)
$$
by summing the product weights times $\sigma_x-\tau_a$. Only $\sigma_x=-\tau_a$ contributes. Start a section with $S=\{a\}$ and $s(a)=x$, write $\xi_u=\sigma_{s(u)}=-\tau_u$ at each discovered vertex, and insert $2\xi_a$. All field factors at these pairs cancel. Fix any deterministic rule for choosing an edge from the available boundary edges using only the exploration history.

While an unprocessed base edge $uv$ runs from $u\in S$ to $v\notin S$, let $y$ be the neighbour of $s(u)$ over $v$ in its matching. Use the identity
$$
 \exp\{J_{uv}\xi_u(\sigma_y-\tau_v)\}
 =
 1+\mathbf1_{\sigma_y=-\tau_v}
       \big[(\cosh(2J_{uv})-1)+\xi_u\sigma_y\sinh(2J_{uv})\big].
 \tag{4}
$$
Mark the base edge and this one lifted edge processed. For the first term (a failure) nothing is added to $S$. For either term in the bracket add $v$ with $s(v)=y$, retain the scalar factor and, for the last term, the spin product $\xi_u\xi_v$. This is an expansion of a finite sum, so all branches are retained. A later discovery of $v$ via a different edge does not change any earlier operation. In particular a failed lifted edge is not reinserted.

When there are no remaining boundary edges, the successful edges form a spanning tree on $S$, and all are matched. The remaining factors separate as follows.

1. The undiscovered base spins give the full partition $Z_{G-S}$. Every boundary edge was processed, and no edge with both endpoints outside $S$ was processed.
2. An unprocessed base edge inside $S$ has factor $\exp(J_{uv}\xi_u\xi_v)$, since both of its base spins carry a minus sign. The remaining lifted edges with both ends selected are likewise ferromagnetic in the $\xi$ variables.
3. The unselected lifted spins span the full graph $R=H-s(S)$. Each unprocessed lifted edge from a selected spin to $R$ comes from an unmatched base edge inside $S$. Indeed an edge to a type outside $S$ would have been processed, and a matched edge stays within $s(S)$. A failed edge can remove one of the two possible exits at an unmatched base edge.
4. Expand the remaining selected-selected and selected-outside factors as $\cosh J+\sinh J$ times the corresponding spin product in the second summand, that is, $\cosh J+\sinh J\cdot\sigma_i\sigma_j$. Sum the selected $\xi$ signs. Only even total powers at every selected site survive, with nonnegative scalar coefficient. The single initial mark forces an odd number of outside factors. After cancelling repeated spins, the residual spin set $B\subseteq V(R)$ is odd and $1\le |B|\le b(S,s)$.

This construction is related to the lifted-edge exploration in [W, Section 6](https://arxiv.org/pdf/2612.02542). Here the unmatched spin products are kept for a coefficient calculation.

## 4. Proofs of the theorems

A nonzero summand of the resulting expression for $g_{H,x}-g_{G,a}$ has the form
$$
       c\,\frac{Z_{G-S}Z_{H-s(S)}}{Z_G Z_H}\;
                 \frac{m_R(B)}{\lambda},
       \qquad c>0. \tag{5}
$$
The scalar includes the sum of the selected signs and all constants from (4) and the final edge expansions. In particular it does not depend on $h$. Write $N(S)=\sum_{u\in S} n_u$. By the deletion comparison the partition ratio is a positive constant times
$$
      (w/4)^{N(S)}\frac{P_{G-S}}{P_G}\frac{P_{H-s(S)}}{P_H}.
$$
Substituting (3) into (5) thus gives an expansion with terms
$$
                     w^{N(S)}(1-w)^j B_{S,s,j}(w),\qquad
 B_{S,s,j}\succeq0,\qquad 0\le j\le\lfloor(b(S,s)-1)/2\rfloor .
 \tag{6}
$$
Here the final edge choices and residual spin sets may be summed for a fixed $S,s,j$. There are at most $\beta$ unmatched edges, since the matched spanning tree can be extended to a spanning tree of $G$. Hence $b(S,s)\le2\beta$. Dividing by $(1-w)^r$ or by the smaller power in Theorem 2 leaves only nonnegative coefficients. This proves the weak assertions of (1).

In common field $N(S)=|S|$. A term of (6) with $j\ge1$ can first have a negative coefficient only at degree at least $|S|+1\ge d_3+1$. No term can occur below degree $d_1$. We now produce a $j=0$ term with strictly positive coefficients at every degree from $d_1$ onward, when $d_1$ is finite.

Choose $S,s$ attaining $d_1$ and a matched spanning tree. In (4) activate edges of this tree at first opportunity and fail all other tested edges. This discovers exactly $S$ with its prescribed lifts: as long as part of the tree is missing it has an untested boundary edge. An unmatched edge of $S$ retains at least one exit, because each base edge can be tested at most once and its two mismatched lifts are different. Choose one retained exit at $u$, ending at $y\in R$. Use the odd term of (4) on the tree path from $a$ to $u$ and the even term in the bracket on every other successful edge. Then select only this one exit in the final expansion, choosing the constant term on all other remaining edges incident to selected vertices. The selected parity conditions hold and $B=\{y\}$. Every chosen factor is positive for positive couplings. The rooted factor $g_{R,y}$ has constant term one. The normalized deletion ratio $P_{G-S}/P_G$ has positive coefficients at every degree, since at least one positive coupling is removed. This proves strictness in (1) and (2). $\square$

## 5. What remains

For example, the first possible difficulty in (6) arises from a product of three outside spins. A term $\lambda^3 A$ in that product contributes $(1-w)A$ after division by $\lambda$. It has no automatic coefficientwise sign. In the case of three independent spins in common field this factor is exactly $1-w$. A proof of (LT) by this approach must control cancellations between different terms or refine the representation. The present proof does not supply that cancellation.

[ExplorationCheck.py](ExplorationCheck.py) tests the full numerator identity before taking Taylor coefficients, using direct spin enumeration as the comparison and a separate sum over paired-spin explorations. The [log](ExplorationCheck.log) covers 19 examples with two to six sheets, residual odd sets of cardinalities one through seven, and a further 323 summed coefficient checks. These are finite consistency checks.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
