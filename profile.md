# The correction on observation sets and its large-argument expansion

We combine the statements [on the incoming slice](linear.md) and [through the catastrophe](composite.md). The correction in [the discrepancy](rate.md) is a single analytic function. For the fixed saturable pulses and every compact subset of $\operatorname{Re}\xi>p_{\rm pole}$ we have, uniformly on the specified real observations,
$$
 \boxed{\quad \mathcal D^\epsilon(x,t)
      =\epsilon^{3/5}\Psi(\xi_\epsilon)+o(\epsilon^{3/5}),\qquad
 \Psi(\xi)=-iU(\xi/\kappa,0)
      =\frac{6ic\mu\mathfrak R}{\sqrt{\beta\kappa^3}}\,
                          \mathcal H(\xi,0) .\quad}                \tag{P1}
$$
The convergent construction for $U$ is (Lin10). We take $\mu,\mathfrak R,\beta$ from [linear.md](linear.md). In this normalization $\mathcal H$ is independent of the pulse. On every closed interior sector $|\arg \xi|\le\pi/2-\theta$ with $0<\theta<\pi/2$,
$$
 \mathcal H(\xi,0)\sim\sum_{j\ge0}d_j\xi^{-7/4-5j/2},
 \qquad d_0=\frac{3\pi}{128\cdot 6^{5/4}}>0.                        \tag{P2}
$$
In particular $\Psi$ has at most isolated zeros. Every fixed observation argument in the half-plane except for this possible discrete set has an error of exact order $\epsilon^{3/5}$. On any compact set disjoint from the zeros the two-sided bounds are uniform. The two limits used here are distinct. Equation (P1) concerns $\epsilon\to0$ on fixed compact sets. Equation (P2) concerns the resulting function at infinity.

## 1. Identification through the final time interval

Choose $a',a,A_1$ as in (C14) and the last part of [extension.md](extension.md), taking $A_1$ larger than the largest scaled earlier time $A=(t_0-t)/d$ needed on the compact set. Recall $d=\epsilon^{4/5}$, $\delta=\epsilon^{2/5}$ and $X_r=x/d$. At $A=A_1$ consider
$$
      \frac{p^\epsilon(dX_r,t_0-dA_1)-\delta f(sA_1-iX_r)}
           {\delta^{3/2}} .
$$
These are locally bounded holomorphic functions on compact subsets of $|\operatorname{Im} X_r|<sA_1+a$ for all sufficiently small $\epsilon$, by (C14) and the analytic choice near positive density. On the nonempty inner strip $|\operatorname{Im} X_r|<sA_1-R_1$ they converge to $U(sA_1-iX_r,0)$ by (Lin1). This limiting function is holomorphic on the larger strip by (Lin10). Montel's theorem on a compact exhaustion and the identity theorem give the same convergence throughout the larger strip.

In the last interval apply the straight characteristic of (X9). The expression $sA-iX_r$ is constant along it. The divided label $p^\epsilon/\delta$ changes by $O(\delta)$, uniformly over the paths to the compact set, by §6 of [composite.md](composite.md). Thus the displayed quotient changes by $O(\sqrt\delta)$. The paths have a uniform interior margin since $a'<a$ and we may choose both arbitrarily close to $-p_{\rm pole}/\kappa$. On the real line the conversion from $-ip^\epsilon$ to $j^\epsilon/u_0+iq(u^\epsilon-u_0)$ costs $O(\delta^2)$. This proves (P1).

## 2. A characteristic integral for the universal function

For clarity, the normalized equation used here is
$$
 \mathcal H_\tau-12(\Omega\mathcal H)_y+\mathcal H_{yyy}
       =\sqrt{\tau}\,\Omega'''(y),\qquad
 \operatorname{Re}(y-6\tau^2)>p_{\rm pole},\qquad \tau\ge0.
$$
It follows from (Lin2) by setting $\tau=\beta\kappa^3 T$, $y=\kappa Z+6\tau^2$ and $U=-6c\mu\mathfrak R\mathcal H/\sqrt{\beta\kappa^3}$. Its uniqueness condition is the vertical bound in (Lin2), in these coordinates.

Put $h(y)=\Omega(y)+\sqrt{y/6}$. In the far right region set
$$
 \zeta=\sqrt y-\sqrt6\,\tau,\qquad
 w_v=\zeta+\sqrt6\,v,\qquad y_v=w_v^2 \quad(v\ge\tau).
$$
Fix $0<\theta'<\pi/4$ and work with $|\arg\zeta|\le\pi/4-\theta'$ and $b=|\zeta|$ sufficiently large. With $W_v=b+v$,
$$
        |w_v|\asymp W_v,\qquad
        \operatorname{Re}(y_v-6v^2)\gtrsim bW_v .
$$
All $y_v$ stay in a closed interior sector of the right half-plane. The vertical estimate in (Lin2), integrated over a disc of radius $c_{\theta'} bW_v$ and used with the mean inequality, implies
$$
                |\mathcal H(y_v,v)|\lesssim b^{-1/2}W_v^{-3}.
                                                                    \tag{P3}
$$
Indeed $(v^2+\operatorname{Re}(y_v-6v^2))^{-5/4}\lesssim W_v^{-5/2}$ and the disc gives a further $(bW_v)^{-1/2}$. The same bounds hold with a slightly smaller angular margin. Cauchy differentiation then costs a factor $C/(bW_v)$ per $y$ derivative at fixed $v$, since the disc changes $\zeta$ by at most a small multiple of $b$. This convention applies also to the bounds below, shrinking sectors finitely many times for any fixed order.

The equation gives, at fixed $\zeta$,
$$
 \mathcal H(y_\tau,\tau)=
 \frac1{w_\tau}\int_\tau^\infty w_v
   \big[\mathcal H_{yyy}-12(h\mathcal H)_y
                          -\sqrt v\,\Omega'''\big](y_v,v)\,dv .     \tag{P4}
