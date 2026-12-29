# First Lee–Yang zeros and the tree of simple paths

*Research note · 29 December 2026 · Preliminary*

## 1. Results

Let $G$ be a finite connected graph without loops. Parallel edges are allowed and are distinguished. Use the Ising partition function
$$
Z_G(h)=\sum_{\sigma\in\{-1,1\}^{V(G)}}\exp\left(
 \sum_{e=vw}J_e\sigma_v\sigma_w+\sum_v h_v\sigma_v\right)
$$
with positive finite couplings. Write $t_G(\lambda)$ for the first positive zero on the ray $h=it\lambda$ where $0\ne\lambda\ge0$. We use the convention $t_G(0)=+\infty$ for restrictions of directions. Everything below allows unequal couplings.

For a vertex $u$ let $T(G,u)$ be the finite rooted tree of vertex-simple paths starting at $u$, including the path of length zero. The parent deletes the last edge. Give a node the field of its endpoint and a tree edge the coupling of the corresponding edge of $G$. Denote the resulting direction by $\lambda_T$.

**Theorem 1 (free tree comparison).**
$$
t_{T(G,u)}(\lambda_T)\le t_G(\lambda).
$$
The inequality is strict if and only if some vertex $v$ with $\lambda_v>0$ has at least two distinct simple paths from $u$ to $v$. The length-zero path is the only simple path from $u$ to itself.

**Theorem 2 (covers).** Let $\pi:H\to G$ be a connected cover of degree $m>1$. Fix a lift $x$ of $u$. Prune $T(G,u)$ to the union of its root paths to nodes with positive direction. Suppose mapping each remaining node to the endpoint of the lift of its path from $x$ is injective. Then
$$
t_H(\pi^*\lambda)<t_G(\lambda).
$$
It is enough that one root and one lift work for the specified direction. In particular the strict comparison holds simultaneously for **all** nonzero nonnegative directions if
$$
\operatorname{girth}(H)>2L(G,u),
$$
where $L(G,u)$ is the maximum length of a simple path starting at $u$. In this condition $2(|V(G)|-1)$ always suffices in place of $2L$. There is no restriction on the number of sheets. A parallel pair counts as a cycle of length two.

For example, for $K_{3,4}$ take a degree-four root. A simple path from this side has length at most five, so girth at least twelve in the cover suffices. This statement concerns covers of arbitrary degree. The [three-sheeted theorem](../IsingCovers2/K34.md) uses a different method and has no girth hypothesis.

**Theorem 3 (complex fields).** If $t_{T(G,u)}(\lambda_T)>1$, then $Z_G(h)\ne0$ for every complex field with $|\operatorname{Im}h_v|\le\lambda_v$, with arbitrary real parts. A bound on the argument of a rooted ratio is proved in Section 5.

