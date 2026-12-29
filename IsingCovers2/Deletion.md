# First Lee–Yang zeros after deleting one vertex of the base

*Research note, 29 December 2026. Preliminary and not peer reviewed.*

## 1. A deletion criterion

Let $G$ be a finite connected graph without loops, possibly with parallel edges. For positive finite edge couplings set

$$
Z_G(h)=\sum_{\sigma\in\{\pm1\}^{V(G)}}
\exp\left(\sum_{e=ij}J_e\sigma_i\sigma_j+\sum_i h_i\sigma_i\right).
$$

For a nonzero nonnegative vector $\lambda$ let $t_G(\lambda)$ denote the first positive zero of $Z_G(it\lambda)$. A finite cover $\pi:H\to G$ carries the pulled-back couplings and direction. A trivial cover is a disjoint union of copies of the base.

Fix a vertex $v$. For a component $B$ of $G-v$, consider the covering of $B$ induced on the preimage. Call a connected component $L\to B$ of this covering **split at $r$** if there is a labelling of the fibres on $B$ for which all edge maps away from $r$ are identities and the maps oriented towards $r$ take at most two values, the identity and a common permutation $\tau$. The permutation may have order greater than two. Equivalently, split the edges incident at $r$ between two terminals, make copies of that graph and join the right terminal of each copy to the left terminal of its successor under $\tau$.

**Theorem A.** Suppose there is a vertex $v$ such that for each component $B$ of $G-v$, each connected component over $B$ has degree at most two or is split at some vertex of $B$. The choices may depend on the component. Then for every $\lambda\ge0$ with $\lambda\ne0$,

$$
t_H(\pi^*\lambda)\ \le\ t_G(\lambda)
$$

with equality exactly for trivial covers.

Couplings on distinct edges are independent. There is no restriction on the permutations at the deleted vertex. In particular the original cover may be connected of odd prime degree and the original base may be 2-connected.

The point of this theorem is that deleting $v$ can leave a **nontrivial** cover. Pinning the whole fibre over $v$ creates real fields on the remaining vertices. A comparison of first zeros on that smaller cover does not, on its own, compare the phases with these real fields. Sections 2 and 3 prove the needed phase comparison.

