# Current expansions and integer field directions

*29 December 2026 · Analytic manuscript · Preliminary*

## 1. Background and notation

The common-field monotonicity and ratio comparisons are background results of [Kazeshima](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). Sections 1–3 record the current formulas and normalization used in the other notes. Section 3a treats a third cumulant and arbitrary nonnegative integer field weights.

Let $X$ be any finite loopless graph, with parallel edges allowed. Use finite nonnegative couplings $J_e$ and the partition function
$$
 Z_X(h)=\sum_{\sigma\in\{\pm1\}^{V(X)}}\exp\left(\sum_{uv}J_{uv}\sigma_u\sigma_v+h\sum_v\sigma_v\right).
$$
Write $m_{X,x}=\langle\sigma_x\rangle$, $C_{X;uv}=\langle\sigma_u\sigma_v\rangle$, and $\chi_{X;xu}=C_{X;xu}-m_{X,x}m_{X,u}$. In a common positive real field put
$$
 \lambda=\tanh h,\qquad w=\operatorname{sech}^2 h,\qquad
 P_X=\frac{Z_X(h)}{e^{\sum J_e}(2\cosh h)^{|V(X)|}},\qquad
 g_{X,x}=\frac{m_{X,x}}{\lambda},\qquad D_{X;uv}=1-C_{X;uv}.
