# Opposite boundary spins on a ferromagnetic path

*Analytic note · 29 December 2026*

Let $R$ be a finite path with distinct endpoints $u,v$. Use ferromagnetic Ising couplings $J_e\ge0$ and fields $n_i h$ for arbitrary nonnegative integers $n_i$. The partition function with the endpoint spins prescribed, retaining all field weights, is denoted by $T_{st}$ for $s,t\in\{+,-\}$. Write $Z_R=\sum_{s,t}T_{st}$, $w=\operatorname{sech}^2h$, and $\succeq$ for coefficientwise comparison at $w=0$.

**Theorem 1.** The product of the two opposite-assignment probabilities satisfies
$$
                \frac{T_{+-}T_{-+}}{Z_R^2}\succeq0. \tag{1}
$$
In the notation of [HighField.md](HighField.md), sixteen times this expression is
$$
  (1-C_{uv})^2-(1-w)(g_u-g_v)^2 .
$$
No ordering of the fields at opposite ends is needed.

## 1. A polynomial inequality

Let $P(w)=\prod_{i=1}^n(1-\rho_i w)$ and $B(w)=\prod_{i=1}^m(1-\alpha_i w)$ with nonincreasing lists of nonnegative real numbers. Suppose $m\le n$ and $\alpha_i\le\rho_i$ for all $i\le m$. Write $\rho=\rho_1>0$. If $j\ge m$ then
$$
        \frac{B(w)-(\rho w)^j B(1/\rho)}{P(w)}\succeq0. \tag{2}
$$
Indeed append zeros to both lists if needed, padding the second to length $j$ and the first to length at least $j$. Telescope the product, replacing the factors $1-\alpha_i w$ by $(\rho-\alpha_i)w$ in order. The difference at step $i$ is
$$
    w^{i-1}\prod_{l<i}(\rho-\alpha_l)\,(1-\rho w)
                        \prod_{l>i}(1-\alpha_l w).
$$
After division by $P$, cancel the first factor $1-\rho w$ of the denominator. Every remaining numerator factor can be paired with the denominator factor of the same index, since $(1-\alpha_l w)/(1-\rho_l w)\succeq1$. Extra reciprocal factors also have nonnegative coefficients. This proves (2). The case $j=0$ is equality. In particular we can use (2) with $B^2,P^2$ and any $j\ge 2m$, by repeating the lists.

## 2. Spectral comparison along subpaths

Use the normalization
$$
 P_R(w)=Z_R/(c_R(2\cosh h)^N),\qquad N=\sum_{i\in R}n_i ,
$$
where $c_R$ gives constant term one, as in [HighField.md, Section 3a](HighField.md). The polynomial has degree at most $\lfloor N/2\rfloor$, by pairing each spin configuration with its global flip. Its reciprocal zeros lie in $[0,1)$ by the Lee–Yang theorem. For every connected subpath $I$ the sorted lists of reciprocal zeros of $P_I$ and $P_R$, padded by zeros, satisfy the coordinatewise comparison in Section 1.

Here are details of the last assertion. First take fields that are one unit at every vertex and grow a graph by adding one leaf with field $h$ and reduced coupling $t=\tanh J$ at $i$. The partition ratio of the larger graph to the smaller, with normalization, is
$$
                   \frac{1+t(1-w)g_i(w)}{1+t}.
