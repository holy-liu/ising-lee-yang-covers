# A coefficientwise comparison for cyclic reconnection of any length

*29 December 2026 · Analytic note*

## 1. Setting and claim

Let $O$ be any finite ferromagnetic Ising graph with distinct vertices $v_1,\ldots,v_n$ and let $D$ be any two-terminal ferromagnetic network with zero fields at the two distinct terminals $l,r$. Couplings are finite and nonnegative. Fields on $O$ and in the interior of $D$ are arbitrary nonnegative integer multiples of a common $h$, copied identically on all $n$ copies of $D$. For a copy attached at $i\to j$ identify $l$ with $v_i$ and $r$ with $v_j$. A loop at $i$ means $i\to i$, including any resulting constant energies. Form $X$ by attaching a loop at each $i$ and $Y$ by attaching the cyclic links $1\to2\to\cdots\to n\to1$. Use the normalization $P$ of [HighField.md, Section 3a](HighField.md) and coefficientwise order at $w=\operatorname{sech}^2 h=0$.

**Theorem 1.** For every $n\ge1$,
$$
                         P_X/P_Y\succeq 1. \tag{1}
$$
No symmetry assumption on the network or core is needed. In particular the partition-ratio comparison (LT′) of [W, Section 12.3](https://arxiv.org/pdf/2612.02542) holds for covers made by split-branch permutations over a trivial core, with arbitrary permutation lengths. Section 5 gives the application to cactus graphs.

## 2. A cyclic transfer identity

The following calculation is purely algebraic. For signs $s,t$ put $T_{st}=Z_D(l=s,r=t)$, $\Sigma=\sum_{s,t}T_{st}=Z_D$, and $\Delta=\det T$. For a fixed configuration of the core, abbreviate $s_i=\sigma_{v_i}$,
$$
 d_i=T_{s_i s_i},\quad R_i=\sum_tT_{s_i t},\quad C_i=\sum_sT_{s s_i},\quad
 T_{ij}=T_{s_i s_j},\quad M_{ij}=\mathbf1_{s_i\ne s_j}.
$$
Thus $R_i$ is a copy with its right terminal free, $C_i$ one with its left terminal free. Put $A_{p,q}=\prod_{k=p}^q d_k$ and $T[p,q]=\prod_{k=p}^{q-1}T_{k,k+1}$, with empty products equal to one. Define
$$
 F_{p,n}=A_{p,n}-T[p,n]T_{np},\qquad F_{n,n}=0.
$$
For $1\le p<n$ put
$$
 \mathcal B_{p,n}=\sum_{j=p+1}^n
    M_{j-1,j} C_p T[p,j-1] A_{j+1,n}
      + M_{p,n} C_{p+1}T[p+1,n].
 \tag{2}
$$
Then
$$
 \Sigma F_{p,n}=\Delta\,(F_{p+1,n}+\mathcal B_{p,n}),\qquad
 F_{1,n}=\sum_{p=1}^{n-1}(\Delta/\Sigma)^p\mathcal B_{p,n}.
 \tag{3}
$$

**Proof.** Direct multiplication of a two by two matrix gives
$$
 \Sigma d_i-C_iR_i=\Delta,\quad
 R_i d_j-T_{ij}R_j=\Delta M_{ij},\quad
 d_i C_j-C_iT_{ij}=\Delta M_{ij},\quad
 C_iR_j-\Sigma T_{ji}=-s_i s_j\Delta.
 \tag{4}
$$
Use the first identity to open the loop at $p$, and the second successively to append $j=p+1,\ldots,n$. The difference between $\Sigma A_{p,n}$ and $C_p T[p,n]R_n$ is $\Delta A_{p+1,n}$ plus $\Delta$ times the sum in (2), excluding its last term. Closing the path gives the last identity of (4), leaving
$$
 A_{p+1,n}-s_p s_n T[p,n]
 = F_{p+1,n}+M_{p,n} C_{p+1} T[p+1,n].
$$
When $s_p=s_n$ this uses the same row twice. Otherwise $T_{p,p+1}+T_{n,p+1}=C_{p+1}$. This proves the recursion. Iteration gives the expansion since $F_{n,n}=0$ and $\Sigma>0$. $\square$

## 3. Opening a loop and extending an open chain

Write $\chi_D$ for the spin covariance of $l,r$ in $D$, so $4\Delta=\Sigma^2\chi_D$. As in [Reconnection.md, Section 2](Reconnection.md), releasing any terminal identification gives a nonnegative series for the ratio $Z_{\rm released}/Z_{\rm attached}$. Indeed the released terminal has zero field, so this follows from decreasing a tying coupling from infinity to zero and [HighField.md, Theorem 1](HighField.md). Both graphs have the same total number of field units. Their raw ratio and their ratio of normalized series differ by a positive constant.

There are three further moves, with the factors shown for fixed core spins. The rest $E$ of the graph is unchanged.
$$
 \Sigma d_i\longrightarrow C_i R_i,\qquad
 R_i d_j\longrightarrow T_{ij}R_j,\qquad
 d_i C_j\longrightarrow C_i T_{ij}.
 \tag{5}
$$
Each move has $Z_{\rm before}/Z_{\rm after}\succeq0$. By (4) this ratio is
$$
 1+\frac{\chi_D}{4}
       \frac{\Sigma^2 Z_E}{Z_{\rm after}}
       \begin{cases}
       1&\text{for the first move},\\
       (1-\langle\sigma_{v_i}\sigma_{v_j}\rangle_E)/2&
              \text{for the other two}.
       \end{cases}
 \tag{6}
$$
The ratio on the right is obtained by releasing every attachment of the two displayed copies to the rest. The covariance and spin disagreement have nonnegative coefficients by [HighField.md, Theorem 1 and Section 3a](HighField.md). This proves the assertion. Normalizing the left side gives a series at least one.

## 4. Proof of Theorem 1

Consider one summand of (2). Omit $M_{ab}$ and interpret the other factors as copies of $D$ attached to $O$, obtaining a graph $B$. It has exactly $n-p$ copies. The following comparison is the point of using the open chains in (2):
$$
                   \Sigma^p Z_B/Z_Y\succeq0. \tag{7}
$$
It suffices to give a sequence from $B$ plus $p$ independent copies of $D$ to $Y$ using (5) and attaching free terminals. For all references to missing links, use the original cyclic order on $1,\ldots,n$.

* For the last term of (2) we have $C_{p+1}T[p+1,n]$. Attach its free left terminal at $p$. Use the $p$ independent copies for the path $n\to1\to\cdots\to p$.
* For a summand of the sum, we have $C_pT[p,j-1]$ and loops at $j+1,\ldots,n$. If $p=1$, prepend those loops, in the order $n,n-1,\ldots,j+1$, using the last move in (5). Attach the free incoming terminal at $j$ and use the one independent copy for $j-1\to j$. This also works with no loops.
* If $p\ge2$ and $j<n$, open the loop at $j+1$ using one independent copy. Append the remaining loops in increasing order using the second move in (5). This gives $C_{j+1}T[j+1,n]R_n$. Attach its free left terminal at $j$ and its free right terminal at $1$. Attach the free left terminal of $C_p$ at $p-1$. There are $p-1$ independent copies left, for $j-1\to j$ and the $p-2$ links of $1\to\cdots\to p-1$.
* If $p\ge2$ and $j=n$, attach the free terminal of $C_p$ at $p-1$ and use the $p$ independent copies for $n-1\to n$, $n\to1$ and $1\to\cdots\to p-1$.

Every described move has the required ratio, and the ratios multiply. This proves (7).

Summing (3) against the unnormalized weight of the core now gives
$$
 \frac{Z_X}{Z_Y}
   =1+\frac12\sum_{p=1}^{n-1}\sum_{\text{terms of (2)}}
    \left(\frac{\chi_D}{4}\right)^p
    \frac{\Sigma^p Z_B}{Z_Y}\,
    \left(1-\langle\sigma_{v_a}\sigma_{v_b}\rangle_B\right).
 \tag{8}
$$
All series on the right have nonnegative coefficients. Normalize the left side by its positive constant term to obtain (1). $\square$

## 5. Covers

An arbitrary permutation of an attachment fibre decomposes into disjoint cycles. Apply Theorem 1 to each cycle, with everything else included in the core. This proves the ratio comparison against the graph with the same lifted core and every branch attached separately in each sheet. Different branches may be treated successively. For a trivial core cover the resulting comparison is $P_G^m/P_H\succeq1$ for an $m$-sheeted cover. If the core cover is nontrivial, a further comparison for the straightened graph would be needed to reach the base.

**Corollary.** For every finite cover of a finite simple cactus graph, with arbitrary nonnegative couplings and nonnegative integer field multiples pulled back from the base,
$$
                              P_G^m/P_H\succeq1.
$$

**Proof.** A cactus has blocks that are bridges or cycles. Root the block tree at a vertex. Start with the outermost blocks. Along a bridge the matching can always be made trivial by labelling the child fibre. In a cycle with its parent attachment vertex split in two, the path that remains lifts as disjoint copies. Once all descendant blocks are straightened they simply decorate the internal vertices of those copies, identically in each sheet. The reconnection at the parent is therefore a single permutation on copies of a two-terminal network. Undo it using (1), leaving the rest of the cover fixed. Processing blocks toward the root gives $m$ disjoint copies of $G$. Multiply the comparisons, and treat disconnected components separately. $\square$

[W, Lemmas 3.6 and 3.8](https://arxiv.org/pdf/2612.02542) already address the first-zero comparison for split branches. The point of (1) is the coefficientwise conclusion. Equation (8) alone does not imply the corresponding statement for the logarithm or a marked spin.

[CycleTransfer.lean](CycleTransfer.lean) proves the three elementary matrix identities for the moves and the full cyclic recursion and its iterated expansion (3) over any commutative ring with a supplied inverse of the total. The Lean proof takes arbitrary finite words, with the first sign given separately. It does not formalize the graph inequalities or the cover reduction. See the [compiler log](CycleTransfer.log) and [kernel replay](CycleTransfer.replay).

[CycleIdentity.py](CycleIdentity.py) checks (3) and (4) for 10,220 binary words across five matrices, including a singular matrix and one with negative determinant. See the [test log](CycleIdentity.log). These checks are independent of the proof at arbitrary length.

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.

