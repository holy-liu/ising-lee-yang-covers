# A ferromagnetic covariance bound with two fixed spins

*29 December 2026 · Analytic proof · Preliminary*

We show that the **total covariance** from a specified pair of spins to two colour classes is at least the covariance in a three-spin comparison graph. We require prescribed totals at just the two specified spins. The number of vertices, the incidences elsewhere and the individual couplings are immaterial. [Rooted.md](Rooted.md) uses the bound to compare all rooted signed Ursell coefficients for finite covers of simple four-vertex graphs.

## 1. Statement

Consider any finite spin system with zero external fields and weight proportional to $\exp(\sum_{uv}J_{uv}\sigma_u\sigma_v)$, with spins $\pm1$ and finite $J_{uv}\ge0$. Combine parallel edges by summation, and disregard loops. Partition the vertices into three types $i,j,k$. Write $S_p$ for the sum of all spins of type $p$. Fix a spin $x$ of type $i$ and a spin $z$ of type $j$. The following are the only constraints on the edges.

* At $x$ all neighbours have type $j$ or $k$, with total couplings $A,B$ respectively.
* At $z$ all neighbours have type $i$ or $k$, with total couplings $A,D$ respectively.

Let $\Delta$ have one spin of each type, with $J_{ij}=A$, $J_{ik}=B$, $J_{jk}=D$. Write $C(x,z)=\mathbb E[\sigma_x\sigma_z]$ and $\Gamma(xz;U)=\operatorname{Cov}(\sigma_x\sigma_z,U)$.

**Theorem 1.** For every $p,q\in\{i,j,k\}$,
$$
 C(x,z)\le C_\Delta(i,j),\qquad
 \Gamma(xz;S_p S_q)\ \ge\ \Gamma_\Delta(ij;\sigma_p\sigma_q).
 \tag{1}
$$
In particular (1) applies to arbitrary finite covers of a three-vertex multigraph. The chosen spins need not be joined. Even for disconnected systems the products on the left include pairs of marks in different components.

We use the zero-field Griffiths inequalities, in particular that any two spin monomials have nonnegative covariance. We use no assumption about the truth of a covering conjecture.

## 2. Extremizing the exterior

Put
$$
 f(u,v)=\tfrac12\log\frac{\cosh(u+v)}{\cosh(u-v)},\qquad
 a(u,v)=\frac{\sinh(2u)}{\cosh(2u)+\cosh(2v)},\qquad b(u,v)=a(v,u).
$$
A spin coupled only to $x,z$ with weights $u,v$ induces coupling $f(u,v)$ and has conditional mean $a(u,v)\sigma_x+b(u,v)\sigma_z$. This follows by summing its two possible values. All three functions are nonnegative for $u,v\ge0$.

Write $s=J_{xz}$ (zero if absent), $T=A-s$. Wiring together all spins outside $\{x,z\}$ increases $C(x,z)$ weakly by Griffiths monotonicity. This gives
$$
 C(x,z)\le \tanh(s+f(B+T,D+T))\le \tanh(s+T+f(B,D))=C_\Delta(i,j)
$$
because $\frac{d}{dt} f(B+t,D+t)=\tanh(B+D+2t)\le1$. An empty exterior gives the same bound directly. For $p=q$ the base covariance is zero. For $\{p,q\}=\{i,j\}$ keep only the summand from $x,z$ to obtain the lower bound $1-C(x,z)^2\ge1-C_\Delta(i,j)^2$. It remains to prove the case $i,k$, since $j,k$ follows by swapping the two fixed spins.

For this case, successively delete or contract every edge not incident with $x,z$, each time choosing the endpoint giving the smaller covariance. This can only lower $\Gamma(xz;S_iS_k)$. Indeed, conditioning on the product of the two spins on the edge, the covariance is affine in the probability $p$ of agreement plus $p(1-p)\Delta_1\Delta_2$, where $\Delta_1,\Delta_2$ are differences of the conditional means of the two observables. These differences are nonnegative by Griffiths, and the two conditional distributions do not depend on the strength of this edge. Hence the minimum is attained with the edge deleted or the endpoints identified. After identifications keep the original multiplicities in $S_i,S_k$.

