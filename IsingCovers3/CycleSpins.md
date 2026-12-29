# Two marked spins on a lifted cycle

*Analytic note · 29 December 2026*

## 1. Result

Let a cycle consist of two internally disjoint paths from $u$ to $v$, allowing a two-edge cycle. Arbitrary graphs may be attached separately at $u,v$, each meeting the cycle only at its own attachment. Give all vertices nonnegative integer field multiples of $h$ and all edges nonnegative finite couplings. Write $X$ for the graph and $X_m$ for the graph obtained by going $m$ times around the cycle with all couplings and fields repeated and a separate copy of each attachment at its own lift. Let
$$
 g_{X,a}=\langle\sigma_a\rangle_X/\tanh h,\qquad
 C=\langle\sigma_u\sigma_v\rangle_X,\qquad C'=\langle\sigma_{u'}\sigma_{v'}\rangle_{X_m},
$$
where $u',v'$ are **any** lifts of $u,v$. Use coefficientwise order at $w=\operatorname{sech}^2 h=0$.

**Theorem 1.** There is a common series $L_m$ independent of the chosen lifts such that
$$
 g_{X_m,u'}=L_m g_{X,u},\qquad g_{X_m,v'}=L_m g_{X,v},\qquad
                   L_m C-C'\succeq L_m-1\succeq0. \tag{1}
$$
The case $m=1$ has $L_1=1$.

This will imply a rooted comparison for a third path of length two, marked at its middle vertex. A central input is [the opposite boundary theorem for paths](OppositePins.md). No reflection symmetry of any path is assumed.

## 2. Transfer matrices and coefficient signs

Let $T,U$ be the two path matrices with row spin at $u$ and column spin at $v$. Include the weights of the poles and attachments in either matrix, once per pole. A weight at a pole is a diagonal row or column factor. Write
$$
 K=TU^{\mathsf T},\quad Z=\operatorname{tr}K=Z_X,\quad
 \delta_T=\det T,\quad\delta_U=\det U,\quad \Delta=\delta_T\delta_U,\quad d=\Delta/Z^2.
$$
For $V=T,U$ set $H_V=2(V_{++}V_{--}+V_{+-}V_{-+})$. Define
$$
 A=\delta_T H_U/Z^2,\qquad B=\delta_U H_T/Z^2.
$$
Then
$$
                      d\succeq0,\qquad A-2d\succeq0,\qquad B-2d\succeq0. \tag{2}
$$
These expressions are invariant under moving a pole factor from one path to the other, as a determinant and $H_V$ both acquire the product of the two diagonal entries. Put all such weights in $T$. The determinants divided by their respective squared path partitions are one quarter of the endpoint spin covariances. Moreover $(H_U-2\delta_U)/Z_U^2\succeq0$ for the bare path $U$ by [OppositePins.md](OppositePins.md). Finally the ratio $Z_T Z_U/Z$ has nonnegative coefficients by freeing the two zero-field terminals of $U$, as in [Reconnection.md, Section 2](Reconnection.md). Multiply these expressions to get the first two comparisons. Transfer the pole weights to $U$ to get the third.

In one variable $z$ put
$$
 F_{-1}=0,\quad F_0=1,\quad F_n=F_{n-1}-z F_{n-2}\quad(n\ge1),
 \qquad f_m=F_m-zF_{m-2}\quad(m\ge1).
$$
Here $F_n$ is the matching polynomial $\sum_M(-z)^{|M|}$ on the $n$-vertex path. For $m\ge2$, $f_m$ is the corresponding cycle polynomial including a parallel pair when $m=2$. We will use
$$
      \frac{F_i F_j}{f_m}\succeq0\qquad (i,j\ge0,\ i+j\le m). \tag{3}
$$
For completeness, for any matching polynomial $P_Q$ in this convention, deletion of a vertex $a$ gives
$$
 P_{Q-a}/P_Q = \left(1-z\sum_{e=ab}P_{Q-a-b}/P_{Q-a}\right)^{-1}.
$$
Induct on the number of vertices. An edge deletion likewise gives $P_{Q-e}/P_Q=1+zP_{Q-a-b}/P_Q$. Thus a ratio obtained by deleting vertices and edges has nonnegative coefficients. Apply this to two disjoint paths contained in the cycle. Empty paths contribute one, and a factor $F_{-1}$ makes the numerator zero.

All these rational functions may be evaluated at $z=d$. For real $h$ the matrix $K$ has positive entries and nonnegative determinant, so $0\le d\le1/4$ by its discriminant. This also bounds $d(0)$. The zeros of $f_m$ lie strictly to the right of $1/4$. Indeed the recurrence gives $f_m(z)=r_+^m+r_-^m$, $r_\pm=(1\pm\sqrt{1-4z})/2$. At a finite zero the ratio $r_+/r_-$ is an $m$-th root of $-1$, giving $z=1/(4\cos^2((2j+1)\pi/(2m)))$ when finite. Thus (3) may be Taylor expanded at $d(0)$ with nonnegative coefficients. Composition with $d$ preserves the required signs.

## 3. Proof of Theorem 1

Now evaluate all $F_i,f_m$ at $d$. We have $Z_{X_m}=\operatorname{tr}K^m=Z^m f_m$. On differentiating with respect to the individual field at $u$ or $v$ in the base, $\Delta$ is constant: the two diagonal factors in its determinant cancel. The derivative of $\operatorname{tr}K^m$ with respect to $Z$ at fixed $\Delta$ is $m Z^{m-1}F_{m-1}$ by the recurrence. A base field variation acts simultaneously at all its lifts, which are equivalent by rotation. Consequently the common multiplier is
$$
              L_m=F_{m-1}/f_m,\qquad
              L_m-1=2d F_{m-2}/f_m\succeq0.
$$

The two paths in $X_m$ from $u'$ to $v'$ are described by $k,l\ge0$ with $k+l=m-1$, the first starting along $T$ and the other along $U$. Put $V^*_{st}=st V_{-s,-t}$ for sign indices. By the two by two matrix recurrence,
$$
 (TU^{\mathsf T})^k T=Z^k F_k T-\delta_T Z^{k-1} F_{k-1} U^*,\qquad
 (UT^{\mathsf T})^l U=Z^l F_l U-\delta_U Z^{l-1} F_{l-1} T^*.
$$
For $k=1$ this follows by expanding $TU^{\mathsf T}T=ZT-\delta_T U^*$, and similarly for $l=1$. The factors at the ends occur exactly once across the two paths. Multiply the entries at the same pair of signs, insert $st$ and sum. After division by $Z^m$ this yields
$$
 C' f_m=(F_k F_l+dF_{k-1}F_{l-1})C
                  - A F_{k-1}F_l-B F_k F_{l-1}.
$$
Use the polynomial identities
$$
 \begin{aligned}
 F_{k+l}&=F_kF_l-dF_{k-1}F_{l-1},\\
 F_{k+l-1}&=F_{k-1}F_l+F_k F_{l-1}-F_{k-1}F_{l-1}
 \end{aligned}
$$
which follow by induction from the recurrence, including when $k$ or $l$ vanishes. We obtain
$$
 \boxed{
 L_m C-C'-(L_m-1)=
 \frac{(A-2d) F_{k-1}F_l+(B-2d) F_k F_{l-1}
           +2d(1-C)F_{k-1}F_{l-1}}{f_m}.}
 \tag{4}
$$
Equations (2) and (3), and the disagreement comparison $1-C\succeq0$ from [HighField.md](HighField.md), give (1). $\square$

## 4. A rooted covering consequence

Adjoin a new vertex $x$ to the two poles $u,v$ of the plain cycle with couplings of hyperbolic tangents $p,q$. At first let $x$ have zero field. Then
$$
                  g_x=\frac{p g_{X,u}+q g_{X,v}}{1+pq C}.
$$
In a finite cover delete all the new vertices except one selected lift of $x$. Removing these edges is a lower bound for its series by coefficientwise coupling monotonicity. Its two neighbours may lie in the same lifted cycle. Substitution of (1) in that case gives a difference with numerator
$$
 (p g_{X,u}+q g_{X,v})\big[L_m-1+pq(L_m C-C')\big]\succeq0
$$
over $(1+pq C)(1+pq C')$. Both reciprocal factors have nonnegative coefficients by edge deletion. If the neighbours lie in different cycles, their series each dominate the base series by (1). Combining independent branches is increasing in each input by [RootSplitting.md, Section 1](RootSplitting.md). With the base series as inputs, independence replaces $C$ by $\lambda^2 g_{X,u}g_{X,v}$, which is smaller by the covariance comparison. This again proves the inequality. Fields at $x$ can be restored by attaching a spin of the required field and identifying it with $x$, using the same monotonicity. The comparison is also preserved on appending identical independent trees at $x$.

**Corollary.** For a graph formed by three internally disjoint paths between two poles, at the middle vertex of any path of length two every finite cover satisfies the pointwise coefficient comparison, for arbitrary positive couplings and nonnegative integer field multiples. The poles themselves satisfy the comparison by [RootSplitting.md, Section 2](RootSplitting.md). Thus it holds at every vertex of every finite cover of $K_{2,3}$, and of every such three-path graph with all three lengths at most two.

[CycleSpins.lean](CycleSpins.lean) proves the two polynomial recurrences for arbitrary indices, the cleared numerator of (4), the scalar opposite-assignment identity and the final restoration numerator. See the [compiler log](CycleSpins.log) and [kernel replay](CycleSpins.replay). The proof of signs for the Ising models is in the manuscripts. [PoleCheck.py](PoleCheck.py) checks 2,992 transfer identities and tests the path inequality through degree 24 on 270 paths by exact spin summation. See the [log](PoleCheck.log).

This is a moment comparison as in [W, Conjecture 12.11](https://arxiv.org/pdf/2612.02542). The first-zero comparison on the small simple base $K_{2,3}$ was already known from Watanabe's work. The two-pole identity (4) treats arbitrarily long cycle arcs. It does not by itself treat two marked sites located away from the cycle in different attachments.