$$
Indeed $y_v'=2\sqrt6\,w_v$ supplies the leading transport and $w_v'=\sqrt6$ its divergence factor after multiplication by $w_v$. The terminal value of $w_v\mathcal H$ vanishes by (P3). The integrals converge by the estimates that follow.

## 3. Expansion to all fixed orders

The expansion of $\Omega$ in [orders.md](orders.md) gives homogeneous terms $\Omega_j(y)=a_j y^{(1-5j)/2}$ with $a_0=-1/\sqrt6$. The remainder after $j<J$ is $O(W_v^{1-5J})$, with derivatives of order $k$ costing $O(W_v^{-2k})$ on the sector, by Cauchy estimates. One can also obtain the expansion recursively by inserting the leading term and dividing $\Omega^2-y/6=\Omega''/6$ by $\Omega-\sqrt{y/6}$ at each step. The function $h$ starts at $j=1$.

Write $\mathcal I$ for the integral operator in (P4) including $w_v/w_\tau$ but without the bracket. Put
$$
 \mathcal S_j=\mathcal I(-\sqrt v\,\Omega_j''')\quad(j\ge0),\qquad
 \mathcal B_j H=\mathcal I\left(\mathbf1_{\{j=1\}}H_{yyy}
                              -12(\Omega_j H)_y\right)\quad(j\ge1).
$$
Derivatives are taken at fixed $v$ before evaluation along the characteristic. Define
$$
         H_j=\mathcal S_j+\sum_{k=1}^j\mathcal B_k H_{j-k}.
$$
We justify this expansion explicitly. Call a bound by $C b^{-1/2-5m}W_v^{-3}$ a bound of index $m$. The three derivatives cost $(bW_v)^{-3}$, and the integral with weight $w_v/w_\tau$ takes $W_v^{-l}$ to $O(W_\tau^{1-l})$ for $l>2$. Thus the gain for the third derivative term is $b^{-3} W_\tau^{-2}\le b^{-5}$. For the term with $\Omega_j$ it is $b^{-1}W_\tau^{1-5j}\le b^{-5j}$. Hence $\mathcal B_j$ increases the index by $j$. For $\mathcal S_j$ we have $O(W_\tau^{-7/2-5j})$, which has index $j$. These same estimates hold for the respective remainders with $j$ the first omitted index.

The integrals define holomorphic functions in the spatial variable by local uniform convergence. These estimates apply recursively with finitely many nested sector margins, so $H_j$ has index $j$. By (P3) the error before taking any terms has index zero. If $\mathcal H-\sum_{j<J}H_j$ has index $J$, substitution in (P4) gives the next error of index $J+1$. Indeed the full operator on the error gains one index by $h=O(W_v^{-4})$, and expanding the operators on the finite sum through total index $J$ gives exactly the defining recursion.

Under $(\zeta,\tau)\mapsto(\lambda\zeta,\lambda\tau)$ with real $\lambda>0$, $y$ has degree two, $\mathcal S_j$ has degree $-7/2-5j$ and $\mathcal B_j$ lowers degree by $5j$. Thus by homogeneity and holomorphy $H_j(\xi,0)=d_j\xi^{-7/4-5j/2}$ with $d_j=H_j(1,0)$, using the homogeneous integrals themselves at unit argument. Convergence of those integrals at unit argument also follows by rescaling from large positive arguments. At $\tau=0$ the index-$J$ error is $O(|\xi|^{-7/4-5J/2})$. Finally
$$
 d_0=\frac{3}{8\sqrt6}\int_0^\infty
                      \frac{\sqrt v}{(1+\sqrt6\,v)^4}\,dv
     =\frac{3}{8\cdot6^{5/4}}B(3/2,5/2)
     =\frac{3\pi}{128\cdot6^{5/4}}.
$$
This proves (P2). As a check on the two derivations, substitution of $c=q\kappa^2/\Lambda$, $\kappa^5=\Lambda^2r/(3q^2)$ and $\gamma=L/(4s)$ gives
$$
       \frac{6c\mu\mathfrak R}{\sqrt{\beta\kappa^3}}\,
                d_0(\kappa s)^{-7/4}=C_{\rm sat}
$$
exactly as in [the independent central-ray calculation](rate.md).