We use Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), v1, especially Lemmas 2.27–2.29, Theorem 4.2 and Lemma 7.5. The zero monotonicity input is the theorem of [Camia, Jiang and Newman](https://arxiv.org/abs/2207.12247) with its [corrected proof](https://arxiv.org/abs/2611.09151). Proposition 2.30 of Watanabe proves the case of a trivial restriction. Theorem A here concerns the additional cases above.

## 2. Real fields and a double cover

For a graph $X$ write $y\in K_X$ if $y\ge0$ and $Z_X(isy)>0$ for all $0\le s\le 1$. This includes zero. Under edge and vertex deletion the corresponding restrictions stay in the first region, by coupling monotonicity, with isolated spins treated separately. For $h\ge0$ and $y\in K_X$ define

$$
\alpha_X(h;y)=\arg Z_X(h+i y)
$$

by continuous continuation from $s=0$ along $h+isy$ starting at argument zero. Watanabe's Lemma 7.5 guarantees nonvanishing there and gives

$$
\partial_{y_j}\alpha_X=\operatorname{Re}\langle\sigma_j\rangle\ge0,
\qquad
\partial_{J_{jk}}\alpha_X=\operatorname{Im}\langle\sigma_j\sigma_k\rangle\ge0 .
$$

Thus $\alpha_X\ge0$, and if $Y$ is an induced subgraph,

$$
0\le\alpha_Y(h|_Y;y|_Y)\le\alpha_X(h;y). \tag{1}
$$

Indeed turn off the omitted couplings, then the omitted angles. The continuation commutes with these operations by nonvanishing on the intervening rectangles. Phases add on disjoint unions.

**Lemma 1.** For a double cover $\rho:L\to B$ let $y\in K_B$, $\rho^*y\in K_L$ and $h\ge0$. If $a=\alpha_B(h;y)<\pi/2$, then

$$
\alpha_L(\rho^*h;\rho^*y)\ge2a.
$$

**Proof.** Watanabe's Theorem 4.2, which holds for complex fields, has the form

$$
Z_B(h+i y)^2=Z_L(\rho^*(h+i y))+\sum_j d_j Z_{L_j}(\rho^*(h+i y)|_{L_j}),
\qquad d_j\ge0, \tag{2}
$$

where every $L_j$ is an induced subcover, possibly empty. Suppose $b=\alpha_L<2a$. In (2) rotate by $e^{-2ia}$. The first term on the right has strictly negative imaginary part since $-\pi<b-2a<0$. All remaining imaginary parts are nonpositive by (1). The left side is positive real. This contradiction proves the claim.

This only uses phase monotonicity on the cover and the signs of the coefficients in (2). No comparison of the individual induced subcovers with their bases is assumed.

## 3. A cyclic joining of two terminals

**Lemma 2.** Under the same field and first-region hypotheses, if the connected cover $L\to B$ is split and has degree $k$, then $\alpha_L\ge k\alpha_B$ provided $\alpha_B<\pi/2$.

**Proof.** Only $k\ge2$ needs attention. Connectivity makes the joining permutation a single $k$-cycle. Split $r$ into terminals $r_1,r_2$ according to the two incident edge classes. Form the two-by-two matrix $T(s)$ whose entries are the partition sums on the split graph at $h+isy$ with both terminal spins prescribed. Assign the field of $r$ to the first terminal and zero to the second. Edges and fields are then counted exactly once on joining. Let $z=\operatorname{tr}T$ and $\Delta=\det T$. Direct summation over the joined spins gives

$$
Z_B=z,\quad Z_L=\operatorname{tr} T^k,\quad Z_{L_2}=\operatorname{tr} T^2=z^2-2\Delta ,
$$

where $L_2$ is the double cover obtained using the same partition of the edges at $r$. The identities apply at every $s\in[0,1]$.

In the signing for $L_2\to B$ all negative cycles contain $r$, since only edges at $r$ can be crossed. Therefore in Theorem 4.2 every nonempty family of disjoint negative current components consists of a single component $U$ containing $r$, and the surviving cover is trivial. Consequently

$$
2\Delta=\sum_{U\ni r} d_U Z_{B-U}^2,\qquad d_U\ge0 . \tag{3}
$$

This algebraic identity does not require a first-region hypothesis for $L_2$. By (1), $0\le\alpha_{B-U}(h;sy)\le\alpha_B(h;sy)\le\alpha_B(h;y)<\pi/2$. Dividing (3) by $z^2$ therefore gives $\operatorname{Im}(\Delta/z^2)\le0$ throughout the path.

For completeness the trace polynomial is

$$
\frac{\operatorname{tr}T^k}{z^k}
=\prod_{j=1}^{\lfloor k/2\rfloor}
\left(1-4\cos^2\left(\frac{(2j-1)\pi}{2k}\right)\frac{\Delta}{z^2}\right). \tag{4}
$$

Indeed the normalized traces as polynomials of $u=\Delta/z^2$ satisfy $P_0=2,P_1=1,P_k=P_{k-1}-uP_{k-2}$. For $k\ge1$ their constant term is one and their degree at most $\lfloor k/2\rfloor$. At $u=(4\cos^2\theta)^{-1}$ the recurrence gives $P_k=2\cos(k\theta)/(2\cos\theta)^k$, yielding exactly the required number of distinct roots.

Every factor in (4) lies in the closed upper half-plane. At $s=0$ the matrix has strictly positive real entries, so $z^2-4\Delta=(T_{11}-T_{22})^2+4T_{12}T_{21}>0$ and all factors are strictly positive. They stay nonzero because $Z_L$ and $z$ are nonzero along the path. The continuous argument of each starts at zero and stays in $[0,\pi]$. Adding these arguments gives the continuous difference $\alpha_L-k\alpha_B$, with no ambiguity by multiples of $2\pi$. This proves Lemma 2.

**Corollary.** For a connected split cover the comparison of all rooted even cumulants also holds, including repeated marks. In (3) put $h=0$ and use the angles as formal variables at zero. Each $Z_{B-U}(iy)^2/Z_B(iy)^2$ has nonnegative coefficients by signed Ursell monotonicity, applied to its logarithm and then exponentiated. By (4) each negative logarithm of a factor, with constant subtracted, has nonnegative coefficients. Thus $\log(Z_B^k/Z_L)$ has nonnegative nonconstant coefficients. Since the cyclic shift of copies acts transitively in every fibre, dividing the fibre-summed derivative by $k$ gives the rooted derivative. Equivalently the signed joint cumulant with one fixed lift and arbitrary other fibre sums dominates the corresponding base cumulant. The argument is valid for independent angular variables at all base vertices.

## 4. Proof of Theorem A

The single-vertex base is immediate. It suffices to work in a connected component of $H$ of degree $m>1$ over $G$. Suppose for contradiction that $T=t_G(\lambda)\le t_H(\pi^*\lambda)$. Let $S=\pi^{-1}(v)$. For each component $B$ of $G-v$ set $h_b=\sum_{e=vb}J_e$ on $B$. Pinning all spins of $S$ to plus produces precisely these real fields lifted to the remaining components. For $0\le t<T$,

$$
\begin{aligned}
\psi_{G,v}(t)&=t\lambda_v+\sum_B\alpha_B(h;t\lambda|_B),\\
\Psi_{H,S}(t)&=mt\lambda_v+\sum_B\sum_{L\to B}
\alpha_L(\rho^*h;t\rho^*(\lambda|_B)).
\end{aligned}
$$

Here $\psi,\Psi$ are the continuous phases of the pinned partition sums as in Watanabe's Lemma 2.27. All restrictions lie in the respective first regions by deletion. Since $\psi_{G,v}(t)<\pi/2$ and all summands are nonnegative, each base phase is below $\pi/2$. Lemmas 1 and 2 apply to every nontrivial component, and one-sheeted components give equality. The component degrees over each $B$ sum to $m$. Hence

$$
\Psi_{H,S}(t)\ge m\psi_{G,v}(t).
$$

Pass to $t=T$ by continuity of the full pinned phases. This avoids requiring strict first-region membership of any deletion at the endpoint. The right side becomes $m\pi/2$. But Lemma 2.28 of Watanabe gives $\Psi_{H,S}(T)<m\pi/2$ for $m\ge2$ and $T\le t_H$. This proves strictness in each nontrivial component. Taking the minimum of the component first zeros proves the theorem also for disconnected covers.

## 5. Three sheets over the complete bipartite graph with parts of size three and four

The graph $K_{3,4}$ is singled out by Watanabe's Remark 7.26. Scott Schubr's [edition 3, 25 December 2026](https://research.luminaryoddities.org/LO-2026-0437/v/3/files/first_lee_yang_zeros_three_sheeted_covers_k34_ed3.pdf) verifies five-parameter families on all connected three-sheeted covers and six-parameter families on certain classes. Here we keep all twelve edge couplings independent and restrict the combinatorial type of the cover.

| Monodromy | Trivial after deletion | Additional by Lemma 1 | Additional by Lemma 2 | Outside this test |
| --- | ---: | ---: | ---: | ---: |
| Cyclic of order three | 4 | 0 | 7 | 2 |
| Symmetric group on three letters | 5 | 33 | 14 | 47 |
| Total | 9 | 33 | 21 | 49 |

For the 63 classes in the first three columns Theorem A gives the strict inequality **for all twelve independent positive edge couplings and all nonzero nonnegative directions**. Of these 63, nine already fall under Watanabe's Proposition 2.30. The last column only denotes a limitation of this test.

**Reproducible enumeration.** Order the rows $u,v,w$ and columns $a,b,c,d$. Each edge is labelled by a permutation carrying row sheets to column sheets. By independent relabelling of fibres on the spanning tree consisting of the first row and first column, their labels may all be made identities. The other six labels form a word in row-major order, with digits 0 through 5 denoting the permutations of $(0,1,2)$ in lexicographic order. The remaining gauge freedom is simultaneous conjugation. A class key is the word prefixed with p, minimized over row and column permutations, renormalization, and simultaneous conjugation. There are $6^6=46656$ normalized words, of which 46466 give transitive actions. The graph has 112 connected cover classes up to lifting base automorphisms. This agrees with Schubr's count.

The [deletion table](deletions.csv) supplies a vertex for every successful class. For a split witness it also records the splitting vertex and the two transports to its fibre. To verify such a witness, delete both named vertices. Propagate three labels from a starting fibre along paths, checking consistency. On reinstating the splitting vertex the distinct maps from those transported labels to its fibre must number at most two. Relabelling the splitting vertex makes one map the identity. The other is a 3-cycle in the connected cases listed under split.

The enumeration is secondary to the analytic theorem. A witness suffices for any one cover, and no enumeration is needed for a cover of a different base.

## 6. Reproduction and limitations

* [orbits.py](orbits.py) generates the normalized cover classes and [orbit data](orbits.csv). [split_test.py](split_test.py) tests normal forms.
* [classify.py](classify.py) independently recomputes the component sizes by graph traversal and verifies the two transports by section propagation. See [counts](classify.log).
* [PhaseLift.lean](PhaseLift.lean) checks the rotated sine inequality, a continuous-argument lemma and the summation of the component bounds. These are scalar steps of the proof. The Ising expansion, phase formulas, trace factorization, applicability to covers and enumeration have not been formalized in Lean.
* [boundary.py](boundary.py) is an independent check of the preceding research note's two-terminal version of the double-cover identity. It evaluates both sides by different sums for 136 exact tests. Theorem A itself only needs Watanabe's original identity.

Use Python 3.11 or later, with assertions enabled. The Lean check uses Lean 4.33.1 and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
python orbits.py
python split_test.py
python classify.py
python boundary.py
lean -o PhaseLift.olean PhaseLift.lean
~~~

The proofs given here do not settle the general covering conjecture. No external review or priority determination is claimed.

