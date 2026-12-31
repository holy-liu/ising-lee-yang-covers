# Pinned phases of Ising covers at the first base zero

*Analytic manuscript · 30 December 2026 · Preliminary*

[Watanabe, Conjecture 12.1](https://arxiv.org/pdf/2612.02542) asks for an additional quarter turn at every vertex of a connected nontrivial graph cover. This note proves the phase comparison and an equality criterion in classes of double covers. For cyclic repetitions of a single cut it gives the exact phase at the base zero, for arbitrary repetition length.

**Prior work.** [Kazeshima](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) proves the pinned comparison and equality test when deletion leaves no two disjoint negative cycles, and gives the zero counts for a single exceptional matching. Here the components can pass different tests. The cyclic calculation below is included for the value of the phase at each marked site.

## 1. Results

Use finite connected loopless multigraphs with positive finite ferromagnetic Ising couplings. For angles $y$ put
$$
 F_X(y)=Z_X(i y),\qquad
 P_{X,u}(y)=\sum_{\sigma:\sigma_u=+1}
     \exp\left(\sum_{ij}J_{ij}\sigma_i\sigma_j+i\sum_j y_j\sigma_j\right).
$$
Write $t_X$ for the first positive zero of $F_X(t\mathbf1)$, and $\psi_{X,u}(t)$ for the continuous argument of $P_{X,u}(t\mathbf1)$ starting at zero. Angles are unwrapped. We use [W, Lemma 2.27](https://arxiv.org/pdf/2612.02542): the pinned sum does not vanish, its phase increases strictly, and it first reaches $\pi/2$ at $t_X$. Indeed $F_X=2\operatorname{Re}P_{X,u}$. All coverings use the pulled-back couplings.

We also use that in a connected graph every proper induced subgraph has strictly larger first zero in common field. Indeed take a component of the subgraph attaining its first zero $s$ and join a new leaf at an edge to the complement. At $s$ the partition of this extended graph has sign equal to that of $-\tanh J\,\sin s\,\operatorname{Im}P_{X,u}(s\mathbf 1)<0$, where $X$ is the original component and $u$ its joining site. The leaf sum gives this identity up to a positive factor. Thus the extension already has a zero before $s$. Adding the remaining vertices and edges cannot increase the first zero by the ferromagnetic coupling comparison used in [W, Section 2](https://arxiv.org/pdf/2612.02542).

In a double cover of $G$ let a cycle be **negative** when lifting it switches sheets. In a sheet labelling this means that the product of the edge signs on it is $-1$. For $v\in G$, let $B$ range over the connected components of $G-v$, and let $\widehat B$ be the restricted double cover, possibly disconnected. For a disconnected graph take the minimum first zero of its components.

**Theorem 1.** Let $H\to G$ be a connected double cover. For a specified $v$ suppose that for each $B$ at least one of the following tests succeeds.

1. No two vertex-disjoint negative cycles occur in $B$.
2. $t_{\widehat B}\ge t_G$.
3. All edges from $v$ into $B$ have the same endpoint $b$ in $B$, and the tests succeed recursively at $b$ in $B$ with the restricted cover. A trivial restricted cover requires no further tests.

Then at both lifts $x$ of $v$,
$$
 \psi_{H,x}(t_G)\ge\pi,\qquad
 \psi_{H,x}(t_G)=\pi\ \Longleftrightarrow\
                     H\text{ is trivial over }G-v . \tag{1}
$$
Different components can use different tests. In particular the first test alone allows arbitrarily many disjoint negative cycles in $G$ if they lie in separate components after removal of $v$. The forward direction in the equality criterion is the part left open in the discussion after [W, Proposition 12.3](https://arxiv.org/pdf/2612.02542), here under the indicated hypotheses.

**Theorem 2.** Split a vertex $a$ of $G$ into two terminals $p,q$, distributing the incident edges between them so that the resulting graph $X$ is connected. Take $m\ge2$ copies of $X$ and identify $q_j$ with $p_{j+1}$ cyclically to form $H_m$. Then at $t=t_G$ and every lift $x$ of $v$,
$$
 \psi_{H_m,x}(t_G)=
 \begin{cases}
  m\pi/2,&m\text{ odd},\\[2mm]
  m\pi/2+\arctan\!\left(-\dfrac{\partial_{y_v}\Delta}{2\Delta}\right),
                   &m\text{ even},
 \end{cases} \tag{2}
$$
where $\Delta$ is a positive determinant defined in Section 5 and is evaluated at $y=t_G\mathbf1$. The arctangent is in $[0,\pi/2)$. It vanishes precisely at $v=a$ and at vertices whose deletion in $X$ separates $p$ from $q$.

This includes connected covers that are trivial away from a single edge matching. Split off the incidence of that edge at one endpoint. The edge cannot be a bridge for a connected cover of this form. The statement is for a cyclic repetition of the indicated cut, without a claim about arbitrary cyclic monodromy.

## 2. Angles and a double-cover identity

For a connected $D$, real $h\ge0$ not identically zero and $y\ge0$, write
$$
             \alpha_D(h;y)=\arg Z_D(h+i y)
$$
using continuation from $h$ along the angular segment. These partitions are nonzero by the boundary Lee–Yang theorem. The phase is nondecreasing in each angle since its derivative is the real part of the corresponding magnetization. The sign follows by varying that one real field in the Lee–Yang disk, or directly from the inequality between the moduli of the two pinned sums for nonnegative real parts. This monotonicity in angles holds beyond the first zero.

In the first region $K_D$, meaning $F_D(sy)>0$ for $0\le s\le1$, deletion gives
$$
     0\le\alpha_{D-U}(h;y)\le\alpha_D(h;y). \tag{3}
$$
On induced subgraphs restrict both vectors, add the phases of components, and use phase zero on components without real field. To see (3), use [W, Lemmas 2.22 and 7.5](https://arxiv.org/pdf/2612.02542). The derivative in an edge coupling is the imaginary part of the corresponding two-point function, nonnegative along every edge reduction. Isolated vertices also have nonnegative phases.

For positive $y$, (3) is strict on the right for nonempty $U$ in a connected $D$ with nonzero $h$. For $U=D$ use $\alpha_D>0$, which follows already from the positive derivative along the ray at zero. Otherwise choose a cut edge $jk$ joining $U$ and its complement. Some vertex with positive real field has a path to one end, say $j$, avoiding $k$. In [W, (7.6)](https://arxiv.org/pdf/2612.02542) the weight for the vertex set of such a simple path is positive. In the two-replica expansion use one real-field insertion at its start and unit edge multiplicities along the path to $j$ (a singleton is allowed). The remaining imaginary magnetization at $k$ is strictly positive in the first region, by the positive field angle there and the nonnegative covariance. Thus decreasing that cut edge a little decreases the phase strictly. The remaining cuts preserve the inequality.

Write $\widehat D$ for a double cover and $\widehat z$ for the pullback of complex fields $z$. There are constants $d(U)\ge0$ such that
$$
 \begin{aligned}
 Z_{\widehat D}(\widehat z)
   &=\sum_{\mathcal A}(-1)^{|\mathcal A|}
         \left(\prod_{U\in\mathcal A}d(U)\right) Z_{D-S}(z)^2,\\
 Z_D(z)^2
   &=\sum_{\mathcal A}\left(\prod_{U\in\mathcal A}d(U)\right)
                  Z_{\widehat D-\pi^{-1}(S)}(\widehat z),
 \qquad S=\bigcup_{U\in\mathcal A}U. \tag{4}
 \end{aligned}
$$
The sums are over families of disjoint nonempty sets, including the empty family. A set of positive weight contains a negative cycle, and every negative cycle has a vertex set of positive weight. These are the two forms of the even-current identity [W, Theorem 4.2](https://arxiv.org/pdf/2612.02542). See also [HighField.md, Section 4](HighField.md). For the first form expand each signed connected current weight as its unsigned value less the difference, and for the second do the reverse. Only negative connected even currents give a difference. They have opposite spins at each occupied pair, cancelling all fields there, so the constants are independent of $z$. The unselected region restores the full partition of the chosen reference system. All steps are finite spin identities with absolutely convergent edge expansions, valid for complex fields.

## 3. A phase comparison for one component

Take a connected $D$ with $y=t\mathbf1$, $0<t<t_D$, and a vector $h\ge0$ not identically zero. Assume
$$
                   0<\alpha=\alpha_D(h;y)<\pi/2 .
$$
We claim
$$
                   \alpha_{\widehat D}(\widehat h;\widehat y)\ge 2\alpha ,
                  \tag{5}
$$
strictly for a nontrivial cover, if either test 1 holds in $D$ or $t\le t_{\widehat D}$. A trivial cover gives equality by multiplication. Here and below these alternatives refer to the component being compared.

For the first alternative, every nonempty family in the first line of (4) has just one set. Multiply by $\exp(-2i\alpha)$. The empty term becomes positive real. Every subtracted term has phase strictly between $-\pi$ and zero by (3). Thus a nontrivial cover gives a strictly positive imaginary part. This holds along the entire angular segment except its start. Continuity from zero proves the strict unwrapped comparison.

For the second alternative, take $t<t_{\widehat D}$ first, and suppose the nontrivial cover has phase $\beta\le 2\alpha$. In the inverse identity rotate by $\exp(-i\beta)$. The left side has nonnegative imaginary part. Every nonempty term on the right has negative imaginary part by strict deletion in $\widehat D$, because $0<\beta<\pi$, a contradiction. For $t=t_{\widehat D}$, every proper induced subgraph of the connected cover is still strictly inside its first region by strict monotonicity for vertex deletion. The strict decrease under a cut holds also at the boundary: all terms used for the cut have proper nonempty removed sets in the two-replica formula, and the real-field partition is nonzero. Alternatively take the limit of the cut inequalities up to a fixed small positive cut, and then continue the strict comparison inside the first region. This proves (5).

## 4. Lifts of a marked vertex and proof of Theorem 1

For the lifts $x,x'$ of $v$ let $A(t)$ be the partition with both spins pinned to plus and let $\Psi(t)$ be its continuous argument. It is nonzero by pinning the pair, since each remaining connected component is reached by a positive real field. Write $B_0(t)$ for the sum with signs $+,-$. The sheet swap and spin reversal give the two-by-two pinned table
$$
                    \begin{pmatrix}A&B_0\\B_0&\bar A\end{pmatrix},
                   \qquad B_0\in\mathbb R .
$$
Thus $\operatorname{Im}P_{H,x}=\operatorname{Im}A$. This is the observation in [W, Proposition 12.3](https://arxiv.org/pdf/2612.02542). The phase $\Psi$ is strictly increasing: it includes the two direct field angles and the remaining partition phases are nondecreasing.

For a component $B$ of $G-v$ put $h_j=\sum_{e:vj}J_e$ on $B$. Pinning in the base and in the cover gives
$$
 \psi_{G,v}(t)=t+\sum_B \alpha_B(h;t\mathbf1),\qquad
 \Psi(t)=2t+\sum_B \alpha_{\widehat B}(\widehat h;t\mathbf1). \tag{6}
$$
For $0<t\le t_G$ we have $t<t_B$ by strict deletion and each base component phase belongs to $(0,\pi/2)$ because the first expression is at most $\pi/2$. Hence (5) handles tests 1 and 2.

For test 3 use induction on the number of vertices. We prove the stronger statement $\Psi(t)\ge 2\psi_{G,v}(t)$ throughout $0<t\le t_G$, strictly if any component restriction is nontrivial. Consider the restricted cover of $B$ with both real fields concentrated at the lifts of $b$, of common strength $r>0$. Let $\gamma$ be its two-plus phase at $b$ before the real fields are inserted, and put $\beta=\psi_{B,b}(t)$. The inductive conclusion gives $\gamma\ge 2\beta$, where $\beta<\pi/2$.

For the corresponding table in this restricted cover write $A_1=|A_1|e^{i\gamma}$ and $b_1=B_1/|A_1|$. Then $|b_1|\le1$, strictly for a connected nontrivial cover. In fact the determinant of the pinned table is one quarter of the unnormalized spin covariance, which is a sum of nonnegative multiples of squares of real induced partitions at imaginary fields. A connected spanning current with the two prescribed odd vertices gives a strictly positive term in a connected graph. This is [W, Corollary 7.6](https://arxiv.org/pdf/2612.02542), extended through possible partition zeros by continuity. The same determinant argument is detailed in Section 5.

After adding the real fields the complex partition, divided by $2|A_1|$, is
$$
                   \cosh(2r)\cos\gamma+b_1+
                                i\sinh(2r)\sin\gamma . \tag{7}
$$
For $0<\gamma<\pi$ its argument is at least its argument with $b_1=1$, strictly if $b_1<1$. That last argument is $2\arg\cosh(r+i\gamma/2)$ by the double-angle formula. It increases in $\gamma$ and is at least $2\arg\cosh(r+i\beta)$, twice the base phase after insertion. If $\gamma\ge\pi$, the angle in (7) has already reached $\pi$, because at the first $\gamma=\pi$ the real part is negative. The unwrapped phase is nondecreasing and the target is below $\pi$. This proves (5) for test 3 as well.

Summation in (6) proves the stronger statement and closes the induction. At $t_G$ we therefore have $\Psi\ge\pi$. When the inequality is strict, $\Psi$ crosses $\pi$ before $t_G$ and so the strictly increasing phase of $P_{H,x}$ has reached a positive multiple of $\pi$ before $t_G$. Otherwise all restrictions are trivial, $\Psi=2\psi_{G,v}$ and the first positive zero of its sine occurs at $t_G$. The same holds for the sine of $\psi_{H,x}$, proving exactly (1). $\square$

## 5. Cyclic repetition and proof of Theorem 2

Put the field of the split vertex on $p$ only and leave $q$ at zero. Let $T$ be the two-by-two matrix of pinned partition sums in $X$ at angles $y$, with row spin at $p$ and column spin at $q$. Define
$$
                 f=\operatorname{tr}T=F_G(y),\qquad \Delta=\det T.
$$
Then $F_{H_m}(\pi^*y)=\operatorname{tr}(T^m)$. Spin reversal makes $f,\Delta$ real.

We record a useful property of the determinant. For real angles,
$$
       4\Delta=\sum_{U\supseteq\{p,q\}} b_U F_{G-\bar U}(y)^2,\qquad
             b_U\ge0 , \tag{8}
$$
where $\bar U$ is the image under the identification. To see this, multiply the endpoint covariance by $Z_X^2$. This gives $4\Delta$ by expanding the two-by-two table. In two replicas expand the interactions of the difference spins and keep the connected current containing $p$ with odd-degree set $\{p,q\}$ as in [HighField.md, Lemma 4](HighField.md). Its vertices have cancelling fields. The remaining two replicas give the squared partition of $X-U$, which equals that of $G-\bar U$. In particular $b_U>0$ for every connected induced $X[U]$ containing both terminals. Take a spanning tree and use multiplicity one on the terminal path and two on its other edges. This includes $U=V(X)$, so $\Delta>0$ for all angles. Formula (8) is independent of $y_a$.

Along the common-field ray up to $t_G$, every proper induced graph is in its first region. Thus $\partial_{y_v}\Delta\le0$, with strict inequality for $t>0$ exactly when some $U$ as in (8) of positive weight omits $v$. For $v\ne a$ that is equivalent to the existence of a $p$-to-$q$ path avoiding $v$. Indeed every surviving vertex in a nonempty proper induced graph has strictly positive imaginary magnetization at these positive angles.

On $0\le t<t_G$ the ratio $\Delta/f^2$ increases strictly. Each summand of (8) divided by $f^2$ is nondecreasing by the imaginary magnetization comparison under deletion [W, Lemma 7.1](https://arxiv.org/pdf/2612.02542), by differentiating the logarithm. The spanning term increases strictly. At zero the ratio is less than $1/4$, since the matrix has positive entries with two distinct real eigenvalues. At $t_G$ the ratio tends to infinity.

Until the ratio reaches $1/4$ the eigenvalues are positive real, possibly equal, and the trace of the power is positive. Thereafter put $\cos\theta=f/(2\sqrt\Delta)$. The angle increases strictly from zero to $\pi/2$ at $t_G$. The two eigenvalues give
$$
                 F_{H_m}(\pi^*y)=2\Delta^{m/2}\cos(m\theta). \tag{9}
$$
For the phase calculation we count the odd multiples of $\pi/(2m)$ in the open interval. In the odd case the endpoint is a zero, hence the pinned phase there is exactly $m\pi/2$ by strict increase.

For $m$ even the pinned phase lies in $((m-1)\pi/2,(m+1)\pi/2)$ at $t_G$. Differentiating (9) in an individual base angle there gives
$$
   \frac{\partial_{y_v}F_{H_m}}{F_{H_m}}=\frac{m\,\partial_{y_v}\Delta}{2\Delta}.
$$
Indeed the derivative of the cosine vanishes. The derivative on the left changes the fields at all $m$ lifts and division by the partition gives $-m\tan\psi_{H_m,x}$ by rotational symmetry. This proves (2), including its equality statement. $\square$

## 6. Checks and limitations

[PinnedPhase.lean](PinnedPhase.lean) proves the trace identities and the differentiated recurrence at trace zero for arbitrary repetition lengths, and the rotation identity for two squares. See its [compiler output](PinnedPhase.log) and [kernel replay](PinnedPhase.replay). [PinnedPhaseCheck.py](PinnedPhaseCheck.py) verifies 48 strict phase comparisons by integer spin sums and 648 marked determinant identities modulo the base activity polynomial. See the [log](PinnedPhaseCheck.log). Neither computation is needed for the analytic arguments.

The double-cover tests are sufficient conditions. In particular, when several disjoint negative cycles remain in a single component and that component has passed its own first zero, the deletion argument of Section 3 is unavailable in general. The cyclic theorem uses a single repeated transfer matrix. General Conjecture 12.1 remains unresolved in this work.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
