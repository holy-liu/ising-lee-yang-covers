# Two arms, a loop and the five-port comparison

*Research manuscript · 30 December 2026 · Preliminary*

We prove an unconditional inequality for a spin in an arbitrary exterior graph when two copies of a two-terminal network meet at a new vertex. We use it to handle a separated pair of positions in the [paired-core expansion](FourPorts.md). This gives a sufficient condition for cyclic reconnection at five sites. We give both a coupling test and a high-field application to paths. At six sites we exhibit a strictly negative individual term in the same expansion.

**Update.** [Joining unequal rings](RingSplitting.md) removes the test from the conclusion of Theorem 2 by keeping a free ring of length three in the partition ratios. The sign of the original test on general networks is left open.

## 1. The two-arm inequality

Use finite nonnegative ferromagnetic Ising couplings and either coefficient order of [FourPorts.md, Section 1](FourPorts.md). In the high-field order put $\lambda=\tanh h$, $z=\lambda^2=1-w$, and $g_v=m_v/\lambda$ for fields $n_v h$ with $n_v$ nonnegative integers. In the angular order put $\lambda=i$, $z=-1$, and $g_v=m_v/i$ for fields $iy_v$ expanded at the origin. Here $m_v=\langle\sigma_v\rangle$, $C_{uv}=\langle\sigma_u\sigma_v\rangle$ and $\chi_{uv}=C_{uv}-z g_u g_v$.

Let $D$ have two distinct terminals of zero field. Let $B$ be the graph formed by identifying the terminals to make a single root. Write $f=g_{B,\mathrm{root}}$. In an arbitrary graph $O$ choose distinct sites $u,v$. Take a new zero-field site $y$ and install two copies of $D$, one from $u$ to $y$ and one from $y$ to $v$, with the corresponding internal fields. Write $E$ for the result.

**Theorem 1.** For every $x\in O$,
$$
                   g_{E,x}-f C_{E;xy}
              \succeq (1-z f g_{E,y})\,g_{O,x}\succeq0 .            \tag{1}
$$
No condition on the terminal matrix is imposed. More generally the two arms may have different networks with the same normalized root magnetization upon identifying their own terminals. Use an independent copy of either identified network for $B$.

We recall the ordinary sign inputs. The series $g,\chi,1-C$ and the derivative of $g$ in a ferromagnetic coupling have nonnegative coefficients. One may introduce an edge at zero coupling. A ratio of partitions with edges cut in the numerator has nonnegative coefficients, including when zero-field identifications are released. Paired losses of field units in the high-field order contribute an extra power of $w/4$ and a positive constant. These facts and the angular analogues are detailed in [HighField.md, Theorem 1 and Section 3a](HighField.md) and [StarGroups.md, Section 2](StarGroups.md), using [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). For two independent graphs, $1-z f g$ is a spin disagreement factor, and $1/(1+z f g)$ is nonnegative by identifying their marked spins.

### 1.1. A free end

