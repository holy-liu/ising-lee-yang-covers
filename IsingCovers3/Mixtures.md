# Directional fourth cumulants and shifted sums over the Lee–Yang zeros of double covers

*Research manuscript · 30 December 2026 · Preliminary*

We give a comparison on every double cover, with no restriction on disjoint negative cycles. The fourth cumulant below is taken four times in a common nonnegative direction. Its signed gap is the sum of a polynomial with nonnegative coefficients and a sum of squares of quadratic forms. The proof uses the inverse form of Watanabe's even-current identity. A logarithmic derivative argument gives a comparison of shifted sums over the zeros throughout the first interval. Both comparisons pass to towers of double covers.

## 1. Statements

Let $G$ be a finite connected loopless graph with finite positive ferromagnetic Ising couplings. Parallel edges are allowed. Let $H\to G$ be a double cover with pulled-back interactions. Write $X=G\sqcup G$. At zero field, for a real vector $y$ on the base define
$$
    S_B(y)=\sum_{x\in V(B)} y_{\pi(x)}\sigma_x,\quad
    V_B(y)=\mathbb E S_B(y)^2,\quad
    K_B(y)=3V_B(y)^2-\mathbb E S_B(y)^4
$$
for $B=G,X,H$ and for induced subgraphs, with the natural projection in each case. Thus $K_B$ is the **negative** fourth cumulant. The means vanish by spin reversal. Independence gives $V_X=2V_G$ and $K_X=2K_G$.

**Theorem 1.** There is a probability distribution on subsets $U$ of the base, independent of $y$, such that with $B=H-\pi^{-1}(U)$,
$$
 \boxed{\quad
   K_H(y)-2K_G(y)
     =\mathbb E_U[ K_H(y)-K_B(y)]
       +3\,\operatorname{Var}_U V_B(y).
 \quad}                                                          \tag{1}
$$
The first term has nonnegative coefficients in the $y_i$. The second is a weighted sum of squares of real quadratic forms. If $H$ is connected and $y\ge0$ is nonzero, both terms are strictly positive.

In fact the probability $p$ of deleting the entire base satisfies $0<p<1$ in the connected case, and
$$
      K_H-2K_G
       \ \ge\ p K_H+\frac{3p}{1-p}(2V_G)^2
             \qquad(y\ge0).                                      \tag{2}
$$

For a nonzero nonnegative direction $y$, let $\xi_{B,j}$ be **all positive zeros**, counted with multiplicity, of $\mathbb E\exp(i t S_B(y))$ as a function of $t$. Use $\xi_{B,1}$ for the first.

**Theorem 2.** For $0\le s<\xi_{H,1}^2$ and $k=1,2$,
$$
    \sum_j\frac{1}{(\xi_{H,j}^2-s)^k}
      \ \ge\ 2\sum_j\frac{1}{(\xi_{G,j}^2-s)^k}.                   \tag{3}
$$
Both comparisons are strict for a connected double cover. They hold with the same strictness for a tower of double covers, replacing the factor two by the degree and requiring at least one nontrivial step on a component. The same extension holds for the sign and the polynomial decomposition in (1), with the contributions of the steps added with their multiplicities.

