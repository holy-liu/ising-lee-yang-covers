# Opposite spins and rooted cover moments with tree attachments

*Analytic note · 30 December 2026 · Preliminary*

This note extends [the rank-two comparison](Theta.md) to a class of graphs with leaves. A strengthened polynomial comparison allows a vertex on the path to carry its own tree, subject to a finite sign test. A direct leaf carrying one unit of field always passes the test. Some longer branches fail the test.

## 1. Result and the local test

Use the notation of [Theta.md](Theta.md), in particular $w=\operatorname{sech}^2 h$, $\lambda=\tanh h$ and $g_i=\langle\sigma_i\rangle/\lambda$. The order $\succeq$ compares Taylor coefficients at zero. All fields are nonnegative integer multiples of $h$ and all couplings are finite and nonnegative unless otherwise stated.

Let a tree $A$ be attached at a vertex $i$, including $i$ as its root. All branches at $i$ are treated together in $A$. Let $N_A$ be its total number of field units, $R_{A,\pm}$ its partition sums with the root pinned, and define
$$
     \Phi_A(w)=R_{A,+}R_{A,-}/(2\cosh h)^{2N_A}. \tag{1}
$$
This is a real polynomial, by spin reversal and the elementary symmetric polynomials in $e^h/(2\cosh h)$ and $e^{-h}/(2\cosh h)$. We call the test passed when $\Phi_A\succeq0$. Changing the field at the root by adding $m$ units only multiplies (1) by $(w/4)^m$. The test is therefore independent of the number of units there. In particular a bare vertex passes.

**Theorem 1.** Let $G$ be connected, loopless and of cycle rank two. Let $K$ be its core obtained by iteratively pruning leaves. At each vertex of degree two in $K$ **lying on a cycle**, suppose the attached tree passes (1). Then every finite cover $\pi:H\to G$, with couplings and fields pulled back, satisfies
$$
                       g_{H,x}\succeq g_{G,\pi(x)}
                       \quad\text{for every }x\in H. \tag{2}
$$
There is no test at a junction of the core or on the path joining the two cycles of a barbell. At those sites arbitrary finite trees are allowed.

For a star at $i$ with centre field $n_i h$, every leaf of field $h$ and reduced coupling $t=\tanh J$ contributes a positive constant times
$$
                   1-t^2+t^2 w
$$
to (1), in addition to the centre factor $(w/4)^{n_i}$. Indeed the two conditioned leaf sums are $2\cosh h\cosh J(1\pm t\lambda)$. A zero-field leaf contributes a constant. This proves the unconditional common-field special case with any number of direct leaves at any vertex of the core.

## 2. Spectral comparison with a polynomial weight

Let $P(w)=\prod_{i=1}^m(1-\rho_i w)$, $B(w)=\prod_{i=1}^m(1-\alpha_i w)$, padding with zeros. Assume both lists are nonincreasing, $0\le\alpha_i\le\rho_i$ and $\rho=\rho_1>0$. Set $r=1/\rho$. For **any** nonzero polynomial $Q\succeq0$,
$$
      \frac{B(w)}{P(w)}\succeq
      \frac{B(r)}{Q(r)}\frac{Q(w)}{P(w)} . \tag{3}
$$
In particular $Q$ need not be a monomial or vanish to a prescribed order.

**Proof.** Telescope $B(w)-B(r)$, replacing the factors in order by their values at $r$. The $i$th difference term is
$$
    \left(\prod_{j<i}(1-\alpha_j r)\right)
       \alpha_i r(1-\rho w)\prod_{j>i}(1-\alpha_j w).
$$
Upon dividing by $P$, cancel $1-\rho w$. Every remaining numerator factor can use the denominator of its own index, since $(1-\alpha_j w)/(1-\rho_j w)\succeq0$. All unpaired inverse factors are nonnegative too. Thus $(B(w)-B(r))/P(w)\succeq0$. Also $(Q(r)-Q(w))/P(w)\succeq0$, since for each monomial the factor $1-(\rho w)^k$ cancels against $1-\rho w$ with a nonnegative geometric sum. This proves (3). $\square$

We record the spectral ordering used here. For a tree $X$ and any connected subtree $I$, write $P_X=Z_X/(c_X(2\cosh h)^{N_X})$ with $c_X$ chosen for constant term one, as in [HighField.md](HighField.md). Define $P_I$ in the same way. The reciprocal zeros of $P_I$ are bounded coordinatewise by those of $P_X$ in nonincreasing order with zero padding. In particular (3) applies to $B=P_I^2$ and $P=P_X^2$ by duplicating the lists.

Here is a justification allowing zero-field branching vertices. For a rooted tree use the activity $x=e^{-2h}$ and let $a_i(x)=R_{i,-}/R_{i,+}$ for the subtree at $i$. One has the recursion
$$
       a_i(x)=x^{n_i}\prod_{j\text{ child of }i}
                      \frac{b_{ij}+a_j(x)}{1+b_{ij}a_j(x)},
                 \qquad b_{ij}=e^{-2J_{ij}}.
