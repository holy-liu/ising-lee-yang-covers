# Even spin insertions and first Lee–Yang zeros

*Research manuscript · 30 December 2026 · Preliminary*

We compare the first zero of an Ising partition function with the first zero after inserting a product of spins. These two functions are on the **same** graph. An exact change of one edge and two angles reduces a possible failure to independent field support. As an application we prove the half-turn and equality conjecture for every connected double cover of a cactus, without a bound on the number of cycles or attachments.

## 1. Result

Let $X$ be a finite connected loopless graph with positive ferromagnetic Ising couplings, and let $S$ be an even subset of its vertices. For nonnegative angles set
$$
 F_S(y)=\sum_{\sigma\in\{-1,1\}^{V(X)}}
       \sigma_S\exp\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j
                                     +i\sum_j y_j\sigma_j\right),
 \qquad \sigma_S=\prod_{j\in S}\sigma_j .
$$
Write $F=F_\varnothing$, and let $K_S$ consist of $y\ge0$ with $F_S(sy)>0$ for every $0\le s\le1$. Put $K=K_\varnothing$. Define $t_S(\lambda)$ as the first positive zero along any nonzero $\lambda\ge0$. Products in this note can be signed, and the normalizing constants at zero are strictly positive by the high-temperature expansion.

**Theorem 1.** Suppose that each block of $X$, after combining parallel edges, has at most five vertices or has cycle rank at most two. Different blocks may use different alternatives. Then for every even $S$,
$$
                         K_S\subseteq K,\qquad
                     t_S(\lambda)\le t_\varnothing(\lambda).       \tag{1}
$$
In particular this holds on cycles of arbitrary length, theta graphs, arbitrary graphs on at most five vertices and all one-vertex unions of such graphs. At every $y\in K_S$ and every $j$ it also gives
$$
              -\partial_j\log F_S(y)\ge -\partial_j\log F(y).       \tag{2}
$$
Here $\partial_j$ is the angular derivative. The ordering of the two regions in (1) is equivalent to the ordering of the first zeros over all directions.

**Theorem 2.** For a finite connected cactus $G$, positive couplings, a connected double cover $H$, a vertex $v$ and either lift $x$,
$$
  \psi_{H,x}(t_G)\ge\pi,\qquad
  \psi_{H,x}(t_G)=\pi
       \quad\Longleftrightarrow\quad H\text{ is trivial over }G-v . \tag{3}
