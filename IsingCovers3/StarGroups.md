# Splitting a star into arbitrary groups of edges

*Research manuscript · 30 December 2026 · Preliminary*

We prove two coefficientwise inequalities for a root joined to independent copies of the same ferromagnetic network. Each copy may receive an arbitrary group of the original incident edges. The proof with three replicas turns the difference of root magnetizations into a positive combination of responses to vertex deletion. One application proves the rooted versions of two of [Watanabe's conjectures](https://arxiv.org/pdf/2612.02542) at every lift of a vertex whose removal trivializes the cover.

## 1. The local operation

Let $D$ be a finite graph with ferromagnetic Ising couplings. A vector $A\ge0$ specifies a star. Add one vertex $r$ to $D$ and join $r$ to $i$ with coupling $A_i$, omitting zero couplings. Write $D[A]$ for the result. Repeated edges in the same group can be combined.

Given $A^1,\ldots,A^s$, write $O=D[\sum_j A^j]$. In $R$ take disjoint copies $D[A^j]$ and identify just their roots, assigning the original field of $r$ **once**. In each copy use the original fields of $D$. We compare a root of $R$ to the corresponding root in $O$.

Use $Z_X$ for the Ising partition and $m_X$ for the magnetization of the indicated root. We write $f\succeq g$ if every coefficient of $f-g$ at the specified expansion point is nonnegative.

**Theorem 1.** The following comparisons hold for all finite nonnegative couplings.

1. Put $h_v=n_v h$ with arbitrary nonnegative integers $n_v$, $\lambda=\tanh h$, and $w=1-\lambda^2$. At $w=0$,
   $$
                           m_R/\lambda\succeq m_O/\lambda .         \tag{1}
   $$
2. In imaginary fields $i y_v$ with independent variables on the original graph, at $y=0$,
   $$
                              -i m_R\succeq -i m_O .                \tag{2}
   $$
   Equivalently, all rooted signed zero-field cumulants compare, with arbitrary repetitions and the remaining marks summed over copies of their prescribed vertex.

For a common field on every vertex, let $d$ be the minimum edge distance in the positive-edge graph of $D$ between the supports of two different groups, allowing distance zero. When $d$ is finite the difference in (1) vanishes below degree $d+2$ and is strictly positive at every degree starting there. When it is infinite both comparisons are equalities.

**Corollary 2.** Let $H\to G$ be any finite graph cover with pulled-back positive couplings. Suppose its restriction to $G-a$ is trivial. For every lift $x$ of $a$ the rooted comparisons of [W, Conjectures 12.11 and 12.5](https://arxiv.org/pdf/2612.02542) hold, including the repeated-mark version in Remark 12.7. The number of sheets, the degree of $a$ and the number and sizes of the groups of edges arriving in the same copy are unrestricted. In common field the strictness threshold in (1) is $d+2$ for the groups at $x$ defined in Section 5.

In [RootSplitting.md, Section 2](RootSplitting.md) a single edge could be detached at each step. The new point here is the comparison of *two arbitrary groups*, even when the edges within each group have to stay together.

## 2. Inputs from ordinary Ising models

We first give $r$ zero field. Use general fields $z$ on $D$ for the algebra. For an induced subgraph on $C\subseteq V=V(D)$ write $Z_C$ for its partition. We abbreviate the star partitions by $Z_A,Z_B,Z_{A+B}$ and use $Z_{B,C}$ for the star $B$ on the induced subgraph. The same notation applies to magnetizations. All roots of these stars have zero field. We retain the isolated root in $Z_{B,\varnothing}$.

We will use the following facts in the two expansions.

* The normalized root magnetization is nonnegative and nondecreasing under addition of ferromagnetic edges. Vertices with no remaining incident edges may be discarded, except for the root.
* Ratios for deletion of edges have nonnegative coefficients, with the deleted graph in the numerator. For (1) normalize $Z_X$ by $c_X(2\cosh h)^{N_X}$, where $N_X=\sum n_v$ and $c_X$ is the positive constant making the normalized series start at one. For (2) it suffices to divide by $Z_X(0)$.

For (1) these are [HighField.md, Theorem 1 and Section 3a](HighField.md). In (2) use the signed cumulant signs and monotonicity of [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). In particular every nonconstant coefficient of $-\log(Z_X(iy)/Z_X(0))$ is nonnegative and nondecreasing under adding edges. Subtraction and exponentiation give the ratio claim, also when some vertices are subsequently dropped. Identifying angular variables by substitution preserves coefficient signs.

When the field at a deleted vertex in (1) is lost, the unnormalized ratio contributes the additional power $(2\cosh h)^{-n_v}$ and a positive constant. In all applications these losses occur in pairs. In (2) deleting an isolated vertex also introduces a factor proportional to $\sec y_v$, which has nonnegative coefficients by the one-site case. A useful ratio is the one from identifying two vertices of disjoint graphs. If their magnetizations are $p,q$ then
$$
           \frac{Z_{\rm disjoint}}{Z_{\rm identified}}=\frac2{1+pq}.
                                                                    \tag{3}
$$
Indeed imposing equality of their spins keeps a proportion $(1+pq)/2$ of the partition. The ratio has nonnegative coefficients in both expansions. One can introduce a coupling tending to infinity between the two vertices, first dividing its edge weight by the agreement weight. All coefficients converge by finite spin summation and a nonzero limiting constant after normalization. In (2) one may alternatively expand $1/(1-(-ip)(-iq))$.

## 3. The three-replica identity

Consider two groups $A,B$. Write $W(\sigma)$ for the unnormalized weight on $D$ and $A_\sigma=\sum_i A_i\sigma_i$. Set
$$
       L_A^\pm=\sum_\sigma W(\sigma)e^{\pm A_\sigma},
 \quad Z_A=L_A^++L_A^-,\quad m_A=(L_A^+-L_A^-)/Z_A .
$$
For the split graph $Z_R=L_A^+L_B^++L_A^-L_B^-$. The original graph has $Z_O=Z_{A+B}$. Direct subtraction gives
$$
\begin{aligned}
 Z_R Z_O(m_R-m_O)
   &=2(L_A^+L_B^+L_{A+B}^- - L_A^-L_B^-L_{A+B}^+)\\
   &=4\big(K(A,B)+K(B,A)\big),\\
 K(A,B)&=\sum_{\tau,\rho,\sigma} W(\tau)W(\rho)W(\sigma)
          \sinh(A_\tau-A_\rho)\cosh(B_\sigma-B_\rho).
\end{aligned}                                                       \tag{4}
$$
The last line uses the addition formula for the hyperbolic sine and the exchangeability of the three copies.

**Claim.** There are field-independent $c_U(A,B)\ge0$ such that
$$
      4K(A,B)=\sum_{\varnothing\ne U\subseteq V}
           c_U(A,B) Z_C Z_B Z_{B,C}(m_B-m_{B,C}),
        \qquad C=V\setminus U .                                    \tag{5}
$$
Every $U$ of positive weight contains a path from the support of $A$ to the support of $B$. The vertex set of any shortest such path has positive weight.

**Proof.** On the pair $\tau,\rho$ use $p=(\tau+\rho)/2$ and $q=(\tau-\rho)/2$. Exactly one is nonzero at each vertex. The interaction becomes $2J_{ij}(p_i p_j+q_i q_j)$, the fields couple only to $p$, and the first hyperbolic factor is $\sinh(2\sum A_i q_i)$. Expand that factor in odd total degree and the $q$ interactions in nonnegative integer multiplicities. Record all occupied $q$-edge components meeting an $A$ insertion, including isolated vertices with an insertion. Write $U$ for their union. On $U$ we have $p=0$ and $q_i=\pm1$. On the complement the unrestricted interactions can be resummed. Every crossing edge contributes one, since the $p$ end inside is zero and no positive $q$ multiplicity crosses.

Write the remaining hyperbolic factor as
$$
                 \cosh(B_\sigma-B_{\rho,C}+B_{q,U}).
$$
Under reversal of all selected $q$ signs the first insertion changes sign. Thus only
$$
                      \sinh(B_\sigma-B_{\rho,C})\sinh(B_{q,U})
$$
contributes. Expand the second factor. The sum of signs on $U$ keeps just even powers at every vertex. All surviving weights are nonnegative and field-independent. Their sum for this set is $c_U(A,B)$. Since some component has odd total $A$ degree, it has odd $B$ degree too, giving the path assertion. Conversely use one insertion at each end and a single copy of each edge of a shortest path. For coincident ends use both insertions at that site with no edges.

The unselected variables $\tau_C$ give $Z_C$. The remaining sum over $\sigma$ and $\rho_C$ is
$$
 \tfrac12(L_B^+L_{B,C}^- - L_B^- L_{B,C}^+)
                   =\tfrac14 Z_B Z_{B,C}(m_B-m_{B,C}).
$$
All series in the interactions converge absolutely. This proves (5). $\square$

For a finite computation of the constants, let $J_U(\xi)=\sum_{ij\subseteq U}J_{ij}\xi_i\xi_j$ and put
$$
\begin{aligned}
 D_U &=\sum_{\xi\in\{\pm1\}^U}e^{2J_U(\xi)}
                        \sinh(2A_{\xi,U})\sinh(B_{\xi,U}),\\
 Q_U &=\sum_{\xi\in\{\pm1\}^U}e^{2J_U(\xi)}\cosh(B_{\xi,U}).
\end{aligned}
$$
Then $Q_\varnothing=1$ and $D_U=\sum_{\varnothing\ne T\subseteq U}c_T(A,B)Q_{U\setminus T}$. Indeed expand the same $q$ components on $U$ with all signs forced to be nonzero. Only the part odd in the selected signs survives and the other vertices give $Q$. This determines $c_U$ recursively without an infinite sum.

## 4. Signs and strictness

Divide (5) by $Z_R Z_O$. The partition factor in each term splits as
$$
     \frac{Z_C Z_B Z_{B,C}}{Z_R Z_O}
            =\frac{Z_C}{Z_A}\ \frac{Z_{B,C}}{Z_O}\
                         \frac{Z_A Z_B}{Z_R}.                      \tag{6}
$$
The first two factors are deletion ratios. The stars in their denominators have a zero-field root. In (1) the missing field totals are both $N(U)=\sum_{i\in U}n_i$, so together they supply $(w/4)^{N(U)}$ times a positive constant and two nonnegative normalized ratios. In (2) both ratios have nonnegative coefficients directly. The last factor has the sign by (3). The normalized form of $m_B-m_{B,C}$ also has the required sign by Section 2. Apply this to both terms in (4) to prove (1) and (2) at a zero-field root for two groups.

To join an unchanged branch with magnetization $f$ to the root, replace the magnetization $p$ by $(p+f)/(1+pf)$. For two possible inputs $p,a$ the new difference is
$$
              (p-a)\frac{1-f^2}{(1+pf)(1+af)}.                    \tag{7}
$$
Both reciprocal factors have nonnegative coefficients by (3). The numerator factor is a spin variance, nonnegative coefficientwise by [HighField.md](HighField.md) for (1) and immediately for (2). Thus one can split groups successively and restore the original field at the root by attaching a single vertex with that field. This proves the weak assertions.

For the common field, first split two groups with closest distance $d<\infty$ and use zero field at $r$. Every term starts at degree at least $d+1$ by (5)–(6). A shortest path gives a positive term at that degree. In fact $m_B/\lambda$ has constant coefficient $\tanh(\sum_i B_i)$ since all ordinary spins of $D$ are fixed to plus at infinite field. The corresponding constant for $C$ is strictly smaller since the path ends at a positive $B_i$. If there are more groups, split one group from all the others so as to separate a closest pair. In a further split the bound $d+1$ still applies. Any unchanged attached zero-field star has limiting magnetization strictly less than one in modulus, so (7) preserves the strictly positive leading coefficient.

Finally restore field $h$ at $r$. In (7) we have $1-f^2=w$. Each reciprocal factor with $f=\lambda$ is positive at every order. To see this, give a disjoint new spin field $h$ and connect it to the zero-field root by an edge with reduced coupling $t\in[0,1]$. The factor is $1/(1+t\lambda p)$ at $t=1$, obtained by identification. The normalized partition ratio for deleting this edge has a logarithm with nonnegative coefficients. The coefficient of degree one in that logarithm at $t=1$ is strictly positive. Here is a direct check of strictness. Write $p/\lambda=b_0+b_1w+\cdots$. The coefficient is $(b_0-b_1)/(1+b_0)$. For a root with zero field in a nonempty star and one field unit at every other spin, $b_0-b_1>0$ by the following argument.

For real $w$ near zero from the right, $p$ is an average of $\tanh(\sum_i A'_i\sigma_i)$ over the remaining spins, where $A'$ is the nonnegative star at this root. Hence $p\le p(0)=b_0$ and $b_1-b_0/2\le0$. Since $b_0>0$, this gives the strict linear coefficient. Exponentiating proves positivity at every degree. This proves the threshold $d+2$. When $d=\infty$ different groups use disjoint connected components and splitting leaves the root distribution unchanged.

## 5. Application at a lift of the deleted vertex

For Corollary 2 put $D=G-a$. Delete all lifts of $a$ except the specified $x$. The remaining component at $x$ is a split star, since the restricted cover consists of copies of the components of $D$. Group the incident edges at $x$ by the copy where they land. For disconnected $D$ one can index the copies separately in each component and add unused disjoint graphs to give copies of the entire $D$. Theorem 1 applies. Restoring the other lifts with their fields and incident edges can only increase the normalized root series by Section 2.

In the common field $d+2$ is exactly the minimum size of a connected obstruction through $a$ for this lift. Indeed a path in $D$ joining two landing groups of a single component yields an obstruction by the two incident edges at $a$. Conversely if each connected part of a candidate subgraph off $a$ uses a single landing copy, those copies and $x$ give a section. Thus no smaller obstruction exists. Use [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) for vanishing below this size in the full cover, and the strict bound on the split subgraph for all degrees from this size on. When $d=\infty$ the whole base has a section through $x$ and the rooted component is one-sheeted. This completes the proof. $\square$

For example, take an arbitrary connected network on six or more vertices and join $a$ to six of its vertices. In a three-sheeted cover trivial on the network, send three pairs of edges at a chosen lift into three different copies, using the identity and the two cyclic shifts as the three matchings. The corollary allows all three pairs to remain intact. Parallel edges and uneven group sizes also present no issue.

The result concerns the root at which the restriction is trivial after deletion. It does not settle these two conjectures for every vertex of every finite cover.

## 6. Verification

[StarGroups.lean](StarGroups.lean) checks the algebra of the pinned numerator, hyperbolic separation, odd projection, residual difference, gluing, field restoration and a finite cone implication. See the [compiler report](StarGroups.log) and [kernel replay](StarGroups.replay). The component expansion and the analysis of the series are mathematical arguments outside Lean.

[StarGroupsCheck.py](StarGroupsCheck.py) compares the full polynomial numerators in (4)–(5) against direct spin enumeration, computing the constants by the finite recursion of Section 3 with integral rescaling. It also checks (1) at a zero-field root through degree 20. The [log](StarGroupsCheck.log) records 54 polynomial identities, 1,208 strictly positive current weights and 1,134 rooted coefficients.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
