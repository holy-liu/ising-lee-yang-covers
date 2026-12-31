# Joining unequal rings and removing the five-port hypothesis

*Research manuscript · 30 December 2026 · Preliminary*

We prove a rooted comparison for joining two rings of arbitrary positive lengths with a common two-terminal network. Each ring initially touches an arbitrary exterior graph at one site. We then remove the terminal test from [FivePorts.md](FivePorts.md). In particular the two rooted comparisons hold for every finite cover of a cactus whose cycle permutations have periods at most five, with no restriction on the strength of the ferromagnetic couplings.

## 1. Definitions and results

Use finite graphs with finite nonnegative Ising couplings. Let $D$ be any network with distinct zero-field terminals $l,r$. All copies of $D$ have identical internal fields. A ring of length $n$ uses $n$ copies in series, with the last right end identified with the first left end. Its joints have zero field until identified with vertices of an exterior graph $O$. A ring of length one is a loop. Retain constant energies.

Compare series coefficientwise in either of the following orders.

* For fields $n_v h$ with $n_v$ nonnegative integers, use $\lambda=\tanh h$, $z=\lambda^2=1-w$ and expand at $w=0$.
* For imaginary fields $iy_v$ use $\lambda=i$, $z=-1$ and expand in independent $y_v$ at zero. Allow the prescribed reuse of variables across copies.

Write $g_v=\langle\sigma_v\rangle/\lambda$, $C_{ij}=\langle\sigma_i\sigma_j\rangle$ and $Z$ for the unnormalized partition function.

**Theorem 1 (two contacts).** Fix distinct $u,v$ in $O$. In $X$ attach a length-$p$ ring at $u$ and a length-$q$ ring at $v$. In $Y$ place a length-$p$ chain from $u$ to $v$ and a length-$q$ chain back from $v$ to $u$. The chains have no other contacts with $O$. For every $p,q\ge1$,
$$
               Z_X/Z_Y\succeq1,\qquad
               g_{Y,x}\succeq g_{X,x}\quad(x\in O).                \tag{1}
$$
The same conclusions hold when the second ring is free in $X$ and the combined ring touches $O$ only at $u$ in $Y$.

**Theorem 2 (five contacts).** Put five loops at five distinct sites of $O$ in $X$ and connect the five sites cyclically by five copies of $D$ in $Y$. Then $g_{Y,x}\succeq g_{X,x}$ for all $x\in O$. There is no terminal test.

