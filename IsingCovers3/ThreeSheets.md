# Three-sheeted covers trivial off one vertex

*Research manuscript · 30 December 2026 · Preliminary*

We prove the rooted cumulant and rooted Lee–Yang moment comparisons at **every vertex** of a three-sheeted cover whose restriction away from a single base vertex is trivial. Different edges at that vertex may carry unrelated permutations. We also give a four-sheeted example where a summand used in the proof has a negative coefficient. The example concerns the summand alone.

## 1. Statement

Let $G$ be finite, connected and loopless with positive finite ferromagnetic Ising couplings. Parallel edges are allowed. Let $\pi:H\to G$ be a three-sheeted cover, with pulled-back couplings, such that the restriction to $G-a$ is trivial for some $a$. Let $m_{H,x}$ and $m_{G,b}$ denote the one-spin expectations at any vertex $x$ and its image $b$. Use $\succeq$ for coefficientwise order.

**Theorem 1.** Both of the following hold.

* At $w=\operatorname{sech}^2 h=0$ with fields $n_v h$ for arbitrary nonnegative integers $n_v$ and their pullbacks,
  $$
                      \frac{m_{H,x}}{\tanh h}
                          \succeq\frac{m_{G,b}}{\tanh h}.            \tag{1}
  $$
* At $y=0$ with independent imaginary fields $iy_v$ on the base,
  $$
                    -i m_{H,x}(i\pi^*y)\succeq -i m_{G,b}(iy).      \tag{2}
  $$

In the common field $n_v=1$, the difference in (1) is strictly positive at every degree starting at the minimum size of a connected obstruction through $x$ and zero at all earlier degrees. Here size counts vertices. An obstruction is a connected subgraph containing $b$ with no section choosing one lift at each vertex in accordance with its edges and choosing $x$ at $b$. In the absence of an obstruction there is equality.