$$
All series below are at $w=0$. We write $A\succeq B$ when $A-B$ has nonnegative Taylor coefficients, constant term included. These functions are analytic at zero: $z=e^{-2h}$ satisfies $w=4z/(1+z)^2$ and the normalized partition polynomial in $z$ has nonzero constant term. The coefficients of $g_{X,x}$ are the moments $q_k(X,x)$ of [W, (12.7)](https://arxiv.org/pdf/2612.02542).

**Theorem 1 (coefficientwise coupling monotonicity).** For every such $X$ and all vertices and edges, including a newly introduced edge at coupling zero,
$$
 \chi_{X;xu}\succeq0,\qquad D_{X;uv}\succeq0,\qquad
 \partial_{J_{uv}}g_{X,x}\succeq0,\qquad g_{X,x}\succeq1.
 \tag{1}
$$
If $X'$ is obtained from $X$ by reducing some couplings, possibly to zero, then
$$
 g_{X,x}\succeq g_{X',x},\qquad
 \log(P_{X'}/P_X)\succeq0,\qquad P_{X'}/P_X\succeq1.
 \tag{2}
$$
In the partition ratios isolated vertices may be discarded. In particular (2) applies to induced subgraphs, with the root retained for the first inequality. The coefficient of every positive degree in $P_{X'}/P_X$ is strictly positive if at least one coupling strictly decreases.

The results concern the expansion at infinite real field. For example, (1) shows that each power sum of the numbers $\cos^2(\arg\zeta/2)$, for the Lee–Yang zeros $\zeta$ counted with multiplicity, is nondecreasing in each coupling. This follows by summing the rooted inequalities as in [W, Lemma 12.9]. This does not require every individual zero to move in the same direction.

## 2. An expansion with one connected component

For nonempty $U\subset V(X)$, including $U=V(X)$, and $x,u\in U$, define
$$
 B_X(U;x,u)=2^{1-|U|}\exp\left(-2\sum_{e:\,e\cap U\ne\varnothing}J_e\right)
 \sum_n\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}.
$$
Here $n$ runs over nonnegative integer edge multiplicities on the induced graph on $U$, with odd-degree set $\{x\}\mathbin{\triangle}\{u\}$ and with occupied edges connecting all of $U$. A singleton has the empty connected configuration. These constants are nonnegative, independent of the field, and the sum converges absolutely. Put
$$
 T_X(U;x,u)=B_X(U;x,u)w^{|U|}
 \left(\frac{P_{X-U}}{P_X}\right)^2,\qquad
 L_X(x;u,v)=\partial_{J_{uv}}g_{X,x}.
$$

**Lemma 4.** For distinct $u,v$,
$$
 \chi_{X;xu}=\sum_{U\ni x,u}T_X(U;x,u),
 \tag{4}
$$
$$
 L_X(x;u,v)=
 \sum_{\substack{U\ni x,u\\ v\notin U}} T_X(U;x,u) g_{X-U,v}
 +\sum_{\substack{U\ni x,v\\ u\notin U}} T_X(U;x,v) g_{X-U,u}.
 \tag{5}
$$
In (4) the case $x=u$ is allowed. The variables $x,u,v$ need not all be distinct in (5).

**Proof.** Take two independent replicas $\sigma,\tau$ and set $p=(\sigma+\tau)/2$, $q=(\sigma-\tau)/2$. The joint weight is
$$
 \exp\left(2\sum_{ij}J_{ij}(p_i p_j+q_i q_j)+2h\sum_i p_i\right).
$$
Exactly one of $p_i,q_i$ is nonzero, with value $\pm1$. The covariance identities are
$$
 \chi_{X;xu}=2\mathbb E[q_x q_u],\qquad
 \lambda L_X(x;u,v)=2\mathbb E[q_x(q_u p_v+q_v p_u)].
$$
Expand the exponentials containing $q_i q_j$ in integer powers and record **only the occupied component of $x$**, with vertex set $U$. The factor $q_x$ requires $q_x\ne0$. On $U$ all $p$ spins vanish. Summation of signs requires $u\in U$ in the first expectation and gives the indicated parity for $n$. Equivalently, if $u$ were outside, the number of odd insertions in the component of $x$ would be one. The same holds for the term $q_xq_up_v$, which additionally requires $v\notin U$.

There are $2^{|U|}$ sign choices in the surviving sum on $U$. Interactions crossing $U$ contribute one, since $p=0$ inside and the $q$ multiplicities crossing the component are zero. Summing every other component, including unrestricted $p$ variables, restores the ordinary two-replica partition function on $X-U$. In the term with $p_v$ the remaining expectation is $m_{X-U,v}$. The overall numerical factor, including the 2 from the covariance identity, is
$$
 2^{1+|U|}\frac{Z_{X-U}(h)^2}{Z_X(h)^2}
 =2^{1-|U|}w^{|U|}e^{-2\sum_{e:\,e\cap U\ne\varnothing}J_e}
   \left(\frac{P_{X-U}}{P_X}\right)^2.
$$
Divide by $\lambda$ when computing (5). The second term in (5) follows by interchange. $\square$

## 3. Proof of coefficientwise monotonicity

Differentiating in the common field and commuting derivatives gives
$$
 2w\,\frac{d}{dw}D_{X;uv}=\sum_{x\in V(X)} L_X(x;u,v).
 \tag{6}
$$
Indeed $\partial_h C_{X;uv}=\sum_x\partial_{J_{uv}}m_{X,x}=\lambda\sum_x L_X(x;u,v)$, while $\partial_h w=-2w\lambda$. Also,
$$
 \partial_{J_{uv}}\log P_X=-D_{X;uv}.
 \tag{7}
$$

Proceed by induction on the order $k$ simultaneously for all finite graphs and all choices of couplings. At zero, $P_X(0)=g_{X,x}(0)=1$ and $D_{X;uv}(0)=0$. Suppose we have proved the coefficient signs for $D$ and $g$ below positive order $k$. Integrate (7) along a path reducing the couplings incident to any $U$ to zero. It follows that $\log(P_{X-U}/P_X)$ has nonnegative coefficients below $k$. Exponentiation preserves that assertion for the ratio. Now every term of (5) has an explicit factor $w^{|U|}$ with $|U|\ge1$. Thus the coefficient at order $k$ of $L_X$ is nonnegative, using only the induction hypotheses. Equation (6) yields the coefficient sign for $D$ at order $k$ upon division by $2k$. Integrating $L_X$ from zero couplings, where $g=1$, proves the assertion for $g$ at order $k$. All integrations can be performed coefficient by coefficient since the finite activity polynomials have fixed nonzero constant terms. This closes the induction.

Equation (4) gives the remaining covariance assertion, and integration proves (2). At order one the two singleton terms of (5), summed over $x$, give $b_u+b_v$, where $b_u=\exp(-2\sum_{e\ni u}J_e)$. Thus $[w]D_{X;uv}=(b_u+b_v)/2>0$. Any strict reduction gives a strictly positive linear coefficient in the log ratio, so exponentiating gives strictly positive coefficients at all positive orders in the ratio. This proves Theorem 1. $\square$

We record two consequences. Suppress $X$ from the notation. First
$$
 1-m_u m_v=D_{uv}+\chi_{uv}\succeq0 .
$$
Second, for any $x$ define $A_x=\chi_{xu}g_v+\chi_{xv}g_u$. Then
$$
 A_x-L_X(x;u,v)\succeq0.
 \tag{8}
$$
Indeed in (5) increasing $g_{X-U,v}$ to $g_{X,v}$ and dropping the exclusion $v\notin U$ increases every coefficient by (2) and (4). Treat the other term the same way. This proves (8) without subtracting two uncontrolled series.


## 3a. A third-cumulant consequence and integer field directions

For distinct $u,v$ and any $x$, the third joint cumulant at field $h$ satisfies
$$
 -\frac{\kappa_h(\sigma_x,\sigma_u,\sigma_v)}{\tanh h}
   =\chi_{xu}g_v+\chi_{xv}g_u-L_X(x;u,v)\succeq0.
 \tag{12}
$$
The identity is the third cumulant formula, and the comparison is (8). When $u=v$ the left side equals $2g_u\chi_{xu}$, giving the same sign. Thus the sign of the Griffiths–Hurst–Sherman inequality holds term by term after this normalization in the common field. The classical reference is R. B. Griffiths, C. A. Hurst and S. Sherman, *Concavity of magnetization of an Ising ferromagnet in a positive external field*, J. Math. Phys. **11** (1970), 790–795. The argument here derives the coefficient sign directly.

The nonnegativity and monotonicity results of (1), (2), (8) and (12) extend, with the adjustment to the constant term below, to nonnegative integer field multiples $h_v=n_v h$. The normalizing variable for every $g_v$ is still $\tanh h$. For the partition function use
$$
 P_X=\frac{Z_X((n_v h)_v)}
 {c_X(2\cosh h)^{\sum_v n_v}},
 \qquad
 c_X=\sum_{\sigma:\,\sigma_v=+1\ \mathrm{if}\ n_v>0}
            \exp\left(\sum_{uv}J_{uv}\sigma_u\sigma_v\right).
$$
This gives constant term one. In this extension we assert nonnegative coefficients of $P_{X'}/P_X$ but do not claim strictness for every edge reduction.

**Proof for fields on a subset.** First let $n_v=\mathbf1_{v\in B}$ for an arbitrary set $B$. The coefficient at order zero of $g_v$ is the mean spin at $v$ with the vertices of $B$ fixed to plus. This is nonnegative, by taking a limit of nonnegative fields in the Griffiths inequality. The duplication expansion below gives nonnegative constant terms of $L$ as well. In (4) and (5) use
$$
 T_X(U;x,u)
 =2^{1+|U|-2|B\cap U|}
 \frac{c_{X-U}^2}{c_X^2}
 \left(\sum_n\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}\right)
 w^{|B\cap U|}\left(\frac{P_{X-U}}{P_X}\right)^2.
$$
The identical two-replica calculation gives this expression. In (6) sum only over $x\in B$, and in (7) replace $-D_{uv}$ by $-D_{uv}(w)+D_{uv}(0)$. These changes follow from the chain rule and the normalizing factor $c_X$.

For clarity, the inequality $g_v\succeq1$ from the common-field formulation must now read $g_v\succeq g_v(0)\ge0$ if $v\notin B$. To carry out the induction at positive order $k$, first use (5) for $x\in B$. Every term then has $|B\cap U|\ge1$. Equations (6) and (7) give the coefficient comparison for $D$ and all deletion ratios **through** order $k$. To finish (5) for $x\notin B$, use a second induction, on the number of vertices at the fixed order $k$. Even a term with $B\cap U=\varnothing$ has a $g$ factor on a strictly smaller graph. Its ratio is known through order $k$. Thus $L$ and then $g$ have the required sign by integration, using the edgeless values $\mathbf1_{v\in B}$. The case of an empty active set also follows directly. Equations (4) and (8) now apply as before.

For general $n_v$ attach $n_v-1$ extra spins at each vertex with $n_v\ge1$, and assign field $h$ to these spins and to their original vertex. Leave all other vertices at zero field. Take the coupling of every added leaf to infinity, keeping all original couplings fixed. After division by the exponential factors of the added couplings, the spin polynomials, their field and original-edge moment numerators and the normalizing constants converge to the stated weighted system. This convergence gives coefficientwise convergence because the activity polynomials have bounded degree for fixed weights, $z=z(w)$ is analytic at zero and the limiting denominators have nonzero constant terms. Coupling comparisons use the same added spins on the two graphs. For deletion of an entire vertex and its attached leaves, reduce the couplings at that whole group to zero before discarding isolated spins. This proves the extension. $\square$

## 4. Double-cover identity used in the other notes

We include the argument to specify the precise consequence of [W, Theorem 4.2] used here. In a two-sheeted cover specify a sign $\epsilon_e$ on each edge, negative for a crossing matching. With the variables $p,q$ of Section 2, the interaction is $2J_e(p_u p_v+\epsilon_e q_u q_v)$. The field couples only to $p$. Expanding the $q$ interactions, the surviving occupied components have even degrees. For each such component the coupling weight apart from sign is that in the trivial double cover, and its sign is $\prod_e\epsilon_e^{n_e}$. Let
$$
 d(U)=2^{|U|+1}\sum_n\prod_{e\subseteq U}\frac{(2J_e)^{n_e}}{n_e!}
$$
with the sum over connected even currents spanning $U$ and having negative sign. Thus $d(U)\ge0$. In the trivial double cover, replace the positive weight of each component by its signed weight plus the difference. The difference is zero or twice the original weight. Chosen difference components have disjoint vertex sets and zero $p$ spins. On all other vertices resumming the signed weights recovers the given double cover. This is the inverse form of the two-sheeted identity in [W]:
$$
 Z_G(h)^2=\sum_{\mathcal F}\prod_{U\in\mathcal F}d(U)\,
      Z_{H-\pi^{-1}(\bigcup\mathcal F)}(h).
$$
The sum is over unordered families of disjoint nonempty vertex subsets of $G$, including the empty family. See [Kazeshima](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) for the coefficientwise comparison of the normalized quotient.

## 5. Verification

[HighField.lean](HighField.lean) proves the coefficient induction of Section 3 over a linearly ordered commutative ring, given the component expansion, the derivative identities in coefficient form and the two sign-preserving integration steps. The Lean file imports only Init and checks the induction given the analytic identities. [HighFieldCheck.py](HighFieldCheck.py) independently checks (4), (5) and (6) by exact polynomial identities in $w/4$, using direct spin enumeration and separate sums over edge parity states. The [log](HighFieldCheck.log) records 1,800 such checks. The graph and formal-series proofs are independent of numerical tests.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