The remaining vertices outside $x,z$ are now conditionally independent given $x,z$. Call them hubs. For hub $\ell$ let $u_\ell,v_\ell$ be its couplings to $x,z$, respectively, and use subscripts $\ell$ for $a,b,f$ evaluated there. In this reduced system put
$$
 C_*=\tanh\left(s+\sum_\ell f_\ell\right).
$$
Let $L$ consist of all hubs containing at least one original $k$-spin. Let $R$ consist of all other hubs. Every hub $h\in R$ with $v_h>0$ contains an original $i$-spin, since it contains an original neighbour of $z$ of type different from $k$.

In the covariance expansion retain one term $x,\ell$ for every $\ell\in L$, and one term $h,\ell$ for $h\in R$ with $v_h>0$ and $\ell\in L$. These terms are distinct. Upon division by $1-C_*^2$, their values are $b_\ell$ and $a_h b_\ell+b_h a_\ell$, respectively, by the conditional means and independence. Hubs with $v_h=0$ have $b_h=0$. Dropping nonnegative terms gives
$$
 \Gamma(xz;S_i S_k)\ge
 (1-C_*^2)\left[\sum_{\ell\in L} b_\ell+
          \left(\sum_{\ell\in L}a_\ell\right)\left(\sum_{h\in R}b_h\right)\right].
 \tag{2}
$$

The function $f$ is superadditive for componentwise addition of nonnegative pairs. Indeed, identifying two hubs increases the two-spin correlation by Griffiths, and $\tanh$ is strictly increasing. The functions $a,b$ are subadditive. To see this use
$$
 2a(u,v)=\tanh(u+v)+\tanh(u-v),\quad
 \tanh p+\tanh q-\tanh(p+q)=\tanh p\tanh q\tanh(p+q).
$$
The absolute value of the last product with $p=u-v,q=u'-v'$ is at most the corresponding product with $p=u+v,q=u'+v'$. This proves the assertion for $a$, and interchanging the coordinates proves it for $b$.

We may therefore sum the coupling vectors in $L$ and in $R$ separately in (2) to get a lower bound. The sums are $(u,v)=(B+t,D+d)$ and $(w,h)$, where
$$
 t+w=d+h=T,\qquad t,w,d,h\ge0 .
$$
In fact every edge from a fixed spin to a $k$-spin lands in $L$. A sum over an empty group gives $(0,0)$. The remaining scalar inequality is
$$
 \frac{b(u,v)+a(u,v)b(w,h)}{\cosh^2(s+f(u,v)+f(w,h))}
 \ \ge\ \frac{b(B,D)}{\cosh^2(s+T+f(B,D))}.
 \tag{3}
$$
The right side equals the required triangle covariance by conditioning on $i,j$. Superadditivity and the derivative bound above give $f(u,v)+f(w,h)\le T+f(B,D)$. Thus the ratio of the right denominator to the left denominator is increasing weakly in $s\ge0$, by the monotonicity of $\tanh$. It suffices to prove (3) at $s=0$.

## 3. A scalar inequality with a short certificate

At $s=0$, (3) becomes
$$
 \frac{\sinh(2v)(\cosh(2w)+\cosh(2h))+\sinh(2u)\sinh(2h)}
 {[\cosh(u+v)\cosh(w+h)+\cosh(u-v)\cosh(w-h)]^2}
 \ge
 \frac{2\sinh(2D)}
 {[e^T\cosh(B+D)+e^{-T}\cosh(B-D)]^2}.
 \tag{4}
$$
This uses $2\cosh(u+v)\cosh(u-v)=\cosh(2u)+\cosh(2v)$.

In this section only, write
$$
 x=e^{-2B},\quad y=e^{-2D},\quad a=e^{-2t},\quad b=e^{-2d},
 \quad c=e^{-2w},\quad r=e^{-2h}.
