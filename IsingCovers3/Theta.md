# Rooted Lee–Yang moments on theta graphs and two joined cycles

*Analytic manuscript · 30 December 2026 · Preliminary*

## 1. Statement

Let $G$ be a finite connected loopless multigraph with minimum degree at least two and cycle rank $|E|-|V|+1=2$. Let $\pi:H\to G$ be any finite graph cover. Give the edges nonnegative finite Ising couplings and the vertices nonnegative integer field multiples $n_i h$, all pulled back to $H$. Write
$$
 \lambda=\tanh h,\quad z=\lambda^2=1-w,\quad
 g_i=\langle\sigma_i\rangle/\lambda,\quad
 C_{ij}=\langle\sigma_i\sigma_j\rangle,\quad D_{ij}=1-C_{ij}.
$$
Order series at $w=0$ coefficientwise, writing $\succeq$.

**Theorem 1.** At every vertex $x$ of every such cover,
$$
                  g_{H,x}\succeq g_{G,\pi(x)}. \tag{1}
$$

In particular (1) proves the individual comparisons of [Watanabe, Conjecture 12.11](https://arxiv.org/pdf/2612.02542) in common field for this class. It strengthens the partial-sum bound for these bases in [MomentSums.md](MomentSums.md). There is no restriction on the permutations, the path lengths or the number of sheets.

The bases are exactly the following types.

* Three internally disjoint paths between distinct poles $u,v$ (a theta graph).
* Two cycles meeting at one vertex (a figure eight).
* Two disjoint cycles joined by a path (a barbell).

Indeed $\sum_i(\deg i-2)=2$, so the vertices of degree above two are either one of degree four or two of degree three. Following each chain of degree-two vertices gives the list. Cycles of length two are allowed. **The minimum-degree hypothesis matters to the proof.** Extra subtrees on the interiors of the paths need an additional sign argument.

We use the coupling and deletion comparisons of [HighField.md, Sections 2–3a](HighField.md). In particular $g_i,D_{ij}$ and the spin covariance $\chi_{ij}=C_{ij}-z g_i g_j$ have nonnegative coefficients. When a zero-field terminal is identified with another vertex, we may first use a reduced coupling $t=\tanh J$ and take $t\to1$. Up to a positive constant the inverse normalizer is the normalized partition function of the separated graph divided by that of the joined graph. Its coefficients are nonnegative. For instance a bond gives the inverse factor $1/(1+t C_{ij})$. The finite spin polynomials give coefficientwise convergence in this limit.

## 2. A three-spin inequality along bridges

Define the normalized majority expression
$$
 M(i,j,p)=g_i+g_j+g_p-\langle\sigma_i\sigma_j\sigma_p\rangle/\lambda .
$$
The spin observable before normalization is twice the majority sign.

**Lemma 2.** Suppose one can walk from $p$ to $i$ along bridges, and cutting each bridge leaves $i,j$ on the side away from $p$. Then $M(i,j,p)\succeq0$. All other edges and vertices are unrestricted.

**Proof.** Let $p y$ be the first bridge, with reduced coupling $t$. Write $A$ for the component containing $p$ and $B$ for the component containing $i,j,y$ after the cut. In the full graph,
$$
 M(i,j,p)=t M(i,j,y)+(1-t)(g_i+g_j)+
    \frac{(1-t^2)g_{A,p}\,D_{B;ij}}{1+t z g_{A,p}g_{B,y}}. \tag{2}
$$
Indeed subtract the first two terms on the right. The remaining spin observable before division by $\lambda$ is $(\sigma_p-t\sigma_y)(1-\sigma_i\sigma_j)$. Multiplication by the bridge factor gives
$$
 (\sigma_p-t\sigma_y)(1+t\sigma_p\sigma_y)=(1-t^2)\sigma_p.
$$
Independence after cutting the bridge proves (2). Each remainder is coefficientwise nonnegative, including the inverse normalizer. Move the third mark repeatedly in the **same full graph**, ending with $M(i,j,i)=2g_i$. This proves the lemma. $\square$

## 3. Splitting a mark and rejoining a single pair

Take an internal mark $x$ on a path $A$ from $u$ to $v$ in a theta graph. For a marked cycle in the other two types, let $u=v$ be its junction and take $A$ to be this cycle cut open at the junction. In all cases the mark is different from the junctions.

Split $x$ into two leaves $p,q$, giving all its field to $p$ and none to $q$. Write $X$ for the resulting base. The path $P$ runs from $u$ to $p$, and $Q$ from $v$ to $q$. Both are attached to a unicyclic core. Keep all original fields of the core, including the junction fields, on the core and give the copies of the junctions in the separate paths zero field. Reidentifying $p,q$ recovers the base. Perform the same splitting throughout $H$, obtaining a cover of $X$.

Select the pair $p',q'$ from one specified lift of $x$. Reidentify **only this pair** and use coupling monotonicity for every other identification. Denote by $g_p',g_q',R'$ the two rooted series and their spin correlation before the identification in the split cover. On $X$ put $R=C_{pq}$ and $N=g_p+g_q$. The comparison needed is
$$
                   \frac{g_p'+g_q'}{1+R'}\succeq\frac{N}{1+R}. \tag{3}
$$
This is the infinite-coupling formula. Both inverse factors have nonnegative coefficients.

If $p',q'$ belong to different components, their individual series dominate the base series. Indeed every connected cover of a unicyclic graph can be labelled with one exceptional matching, so [Kazeshima, one exceptional matching](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses) applies. For independent inputs the left side is $F_1(g_p',g_q')$ where $F_t(a,b)=(a+t b)/(1+t z ab)$. By [RootSplitting.md, Section 1](RootSplitting.md) this is at least $F_1(g_p,g_q)$ coefficientwise. Subtracting the right side of (3) from this last expression gives a nonnegative term with numerator $N\chi_{pq}$. Hence it suffices to consider one connected cyclic lift $X_m$ containing both leaves.

For the path $P$ use the matrix $T_P$ of partition sums indexed by its starting and ending spins. Put
$$
 \Delta_P=\det T_P,\quad O_P=4 T_{P,+-}T_{P,-+},\quad
 \Pi_P=\Big(\sum_j T_{P,+j}\Big)\Big(\sum_j T_{P,-j}\Big).
$$
Use the same definitions for $Q$. Conditional independence gives
$$
 \mathbb E[\sigma_p\mid\sigma_u]=\lambda c+d\sigma_u,\qquad
 \mathbb E[\sigma_q\mid\sigma_v]=\lambda f+e\sigma_v .
$$
The two row means give
$$
 d=\Delta_P/\Pi_P,\quad H_P=(1-d)^2-zc^2=O_P/\Pi_P,\qquad
 e=\Delta_Q/\Pi_Q,\quad H_Q=(1-e)^2-zf^2=O_Q/\Pi_Q. \tag{4}
$$
These conditional coefficients are identical in the lift. We will only use their signs in products where the $\Pi$ factors cancel. For every path $V$ in this proof,
$$
            \Delta_V/Z_V^2=\chi_{\mathrm{ends}(V)}/4\succeq0,\qquad
            O_V/Z_V^2\succeq0. \tag{5}
$$
The second sign is the [opposite boundary theorem](OppositePins.md). All the following identities can first be read at real $h>0$. The final products whose coefficient signs we use are analytic at zero.

Let $a=g_u$, $b=g_v$, $C=C_{uv}$ in $X$, with $a',b',C'$ the values at the starting points of the selected paths in the split lift. Then
$$
 N=c+d a+f+e b,\qquad
 R=z(c f+d a f+e b c)+d e C . \tag{6}
$$
The same formulas hold with primes on $N,R,a,b,C$. They are valid also when the two starting points coincide, since the paths are conditionally independent given that spin.

## 4. The theta graph

Here the core is the cycle made up of the other two paths $B,E$ from $u$ to $v$. Distribute the junction fields between $B,E$ once in total at each junction. By [CycleSpins.md, Theorem 1](CycleSpins.md) we have $a'=L a$, $b'=L b$. Put
$$
                 I=L-1,\qquad J=LC-C'-I.
$$
A useful cancellation in (6) gives
$$
\begin{aligned}
 N'(1+R)-N(1+R')
  &= I d H_Q\, a + I e H_P\, b \\
  &\quad+ I d e \big(M(u,v,p)+M(v,u,q)\big)+ J d e\, N . \tag{7}
\end{aligned}
$$
Indeed the two majority expressions are $a+b+g_p-d b-c C$ and $b+a+g_q-e a-f C$ by conditioning. Substituting these in (7) and using (4) gives $I[d a(1-z f^2)+e b(1-z c^2)-de(c+f)C]+(LC-C')deN$, as does direct expansion of the left side. Both majority terms are nonnegative by Lemma 2. There is no need to assign a coefficient sign to $z$.

For clarity, we check all four products multiplying the nonnegative observables in (7). In the notation of [CycleSpins.md, Sections 2–3](CycleSpins.md), take the cycle parameter
$$
 s=\Delta_B\Delta_E\Pi_P\Pi_Q/Z_X^2.
$$
The polynomials $F_i$ and $f_m$ below are evaluated at $s$. They are defined by $F_{-1}=0$, $F_0=1$, $F_j=F_{j-1}-sF_{j-2}$, $f_m=F_m-sF_{m-2}$. There are $k,l\ge0$ with $k+l=m-1$ from the positions of the lifts. Equations (1) and (4) of that note give
$$
\begin{aligned}
 I&=2s F_{m-2}/f_m,\\
 J&=\frac{\Pi_P\Pi_Q}{Z_X^2}
 \left(\Delta_B O_E\,\frac{F_{k-1}F_l}{f_m}
 +\Delta_E O_B\,\frac{F_k F_{l-1}}{f_m}
 +2\Delta_B\Delta_E D_{uv}\,\frac{F_{k-1}F_{l-1}}{f_m}\right).
\end{aligned}
$$
Indeed the attachments supply diagonal weights whose contributions to a determinant or an opposite product are exactly $\Pi_P\Pi_Q$. The matching-polynomial ratios displayed here have nonnegative coefficients, including the cases of a zero $F_{-1}$.

By (4), the products $d H_Q,e H_P,de$ cancel $\Pi_P\Pi_Q$ and supply respectively $\Delta_P O_Q,\Delta_Q O_P,\Delta_P\Delta_Q$. Each resulting product of four path factors divided by $Z_X^2$ has nonnegative coefficients. To see this, multiply the four corresponding signs in (5) by
$$
                 (Z_B Z_E Z_P Z_Q/Z_X)^2\succeq0 .
$$
The ratio comes from separating the zero-field copies at the junctions. This establishes every sign in (7), proving (3) and thus (1) at the internal marks. At either pole deleting the pole from the base leaves a tree, and the three-edge star criterion in [RootSplitting.md, Section 2](RootSplitting.md) applies.

## 5. The figure eight and the barbell

Write $v=u$ and suppose the mark is internal to one of the two cycles, as in Section 3. In a connected lift $X_m$ of the unicyclic split graph, every lift of $u$ has the same magnetization by rotation of the lifted cycle and its attached copies. Put $a'=b'=a+\delta$. We have $C=1$. Formula (6) now gives the particularly simple identity
$$
 N'(1+R)-N(1+R')=
   \delta d H_Q+\delta e H_P+4\delta de+(1-C')deN . \tag{8}
$$
We give the cancellation argument even when $u$ is some distance from the remaining cycle.

Remove the two paths $P,Q$ from their junction, retaining that junction, to give a graph $S$ in the base. Do the same **only at one specified lift** of the junction, to give $S'$ in $X_m$. Put $r=g_{S,u}$, $r'=g_{S',u'}$. Then $r'\succeq r$, since removing both paths at all the other lifts leaves a cover of $S$ and coupling monotonicity applies. The comparison for this last cover is the one-exceptional-matching theorem.

Let $W$ consist of $P,Q$ joined at their zero-field starting point, and let $b_0$ denote its rooted series at this point. Since $a=F_1(r,b_0)$ and $a'=F_1(r',b_0)$, we have
$$
 \delta=\frac{(r'-r)(1-z b_0^2)}
                 {(1+z r b_0)(1+z r' b_0)},\qquad
 1-z b_0^2=\frac{4\Pi_P\Pi_Q}{Z_W^2}.
$$
Thus $\delta d H_Q,\delta e H_P,\delta de$ have nonnegative coefficients by (4), (5), the sign of the two inverse normalizers and $(Z_P Z_Q/Z_W)^2\succeq0$.

If the two selected paths start at the same lifted junction then $C'=1$. Otherwise erase both attached paths at **both** junctions $u',u''$, retaining the junctions, to give a graph $Y$. In a configuration with $\sigma_{u'}\ne\sigma_{u''}$ the product of the four erased path weights, summed over their internal spins, is precisely $\Pi_P\Pi_Q$. Hence
$$
 (1-C')de
   =D_{Y;u'u''}\frac{\Delta_P}{Z_P^2}\frac{\Delta_Q}{Z_Q^2}
                \frac{Z_Y Z_P^2 Z_Q^2}{Z_{X_m}}\succeq0 .
$$
Again the last factor is a separation ratio. This proves (8) has the required sign and completes the proof at cycle-interior marks.

At a common junction of the two cycles, deleting that junction in the base gives two separate paths. In each path the cover is trivial and only two edges from the marked junction enter that component. Apply the star criterion separately to the two components. At a junction of a barbell the path from the incident cycle works in the same way. The one additional edge goes to a different base component whose cover is unicyclic, so the single-edge splitting rule and the one-exceptional-matching comparison suffice. At a mark internal to the joining path, deleting its entire fibre leaves covers of two separate unicyclic graphs. Restore only the two bonds at the chosen lift. The two independent inputs dominate the base inputs, so monotonicity of $F_t$ proves the claim, including the field at the mark. These arguments exhaust the vertices of all three types and prove Theorem 1. $\square$

## 6. Checks and scope

[Theta.lean](Theta.lean) verifies the bridge identity, the two row formulas with denominators cleared, the factorization (7), a sign implication in an abstract cone, and (8). See the [compiler log](Theta.log) and [kernel replay](Theta.replay). The use of the graph identities, path signs and transfer-matrix theorems is in the analytic proof.

[ThetaCheck.py](ThetaCheck.py) sums spin weights independently by conditioning on all pole spins and using integer arithmetic. It compares all 1,286 lifted sites in 54 finite covers through degree 24, with common fields and with unequal integer field units including zero. See the [log](ThetaCheck.log). This test does not enter the proof.

The theorem concerns rooted high-field moments. It gives neither a general proof of the covering conjecture nor an assertion of priority for its special cases. Earlier results on the first zero, including low cycle rank, should be distinguished from (1). See Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, in particular Section 12.3.