We use Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), v1 [W], and the monotonicity theorem of Camia, Jiang and Newman [original article](https://arxiv.org/abs/2207.12247) and [correction](https://arxiv.org/abs/2611.09151). Section 9 of [W] discusses path trees in related models and the boundary conditions in complex Ising recursions. See also Peters and Regts, [*Location of zeros of the partition function of the Ising model*](https://arxiv.org/abs/1810.01699). We only use the free tree to bound a first region. We do not identify the Ising partition functions on $G$ and $T(G,u)$.

## 2. A phase inequality on deletion of a vertex

Write $F_X(y)=Z_X(iy)$ and $y\in K_X$ if $y\ge0$ and $F_X(sy)>0$ for $0\le s\le1$. For $y\in K_X$ and $h\ge0$ define
$$
M_{X,v}(y)=-i\langle\sigma_v\rangle_{iy},
\qquad \alpha_X(h;y)=\arg Z_X(h+iy)
$$
with continuous argument from zero along $h+isy$. We use [W, Lemmas 7.1 and 7.5]. In particular $M_{X,v}\ge0$, removing vertices cannot increase the magnetization at a surviving vertex, and the partition function defining the phase is nonzero.

For $m_v=\langle\sigma_v\rangle_{h+iy}$,
$$
\operatorname{Re}m_v\ge0,\qquad
0\le\operatorname{Im}m_v\le M_{X,v}(y).\tag{1}
$$
The real part is in [W, Lemma 7.5]. To check the imaginary part, use the expansion in that proof
$$
|Z_X(h+iy)|^2=\sum_U c_h(U)F_{X-U}(y)^2,\qquad c_h(U)\ge0.
$$
The coefficients do not depend on the angles. Differentiate in $y_v$ and divide the negative derivative by twice the left side. This writes $\operatorname{Im}m_v$ as a convex combination of the $M_{X-U,v}$, interpreted as zero when $v\in U$. This proves (1). Moreover $\operatorname{Re}m_v>0$ if $h$ is positive somewhere in the connected component of $v$. Indeed the numerator in [W, Lemma 7.5] is a nonnegative combination of the same strictly positive squares, with coefficients independent of $y$. It is positive at $y=0$ by ordinary ferromagnetic positivity, as is seen by taking a path to a positive field in the high-temperature expansion.

For $r>0$ the increment from adding $r$ to the real field at $v$ is
$$
\alpha_X(h+re_v;y)-\alpha_X(h;y)
=\arctan\left(\frac{\tanh r\,\operatorname{Im}m_v}
  {1+\tanh r\,\operatorname{Re}m_v}\right)
\le\arctan\big(\tanh r\,M_{X,v}(y)\big).\tag{2}
$$
This follows by multiplying the partition function by $\cosh r(1+\tanh r\,m_v)$. Its real part as a factor is positive along the whole angular segment, so the principal arctangent gives the actual increment. If the component of $v$ meets both the positive real field of $h$ and the positive angles of $y$, the inequality is strict. The latter condition makes $M_{X,v}(y)>0$ by its nonnegative series with positive linear contribution from a path [W, Lemma 2.12].

For a connected graph $X$ and root $w$, write $\psi_{X,w}(t)$ for the continuous phase of its partition sum with $\sigma_w=+1$ at $it\lambda$. It reaches $\pi/2$ for the first time at $t_X$ [W, Lemma 2.27]. Pinning $w$ gives real fields $h_v=\sum_{e=wv}J_e$ on $X-w$. For $t<t_X$, and also whenever $X-w$ stays in its first region along the segment, (2) yields
$$
\psi_{X,w}(t)\le t\lambda_w+
\sum_{e=wv}\arctan\big(\tanh J_e\,M_{C_e,v}(t\lambda)\big),\tag{3}
$$
where $C_e$ is the component of $v$ in $X-w$. If two edges at $w$ enter the same component carrying some positive direction then (3) is strict for $t>0$. For a tree it is an equality.

## 3. Proof of Theorem 1

We induct on the size of the base, proving also the phase comparison
$$
\psi_{G,u}(t)\le\psi_{T,u}(t)
\quad(0\le t<t_T),
$$
strict for $t>0$ in the multiple-path case. The one-vertex case and the all-zero auxiliary direction are immediate.

For each edge $e=uv$ the branch of $T$ is $T_e=T(C_e,v)$. By induction $t_{T_e}\le t_{C_e}$. We have $t_T\le t_{T_e}$ by deletion. Thus for $0<t<t_T$, all base deletion components and all tree branches are in their first regions. Apply (3) and use $M_{C_e,v}=\tan\psi_{C_e,v}\le\tan\psi_{T_e,v}=M_{T_e,v}$ by induction. The resulting upper bound equals $\psi_{T,u}(t)<\pi/2$. This excludes a zero of $G$ before $t_T$, since its partition function is twice the real part of its nonzero pinned sum. The phase comparison is strict if paths to a positive vertex diverge at the root by (3), or inside a branch by the induction hypothesis and strict increase of the arctangent expression. These alternatives cover any two distinct simple paths to the same positive vertex.

For strictness of the first-zero comparison, one must check the endpoint. Call a branch active if $t_{T_e}<\infty$. If at least two branches are active, or there is an active branch and $\lambda_u>0$, then every branch has first zero strictly after $t_T$. Indeed as a first branch approaches its zero, its contribution to the root phase approaches $\pi/2$, with a positive contribution from another branch or the root. The tree must cross earlier. The base deletion components therefore remain in their first regions at $t_T$ and the strict inequality just proved by (3) and induction holds there as well. Hence $\psi_{G,u}(t_T)<\pi/2$ in the multiple-path case.

If only one branch is active and $\lambda_u=0$, its component is attached to $u$ by just one edge. Every other attached component has zero direction. Summing out the part on the root side of this edge contributes a positive constant independent of the spin at the other end, by spin flip. Thus $t_G=t_{C_e}$ and $t_T=t_{T_e}$. Apply the strictness statement by induction. With no active branches there is only the field at the root.

Conversely, if all simple paths from $u$ to positive vertices are unique, their union is a tree of bridges, and every remaining part attaches through at most one vertex and has zero direction outside the tree. Summing out those parts contributes only positive constants. The pruned path tree is that same tree. This gives equality. $\square$

## 4. Proof of Theorem 2

Deleting terminal subtrees with zero direction changes the partition function by a positive constant. Under the injectivity assumption the pruned tree embeds in $H$ with the correct couplings and fields, so $t_H\le t_T$ by coupling monotonicity. In the multiple-path case Theorem 1 is strict. In the unique-path case the pruned tree contains only one lift of each vertex with positive direction. Since $m>1$, a vertex with positive direction has been omitted. Strict decrease follows by [W, Lemma 2.23] on deleting one such omitted vertex from $H$, followed by ordinary deletion monotonicity down to the embedded tree.

A collision between two lifted simple paths from $x$ would give two different simple paths with the same endpoints in $H$. Their union contains a cycle of length at most the sum of their lengths. This proves the girth criterion. $\square$

## 5. A zero-free domain with unrestricted real parts

Here is a second proof of the weak inequality which also proves Theorem 3. It explains how to bound real shifts in a tree recursion. For a rooted tree in its first region, the free angular message from a node $p$ is given by
$$
\theta_p=\lambda_p+\sum_{q\text{ child of }p}
  \arctan(\tanh J_{pq}\tan\theta_q),\qquad 0\le\theta_p<\pi/2.\tag{4}
$$
This is (3) for the rooted subtree. All subtrees are in the first region by deletion. The messages are phases of the corresponding pinned sums.

For $z=a+ib$ with $|b|<\pi/2$ let
$$
f_J(z)=\tfrac12\big(\log\cosh(z+J)-\log\cosh(z-J)\big)
$$
using the logarithm in the right half-plane. Then
$$
|\operatorname{Im}f_J(a+ib)|\le\arctan(\tanh J\tan |b|).\tag{5}
$$
For $0\le b<\pi/2$, the argument of $\cosh(v+ib)$ is $\arctan(\tanh v\tan b)$, whose derivative in $v$ is $\sin(2b)/(\cosh(2v)+\cos(2b))$. This is nonnegative, even and nonincreasing in $|v|$. Its integral over $[a-J,a+J]$ is maximal for $a=0$. Divide by two and use conjugation for $b<0$.

For any complex fields satisfying the bounds of Theorem 3, we show by induction that the two pinned sums $P_+,P_-$ at $u$ are nonzero and there is $w$ with
$$
P_+/P_-=e^{2w},\qquad|\operatorname{Im}w|\le\theta_{\mathrm{root}} .
$$
It follows that $P_++P_-\ne0$. The single-vertex case takes $w=h_u$.

Pinning $u$ shifts the fields at its neighbours by real numbers. By induction the partition functions after removing $u$ are nonzero for any choices of such shifts. In their ratio pass from the negative shifts to the positive ones one edge at a time. At an edge $e=uv$ temporarily omit just its shift and write $e^{2w_e}$ for the ratio at $v$ in its component with all other current real shifts. Its imaginary part as a message is bounded in absolute value by the free message of the branch $T_e$. The ratio for changing this shift from $-J_e$ to $+J_e$ is
$$
\frac{e^{J_e}e^{2w_e}+e^{-J_e}}{e^{-J_e}e^{2w_e}+e^{J_e}}
 =\frac{\cosh(w_e+J_e)}{\cosh(w_e-J_e)}.
$$
Multiplying the ratios, including the root field, gives $w=h_u+\sum_{e=uv} f_{J_e}(w_e)$. Equations (4) and (5) give the claim without any condition on the signs or sizes of the real shifts. This proves Theorem 3. $\square$

## 6. Grouping branches

In (2) one can also add a whole group of real fields at once when their total phase is below $\pi/2$. For $r,s\ge0$ and $y\in K_X$,
$$
\alpha_X(r+s;y)\le\alpha_X(r;y)+\alpha_X(s;y)
\quad\text{if }\alpha_X(r+s;y)\le\pi/2.\tag{6}
$$
Indeed (1) makes the phase nondecreasing in every real coordinate. Its mixed second derivatives in those coordinates are the imaginary parts of spin covariances. For distinct $v,w$ the standard duplication identity has the form
$$
Z_X(h+iy)^2\operatorname{Cov}_{h+iy}(\sigma_v,\sigma_w)
=\sum_{U\supseteq\{v,w\}} d_{vw}(U) Z_{X-U}(h+iy)^2,\quad d_{vw}(U)\ge0.
$$
To see this directly, take two replicas with the same field and use half the product of the two spin differences at $v,w$. Set $p=(\sigma+\tau)/2$, $q=(\sigma-\tau)/2$. The difference product contributes $2q_vq_w$. Expand $\prod_{ab}\exp(2J_{ab}q_aq_b)$ in nonnegative integer powers. Occupied vertices have $p=0$, the field drops out, and summing the $q$ signs gives nonnegative coefficients. The remaining spins sum to $Z_{X-U}^2$. For $v=w$ one may use $1-\langle\sigma_v\rangle^2$ and $2q_v^2$ in the same argument. By the coupling and angle monotonicity in [W, Lemma 7.5], on the real-field box $[0,r+s]$ the induced-subgraph phases lie between zero and the full phase, which is at most $\pi/2$. Thus the imaginary parts after division are nonpositive. Integrate the mixed derivative of $\alpha_X(ar+bs;y)$ on $0\le a,b\le1$ to obtain (6).

**A consequence for arbitrary sheet counts over $K_{3,4}$.** Choose a degree-three vertex $u$ and a lift $x$. In the covering restricted to $G-u=K_{3,3}$, suppose that every component meeting two or more neighbours of $x$ is a one-sheeted copy. Components meeting at most one neighbour are unrestricted. Then the strict first-zero comparison holds for a connected nontrivial cover, for all couplings and directions.

Indeed a failure gives a rooted inversion with root $u$, lift $x$ and angles on the other three degree-three vertices, by [Schubr, Lemmas 5–6 and Proposition 8, proof of the reduction](https://research.luminaryoddities.org/LO-2026-0437/v/3/files/first_lee_yang_zeros_three_sheeted_covers_k34_ed3.pdf). These descent lemmas concern finite covers and do not require the sheet count in the computational part of that paper. Delete all incident edges of the other lifts of $u$. By [W, Lemma 7.1] the magnetization at $x$ can only decrease, so the inversion persists. The pinned phase at $x$ is the sum of contributions from the components of the restriction, each with its own group of incident edges. A one-sheeted component gives exactly the phase of that group on $G-u$. For a group of size one the phase is $\arctan(\tanh J_e M_{L,v})$ and is at least its counterpart on $G-u$, by inversion-freeness of the simple six-vertex base [W, Proposition 7.23(b)]. The corresponding neighbour angle is zero. By (6) these base contributions sum to at least the pinned phase at $u$ with all three incident edges. That phase is below $\pi/2$ by the first-region condition. Both final pinned phases are below $\pi/2$, so taking tangents contradicts inversion.

This criterion does not require long cycles throughout the cover. It can hold even when the part above $K_{3,3}$ contains components of large degree and short cycles. It leaves the general case in which several contacts from the same lift enter a nontrivial component.