The $k=1$ case is also a directional consequence of the magnetization comparison in [W, Section 4](https://arxiv.org/pdf/2612.02542). The $k=2$ assertion at $s=0$ is Theorem 1's directional comparison. We include the first derivative to exhibit the relation to the second.

## 2. A zero-field mixture of induced subgraphs

Here are the details of the identity used in the proof. Choose sheet labels. An edge has sign $\epsilon_e=1$ for a straight matching and $-1$ for a switch. Use a common complex field $z_v$ on both lifts of $v$. Write $Z$ for raw partitions. For nonempty $A\subseteq V(G)$ define
$$
 d(A)=2^{|A|+1}
 \sum_{\substack{n\ {\rm even,\ connected\ on}\ A\\
                 \prod_e\epsilon_e^{n_e}=-1}}
      \prod_{e\in E(G[A])}\frac{(2J_e)^{n_e}}{n_e!}.
$$
The currents $n$ have nonnegative integer multiplicities, with even degree at each vertex and occupied support connecting all of $A$. If $\mathcal A$ is a family of pairwise disjoint such sets, put $U=\bigcup\mathcal A$ and $d_{\mathcal A}=\prod_{A\in\mathcal A}d(A)$. Include the empty family.

The inverse expansion of [W, Theorem 4.2](https://arxiv.org/pdf/2612.02542) is
$$
              Z_X(z)
              =\sum_{\mathcal A} d_{\mathcal A} Z_{H-\pi^{-1}(U)}(z).
                                                                    \tag{4}
$$
For clarity, at each vertex put $p_v=(\sigma_v+\tau_v)/2$, $q_v=(\sigma_v-\tau_v)/2$. The edge energy in the exponent is $2J_e(p_i p_j+\epsilon_e q_iq_j)$ and the field term is $2z_v p_v$. Expand just the $q$ interactions. On an occupied component $p=0$, and sign summation requires even incidence. To replace its signed weight by the unsigned one, add twice its unsigned weight when the sign is negative. Expand this choice over components. All remaining sites resum to the signed cover on the complement. Crossing edges have zero $q$ multiplicity and a zero $p$ endpoint. This proves (4). The sums converge absolutely. See also [PinnedPhase.md, (4)](PinnedPhase.md).

At zero field put
$$
                 P(\mathcal A)=d_{\mathcal A}\, Z_B(0)/Z_X(0).
$$
This probability law induces the claimed law on $U$. Dividing (4) by $Z_X(0)$ gives an identity of moment generating functions for the entire vector of fibre sums. In particular, for each $y$, the law of $S_X(y)$ is the mixture of the laws of $S_B(y)$, with the same mixing distribution for every direction.

The empty family has positive weight. If $H$ is connected a negative cycle exists. Take it with multiplicity one and attach a spanning forest to it with multiplicity two on the added edges. This proves $d(V(G))>0$, hence $p>0$. For a trivial cover only the empty family occurs.

## 3. Fourth cumulants

The mixture gives $2V_G=\mathbb E_U V_B$ and $\mathbb E S_X^4=\mathbb E_U\mathbb E S_B^4$. Thus
$$
              K_X=\mathbb E_U K_B-3\,\operatorname{Var}_U V_B ,
$$
which proves (1). The variance is $\sum_{\mathcal A} P(\mathcal A)(V_B-2V_G)^2$. For each $B$ the polynomial $K_H-K_B$ has nonnegative coefficients by the ordinary signed cumulant signs and coupling monotonicity [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). Cut edges at deleted vertices, then drop their independent spin contributions. This reasoning permits repeated labels.

In the connected case full deletion contributes $p K_H$ to the first term. For $y\ge0$ nonzero, $K_H>0$ since the fourth cumulant of a single spin is $-2$ and all signed coefficients are nonnegative. On the full deletion event $V_B=0$, and on its complement the conditional mean is $2V_G/(1-p)$. Taking the variance of these conditional means gives the second term of (2).

**Mixed labels.** Let $C_B(a,b)$ be the covariance of two fibre sums. Polarizing the variance contribution at $a,b,c,d$ gives
$$
 \operatorname{Cov}_U(C_B(a,b),C_B(c,d))+
 \operatorname{Cov}_U(C_B(a,c),C_B(b,d))+
 \operatorname{Cov}_U(C_B(a,d),C_B(b,c)).
$$
Squares of quadratic forms need not have nonnegative mixed coefficients. The variance argument gives the common-direction comparison, leaving the separate signs in [W, Conjecture 12.5](https://arxiv.org/pdf/2612.02542) open in general.

## 4. Shifted sums

Set $F_B(s)=\mathbb E\exp(i\sqrt{s}\,S_B(y))$ and $\ell_B=-\log F_B$ near zero. This is well defined there because $F_B$ is even in $\sqrt{s}$ and $F_B(0)=1$. If all its field weights vanish take $\ell_B=0$. Otherwise $F_B$ is entire of order at most $1/2$ in $s$ and all its zeros are positive by the Lee–Yang theorem applied componentwise. For directions with zero coordinates this follows by a positive approximation, or the boundary form of that theorem. The genus-zero product formula gives
$$
       F_B(s)=\prod_j(1-s/\xi_{B,j}^2),\qquad
       \ell'_B(s)=\sum_j(\xi_{B,j}^2-s)^{-1},\qquad
       \ell''_B(s)=\sum_j(\xi_{B,j}^2-s)^{-2}.                    \tag{5}
$$
These sums converge locally uniformly before the first zero. By deletion monotonicity the induced subgraphs have no earlier first zero than $H$. By (4) the same holds for $X$. On this interval $D_B=\ell_H-\ell_B$ has a Taylor series at zero with nonnegative coefficients by the signed cumulant comparison under deletion. In particular $D_B',D_B''\ge0$.

The mixture gives
$$
           R(s)=F_X(s)/F_H(s)=\sum_{\mathcal A}P(\mathcal A)e^{D_B(s)}.
$$
Tilt the probabilities by $e^{D_B(s)}/R(s)$ and denote this law by $P_s$. Ordinary differentiation gives
$$
 \begin{aligned}
     \ell'_H-2\ell'_G &=\mathbb E_s D'_B,\\
     \ell''_H-2\ell''_G&=\mathbb E_s D''_B+
                                   \operatorname{Var}_s(D'_B).
 \end{aligned}                                                     \tag{6}
$$
This proves (3) by (5). Full deletion retains positive mass and gives $D_B=\ell_H$ in the connected case, proving strictness. At $s=0$, $\ell'_B=V_B/2$ and $\ell''_B=K_B/12$.

The same argument works on an angular segment $y+t u$ for $y,u\ge0$ inside the first region of $H$. The deletion gaps have nonnegative first and second derivatives along that segment by the multivariate signs. To justify differentiation, at an interior point enlarge the nonnegative vector slightly coordinatewise within the region. The series of the ordinary negative log partition along the enlarged ray converges past parameter one by (5), so its nonnegative multivariate expansion converges absolutely on the smaller box. The same holds for deletions and their differences. Thus (6), with the first and second derivatives now taken along $u$, gives a tilted directional susceptibility comparison.

At successive double-cover steps add the identities, multiplying each gap by the degree of the remaining tower. On disconnected intermediate graphs add over connected components. Every component covers the original connected base and receives a nonzero direction. This proves the tower assertions. $\square$

## 5. A spectral count in common field

Here is a probabilistic consequence of the partition-ratio sign in [Kazeshima, double-cover quotient](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). We use a different variable, $w=\operatorname{sech}^2 h$, and the common-field normalized polynomial
$$
       P_B(w)=\prod_j(1-\rho_{B,j}w)
$$
from [W, (12.10)](https://arxiv.org/pdf/2612.02542). The list here is finite, with one parameter for each pair of nonreal conjugate activity zeros, counting multiplicities. Each $\rho$ lies in $(0,1)$. Let $H\to G$ now be any degree-$m$ cover for which $Q=P_G^m/P_H$ has nonnegative Taylor coefficients. This includes towers of double covers and [all cactus covers](CycleRatio.md).

Fix $r>0$ below the reciprocal of the largest parameter in either list. For $B=G,H$, let $N_B$ be the sum of independent geometric random variables, one per parameter, with probabilities $(1-r\rho)(r\rho)^k$ at $k\ge0$. There exists an independent nonnegative integer variable $D$ such that
$$
              N_H\ \overset{\rm law}=\ N_{G,1}+\cdots+N_{G,m}+D,
                 \qquad \mathbb E u^D=Q(ru)/Q(r),                 \tag{7}
$$
with independent copies of $N_G$. Indeed the generating function of $N_B$ is $P_B(r)/P_B(ru)$ and the proposed quotient for $D$ has nonnegative coefficients summing to one. This proves (7) by multiplication. It yields stochastic domination and, in particular,
$$
  \sum_j\frac{r\rho_{H,j}}{(1-r\rho_{H,j})^2}
       \ \ge\ m\sum_j\frac{r\rho_{G,j}}{(1-r\rho_{G,j})^2}.
$$
This is the variance comparison. Both the mean and variance comparisons are strict when $Q$ is nonconstant, since $Q(0)=1$. Formula (7) gives no infinite-divisibility assertion for $D$. Such a distinction matters for the signs of individual coefficients of $\log Q$.

## 6. Checks

[Mixtures.lean](Mixtures.lean) proves the finite-list mixture identity and its sign implication under explicit hypotheses over a commutative ring, together with the independent-sum, derivative and telescoping algebra. See the [compiler log](Mixtures.log) and [kernel replay](Mixtures.replay). The graph and analytic steps are outside this formalization.

[MixturesCheck.py](MixturesCheck.py) recovers the deletion weights by inversion on vertex subsets, checks the mixed fourth identity by exact spin moments, evaluates the two positive terms for 15 directions and checks the coefficient convolution underlying (7) through degree 24. The [output](MixturesCheck.log) includes a connected example with two disjoint negative triangles in a single block. These finite tests are independent of the sign proof.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
