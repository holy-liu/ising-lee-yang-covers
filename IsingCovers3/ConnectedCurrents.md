# Connected currents in arbitrary finite covers

*Research manuscript · 30 December 2026 · Preliminary, for independent review*

For a fixed connected multigraph of edge occurrences with a nonempty set of odd vertices, we compare the weights of its connected lifts through a prescribed root. The weight is the number of binary cycles, including the empty cycle. The comparison holds for arbitrary edge permutations, with an exact equality criterion. It gives a leading-term theorem for a **mixed fourth cumulant** on every finite cover, for arbitrary positive anisotropic costs.

## 1. A rooted counting theorem

Let $D=(V,E)$ be a finite connected loopless multigraph. Every occurrence of an edge is distinguishable. Let $M$ be the odd-degree vertices, with $|M|=2q>0$. Add a new vertex $*$ and one edge from $*$ to each mark in $M$, called a stub. The resulting graph $D^*$ is Eulerian. For a connected graph $L$ let
$$
                    \beta(L)=|E(L)|-|V(L)|+1.
$$
Its binary cycle space has size $2^{\beta(L)}$. Here a binary cycle means any even subset of edges.

Give each vertex $m$ sites and each edge a perfect matching between the two corresponding fibres. Matchings of distinct occurrences can be independent. Choose $a\in M$ and a site $x$ over $a$.

A placement $h$ chooses **one** matched edge for each occurrence and one site for each stub, with $a$'s stub at $x$. It must have even incidence at every site when the stubs are included. The lifted graph $D_h$ keeps only the ordinary edges and their incident sites. Each stub meets such a site by parity. We require $D_h$ to be connected **before** adjoining $*$. Call these placements admissible. The graph $D_h^*$ includes all stubs and the single new vertex.

**Theorem 1.** For every such input,
$$
        \boxed{\qquad
        \sum_{h\ {\rm admissible}} 2^{\beta(D_h)}
                   \ \ge\ 2^{\beta(D)} .
        \qquad}                                                     \tag{1}
$$
Equality holds exactly when, for **every** admissible placement, each base vertex using more than one site uses exactly two and is a degree-four cut vertex of $D^*$. The degree counts its stub if present.

In particular, if $D^*$ has no such cut vertex in $V$, equality holds exactly when the matchings admit a section through $x$. A section chooses one site per vertex, using $x$ at $a$, consistently with all matchings. Summing (1) over the first site gives the unrooted factor $m$.

## 2. Identifying vertices in an Euler circuit

For a connected Eulerian graph $L$ with labelled edges let $T(L)$ count pairings of the half-edges at every vertex that trace **one** circuit. Equivalently, traverse a distinguished first edge in a fixed orientation and count the Euler tours with that start. In particular $T(L)>0$.