These are [Watanabe's Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542) on this class, including the repeated-mark assertion of Remark 12.7. In particular the theorem holds for **every three-sheeted cover** of any graph becoming a forest upon deletion of one vertex, for instance $K_{2,n}$ with an optional edge between the two vertices on the small side. It also applies to arbitrary graphs on which the matching permutations away from $a$ can be made trivial. The permutations at $a$ need not coincide. This allows more general arrangements than the star type defined in [W, Appendix D.4](https://arxiv.org/pdf/2612.02542), for which the arbitrary-degree conclusion already follows from [TwoTargets.md](TwoTargets.md).

## 2. The missing term

We use [StarGroups.md](StarGroups.md) at the lifts of $a$. At another vertex use the expansion in [TwoTargets.md, Sections 2–3](TwoTargets.md). Recall its setup. A component $D$ of $G-a$ contains $b$, and $x$ belongs to a copy $D'$ of $D$. The paired spins on this copy and on the base give a connected occupied set $U\subseteq V(D)$ containing $b$. For its corresponding copy $U'$ define $X=G-U$ and $Y=H-U'$. A nonempty set $I$ of lifts of $a$ is contacted by the expansion at $U$. The contributions with one or two contacts are already coefficientwise nonnegative by the two cited notes. Their proofs allow other edges to reach any number of boundary vertices.

Write $s_1,s_2,s_3$ for the three lifted spins over $a$ and $t$ for the spin at $a$ in $X$. In the three-contact case the retained spin polynomial, up to a positive scalar, is
$$
 T=s_1+s_2+s_3+s_1s_2s_3-t(1+s_1s_2+s_1s_3+s_2s_3).
$$
Indeed the product of the contact differences in (4) of [TwoTargets.md](TwoTargets.md) with odd total multiplicity $N$ is $2^{N-3}T$. Both vanish unless all three spins are opposite to $t$, in which case $T=-8t$.

Let $L(m)$ stand for $m/\tanh h$ in (1) or $-im$ in (2), and let $g=L(m)$. Put $p=m_{X,a}$ and use unnormalized partition functions. The contribution in question, without its positive scalar, is exactly
$$
 \boxed{\quad
 \frac{Z_Y Z_X}{Z_H Z_G}\,L(\mathbb E_{Y,X}T)
     =2(1-p^2)\,g_{G,a}
            \left(\frac{Z_X}{Z_G}\right)^2\frac{Z_G^3}{Z_H} .
      \quad}                                                       \tag{3}
$$
Here the product expectation uses independent spins on $Y$ and $X$.

To see this, write $u,v$ for the plus and minus pinned sums at $a$ in $X$, and $P,Q$ for those in $G$. Fixing all three lifted spins in $Y$ to plus gives exactly $uP^2$. In the distinguished copy the vertices of $U'$ have been removed and all its remaining incident spins see a plus boundary. The other two copies see the full boundary. This also accounts for the field of each of the three fixed spins and all other components of $G-a$. The all-minus value is $vQ^2$. Hence
$$
 \begin{aligned}
 Z_Y Z_X\mathbb E_{Y,X}T
    &=4[(u+v)(uP^2-vQ^2)-(u-v)(uP^2+vQ^2)]\\
    &=8uv(P^2-Q^2)\\
    &=2Z_X^2(1-p^2)Z_G^2 m_{G,a}.
 \end{aligned}
$$
This proves (3). It is essential here that the three contacts exhaust the fibre.

## 3. Induction for the partition ratio

The factor $1-p^2$ in (3) is the spin variance. It is nonnegative coefficientwise in (1) by [HighField.md](HighField.md), and in (2) it is $1+(-ip)^2$. The coefficients of $g_{G,a}$ are also nonnegative. The squared deletion ratio is nonnegative in either expansion by the facts in [StarGroups.md, Section 2](StarGroups.md). In (1) it has the factor $(w/4)^{N(U)}$, where $N(U)=\sum_{i\in U}n_i$.

It remains to justify the sign of $Z_G^3/Z_H$. In either expansion divide this ratio by its positive constant coefficient to get $R$ with $R(0)=1$. In the high-field expansion the divergent elementary factors cancel since the field totals are the same. All differentiations below can be made on the original finite sums before expansion.

**High field.** With $\delta_x=g_{H,x}-g_{G,\pi(x)}$ we have
$$
           2 w\, \frac{d}{dw}\log R
                          =\sum_{x\in H} n_{\pi(x)}\,\delta_x .       \tag{4}
$$
This follows by differentiating in $h$ and using $dw/dh=-2w\tanh h$. Suppose the coefficients of $R$ are nonnegative through degree $k-1$, for $k\ge1$. For the marks in (4) with nonzero weight, every selected $U$ contains $b$, so $N(U)\ge1$. Thus (3) is nonnegative through degree $k$. The one- and two-contact terms and the case $b=a$ are already known at every degree. This gives (4) with a nonnegative coefficient at degree $k$. It follows inductively that $\log R$ has nonnegative coefficients through degree $k$ and exponentiation gives the same for $R$. This proves the sign of $R$ at all orders. Now (3) also works for marks of zero weight, without needing a positive power of $w$ in their deletion ratio. If there are no field units at all, the ratio is constant and all magnetizations vanish.

**Imaginary fields.** Here
$$
         \sum_{i\in G} y_i\partial_{y_i}\log R
                          =\sum_{x\in H} y_{\pi(x)}\,\delta_x .       \tag{5}
$$
The derivative of $\log Z(iy)$ is $i m$. In (3) the factor $g_{G,a}$ has zero constant coefficient. Consequently every homogeneous part of positive degree $j$ of each $\delta_x$ needs only degrees below $j$ of $R$, and the constant part is zero. Induct on total degree in (5). The right-hand side in degree $k$ uses gaps only through degree $k-1$. The left-hand side in degree $k$ is $k$ times the homogeneous part of $\log R$. Exponentiate at each step as before. This gives (2).

**Strictness.** In common field the arguments in [TwoTargets.md, Section 4](TwoTargets.md) apply unchanged except for one detail. When the smallest obstruction reaches three targets from the component at $b$ off $a$, select **any two** of them as the nonzero boundary multiplicities in the expansion. This is allowed by the connected-current construction there. The two-target term alone supplies strictness from degree $|U|+1$ onward. The third contact has zero multiplicity in this term. We now know that all three-target contributions are nonnegative. In the single-target case the original smaller obstruction at $a$ argument applies, and [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) gives vanishing below the minimum obstruction size. This completes the proof. $\square$

## 4. A limitation at four sheets

The sign of each separate contact term is stronger than the desired comparison. We give a counterexample to that sign at four sheets, even with common field.

Take two vertices $a,b$ joined by four parallel edges with cyclic shifts $0,1,2,3$ on four sheets. The identity edge has $e^{2J}=3$ and each other edge has $e^{2J}=d>1$. Mark $b$ on sheet zero, use $U=\{b\}$, and take as targets just the three other sheets over $a$. All three can have multiplicity one and the identity edge multiplicity zero, so the omitted scalar is strictly positive. Consider the left-hand side of (3) for this set of targets.

First take the limit $d=1$ **after omitting the scalar**. The cover then consists of four independent copies of the single-edge graph. In $Y$ the three target spins lie in independent intact copies. Put $z=1-w$ and
$$
           A=(1-w/3)^{-1}.
$$
Their individual means are $\lambda A$ for $\lambda=\tanh h$, since $\tanh J=1/2$. The base graph $X$ after deletion is just $a$ with mean $\lambda$. Therefore the normalized expectation is
$$
                  3A+zA^3-1-3zA^2=-2A^3+9A^2-6A-1 .
$$
The partition factor is $(Z_X/Z_G)^2=wA^2/12$. At degree 13 in their product we obtain
$$
 \frac{-2\binom{16}4+9\binom{15}3-6\binom{14}2-13}{12\cdot 3^{12}}
                       =-\frac{26}{3^{13}}<0 .
$$
Continuity gives negative coefficients for $d>1$ sufficiently close to one. The exact check below also verifies $d=1001/1000$. Restoring the omitted positive scalar keeps the negative sign. With four targets in the same example and all couplings tending to zero, the normalized expectation tends to $4+4z-(1+6z+z^2)=4w-w^2$. The partition factor tends to $w/4$, so even the four-target summand can fail to have nonnegative coefficients.

Neither example contradicts (1) for the whole graph. Indeed here deleting **either** vertex trivializes the restriction, so [StarGroups.md](StarGroups.md) proves the full rooted comparison in every degree. A method based on this expansion for four or more sheets must allow cancellation or regroup the terms.

## 5. Checks

[ThreeSheets.lean](ThreeSheets.lean) verifies the projection onto equal boundary spins, the pinned numerator, the scalar fourth-sheet calculation and an abstract degree induction. See the [compiler report](ThreeSheets.log) and [kernel replay](ThreeSheets.replay). The component expansion and the construction of the power series are not formalized.

[ThreeSheetsCheck.py](ThreeSheetsCheck.py) checks 24 full polynomial identities, including 34 separate three-target computations of (3), and 912 rooted and ratio coefficients. It verifies the negative subterm both in the limit and for a positive weak coupling by exact rational arithmetic. See the [output](ThreeSheetsCheck.log).

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