$$
These numbers lie in $(0,1]$ and $ac=br=e^{-2T}$. Put $X=xa$, $Y=yb$, $V=xy$, and
$$
 P=1+cX+rY+V,\qquad Q=(1+XY)(1+cr)+(X+Y)(c+r).
$$
In (4) the two brackets are $e^{B+D+2T}Q/4$ and $e^{B+D+T}P/2$. Multiplying the left numerator by $4ye^{-2T}$ gives the bracket on the right in the following equivalent inequality:
$$
 (1-y^2)Q^2\le P^2\left[(1-Y^2)(1+rc)(1+r/c)
                  +(1-X^2)\frac YX(1-r^2)\right].
 \tag{5}
$$

We have $V\ge XY$ and $rV\ge cXY$ since $abc=b^2r\le r$. The following identities consequently have nonnegative right sides:
$$
\begin{aligned}
 2P-Q&=2(V-XY)+(1-cr)(1-X)(1-Y)\\
 &\hspace{8mm}+(1+c)(1-r)X+(1-c)(1+r)Y,\\
 (1+X)P-4cX&=(1-c)(1+X)+c(1-X)^2+(1+X)(rY+V),\\
 Y(1-X)c(1-r^2)-[Q-(1+r)P]
 &=r(1-c)(1-X)(1+Yr)\\
 &\hspace{8mm}+(1+r)[(1-r)(V-XY)+(rV-cXY)] .
\end{aligned}
$$
Multiplying the last bound by $Q+(1+r)P\le4P$ and using $4cX\le(1+X)P$ gives
$$
 X[Q^2-(1+r)^2P^2]\le (1-X^2)Y(1-r^2)P^2.
$$
Finally $(1+r)^2\le(1+rc)(1+r/c)$ follows from $r(1-c)^2\ge0$, and $0\le1-y^2\le1-Y^2\le1$. This proves (5), then (3) and Theorem 1. $\square$

**Checks.** [Triangle.lean](Triangle.lean) proves (5) after multiplication by $cX$, including all three polynomial certificates, the square comparison, and the implication from $ac=br$ for inputs in $[0,1]$. The proof needs no parameter grid. Independently, [TriangleCertificate.py](TriangleCertificate.py) checks (4) with exact integers by splitting into the two cones $t\le d$ and $d\le t$, shifting the Laurent exponents and substituting $e^{2s_i}=1+z_i$ in the five nonnegative coordinates of each cone. Neither check formalizes the probabilistic reduction.

## 4. Two marked vertices of degree at most two

Consider three row vertices and arbitrary pair interactions between them, with parallel edges allowed. Attach two further vertices $b,c$, each joined to at most two **distinct** rows by one edge per neighbour and with no edge between $b,c$. Allow other unmarked three-row stars, with a single edge to each row. Take any finite cover, and fix $x$ over $i$, $z$ over $j$.

**Corollary.** Writing $H\to G$ for the cover and $S_b,S_c$ for the sums of spins over the indicated fibres, at zero field we have
$$
\operatorname{Cov}_H(\sigma_x\sigma_z,S_bS_c)
\ge \operatorname{Cov}_G(\sigma_i\sigma_j,\sigma_b\sigma_c).
$$

**Proof.** Eliminate the unmarked stars by the zero-field star-triangle identity, then eliminate $b,c$ and their fibres. Each resulting interaction joins distinct row types with matching transported weights. The two conditional means are nonnegative linear combinations of their neighbouring row spins, with coefficients $a,b$ from Section 2 (a missing edge has coupling zero). Each chosen incident edge matches the entire column fibre bijectively to the corresponding row fibre. Hence after summation each conditional mean is the same linear combination of row sums as on the base. The two marks are conditionally independent given all rows. Expanding their product and applying (1) term by term yields the assertion. $\square$

For a degree-three marked vertex the conditional mean generally has a nonzero cubic term. Section 4 does not address that case.