$$
By [W, Lemma 12.9 and (12.6)](https://arxiv.org/pdf/2612.02542), $g_i(w)$ is a positive weighted sum of $1/(1-\rho w)$ over the reciprocal zeros, with the possible additional parameter $\rho=0$. For $t>0$ this ratio is decreasing strictly between the poles and is positive at zero. Each distinct positive parameter of nonzero weight gives a simple pole, approached with value $-\infty$ from its left and $+\infty$ from its right. Hence a zero replaces each such pole strictly to its left, counting in order from the origin. Uncancelled old zeros remain, and any extra zeros do not weaken the sorted comparison. The case $t=0$ is immediate.

For positive integer field units, represent a vertex carrying $n_i$ units by a star of $n_i$ ordinary spins with $n_i-1$ leaf couplings tending to infinity. A path enlarged from a subpath, including these auxiliary stars, can still be grown one leaf at a time. Coefficients of the normalized polynomials converge, and so do the sorted reciprocal zeros by continuity of roots, padding with zeros to fix the degrees of the reversed polynomials.

Zero-field vertices cause no difficulty on a path. Suppress every zero-field interior vertex by the series rule $\tanh J_{\rm eff}=\tanh J_1\tanh J_2$, and drop zero-field leaves. Each operation changes the unnormalized partition only by a positive constant. The positive-weight vertices of a subpath still form an interval in the resulting path with the same intervening effective couplings. If there are none its normalized polynomial is one. This proves the asserted ordering, without a claim of coordinatewise ordering for general graph inclusions.

## 3. Proof of Theorem 1

Take two replicas $\sigma,\tau$ with $(\sigma_u,\tau_u)=(+,-)$ and $(\sigma_v,\tau_v)=(-,+)$. Then $T_{+-}T_{-+}$ is their total weight. As in [HighField.md, Section 2](HighField.md), use $p=(\sigma+\tau)/2$, $q=(\sigma-\tau)/2$, and expand only the $q$ interactions in integer powers. Here $q_u=1$ and $q_v=-1$. Every free sign on an occupied vertex requires even degree.

Record the occupied components of the two endpoints, including isolated endpoints. When the components differ, each has even degree at its fixed endpoint by parity. All selected weights are nonnegative. On their complement, an interval $I$ which may be empty, all remaining interactions resum to $Z_I^2$. When the components agree, they span the entire path. Every field contribution cancels, and there can be a sign from the fixed pair. This last term is independent of $h$. Thus, for some real constant $c$ and nonnegative constants $c_I$,
$$
 \frac{T_{+-}T_{-+}}{c_R^2(2\cosh h)^{2N}}
       =B_R(w)=c w^N+\sum_I c_I w^{N-N_I} P_I(w)^2,
       \qquad N_I=\sum_{i\in I}n_i. \tag{3}
$$
The constants absorb all powers of four and all normalization factors. Edges crossing the recorded components contribute one, because $p=0$ inside and the crossing $q$ multiplicity is zero.

For every real $w\ge1$, write $h=i\theta$ with $0\le\theta<\pi/2$ and $w=\sec^2\theta$. Global spin reversal gives $T_{-+}=\overline{T_{+-}}$. Consequently $B_R(w)\ge0$ on that interval, including at every finite zero of $P_R$.

If $P_R$ is nonconstant let $\rho$ be its largest reciprocal zero. Apply (2) with denominator $P_R^2$, numerator polynomial $P_I^2$ and $j=N_I$, which is at least $2\deg P_I$. Multiply by $c_I w^{N-N_I}$ and sum. Equation (3) gives
$$
 \frac{B_R(w)}{P_R(w)^2}
     \succeq \frac{(\rho w)^N B_R(1/\rho)}{P_R(w)^2}
     \succeq0 .
$$
The term with the possibly signed $c$ cancels in the first comparison. This proves (1). If $P_R=1$, all $P_I=1$ by the sorted comparison. Only the coefficient at degree $N$ of (3) could have a negative sign. Nonnegativity on $[1,\infty)$ excludes this. $\square$

## 4. A two-terminal consequence

Let $\Delta_T=T_{++}T_{--}-T_{+-}T_{-+}$ and $H_T=2(T_{++}T_{--}+T_{+-}T_{-+})$. Then
$$
       (H_T-2\Delta_T)/Z_R^2=4T_{+-}T_{-+}/Z_R^2\succeq0.
$$
The proof uses that an occupied component joining the two endpoints fills the entire graph, together with the sorted comparison for intervals. The argument makes no assertion for arbitrary two-terminal networks.

[Two marked spins on a lifted cycle](CycleSpins.md) uses this result to compare a two-point function at arbitrary lifts with its value in the base. [PoleCheck.py](PoleCheck.py) includes 270 exact path checks through degree 24, also allowing zero-field vertices. See the [log](PoleCheck.log).

[W] Yusuke Watanabe, [*A Covering Conjecture for the First Lee–Yang Zero of the Ferromagnetic Ising Model*](https://arxiv.org/pdf/2612.02542), arXiv:2612.02542, v1.