**Lemma.** Identify two distinct nonadjacent vertices $u,v$ of degrees $2p,2r$ in $L$, forming $L'$. Then
$$
                T(L')\ \ge\ (1+pr)T(L).
                                                                    \tag{2}
$$
Moreover $T(L')=2T(L)$ exactly when $p=r=1$ and $L-\{u,v\}$ is disconnected.

**Proof.** Each old circuit remains a circuit. For each of its $p$ transitions at $u$ and $r$ at $v$, cut the two transitions. Of the two crosswise reconnections, exactly one gives a single circuit. The other closes the two resulting paths separately. The new system has just two crossing transitions between the former vertices. They locate the changed half-edges, and pairing back within each vertex recovers the old system uniquely. This proves (2).

For equality in the factor two we need $p=r=1$. Suppose first that the deletion is disconnected. Each component meets a positive even number of the four boundary edges. There are exactly two components and each meets both vertices, by connectivity of $L$. A crossing system in $L'$ that gives a single circuit always uncrosses to one circuit in $L$. Indeed, if it uncrossed to two circuits, they would have to separate $u$ from $v$, which the two boundary edges of each component preclude. Hence (2) counts all systems.

If the deletion is connected, choose a cycle through $u$ avoiding $v$ by joining the two neighbours of $u$ in the deletion. Two parallel edges are allowed. Removing the cycle edges leaves even degrees. Keep the nonempty component through $v$ as one circuit. Splice Euler circuits of all remaining nonempty components into the chosen cycle at shared vertices. This gives two circuits separating $u$ and $v$. Crosswise joining them after identification gives a further single circuit whose uncrossing has two circuits, outside the count in (2). $\square$

## 3. Counting lifts of a circuit

Identify the occupied sites in each fibre of $D_h^*$ until we recover $D^*$. No pair identified is adjacent. The number of identifications is $|V(D_h)|-|V|=\beta(D)-\beta(D_h)$. By the lemma,
$$
        2^{\beta(D)} T(D_h^*)\ \le\ 2^{\beta(D_h)} T(D^*).
                                                                    \tag{3}
$$
Equality for a fixed $h$ is exactly the condition on its multiple sites in Theorem 1. Three or more sites would force a merge with a degree at least four on one side. For two sites, merge that fibre last. The lemma forces two degrees of two and disconnection of $D^*$ with that base vertex deleted. Conversely such disconnection persists if other vertices are still split, since there are no edges between the different parts of the deletion. Each merge then has factor two.

We also have
$$
                         \sum_h T(D_h^*)\ \ge\ T(D^*).            \tag{4}
$$
To see this, take any one-circuit pairing on $D^*$ and cut at $*$. This gives $q$ trails between stubs. The graph of intersections of the trails at ordinary vertices is connected, since $D$ is connected. Choose a spanning tree rooted at the trail containing the distinguished stub, and for each tree edge fix a meeting and the visits of the two trails at that meeting.

Lift the root trail starting at $x$. When a parent trail has been lifted, prescribe the child's site at the selected visit to be the parent's site there. This determines the entire child trail, since each matching can be followed in either direction. The union is connected without $*$. The lifted transitions give even incidence with stubs and one circuit upon restoring $*$. Projection of the lifted pairing recovers the given pairing, proving (4).

Multiplying (4) by $2^{\beta(D)}$, using (3) and cancelling $T(D^*)$ proves (1).

For the equality assertion it remains to check that if every (3) is tight, the lift in (4) is unique for each pairing. A degree-four cut vertex of $D^*$ in $V$ separates a side away from $*$ with exactly two incident edges. A trail entering this side must leave by the other edge. It therefore uses all four incidences of the cut vertex, counting a stub as appropriate. No two distinct trails meet there. Thus every intersection used by the spanning tree is at a vertex with a unique occupied site in each admissible placement. The prescribed meetings are forced, giving uniqueness and equality in (4).

When there are no degree-four cuts in $V$, equality implies the existence of a section by (4) and (3). Conversely a section through $x$ is closed under traversing every matching. A connected placement starting there must stay in that section, giving equality. $\square$

## 4. A leading comparison for four distinct spins

Let $G$ be a finite connected loopless graph with four distinct vertices $a,b,c,d$, and $\pi:H\to G$ **any** finite cover. Fix $x$ over $a$ and write $S_v=\sum_{\pi(z)=v}\sigma_z$. With zero field and pulled-back ferromagnetic couplings define the signed joint cumulants
$$
    K_G=-\kappa_G(\sigma_a,\sigma_b,\sigma_c,\sigma_d),\qquad
    K_{H,x}=-\kappa_H(\sigma_x,S_b,S_c,S_d).
$$
Take $J_e=j_e t^{\lambda_e}$, with $j_e,\lambda_e>0$ and $t\downarrow0$. For an integer vector of occurrences $n\ge0$ write $D(n)$ for the resulting multigraph, dropping isolated vertices, and $\partial n$ for its odd set. Let
$$
    L=\min\left\{\sum_e\lambda_e n_e:
           \partial n=\{a,b,c,d\},\quad D(n)\text{ connected}\right\}.
$$
Such vectors exist by pairing the marks by paths and adding doubled connecting paths. There are only finitely many below any fixed cost.

**Theorem 2.** There are positive constants $A_G,A_{H,x}$ with
$$
    K_G=A_G t^L+o(t^L),\qquad K_{H,x}=A_{H,x}t^L+o(t^L),\qquad
                             A_{H,x}\ge A_G.
$$
Equality holds exactly when every minimizing $D(n)$ admits a section through $x$. In particular, one minimizer failing this test suffices for $K_{H,x}>K_G$ at all sufficiently small positive $t$.

**Proof.** Normalize every zero-field partition $Z_B$ by dividing the spin sum by $2^{|V(B)|}$, so $Z_B(0)=1$ at zero couplings. We recall the elementary two-current count behind the fourth cumulant. For four fixed sites the negative joint cumulant is the sum of the three products of pair correlations minus the four-spin moment. After multiplying by $Z_B^2$, expand both factors of each term in the exponential series. Mark the occurrences to extract coefficients in the basis $\prod J_e^{n_e}/n_e!$. Splitting the occurrences between the two factors amounts to choosing a binary edge subset with the first factor's boundary. The full boundary must be the four sites. A prescribed first boundary is feasible exactly when it is even in each component. Then there are $2^\beta$ solutions, by solving along a spanning forest, with $\beta$ the sum of component cycle ranks.

If the four sites are together, all three pair choices and the subtracted term are feasible, giving $2\cdot 2^\beta$. If they split into two pairs, one pair choice cancels the subtracted term. This accounts also for components free of marks.

In the cover the expansion in the **base** couplings additionally assigns each labelled occurrence to a matched edge. Multilinearity assigns the three free spins to sites and fixes the first at $x$. Any surviving term has a component connecting the four sites, which projects to a connected base current with the prescribed odd vertices. Its cost is at least $L$. At cost $L$ there can be no other nonempty component, since all costs are positive. The same holds on the base. Consequently
$$
 \begin{aligned}
 A_G &= 2\sum_{n\ {\rm minimizing}}
               \left(\prod_e j_e^{n_e}/n_e!\right)2^{\beta(D(n))},\\
 A_{H,x} &= 2\sum_{n\ {\rm minimizing}}
               \left(\prod_e j_e^{n_e}/n_e!\right)
               \sum_{h\ {\rm admissible}}2^{\beta(D(n)_h)}.
 \end{aligned}
$$
Indeed division by $Z_B^2=1+o(1)$ preserves this first term. Absolute convergence at $t=1$ justifies the remainder estimate by dominated convergence for $0<t\le1$.

A minimizer has no ordinary degree-four cut in $D(n)^*$. At such a cut the side away from $*$ has no stubs and attaches by two edges. Removing that side and its two attaching edges preserves the required parity. It also preserves ordinary connectivity on the rest, since the removed part meets the rest only at the cut. This would lower the cost. Both assertions now follow from Theorem 1. $\square$

For example, attach two marked leaves at each end of two parallel unit-cost edges. All four leaf edges have unit cost as well. A minimizer takes the four leaves and one occurrence of each parallel edge. If their two matchings disagree at the site reached from $x$, the comparison is strict to leading order. With unit prefactors the base coefficient at order six is $8$. For the identity and a transposition on three sites the three lifted coefficients are $(12,12,8)$, with the fixed site listed last. Subdividing both middle edges into paths with the same total cost gives a simple-graph version.

Theorem 2 only compares the leading term. At higher costs an independent even component can appear in either current expansion, and division by the two partition functions affects the coefficients. Theorem 1 does not supply a sign for this normalization. In particular this is a partial result on [Watanabe's Conjecture 12.5](https://arxiv.org/pdf/2612.02542). See also [Mixtures.md](Mixtures.md) for a common-direction comparison at all couplings on towers of double covers.

## 5. Checks

[ConnectedCurrents.lean](ConnectedCurrents.lean) checks the finite-list double count, equality algebra and accumulation of the local factors, conditional on the circuit counts and their inequalities. The constructions on graphs and the Ising argument are mathematical proofs above. See the [compiler log](ConnectedCurrents.log) and [kernel replay](ConnectedCurrents.replay).

[ConnectedCurrentsCheck.py](ConnectedCurrentsCheck.py) independently enumerates every matched-edge placement on each test instance, infers stubs by parity and counts Euler tours by following unused edges. It checks (1), (3), (4) and both equality criteria at each root. A separate high-temperature expansion with $\tanh J=t$ independently checks the coefficients of the mixed cumulant through order six in the parallel-edge example. This substitution preserves the leading term because $\operatorname{atanh}t=t+O(t^3)$. The [log](ConnectedCurrentsCheck.log) includes all 1,576 matching systems in three small families and 244 additional examples with two through five sheets. For three parallel occurrences with permutations given by two identities and a transposition on three sites, the rooted masses are $(6,6,4)$ against base mass $4$.