First let one arm have a free outside end $a$ and an inside end $y$. On the isolated arm put $p=g_a$, $q=g_y$, $c=C_{ay}$. Glue an arbitrary independent rooted network at $y$, with normalized root value $r$. Write $E'$ for this union. Then
$$
 g_{E',a}=\frac{p+cr}{1+zqr},\qquad
 C_{E';ay}=\frac{c+zpr}{1+zqr},\qquad f=\frac{p+q}{1+c}.
$$
The last formula conditions the two terminal spins of the isolated arm to agree. Direct subtraction gives
$$
 g_{E',a}-f C_{E';ay}
   =\frac{1}{1+zqr}\left[
       \frac{(p-cq)(1-zpr)}{1+c}+r(c-zpq)\right]\succeq0 .         \tag{2}
$$
Indeed $p-cq$ is the coupling derivative of $g_y$ on inserting an edge $ay$, and $c-zpq=\chi_{ay}$. All remaining signs are among the ordinary inputs.

### 1.2. Two contacts to the exterior

Let $\eta$ be the root spin on an independent $B$. In the product measure on $E,B$ insert $1-\sigma_y\eta$. Its expectation is $1-z f g_{E,y}$. The normalized expectation with a further factor $\sigma_x$ is the left side of (1). Thus the required first difference in (1) is the normalized expectation
$$
 \frac{1}{\lambda}\mathbb E_{E,B,O}
           \big[(\sigma_x-\tau_x)(1-\sigma_y\eta)\big],             \tag{3}
$$
with an independent copy $\tau$ of $O$.

Use $p_i=(\sigma_i+\tau_i)/2$, $q_i=(\sigma_i-\tau_i)/2$ on $O$ only. Expand the $q$ interactions and keep the occupied component $U$ of $x$, which can be a singleton. The insertion is $2q_x$. On $U$ the paired fields cancel and the two spins are opposite. At each selected site other than the contacts $u,v$, summing signs requires even incidence including the insertion. The parities remaining at the selected contacts have **odd total**. With at most two contacts, exactly one, called $a$, has odd parity. All scalar current weights are nonnegative.

The spin sum on the $E$ side is now the ordinary one with $O-U$ as exterior, and the outside ends of the arms at selected contacts released. In detail, the selected signs at the contacts still range freely over $\pm1$ in the arm interactions. The odd one carries the insertion $\sigma_a$. The other, if present, has no insertion. Thus $a$ is a free outside end and the rest meets its arm only at $y$. This gives (2) after the sum over $B$. The $\tau$ side contributes $Z_{O-U}$. The remaining ratio is
$$
                     \frac{Z_{E'}Z_{O-U}}{Z_E Z_O}\succeq0 .
$$
It releases the selected contacts, then deletes the two copies of $U$ in the exterior. No field of a selected exterior site is left on a free end. This proves (3) is nonnegative coefficientwise. The second sign in (1) follows by independence. $\square$

## 2. Five cyclic links

Use the same loop network $D$ at five distinct vertices of a core $O$. In $X$ make five loops, and in $Y$ make one directed cycle of five links, as in [FourPorts.md](FourPorts.md). Write
$$
 T=\begin{pmatrix}A&B_1\\ C_1&D_0\end{pmatrix},\qquad
 T_{ij}=Z_D(l=i,r=j),\qquad \Sigma=Z_D,\quad
 a=AD_0,\quad b=B_1C_1,\quad \delta=a-b,\quad K=a+3b .
$$
The spin indices take the values $+1,-1$ in that order.

**Theorem 2.** In either coefficient order, if
$$
                            K/\Sigma^2\succeq0,                    \tag{4}
$$
then $g_{Y,x}\succeq g_{X,x}$ at every site $x$ of the core. In particular (4) holds in both orders if every simple path from $l$ to $r$ in $D$ satisfies
$$
                        \prod_{e\in P}\tanh J_e\ \ge\ 1/2.          \tag{5}
$$
If $D$ is itself a path, (4) holds in the high-field order for **every** choice of couplings and nonnegative integer field multiples.

**Why these tests work.** By [FourPorts.md, Section 2](FourPorts.md), $a/\Sigma^2$, $\delta/\Sigma^2$ and $(a+b)/\Sigma^2$ have nonnegative coefficients. On a path $b/\Sigma^2\succeq0$ in the high-field order by [OppositePins.md](OppositePins.md).

For (5), note that $K=2(a+b)-\delta$. In two replicas of $D$ put $q=(\sigma-\tau)/2$. We have
$$
             \mathbb E(q_l^2 q_r^2)=2(a+b)/\Sigma^2,\qquad
             \mathbb E(q_l q_r)=2\delta/\Sigma^2.
$$
In the first expansion retain the occupied components of both terminals, and in the second retain their common occupied component. Disjoint components in the second give zero. For a connected edge support containing both terminals choose a simple path between them depending only on that support. Sum the multiplicities on each occupied edge according to parity. Their weights are $\sinh(2J_e)$ for odd and $\cosh(2J_e)-1$ for positive even. Flip the parity along the path. This maps the terms with odd boundary $l,r$ injectively to even terms of the same support. The sign counts and remaining squared deletion ratios agree. The weight ratio on a flipped edge is $\tanh J_e$ or its reciprocal. Zero couplings can be removed. Hence the first expectation dominates half of the second under (5), proving (4). The same estimate gives a factor equal to the minimum path product. If there is no path the second expectation vanishes. $\square$

### 2.1. Proof of Theorem 2

We give the details beyond [FourPorts.md, Sections 3–5](FourPorts.md). Pair the two copies of the core and retain the occupied component $U$ of the mark as in that note. Let $I$ be the set of selected ports and let $e$ give their parities, whose total is odd. Each selected port with spin $s$ in $Y$ carries the loop weight $d_{-s}=T_{-s,-s}$ from $X$. Use
$$
 L=\operatorname{diag}(D_0,A),\qquad S=\operatorname{diag}(1,-1),
 \qquad V=TLT,\qquad W=TSLT .
$$
A selected port between links inserts $L$ for parity zero and $SL$ for parity one. A mark in the formulas below is a sign variable of a surviving port. All surviving $X$ loops remain. We must show the sum on the other core divided by the original denominators is nonnegative after the one-spin normalization.

If one position or two consecutive positions are selected, the same marked-link release as in [FourPorts.md, (8)](FourPorts.md) applies. If all positions are selected, reversal of every selected sign gives cancellation.

**Two separated selections.** One has parity one, the other zero. Each lies between two surviving sites. On the parity-one segment use
$$
 W_{ij}=\delta(i+j)T_{ij}/2,\qquad
       \Sigma W_{ij}=\delta(i+j)(R_i C_j+\delta)/2,                \tag{6}
$$
where $R_i,C_j$ are the row and column sums. Here $i,j$ denote signs, not vertex indices. Retain the unchanged fifth link. In either term of (6) there is just one exterior mark after distributing $i+j$. The row and column represent links with an inside terminal free.

The other segment, of parity zero, supplies $V_{kl}=\sum_s T_{ks}d_{-s}T_{sl}$. Form the ordinary graph $E$ on this remaining exterior with two arms meeting at a new zero-field $y$. Let $Z_B=A+D_0$ be the partition of a separate loop. The summation with $V$ is the one on $E,B$ restricted to opposite spins at $y$ and the loop root. Thus its normalized marked sum, divided by $Z_E Z_B$, is exactly half the left side of (1).

For the partition factors, keep one of the two removed $X$ loops as an independent $B$, and release the other as an independent $D$. Keep the two $Y$ arms of the parity-zero segment tied to each other at $y$ but release them from their core site. The parity-one segment keeps the two free-ended links or releases them as two independent networks. The coefficients $\delta/\Sigma$ and $\delta^2/\Sigma$ in (6) supply one or three factors of $\Sigma$ after extracting powers of $\delta/\Sigma^2$. These are precisely the independent copies of $D$ just counted. The remaining ratios are for releases and paired core deletions, hence have the required sign. **This case does not require (4).**

**Three selections.** Two ports survive. Two identities, with $i,j$ the surviving signs, are
$$
\begin{aligned}
      2 i V_{ij} T_{ji}&=(K i+\delta j)d_i d_j,\\
      2 j V_{ij} T_{ji}&=(K j+\delta i)d_i d_j.                     \tag{7}
\end{aligned}
$$
For equal signs use $V_{ii}=(a+b)d_i$. For opposite signs use $V_{ij}=2a T_{ij}$. For three consecutive selections $100,001$ the long segment is respectively $\delta a\,i V_{ij}$ and $\delta a\,j V_{ij}$, so apply (7) with the remaining link. For $010,111$ the long segment is $\delta a W_{ij}$. Multiply by $T_{ji}$ and retain only equal signs as in (6), giving $\delta^2 a(i+j)d_i d_j/2$.

For two consecutive positions and a singleton, if the pair has odd total its transfer is $\delta a\,i T_{ij}$ or $\delta a\,j T_{ij}$. The other segment is $V_{ji}$. Use (7) with the endpoints interchanged. For even total on the pair, the singleton has transfer $W$, so only the diagonal of the pair matters. Its entry at sign $i$ is $aK d_i$ for $00$, or $a\delta d_i$ for $11$. These again yield $d_i d_j$ times a nonnegative scalar series after the usual extraction of powers of $\Sigma$, and a sum of single marks.

**Four selections.** At the one remaining sign $i$, the cyclic product is
$$
                i d_i\ \delta a^2
           \begin{cases}
             K,& e=1000\text{ or }0001,\\
             \delta,&\text{all six other odd words}.
           \end{cases}                                             \tag{8}
$$
Start the word after the surviving port. Direct multiplication proves these eight identities.

For three and four selections the reduced graph on the marked side has loops at the surviving sites. The scalar before dividing by $\Sigma$ has one quadratic invariant per selected site. Use (4) and the signs for $a,\delta$. The remaining partition ratio first replaces $Y$ by $X$ using the arbitrary-length partition theorem [CycleRatio.md](CycleRatio.md) and its angular extension in [FourPorts.md, Section 2](FourPorts.md). It then releases the selected loops and deletes $U$ in both cores. This is exactly the loop case of [FourPorts.md, (9)](FourPorts.md). Every remaining spin insertion has the ordinary sign. These cases exhaust the choices of $I,e$. $\square$

### 2.2. Application to cacti

For a finite cover of a cactus suppose every cycle permutation has periods at most five. Fix a root. For each block using a period of five, split its entrance vertex into two terminals and include all descendants in their base form. If this network satisfies (4) in the expansion of interest, the rooted comparison holds there. In common field the exact strictness threshold in [FourPorts.md, Corollary 2](FourPorts.md) is unchanged. Its proof uses only a single selected position for the strict term.

For example it suffices in both orders that each base cycle using a period of five has product of reduced couplings at least $1/2$. This criterion works for **every** choice of root and arbitrary descendants since there is only one simple path between the split terminals. In the high-field order one can also use the unrestricted path result at a block with no decorations on its internal sites. We have not established (4) for all networks here.

## 3. An obstruction to termwise positivity at six ports

Take six ports $0,\ldots,5$ in cyclic order. The core has only edges $02,24$. Every attached network consists of a single edge, and $e^{2J}=4/3$ on all core and attached edges. Give field $h$ to $1,3,5$ and zero to the even sites. Mark site $2$.

In the component expansion choose $U=\{0,2,4\}$ with one copy of each core edge. Including the root insertion gives parity one at all three selected sites. The product of three $W$ matrices evaluated on the alternating gaps vanishes unless the three remaining signs are equal. When they agree it is a positive constant times their common sign. The $X$ spins on those three sites are independent and the normalization by $\tanh h$ gives, up to a positive constant,
$$
             \frac{1-w/4}{1-3w/40}.                                \tag{9}
$$
Indeed the free three-spin numerator from the all-equal restriction, divided by $(2\cosh h)^3\tanh h$, is
$((1+\tanh h)^3-(1-\tanh h)^3)/(8\tanh h)=1-w/4$.
The normalized $X$ partition is constant. The normalized $Y$ partition is $1-3w/40$, by summing the 64 spin assignments with weight $(4/3)^{\#\text{agreements}}$ times the field factor. The selected sites lose no field units. The coefficient of $w$ in (9) is **$-7/40$**.

This disproves positivity for each individual component and parity in this expansion. The full comparison here follows immediately from ordinary coupling monotonicity. The loops in $X$ have constant energies and the added edges in $Y$ are ferromagnetic.

## 4. Checks

[FivePorts.lean](FivePorts.lean) imports [FourPorts.lean](FourPorts.lean) and checks (2), its cone implication, the transfer algebra in (7), the other three-position reductions and all eight words in (8). See the [compiler log](FivePorts.log) and [kernel replay](FivePorts.replay). The graph and analytic arguments are not formalized end to end.

[FivePortsCheck.py](FivePortsCheck.py) checks 150 arm inequalities through degree 20, 50 five-port numerator identities, 870 component and parity cases, and the six-site example by exact arithmetic. Some examples test beyond the stated coupling criterion. See the [output](FivePortsCheck.log).

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