$$
Start with positive couplings. The recursion maps $|x|<1$ to $|a_i|\le1$, strictly if the subtree contains a field unit. It also shows the plus-pinned partition has no zeros there, by induction on children. Spin reversal gives the complementary exterior statement for the full partition. Thus its activity zeros lie on the unit circle, and the reciprocal zeros in $w=4x/(1+x)^2$ lie in $[0,1)$.

At any chosen root, $m_i=(1-a_i)/(1+a_i)$ has nonnegative real part on the disk and is imaginary on its boundary away from poles. For completeness, its rational form gives
$$
        g_i=\sum_j \frac{\mu_j}{1-\gamma_j w},\qquad \mu_j\ge0 ,
$$
where the $\gamma_j$ are reciprocal zeros, allowing zero. Indeed every boundary pole is simple by the nonnegative real part on an inward half-disk. In the local coordinate $1-x/\zeta$ at a pole, the leading coefficient must be positive real, since a higher order or a nonzero phase would give negative real part in some inward direction. Subtract positive multiples of $(\zeta+x)/(\zeta-x)$ to cancel the poles. The remainder has zero real part on the boundary and hence throughout the disk, and is real at zero, so vanishes. Pair conjugates as in [Watanabe, Lemma 12.9 and (12.6)](https://arxiv.org/pdf/2612.02542). The all-zero case has $m_i=0$.

Adding a unit-field leaf with reduced coupling $t>0$ at $i$ multiplies the normalized partition polynomial, up to a positive constant, by $1+t(1-w)g_i$. The derivative of $(1-w)/(1-\gamma w)$ is $(\gamma-1)/(1-\gamma w)^2$. Consequently every positive pole of the multiplier is preceded by a zero between it and the previous pole, or between zero and the first pole. Old zeros not cancelled persist. This proves sorted dominance for a unit leaf. A zero-field leaf does nothing and a higher integer field can be made using a unit-field star with its internal couplings tending to infinity. Grow $X$ from $I$ one leaf at a time. Continuity of the roots of reversed polynomials with fixed zero padding handles these limits, and also zero couplings. This proves the ordering.

## 3. Opposite assignments on a path carrying trees

Let $X$ be a path with endpoints $u,v$ and attached trees $A_i$ at its sites. If every **interior** attachment passes (1), then for the endpoint partition sums,
$$
                  \frac{T_{+-}T_{-+}}{Z_X^2}\succeq0 . \tag{4}
$$
First suppose the endpoints themselves pass the test. Write $\Phi_S=\prod_{i\in S}\Phi_{A_i}$, with $S$ a set of sites on the path and $V$ the full set of sites. For an interval $I$ use $P_I$ for the normalized partition of the interval **including** its trees, and put $P_\varnothing=1$.

Use two replicas with opposite prescribed endpoint spins as in [OppositePins.md, Section 3](OppositePins.md), but expand the $q=(\sigma-\tau)/2$ interactions only on path edges. On a recorded component $q_i=\pm1$ and the other replica has the opposite spin, so the entire tree at $i$ supplies the factor $R_{A_i,+}R_{A_i,-}$ irrespective of the sign. For two distinct endpoint components parity gives nonnegative weights and a remaining interval. A single component joins the endpoints only by using the whole path. It follows that
$$
 \frac{T_{+-}T_{-+}}{c_X^2(2\cosh h)^{2N_X}}
     =L(w)=c\Phi_V+\sum_I c_I\Phi_{V\setminus I}P_I^2,
                     \qquad c_I\ge0, \quad c\in\mathbb R. \tag{5}
$$
All coefficients $c,c_I$ here are constants. Crossing interactions disappear at the recorded component because the $q$ multiplicity is zero and the sum spin is zero there. The unrestricted middle contributions therefore restore two independent replicas of the interval.

For every real $w\ge1$ we have $L(w)\ge0$, since at $h=i\theta$, $w=\sec^2\theta$, the two opposite assignments are conjugate. Suppose $P_X$ is nonconstant with first positive zero $r$. Use (3) with $Q=\Phi_I$ and multiply by $c_I\Phi_{V\setminus I}$. Summing and keeping the signed term unchanged gives
$$
                \frac{L(w)}{P_X(w)^2}
           \succeq \frac{L(r)}{\Phi_V(r)}
                            \frac{\Phi_V(w)}{P_X(w)^2}\succeq0.
$$
If $P_X=1$, every $P_I=1$. A term of the sum in (5) has the degree of $\Phi_V$ only if $\Phi_I$ is constant, in which case it is a nonnegative multiple of $\Phi_V$. Combine these terms with $c\Phi_V$. Nonnegativity for large $w$ forces their combined multiplier to be nonnegative, as required.

To drop a tree at an endpoint from the test, detach it while keeping a bare zero-field terminal on the path. Its restoration multiplies the two opposite numerators in product by $R_{A,+}R_{A,-}$. After division by $Z_A^2$ this gives $(1-\lambda^2 g_{A,i}^2)/4\succeq0$, a spin variance divided by four. The remaining correction is the squared partition ratio for separating the two zero-field terminal copies, nonnegative by [HighField.md](HighField.md). The same argument applies at the other endpoint. This proves (4).

## 4. Applying the path comparison

We give the details needed to use [Theta.md](Theta.md) on decorated graphs. The pruning outside the core gives disjoint trees attached at single vertices. Their lifts are independent copies conditional on the core spins.

For a mark in the core, carry the trees along with their sites. When splitting the mark, give its entire tree and its field to one of the two new leaves in the split path, leaving the other bare. When two or more paths meet at a junction, keep the junction tree on the core side in the splitting formula. In the cycle matrix computation it belongs to just one of the two cycle arcs and acts as a diagonal factor at the end of that arc.

* The two conditional row identities in (4) of [Theta.md](Theta.md) are unchanged. The bridges in the majority recursion (2) of that note remain bridges in the split base. Its two factors in (5) are the covariance and (4) above, now for paths with their own trees.
* For a theta graph the transfer calculation on the other two paths is unchanged, including the common multiplier at the poles. The proof of the signs in [CycleSpins.md, Section 2](CycleSpins.md) uses exactly the covariance, the opposite product for each bare-ended arc, and a ratio obtained by separating the poles. Equation (4) here supplies the required product for the decorated arcs. Hence all factors of (7) of [Theta.md](Theta.md) have the same signs. At a pole, first separate its tree, use the three-edge argument, then reattach by monotonicity of $F_1$.
* For a figure eight or a barbell, only the two portions of the split cycle require (4). The remaining part is unicyclic with arbitrary trees, and rotations still act on the lifts within each connected component. Removing the selected branches in (8) of [Theta.md](Theta.md) still gives the same partition ratios. A junction or an interior vertex of the joining path uses the original proof after first separating its own tree.

In using the comparison before reattaching a tree at a mark, remove its other copies too for the lower bound in the lift. They can then be restored by coupling monotonicity. Finally suppose the mark is in a tree outside the core. Remove that whole tree except for its root, at all corresponding lifts and in the base. At the root (2) holds by the result just proved, since the bare root passes (1). Keep only the desired copy of the removed tree in the lift. Along the unique path from the root to the mark the incoming magnetization is combined with independent side branches and local fields by the functions $F_t$ of [RootSplitting.md, Section 1](RootSplitting.md). They are increasing in the two input series. This proves the comparison at the mark. Restoring other copies only increases its series. This finishes Theorem 1. $\square$

## 5. Passing the test by adding leaves

The test is restrictive. For example, let the rooted tree be a two-edge path with field units $(0,1,1)$ from its root and bond weights $\exp(2J)=(2,3)$. With $s=w/4$, (1) is proportional to
$$
                            36-90s+72s^2.
$$
This fails the coefficient test. It is **not** a counterexample to (2) or (4).

There are examples of unbounded depth passing the test. In fact any rooted tree with strictly positive finite couplings passes after adding sufficiently many independent unit-field leaves at the root with $\tanh^2 J=1/2$. This operation changes the graph.

To prove this assertion, first observe $\Phi_A(w)>0$ for $w>0$. Up to $w=1$ this follows from real fields. For $w\ge1$ use imaginary fields. A pinned sum is nonzero by induction from the leaves, since each child contributes a sum of two conjugate values with unequal positive multipliers $e^J,e^{-J}$. Now remove any initial power of $w$ from $\Phi_A$ to obtain $F(w)=\sum_{j=0}^d b_j w^j$ with strictly positive constant and leading coefficients. Its homogenization $\sum b_j x^j(1-x)^{d-j}$ has a positive minimum on $[0,1]$. For $n\ge d$ the coefficient of $w^k$ in $(1+w)^{n-d}F$, divided by $\binom{n}{k}$, equals
$$
            \sum_{j=0}^d b_j\frac{(k)_j(n-k)_{d-j}}{(n)_d},
$$
where $(a)_b$ denotes a falling factorial. This converges uniformly in $0\le k\le n$ to the homogenized value at $x=k/n$, by expanding the fixed finite products. Thus all coefficients are positive for large $n$. Each added leaf supplies a factor proportional to $1+w$, proving the assertion.

[Decorated.lean](Decorated.lean) verifies the finite product and polynomial telescopes of (3) in an abstract additive and multiplicative cone. Its leading-factor lemma separates the cancelled denominator. See [compiler output](Decorated.log) and [kernel replay](Decorated.replay). The tree and covering arguments are analytic. [DecoratedCheck.py](DecoratedCheck.py) checks (4) through degree 30 on 90 paths with attachments, and tests the polynomial multiplier on 90 rooted trees. See the [log](DecoratedCheck.log).

The unrestricted attached-tree case is not concluded by this note. The main obstruction in this method is the possible sign of the coefficients of $\Phi_A$, even though its value at every positive real argument is positive for strictly positive couplings.