**Corollary 3.** On any finite cover of a cactus whose individual cycle permutations have all periods at most five, both [Watanabe's Conjectures 12.5 and 12.11](https://arxiv.org/pdf/2612.02542) hold at every lift. This includes every cactus cover of degree at most five. In common field and with positive couplings, the coefficient gap is strictly positive from the first obstruction size onward, with equality in earlier degrees. Here the first obstruction size is the minimum number of vertices of a connected subgraph through the base mark which admits no section through the lifted mark. Use infinity if no such subgraph exists.

A contact in Theorem 1 is a joint at which an arbitrary exterior graph is attached. Theorem 1 allows unbounded ring lengths with two contacts. It does not by itself give the five separate contacts of Theorem 2.

## 2. Free rings and a single contact

We use the ordinary coefficient facts recorded in [HighField.md, Theorem 1 and Section 3a](HighField.md), [StarGroups.md, Section 2](StarGroups.md) and [W, Theorem 2.10](https://arxiv.org/pdf/2612.02542). The series $g$, the covariance, $1-C_{ij}$ and the coupling derivative of $g$ have nonnegative coefficients. A zero-field identification can be released by decreasing a tying coupling. The partition ratio with the released graph in the numerator has nonnegative coefficients, and magnetizations can only decrease upon release. For normalized moments we always compare with $\lambda$ held fixed. In particular for independent rooted graphs with values $r,t$ we can use
$$
                        1-zrt\succeq0,\qquad (1+zrt)^{-1}\succeq0.
$$
The first is a disagreement factor and the second comes from releasing an identification.

Write $T_{ij}=Z_D(l=i,r=j)$ with signs ordered $+,-$. Put
$$
 \delta=\det T,\qquad t_n=\operatorname{tr}T^n,\qquad
 e_n=(T^n)_{++}-(T^n)_{--},\qquad L=t_1,\qquad
 d=\delta/L^2,\quad F_n=t_n/L^n .
$$
Set $T^0=I$, so $F_0=2$ and $e_0=0$. Write $f_n=e_n/(\lambda t_n)$ for $n\ge1$ and $f_0=0$. All the ratios below have the appropriate cancellation of field units. We have $d\succeq0$ by $4\delta/Z_D^2=\chi_{lr}$, the terminal covariance, and the release $Z_D/L\succeq0$. At the expansion point $0\le d(0)\le1/4$ by positivity of the leading terminal weights and the bound $T_{++}T_{--}\le L^2/4$ there. At high field take the leading weights after removing the common field factor.

Cayley–Hamilton gives $F_{n+1}=F_n-d F_{n-1}$ and $F_1=1$. These polynomials in $d$ have positive constant values at the expansion point, also seen from the traces. In particular
$$
       F_{n-1}/F_n\succeq0,\qquad 1/F_n\succeq0,\qquad
       F_k/F_n\succeq0\quad(0\le k\le n).                           \tag{2}
$$
Start at $F_0/F_1=2$ and successively take $1/(1-d F_{n-1}/F_n)$. The subtracted series has constant coefficient less than one. Products give the other ratios.

The two sequences $t_n,e_n$ satisfy the same second-order recurrence with parameters $L,\delta$. Consequently $e_{n+1}t_n-e_n t_{n+1}=\delta(e_n t_{n-1}-e_{n-1}t_n)$, starting with $2e_1$. Thus
$$
                    f_{n+1}-f_n
             =\frac{2d^n f_1}{F_n F_{n+1}}\succeq0
                 \qquad(n\ge0).                                  \tag{3}
$$
At a single contact $u$ the exterior magnetization with the ring attached is
$$
          \frac{g_{O,x}+C_{O;xu} f_n}{1+z g_{O,u} f_n}.
$$
Replacing $f_p$ by $f_n$ for $n\ge p$ changes this by $f_n-f_p$ times the exterior covariance at $x,u$, divided by both gluing denominators. This proves the one-contact rooted assertion.

Let $B_m$ denote the partition with a length-$m$ ring touching $O$ at $u$, with $B_0=Z_O$. Set $N=p+q$. We claim
$$
                         B_p t_q/B_N\succeq 1 .                    \tag{4}
$$
For $p\le q$ write $k=q-p$. At each sign $i$,
$$
          (T^p)_{ii}t_q-(T^N)_{ii}=\delta^p (T^k)_{-i,-i}.         \tag{5}
$$
This follows from the two-by-two adjugate identity, or by summing (7) below over $j$. The sign on the right is opposite to the exterior spin. Its summed weight without $\delta^p$ is $Z_O t_k(1-zg_{O,u}f_k)/2$, including $k=0$. Hence
$$
    B_p t_q/B_N-1
       =d^p\frac{F_k}{F_N}
            \frac{1-z g_{O,u} f_k}{1+z g_{O,u} f_N}\succeq0 .
$$

For $p>q$, now $k=p-q$, the corresponding right side of (5) is $\delta^q(T^k)_{ii}$ with the **same** sign. Indeed $t_q T^q-T^{2q}=\delta^q I$. It follows that
$$
                  B_p t_q/B_N-1
                   =\frac{d^q}{F_{2q}}\frac{B_k t_{2q}}{B_N}.
$$
Induct on $p$ at fixed $N$. The last ratio has attached length $k<p$ and the same total. This proves (4). Taking the trace in (5) also gives
$$
            \frac{t_p t_q}{t_N}
               =1+d^{\min(p,q)}\frac{F_{|p-q|}}{F_N}\succeq1 .     \tag{6}
$$

## 3. Two contacts

Exchange the two sites if needed so that $p\le q$, and put $k=q-p$. For signs $i$ at $u$ and $j$ at $v$,
$$
  (T^p)_{ii}(T^q)_{jj}-(T^p)_{ij}(T^q)_{ji}
       =\delta^p \mathbf1_{i\ne j}(T^k)_{jj}.                     \tag{7}
$$
For different signs expand $T^q=T^k T^p$. The intermediate sign $i$ cancels and $j$ gives the determinant of $T^p$. For equal signs both sides vanish.

Let $E$ denote $O$ with a length-$k$ ring at $v$, taking $E=O$ when $k=0$. Put $D_{uv}=1-C_{E;uv}$. Equation (7) gives
$$
                   Z_X-Z_Y=\tfrac12\delta^p Z_E D_{uv}.           \tag{8}
$$
Both $\delta^p Z_E/Z_Y$ and $\delta^p Z_E/Z_X$ have nonnegative coefficients. Here are the details, with all single-contact partitions in the following argument taken at $v$.

* Release $u$ from the combined ring in $Y$, leaving $B_N$. For $k>0$ use (4) on $B_k t_{2p}/B_N$ and multiply by $d^p/F_{2p}$. For $k=0$ release $v$ as well, giving $Z_O t_{2p}$, then use $d^p/F_{2p}$.
* Release the $p$-ring in $X$ from $u$, leaving $t_p B_q$. For $k>0$ use $B_k t_p/B_q$ and multiply by $d^p/F_p^2$. For $k=0$ release both rings and use $d^p/F_p^2$.

Equation (8) proves the partition assertion. For a mark $x\in O$, insert $\sigma_x/\lambda$ on both sides before summing. The normalized marked disagreement in $E$ is $g_{E,x}D_{uv}-L_x$, where $L_x=\partial_{J_{uv}}g_{E,x}$ uses an extra edge at zero coupling. Subtract the two resulting normalized magnetizations to get
$$
            g_{Y,x}-g_{X,x}
   =\frac{\delta^p Z_E}{2Z_X}
       \left[L_x+D_{uv}(g_{Y,x}-g_{E,x})\right].                  \tag{9}
$$
Release $u$ in $Y$, then use (3) at $v$ to shorten the remaining ring to length $k$. This proves $g_{Y,x}\succeq g_{E,x}$. Every factor in (9) has the required sign. This completes Theorem 1. $\square$

## 4. The missing factor for five contacts

Use the notation of [FivePorts.md, Section 2](FivePorts.md),
$$
            a=T_{++}T_{--},\quad b=T_{+-}T_{-+},\quad K=a+3b .
$$
The key sign is
$$
             \boxed{\quad
             \frac{LK}{t_3}
                =1-\frac{z}{2} f_2(f_1+f_3)\succeq0 .
             \quad}                                               \tag{10}
$$
Indeed $K/L^2=1-3d-z f_1^2$, $F_2=1-2d$, $F_3=1-3d$ and
$f_2=f_1/F_2$, $f_3=f_1(1-d)/F_3$. This gives (10). Each of $1-z f_2 f_1$ and $1-z f_2 f_3$ is a disagreement factor on two independent rings. Thus the factor on the left is nonnegative in both orders. We do not infer the same sign for $K/Z_D^2$.

We give the full bookkeeping for Theorem 2. In the paired-core expansion of [FourPorts.md, Section 3](FourPorts.md) retain the occupied difference-spin component $U$ of the mark. Denote by $r$ the number of the five ports in $U$. Only odd total parity on the selected ports contributes. The cancellations for $r=0,5$ and the reductions for $r=1,2$ in [FivePorts.md, Section 2.1](FivePorts.md) are unconditional. In particular separated selections use the two-arm inequality there.

For $r=3,4$ the reductions in equations (7) and (8) of that note leave loops on all surviving ports, and exactly one spin insertion at a surviving port $i$. The scalar multiplying the marked term is, up to a positive constant,
$$
                    \delta\, a^{r-2} Q,\qquad Q\in\{K,\delta\}.    \tag{11}
$$
This includes splitting a sum of two marks into its two summands. The $\delta$ case already follows from the nonnegative series $a/L^2,\delta/L^2$ and the original all-loop ratio. Indeed $a/Z_D^2$ has the two-replica sign in [FourPorts.md, Section 2](FourPorts.md), and $Z_D/L$ is a release. We explain the $K$ case.

Write $O'=O-U$, and let $X'$ be $O'$ with loops at the surviving ports. There is an unmarked factor $Z_{X'}$ on the $X$ side. Let $B$ be $X'$ with the loop at the marked port $i$ removed. Thus $B$ is $O'$ with a single loop at a second surviving port $j$ for $r=3$, and just $O'$ for $r=4$. The marked factor on the other side is
$$
        Z_{X'}g_{X',i}=\tfrac12 L Z_B\,(g_{B,i}+f_1).              \tag{12}
$$
This follows by summing the two values of the spin at $i$. We have kept the remaining loop, if present, inside $B$.

Divide the product of (11), (12) and $Z_{X'}$ by the original $Z_X Z_Y$. After using (10), the factors, apart from positive constants, are precisely
$$
  d\left(\frac a{L^2}\right)^{r-2}
      \frac{L K}{t_3}\,(g_{B,i}+f_1)
      \cdot\frac{L^r Z_{X'}}{Z_X}
      \cdot\frac{L^{r-2} t_3 Z_B}{Z_Y}.                           \tag{13}
$$
To check the powers, $L^r L^{r-2}=L^{2(r-1)}$ cancels the denominators of $d(a/L^2)^{r-2}$. The remaining numerator is $LK$ as in (12).

On the $X$ side release all selected loops from the core as free length-one rings, and delete $U$ from the core. On the $Y$ side proceed as follows.

* If $r=3$, keep only the contact at $j$ and delete $U$ from the core. Split the five-ring into a length-one ring at $j$ and a free four-ring by (4). Split the latter into lengths one and three by (6). This gives $L t_3 Z_B$.
* If $r=4$, release the entire five-ring from the core and delete $U$. Use (6) twice to split it into lengths one, one and three. This gives $L^2 t_3 Z_B$.

Every split has nonnegative partition ratio. The two core deletions in (13) are taken together. In the high-field expansion each side loses the field units of $U$ once, so their product contributes $(w/4)^{\sum_{v\in U} n_v}$ in addition to positive constants and the normalized cutting ratios. In the angular expansion the deleted isolated spins contribute secant factors. No internal field of a copy of $D$ is lost. Thus (13) has the required sign. This finishes Theorem 2. $\square$

**Proof of Corollary 3.** Root the block tree at the base mark. Starting with the outermost blocks, undo one permutation cycle at a time. Split the entrance to the base cycle into two terminals, including its straightened descendants in $D$. The rest is the exterior. The rooted comparison for lengths two through four is [FourPorts.md, Theorem 1](FourPorts.md), and length five is Theorem 2. The process ends with independent copies of the base. The proof of the common-field threshold in [FourPorts.md, Section 6](FourPorts.md) uses a component selecting just one port for the positive contribution, unchanged here. The earlier coefficients vanish by [Kazeshima's first-discrepancy formula](https://github.com/Kazeshima/solved-problems/tree/77e1c03e8180e4c69050f449edc698a1ba57ed3e/problems/ising-cover-responses). $\square$

## 5. Checks and limits

[RingSplitting.lean](RingSplitting.lean) imports [FourPorts.lean](FourPorts.lean). It checks the matrix identities, the fixed-total sign induction under its explicit hypotheses, the marked subtraction, the cleared identity (10) and the two-spin algebra of (12). See the [compiler log](RingSplitting.log) and [kernel replay](RingSplitting.replay). The expansion of the Ising model and the full graph theorems are not formalized.

[RingSplittingCheck.py](RingSplittingCheck.py) independently compares spin sums for 39 ordered length pairs on four networks. It checks 1,248 rooted high-field comparisons through degree 18. It also checks 3,140 mixed angular derivatives through degree five on a two-contact example and a five-contact example. See the [output](RingSplittingCheck.log).

The six-port negative individual term in [FivePorts.md, Section 3](FivePorts.md) remains an obstruction to using exactly the same termwise proof for all lengths. It is not a counterexample to the rooted comparison.

[W] Y. Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.