$$
Here a cactus has each block a bridge or a cycle, $t_G$ is the first zero of the base in common field, and $\psi$ is the continuous argument of the partition pinned to plus at the specified spin. Equation (3) is the double-cover case of [Watanabe's Conjecture 12.1 and the discussion following Proposition 12.3](https://arxiv.org/pdf/2612.02542) on this class. The weaker first-zero comparison for double covers of arbitrary graphs is already [W, Theorem A].

## 2. Properties of the signed first region

Inserting $\sigma_S$ shifts the angles in $S$ by $\pi/2$ and multiplies the partition by $i^{-|S|}$. In particular $F_S$ is real, $F_S(0)>0$, and all the following facts apply even though the inserted weights need not be probabilities.

On $K_S$ let $M_j^S=-\partial_j\log F_S$. By the shift and [W, Corollary 7.6](https://arxiv.org/pdf/2612.02542) at arbitrary real angles,
$$
     \partial_k M_j^S\ge0\quad (j\ne k),\qquad
     \partial_j M_j^S=1+(M_j^S)^2 .
$$
The diagonal identity follows from $\partial_j^2F_S=-F_S$. At the origin all $M_j^S$ vanish by spin reversal. Thus along any ray up to the first zero the $M_j^S$ are nonnegative and $\arctan M_j^S(sy)\ge s y_j$. This bounds every coordinate by $\pi/2$ strictly inside and ensures existence of a first zero. The function $F_S$ is nonincreasing along the ray before the first zero.

The set $K_S$ is relatively open in the nonnegative orthant by compactness of the ray segment. At a relative boundary point $z$ one has $F_S(z)=0$. Indeed $s\mapsto F_S(sz)$ is nonnegative and nonincreasing on $[0,1]$ by approximation, so a zero anywhere forces a zero at the endpoint. Decreasing any coordinates along a segment from a point of $K_S$ cannot reach this boundary, since $F_S$ is nondecreasing during this decrease. Thus $K_S$ is downward closed.

For any vertex $j$ let $\psi^S_{X,j}(y)$ be the argument of the inserted partition with $\sigma_j=+1$, continued from zero angles. The pinned partition at zero is $F_S(0)/2$. Nonvanishing for all real angles follows from the shift and the pinned Lee–Yang theorem. Its phase is nondecreasing in each angle and increases at unit rate in $y_j$. Indeed after the pin, each remaining component has a nonzero nonnegative real field vector supplied by couplings from $j$. The derivative in a remaining angle is the real part of the corresponding magnetization at shifted angles, hence nonnegative by Lee–Yang. As $S$ is even, the single-minus partition is the complex conjugate. It follows that membership in $K_S$ is equivalent to $\psi^S_{X,j}(y)<\pi/2$, and on that set $\tan\psi^S_{X,j}=M_j^S$.

A useful consequence of (1), whenever it holds, is
$$
             \psi^S_{X,j}(y)\ge\psi^\varnothing_{X,j}(y)
                \qquad (y\in\overline K).                          \tag{4}
$$
If this failed, increasing $y_j$ by $\pi/2-\psi^\varnothing_{X,j}(y)$ would give a point in $K_S$ lying outside $K$. This proves (4) and then (2).

**One-vertex unions.** Suppose $X$ is the union of two connected pieces sharing only the vertex $j$. In each piece take the part of $S$ away from $j$ and include $j$ if necessary to make it even. Denote the two resulting sets by $S_1,S_2$. Their symmetric difference is $S$. Assign the full angle of $j$ to one piece. The two pinned partitions multiply, so their continuous arguments add. At the ordinary first zero of $X$ the two ordinary phases sum to $\pi/2$ and are nonnegative. Each piece is therefore in its ordinary closed first region. To see the latter also at equality, the ordinary phase cannot stay constant on a nondegenerate radial interval at $\pi/2$, by analyticity and positivity of the ordinary partition at zero. Applying (4) to each piece gives an inserted sum of phases at least $\pi/2$. This proves (1) for $X$ if it holds for both pieces, including directions vanishing on a piece.

## 3. Local reductions

A violation of (1) is equivalently a point on the ordinary first-zero boundary still inside $K_S$. Combine parallel edges by adding couplings. We call a vertex active when its angle is positive.

**Few active vertices.** With at most three active vertices (1) holds on any graph along that ray. If just one angle reaches $\pi/2$ the signed region has already ended. Otherwise put $p_i=\tan y_i$. After dividing $F_S(y)$ by $F_S(0)\prod_j\cos y_j$ the result is
$$
     1-\sum_{i<j}\frac{\langle\sigma_S\sigma_i\sigma_j\rangle_0}
                           {\langle\sigma_S\rangle_0}\,p_i p_j .
$$
The coefficient ratios are at least $\langle\sigma_i\sigma_j\rangle_0$ by the second Griffiths inequality in the ordinary model. Thus the inserted expression is nonpositive at the ordinary first zero. This is enough by continuity.

**Inactive vertex of degree two.** Let $k$ be inactive with distinct neighbours $i,j$. Remove a positive spin-independent factor on each incident edge so that agreement has weight one and disagreement weights are $a=e^{-2J_{ik}},b=e^{-2J_{kj}}$, in $(0,1)$. In the ordinary model eliminating $k$ yields disagreement weight
$$
                         p=\frac{a+b}{1+ab}
$$
after a further positive normalization. If $k\notin S$ the inserted model has the same reduction. If $k\in S$, move the insertion to $i$ by multiplying the edge $ik$ by $\sigma_i\sigma_k$. The new set is $(S\setminus\{k\})\mathbin{\triangle}\{i\}$, and $a$ changes to $-a$. Eliminating $k$ now yields disagreement weight
$$
                         q=\frac{b-a}{1-ab},\qquad |q|<p .
$$
The strict bound follows by clearing denominators, giving $2a(1-b^2)$ and $2b(1-a^2)$ for the two differences. If $q<0$, use weight $|q|$ and toggle both $i,j$ in the remaining insertion. Every removed factor is positive. If an edge $ij$ already exists, multiply the disagreement weights.

For $q\ne0$ the inserted graph after reduction thus uses **stronger** ordinary couplings on the reduced topology than the ordinary elimination. If (1) holds for all positive couplings and even insertions on the reduced graph, it compares the inserted first zero to that of the stronger ordinary graph. Increasing ordinary couplings cannot delay the first zero [W, Theorem 2.10 and Lemma 7.1](https://arxiv.org/pdf/2612.02542). Hence the comparison in the original direction follows. At $q=0$ approximate by positive disagreement weights tending to zero, keeping the inserted set after moving the mark. Their ordinary first zeros are bounded above by the ordinary elimination threshold. The inserted functions converge uniformly on bounded angular intervals, and the limit is positive at zero (identify $i,j$ and cancel repeated insertions). A subsequence of inserted zeros therefore gives a strictly positive zero at or before that threshold. This proves the reduction in every case.

## 4. An angular split at an edge

Here the two angles move in opposite directions while one edge is weakened. We use the same moves for the ordinary and inserted functions. There is no choice of a different move according to the insertion.

**Lemma 3.** Suppose a counterexample has at least four active vertices and $ij$ is an edge with both endpoints active and with $X-ij$ connected. Then either there is a counterexample after deletion of that edge or there is a counterexample with fewer active vertices on the same graph, allowing a change of its coupling.

**Proof.** Fix the other angles and couplings. Allow the edge strength $J$ to decrease in $[0,J_{\mathrm{initial}}]$ and the two angles to range in $[0,\pi/2]$. Consider the compact set on which $y$ is an ordinary first zero along its ray and
$$
                F_S(sy)\ge0\quad(0\le s\le1),
       \qquad s\longmapsto F_S(sy)\text{ is nonincreasing on }[0,1].
$$
The latter conditions are closed, and a positive endpoint value implies membership in $K_S$. The ordinary first-zero requirement is closed because the graphs stay connected and every ordinary first zero is simple by [W, Lemma 2.13](https://arxiv.org/pdf/2612.02542). More explicitly a limit is nonnegative along the segment and zero at the endpoint, and any earlier first zero would change sign. At least two other angles remain positive, so the direction is nonzero. No variable angle can reach $\pi/2$: keeping that angle and just one other positive angle gives an ordinary zero strictly earlier by the positive two-point correlation and the two-angle formula in Section 3. Downward closure then excludes an ordinary first zero at the proposed endpoint. The fixed angles are also below $\pi/2$.

On this compact set take a positive maximum of
$$
           Q_J(y)=\frac{F_S(y)}
                        {\prod_f\cosh J_f\,\prod_j\cos y_j}.
$$
It exists since the original counterexample is in the set. If the coupling or one of the two angles is zero, the lemma follows. Assume they are all positive at the maximum.

For small $\delta>0$ use subscript $-$ to indicate weakening $J$ to $J-\delta$. Put $d=\tanh\delta$, $A=\partial_i F_-(y)$ and $B=\partial_j F_-(y)$ for the **ordinary** function. At $\delta=0$ both derivatives are strictly negative by [W, Lemma 2.13](https://arxiv.org/pdf/2612.02542), and remain so for sufficiently small $\delta$. Choose
$$
       u=\sqrt{d B/A},\qquad w=\sqrt{d A/B},\qquad
       \eta=(\arctan u)e_i-(\arctan w)e_j .
$$
Thus $uw=d$, $uA=wB$. For either the ordinary or the inserted function $L$, direct expansion gives
$$
\begin{aligned}
 \frac{L_-(y\pm\eta)}{\cos(\arctan u)\cos(\arctan w)}
     &= L_-(y)-uw\,\partial_i\partial_j L_-(y)
                 \ \pm (u\partial_i L_-(y)-w\partial_j L_-(y)),\\
 \frac{L_J(y)}{\cosh\delta}
     &= L_-(y)-d\,\partial_i\partial_j L_-(y).
\end{aligned}                                                    \tag{5}
$$
For the second identity insert $1+d\sigma_i\sigma_j$ in the weakened partition. Both ordinary shifted functions therefore vanish. Their zeros are first zeros for small $\delta$ by simplicity and continuity (uniform positivity away from the endpoint and negative radial derivative near it). The shifted points stay inside the inserted first region by openness, and their angles are nonnegative.

Averaging the first line of (5) for the inserted function and using the second gives
$$
 2(1+xd)Q_J(y)
   =(1-pu)(1+qw) Q_-(y+\eta)
      +(1+pu)(1-qw) Q_-(y-\eta),                              \tag{6}
$$
where $p=\tan y_i$, $q=\tan y_j$ and $x=\tanh(J-\delta)$. Both weights are positive for small $\delta$. Their sum is $2(1-pqd)$, strictly smaller than $2(1+xd)$. Since $Q_J(y)>0$, at least one shifted value must be larger. This contradicts maximality. $\square$

## 5. Counting the vertices and edges

If Theorem 1 fails, choose a counterexample minimizing in sequence the numbers of vertices, edges after combining parallel edges, and active vertices. By Section 2 it has no cut vertex, and by Section 3 at least four vertices are active. It is a single simple block of minimum degree at least two. Deleting any edge leaves a connected graph. In this block either the vertex bound or the cycle-rank bound holds. Both deletion of a nonbridge and suppression of a degree-two vertex preserve the relevant upper bound, since every block of the resulting graph has cycle rank at most that of the whole graph.

By Section 3 every inactive vertex has degree at least three. By Lemma 3 the active vertices are independent. Let $a$ be their number, $b$ the number of inactive vertices, $e$ the number of edges and $r=e-a-b+1$. Then
$$
             a\ge4,\qquad b\ge2,\qquad e\ge2a,\qquad
                               2e\ge2a+3b .
$$
The second assertion follows because an active vertex has at least two distinct neighbours, all inactive. Thus $a+b\ge6$. If $r\le2$, the last inequality gives $b\le2$ and the preceding inequality gives $a\le b+1\le3$, a contradiction. This proves Theorem 1.

The same reasoning gives a necessary condition for an unrestricted minimal counterexample. It must contain at least four independent active vertices, at least two inactive vertices, and have cycle rank at least three. These restrictions alone do not exclude the complete bipartite graph $K_{2,4}$.

## 6. Application to pinned phases

We give a more general version of the fourth test of [Junctions.md](Junctions.md). Keep all its hypotheses except the bound on the number of distinct attachment sites. Instead, require that the graph $X$ consisting of $D$, the marked vertex $v$ and all edges from $v$ into $D$ satisfy (1) for all even insertions. This includes the graphs of Theorem 1. The enlarged test may be used recursively.

To verify the new step, take the notation of [Junctions.md, Sections 2–3](Junctions.md). At $0<t\le t_G$, compression on the base gives angles $Y>0$ on $D$, real field $h$ induced by the pin at $v$, and
$$
                 \alpha=\theta_\varnothing(h;Y)<\pi/2 .
$$
Indeed the total pinned phase on the base is at most $\pi/2$ and comprises the positive direct contribution $t$ and the nonnegative component contributions. On $X$ use angle zero at $v$ and angles $Y$ elsewhere. The ordinary pinned phase at $v$ is precisely $\alpha$, so these angles are in the first region of $X$.

For each subset $T$ of the attachment sites put $S=T$ if $|T|$ is even and $S=T\cup\{v\}$ otherwise. With the spin at $v$ pinned to plus the extra factor $\sigma_v$ is one. Consequently
$$
                  \theta_T(h;Y)=\psi^S_{X,v}(0,Y)
                   \ \ge\ \psi^\varnothing_{X,v}(0,Y)=\alpha          \tag{7}
$$
by (4). This is exactly the corner bound required in [Junctions.md, Lemma 3](Junctions.md), now for **every** subset of sites. The remaining argument there applies without change to give (1)–(2) of that note. For clarity about strictness, the actual link parameters in that lemma are either $1$ or strictly between $-1$ and $1$. If there is a nontrivial branch, at least one is interior. Equality at an interior minimum would allow us to send that one coordinate to $-1$ and every other interior coordinate to $1$, retaining the minimum each time. But the single-insertion inequality of [Junctions.md, Lemma 2](Junctions.md) is strict. This excludes equality. No strict version of Theorem 1 is needed.

Now let $G$ be a cactus. After removing $v$, each component corresponds either to a bridge at $v$ or to a cycle through $v$. In the bridge case use the one-neighbour test recursively. In the cycle case the part of the cycle left after removing $v$ is a path $D$ with trivial restricted cover. All other parts of that component are attached to the path at single sites and are smaller cacti. The graph $X$ of the preceding argument is the original cycle. A two-edge cycle, if allowed, also works with $D$ a single vertex. Apply Theorem 1 and induction. This proves (3), including the equality criterion. $\square$

In particular the result concerns each lift of each specified vertex. It allows any number of vertex-disjoint negative cycles in a single component after removing that vertex.

## 7. Checks and scope

[TwistDescent.lean](TwistDescent.lean) verifies the simultaneous zero algebra of (5), the averaged identity, the deficit calculation of (6), the two degree-two certificates and the counting bounds. See the [compiler report](TwistDescent.log) and [kernel replay](TwistDescent.replay). The first-region arguments and the reduction to the scalar identities are mathematical proofs outside Lean.

[TwistDescentCheck.py](TwistDescentCheck.py) uses integer spin sums and a Walsh transform at 85 weighted ordinary boundary points. It checks 6,480 even-insertion instances and 12,960 split identities, as recorded in the [output](TwistDescentCheck.log). In the first check the early angles are small with rational tangents, and the last tangent is chosen exactly to give an ordinary zero. The early total angle is below one radian, so no ordinary zero precedes the last step of that coordinate path. Each even insertion has a nonpositive value at some prefix of this path, which by downward closure excludes membership in its first region. These finite checks are independent of the proof.

The unrestricted comparison (1) is left open here, as is Watanabe's general pinned phase conjecture.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
