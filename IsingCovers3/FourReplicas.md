# A four-replica inequality for Ising models with spin insertions

*Research manuscript · 30 December 2026 · Preliminary*

For an arbitrary even product of spins we prove a coefficient inequality in a sector of complex external fields. It implies an ordering of fourth cumulants on all finite ferromagnetic Ising graphs. We use it to compare first zeros in directions supported on at most **five** vertices and on every base whose blocks have at most **seven** vertices, with no restriction on the field support in the latter result.

The technique of changing variables in replicated spin systems has a long history, including [Percus (1975)](https://link.springer.com/article/10.1007/BF01610004). The inequality below concerns a signed insertion. Our argument keeps two binary labels for each transformed spin coordinate and sums one of them before estimating any sign. We do not claim priority for the general method.

## 1. Statement

Let $X$ be a finite connected graph with positive ferromagnetic couplings and let $S$ be an even subset of its vertices. Put
$$
 Z_S(z)=\sum_\sigma \sigma_S
      \exp\left(\sum_{ij}J_{ij}\sigma_i\sigma_j+\sum_j z_j\sigma_j\right),
 \qquad \sigma_S=\prod_{i\in S}\sigma_i,\qquad
 P_S(z)=\frac{Z_S(z)}{Z_S(0)} .
$$
A missing subscript means $S=\varnothing$. The high-temperature expansion gives $Z_S(0)>0$. The spin product need not define a positive measure. Its moments and cumulants are defined by derivatives at zero of $P_S$ and $\log P_S$, respectively.

**Theorem 1.** For independent field variables $x_j,y_j$ set
$$
 z=(1+i)x+(1-i)y,\qquad z^*=(1-i)x+(1+i)y .
$$
Then
$$
                 P_S(z)P_S(z^*)-P(z)P(z^*)\succeq0                 \tag{1}
$$
coefficientwise in $x,y$. In fact after multiplication by $Z_S(0)^2 Z(0)^2$ the difference has nonnegative coefficients jointly in the fields and the ordinary edge couplings $J_e$. The latter form holds without connectivity or positivity assumptions on the constant terms, as an unnormalized series identity.

In particular, for real vectors $h,k$ satisfying $h_j\ge |k_j|$ at each vertex,
$$
                  |P_S(h+i k)|\ge |P(h+i k)|.
$$
Take $x=(h+k)/2$ and $y=(h-k)/2$ and use absolute convergence.

**Corollary 2.** For any four vertices, repetitions allowed,
$$
              -\kappa_4^S(j_1,j_2,j_3,j_4)
                    \ \ge\ -\kappa_4(j_1,j_2,j_3,j_4).             \tag{2}
$$
Indeed take $y=0$ in (1). The constant terms are one in each product. The odd parts vanish by spin reversal and the quadratic terms cancel because $(1+i)^2+(1-i)^2=0$. The coefficient comparison of degree four thus holds also after taking the logarithm of each product separately. Since $(1+i)^4+(1-i)^4=-8$, differentiation in the four labelled positions gives (2).

For the ordinary zero-field model the sign of the fourth cumulant is classical. For context on signed cumulants of the ordinary model and their dependence on the couplings, see [Camia, Jiang and Newman](https://arxiv.org/abs/2207.12247) and their [corrected argument](https://arxiv.org/pdf/2611.09151). We prove (2) directly below through (1).

## 2. The character sum

Let $L$ be a finite vector space over the two-element field. Let $B:L\times L\to\{1,-1\}$ be multiplicative in each argument with respect to addition. Suppose $q:L\to\{1,-1\}$ satisfies
$$
              q(a+x)=q(a)q(x)B(a,x).
$$
Then
$$
                 \sum_{x\in L}\sum_{y\in L}q(x)B(x,y)\ge0 .         \tag{3}
$$
Indeed translating $y$ kills each row for which $B(x,\cdot)$ is nonconstant. On the remaining rows, either every $q(x)=1$, or some $a$ with $B(a,\cdot)=1$ has $q(a)=-1$. In this last case translating $x$ by $a$ negates the whole sum.

## 3. Proof of the coefficient inequality

Use four copies with spins $a,b,c,d$ at each site. Include the product $a_S b_S$ of the insertions in the first two copies. A derivative in one of the field variables at a vertex has a sign label $\epsilon=1$ for $x$ and $\epsilon=-1$ for $y$. The unnormalized difference of the two products in (1), after taking a list of derivatives at zero, is the sum with the insertion $a_S b_S$ and the extra factor
$$
 \prod_{\ell=1}^m \big[(a+b)+i\epsilon_\ell(a-b)\big]_{j_\ell}
   -\prod_{\ell=1}^m \big[(c+d)+i\epsilon_\ell(c-d)\big]_{j_\ell} . \tag{4}
$$
The interaction is the same on each copy. Positions in the list are labelled separately even if they specify the same site and variable.

At every site use the orthogonal change of variables
$$
 (s,t,u,v)=\tfrac12(a+b+c+d,\ a+b-c-d,\ a-b+c-d,\ -a+b+c-d).
$$
By direct enumeration the sixteen states become two disjoint types.

* Eight axis states have one component equal to $2$ or $-2$ and the rest zero. The value of $ab$ is $1$ for axes $s,t$ and $-1$ for axes $u,v$.
* Eight sign states have all four coordinates in $\{1,-1\}$ with product $1$. Here $ab=st$.

Label $s,t,u,v$ in order by $(g,h)=00,01,10,11$. The first type of factor in (4) is $s+t+i\epsilon(u-v)$, the second $s-t+i\epsilon(u+v)$. The first has coefficient $(i\epsilon)^g(-1)^{gh}$ at a chosen coordinate. The second has the additional factor $(-1)^h$. Thus only assignments with $\sum_\ell h_\ell$ odd survive, and the subtraction contributes a factor two.

Fix the multiplicity of each edge in the exponential expansion. Orthogonality writes each replicated interaction as the scalar product of the four new coordinates at the two endpoints. Distinguish the copies of every edge in its power and expand each scalar product by choosing one label shared by its two ends. Also choose one label for each derivative position in (4). The factorial weights are positive. Fix the type of state at every vertex, and sum the signs of the allowed states there.

* At an axis site introduce a label for its axis, even if no edge or mark is incident. Every incident label, counting edge copies and derivative positions, must equal this label. The incidence count must be even, by summing the two signs of the axis. The magnitudes give a positive power of two. If the vertex lies in $S$, retain the multiplier $(-1)^{g_{\rm axis}}$.
* At a sign site the product of coordinates summed over the eight states vanishes unless the four multiplicities have the same parity, in which case the sum is eight. Include an extra $s$ and $t$ in this test at vertices in $S$. Equivalently the incidence count must be even and the incident labels satisfy
$$
               \sum g=0,\qquad \sum h=\mathbf1_{\{j\in S\}}
                         \quad\text{in }\mathbb F_2 .              \tag{5}
$$
Indeed the extra coordinates have labels $00,01$. With even total count the two parity equations after including them say exactly that all four parities agree.

Drop assignments of site types with an odd incidence count. The $g$ variables now range over a homogeneous binary solution space $L$. The total of $g$ at the marks is even, since at every vertex its local sum is zero and each edge is counted twice. Include this redundant homogeneous equation in the system for $g$. The $h$ variables satisfy the very same linear system, with right sides changed as in (5) and with the total at the marks odd. Thus they range either over the empty set or over $h_0+L$ for one fixed solution $h_0$.

Let $g_\ell$ denote the $g$ at mark $\ell$, and write $|g_M|$ for their ordinary integer sum. For $g,k\in L$ put
$$
\begin{aligned}
 B(g,k)&=(-1)^{\sum_\ell g_\ell k_\ell},\\
 q(g)&=i^{|g_M|}
          \prod_\ell\epsilon_\ell^{g_\ell}
          (-1)^{\sum_\ell g_\ell (h_0)_\ell}
          (-1)^{\sum_{j\in S\text{ of axis type}}g_{{\rm axis},j}} .
\end{aligned}
$$
The factor $i^{|g_M|}$ is a real sign since $|g_M|$ is even. All other factors in $q$ are characters. The integer identity
$$
       |(g+k)_M|=|g_M|+|k_M|-2\sum_\ell g_\ell k_\ell
$$
for binary addition gives $q(g+k)=q(g)q(k)B(g,k)$. Apart from a fixed positive multiplier the whole contribution is (3), using $h=h_0+k$. The empty affine space contributes zero. This proves positivity for each edge multiplicity and each choice of the vertex types after summing the labels. It proves (1). $\square$

## 4. From four cumulants to five field sites

**Theorem 3.** In the notation of [TwistDescent.md](TwistDescent.md), $t_S(\lambda)\le t_\varnothing(\lambda)$ holds on **every** finite connected graph if the nonnegative nonzero direction has support of size at most five.

**Proof.** Let $W$ be the support and write $a_U,b_U$ for the ordinary and inserted moments of the product on $U$. For a pair $e$ put $d_e=b_e-a_e\ge0$ by the ordinary second Griffiths inequality. In fact every moment $b_U$ used here is nonnegative since it is an ordinary moment on $S\triangle U$ divided by the positive ordinary moment on $S$.

Suppose the ordinary first zero $y$ is in the inserted first region. All $y_j<\pi/2$ by Section 2 of [TwistDescent.md](TwistDescent.md). Put $p_j=\tan y_j$ and $p_U=\prod_{j\in U}p_j$. Divide each partition by its value at zero and by the cosines of the angles. Its value in the inserted case becomes
$$
        R_b(W)=1-\sum_{e\subseteq W,\ |e|=2} b_e p_e
                    +\sum_{U\subseteq W,\ |U|=4} b_U p_U,
$$
and analogously for $R_a$. By assumption $R_b(W)>0=R_a(W)$. For each four-set $U$, (2) gives the upper bound
$$
 b_U-a_U\le
      \sum_{\{e,f\}:\, e\sqcup f=U}(b_e b_f-a_e a_f)
      \le \sum_{(e,f):\,e\sqcup f=U} d_e b_f .
$$
The first sum is over unordered pairings, the second over ordered pairs of pairs. The second inequality drops $-d_e d_f$ for each unordered pairing. Multiplying by $p_U$ and summing,
$$
 R_b(W)-R_a(W)
     \le -\sum_{e\subseteq W,\ |e|=2}
           d_e p_e\left(1-\sum_{f\subseteq W\setminus e,\ |f|=2} b_f p_f\right)
     \le0 .                                                       \tag{6}
$$
In fact the parentheses are $R_b(W\setminus e)>0$ since at most three sites remain and the inserted first region is downward closed. This is a contradiction. $\square$

**Corollary 4.** The first-zero and logarithmic derivative conclusions of [TwistDescent.md, Theorem 1](TwistDescent.md) hold if each block has at most **seven** vertices or has cycle rank at most two. In particular the result for insertions holds on the seven-vertex graph $K_{3,4}$ in arbitrary field directions. The insertion comparison on one graph is different from the covering conjecture for that graph.

Indeed repeat the descent there. A smallest counterexample would be a single block, with at least six independent active vertices by Theorem 3 and the simultaneous split of an active edge. Every active vertex has two distinct inactive neighbours, giving at least eight vertices. The rank bound follows already from the preceding manuscript. The improved block condition may likewise be used for the central graph in Section 6 of that manuscript, extending the recursive half-turn test for double covers.

## 5. Checks and limitations

[FourReplicas.lean](FourReplicas.lean) verifies the finite cancellation argument (3) for an arbitrary list stable under translations, with the multiplicativity and quadratic identities as hypotheses. See the [compiler report](FourReplicas.log) and [kernel replay](FourReplicas.replay).

[FourReplicaChecks.py](FourReplicaChecks.py) enumerates the sixteen transformed states and uses integer spin sums for the coefficient and boundary tests. It verifies 18,600 mixed coefficient inequalities of degrees two through ten, 62,560 fourth cumulant comparisons and 1,200 five-angle boundary instances. See its [output](FourReplicaChecks.log). The calculations are finite cross-checks. The analytic arguments and the reduction to the character sum are not formalized in Lean.

A coefficient inequality for products does not itself imply the same inequality for their logarithms in every degree. The special cancellation of lower degrees above proves the fourth-order statement. We leave higher-order comparisons and unrestricted first-zero inclusion for spin insertions open.
