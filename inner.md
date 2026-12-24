# The critical profile sufficiently far on the incoming side

For the data of [datum.md](datum.md) with the choices of [strip.md](strip.md), there exists a finite $R_*>0$ such that the proposed limit of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) holds on **every compact subset of $\operatorname{Re}\xi>R_*$**. This time the argument of the tritronquée stays fixed as $\epsilon\to0$. The half-plane is contained in the stated pole-free sector. The proof does not cover the point $\xi=0$.

We use physical coordinates and constants from [outer.md](outer.md). In this note write $L=L(u_0)=\Lambda/(4V'_0)$, so $4sL=\Lambda/q$. Define
$$
 \delta=\epsilon^{2/5},\quad
 Y(t)=M y(\lambda t/M),\qquad
 T=(t_0-t)/\delta,\qquad Z=(Y(t)-ix)/\delta^2 .                    \tag{I1}
$$
This $Y$ is a positive strip height in physical position. The $T$ coordinate resolves a longer time scale than the one in the question. We will follow the lower edge $x=-iY(t)$ first at fixed $T>0$, then take the result to the real observation points at $T$ of order $\delta$.

Use the labels $p,m$ of (O3) for the dispersionless fields. Evaluate those same label functions on the actual density and velocity to get $p^\epsilon,m^\epsilon$. We specify the analytic continuation used below. On the lower characteristic, $p=0$, $m=m_b(t)>0$ at late times and
$$
       b_+(0,m_b)=-iY'(t),\qquad
       m_b^2=2(t_0-t)/a+O((t_0-t)^{3/2}),\qquad a=1/(2sr).
$$
These are (S1), reflection and (O4). We use $b_\pm=v\pm iS(u)$ as functions of the two labels.

## 1. Estimates for the exact labels

Here are consequences of the strip estimate in [edge.md](edge.md) in the units needed here. There are constants $R_0,A_0>0$ such that for every fixed $R>R_0$, the following bounds apply at late times $t_0-t=\delta T$ whenever
$$
        T\ge A_0 R\delta,\qquad
        |\operatorname{Im}x|\le Y(t)-R\delta^2 .
$$
We work near the terminal point, restricting $|\operatorname{Re}x|$ to a fixed small interval. On any such horizontal line, set $d_0=\delta(T^2+R)^{1/2}$. For either label difference $e^\epsilon=p^\epsilon-p$ or $m^\epsilon-m$ we have
$$
 \|e^\epsilon\|_\infty\le C\delta^5 d_0^{-4},\qquad
 \|e^\epsilon\|_{L^2(d\operatorname{Re}x)}\le C\delta^5 d_0^{-3}.
                                                                    \tag{I2}
$$
Constants are uniform for all sufficiently large $R$ in taking the limit at each fixed $R$. We detail the translation of the estimate because the second bound will determine the class in which the limiting evolution is unique.

Choose the gap $\Delta$ in [edge.md](edge.md) a fixed positive multiple of $R\delta^2$, with the multiple small enough that the strip deficit in physical units is below $R\delta^2/2$. Increase $A_0,R_0$ accordingly. Then the length parameter $(\rho^2+\Delta)^{1/2}$ there is comparable to $d_0$ and $|\nu|d_0^{-5/2}$ is small, where $\nu=\epsilon/(\lambda M)$. Use a fixed sufficiently high odd truncation and take at least three spatial orders in the strip norm. By (B1), the even corrections to $a,w$ of (W2) have the stated bounds. For the $L^2$ estimate use
$$
   \int_{\mathbb R}(d_0^2+|x'|)^{-k}\,dx'\le C_k d_0^{2-2k}
                        \quad(k>1)
$$
locally with the uniform regular and tail bounds elsewhere. Each further even order costs a factor bounded by a constant times $\delta^5 d_0^{-5}$, small at large $R$. The remainder from [edge.md](edge.md) obeys both bounds too, by its scaled norm and one-dimensional Sobolev embedding. One further derivative in all these bounds costs $C d_0^{-2}$. For the odd amplitude $b$ the leading term is $O(\epsilon d_0^{-1})$ in supremum, and its derivative is $O(\epsilon d_0^{-3})$ in supremum and $O(\epsilon d_0^{-2})$ in $L^2$. The leading term itself has local $L^2$ cost at most $C\epsilon(1+|\log d_0|)^{1/2}$. The higher odd terms satisfy these bounds by (B1), in addition to the stated separate remainder bound. Bounds on intermediate lines follow from the two boundaries by Fourier weights for the remainder.

Continue the observables by the polynomial expressions (W7) and form the velocity as their ratio. The background density is bounded away from zero in this neighborhood, and the estimates give a small uniform perturbation. Thus the ratio and the label functions have their unambiguous analytic branches from the real slice. The odd terms enter the density through $b^2$ and the velocity correction through $\nu(a b_X-b a_X)/(a^2+b^2)$. The preceding bounds put these combinations within (I2), since $\epsilon^2=\delta^5$ and $\epsilon d_0^{-2}$ is bounded. This proves (I2). The fields are analytic in space on the interior strip with the necessary time derivatives from (W2). For example on smaller open strips Fourier truncation gives continuity as in [outer.md, §1](outer.md), then (W2) gives the derivatives. Uniqueness on the real slice identifies the same observable functions wherever these constructions overlap. In particular analytic continuations of the exact Madelung equations hold locally with the $G$ of (O5).

## 2. A limit at fixed positive $T$

Write $P^\delta(Z,T)=p^\epsilon(x,t)/\delta$ with (I1). Work first on arbitrary compact subsets of $T>0,\ \operatorname{Re} Z>R_0$, increasing $R_0$ by a constant factor if needed. On such sets,
$$
  p/\delta\longrightarrow P_0(Z,T)=
               \sqrt{2rZ+r^2L^2 T^2}-rLT,\qquad
  m=m_b+O(\delta^{3/2}).                                           \tag{I3}
$$
Indeed the lower row in position, $x=-iY+i\delta^2 Z$, has $|D|\asymp\delta$ and $|E|\asymp\sqrt\delta$ by (U2), with constants depending on the compact set. Integrate the exact spatial derivatives from the edge along the straight segment to get $p=O(\delta)$ and the bound on $m$. At fixed time $dx/dp=2iSD$ and (O4) gives $D=ap+\Gamma_0\delta T+O(\delta^{3/2})$ along that segment. Integration gives
$$
       Z=\frac{(p/\delta)^2}{2r}+LT(p/\delta)+O(\delta^{1/2}).
$$
The root tending to zero at $Z=0$ is selected by continuation, since the two roots stay separated on the segments for $T$ bounded away from zero. This proves (I3).

We need the stronger estimate
$$
                    (m^\epsilon-m)/\delta\longrightarrow0           \tag{I4}
$$
on the same compact sets. The opposite characteristic runs strictly into the strip **backwards** from these positions. To see the quantitative effect, fix any large $B$ and follow the background $b_-$ characteristic backwards in physical time by $B\delta^2$. It stays in the lower half for all small $\delta$ since $Y\asymp\delta$ and $\operatorname{Im} b_-\to-s$. The deficit from the lower boundary increases at rate tending uniformly to $2s$. The endpoint therefore has deficit at least $sB\delta^2$. The initial point and this whole short path have complex neighborhoods of radius $c\delta^2$ within the region of (I2), for a smaller fixed $R$.

On those neighborhoods both perturbed labels vary by $O_B(\delta)$ by (I2)–(I3), and so do the density and velocity. Thus $|\partial_x^k u^\epsilon|\le C_B\delta^{1-2k}$ for $1\le k\le3$ by Cauchy's estimate, and the first label derivatives cost $O_B(\delta^{-1})$. In particular $\epsilon^2 G[u^\epsilon]=O_B(1)$. The equation along the background minus characteristic for $m^\epsilon-m$ has this bounded forcing plus the difference of the two speeds times $\partial_x m^\epsilon$, again $O_B(1)$. The change along the path is $O_B(\delta^2)$. At its earlier endpoint (I2) with $R=sB$ bounds the quotient in (I4) by $C(sB)^{-2}$. First let $\delta\to0$ and then $B\to\infty$ to obtain (I4). It also holds with every fixed number of $Z$ derivatives on smaller compact subsets by holomorphy.

The scaled plus equation is exactly
$$
  -P^\delta_T-i\frac{b_+(p^\epsilon,m^\epsilon)-b_+(0,m_b)}{\delta}
                      P^\delta_Z=i\epsilon^2 G[u^\epsilon].        \tag{I5}
$$
The speed quotient is $-iL P^\delta+o(1)$ by (I3)–(I4). The density on compact sets equals its value at the background edge minus $\delta P^\delta/(2q)+o(\delta)$, also in positive spatial $Z$ derivatives. Since $\partial_x=-i\delta^{-2}\partial_Z$, the right side is $(8s)^{-1}P^\delta_{ZZZ}+o(1)$. Products of two differentiated density factors incur an extra power of $\delta$. These estimates give local equicontinuity in $T$, and holomorphy gives compactness in $Z$ by (I2)–(I3). Taking any locally uniform subsequential limit $P$, and passing in the time integral of (I5), gives
$$
              P_T+L P P_Z+\frac1{8s}P_{ZZZ}=0 .                    \tag{I6}
$$
It is holomorphic in $Z$ and continuously differentiable in real $T>0$.

On each line $\operatorname{Re}Z=R$ sufficiently far to the right,
$$
 \sup |P-P_0|\le C(T^2+R)^{-2},\qquad
 \|P-P_0\|_{L^2(d\operatorname{Im} Z)}
                 \le C(T^2+R)^{-3/2}.                             \tag{I7}
$$
Indeed apply (I2) at fixed $T,R$ to each compact segment before exhausting the line. In the second bound the change of position and division by $\delta$ cost a combined $\delta^{-2}$. These estimates hold for every $T>0$ with the same constants.

## 3. Returning to the real observation points

The uniqueness argument of [uniqueness.md](uniqueness.md) applies by (I6)–(I7). Thus the entire family converges locally uniformly in the indicated open region to
$$
      P(Z,T)=f(Z+rL^2T^2/2)-rLT,\qquad
                        f(z)=-6c\,\Omega(\kappa z).               \tag{I8}
$$
This follows first sufficiently far to the right, and then on the domain of convergence by holomorphic uniqueness.

For later use the convergence holds uniformly down to moving endpoints as follows. Fix $R_1$ sufficiently large and $A_1$ sufficiently large depending on $R_1$. On compact sets in $\operatorname{Re}Z>R_1$ it holds also for sequences $T\to0$ provided
$$
          T\ge A_1\delta,\qquad
          |\operatorname{Im}x|\le Y(t)-(R_1+1)\delta^2,
          \qquad x=i\delta^2 Z-iY(t) .                          \tag{I9}
$$
Indeed, when increasing $T$ at fixed $Z$, both deficits in units $\delta^2$ stay above $R_1+1$ since they are $\operatorname{Re}Z$ and $2Y/\delta^2-\operatorname{Re}Z$. Use (I2) with room for discs of radius $c\delta^2$. Uniformly for $T$ up to a small fixed positive number, $|p|+|m-m_b|=O(\delta)$ on these discs. To see this, integrate the background derivatives from the lower edge along the straight segment of length $O(\delta^2)$. In the lower half the derivative bound costs at most $C(y-|\operatorname{Im}X|+\rho^2)^{-1/2}$ in scaled position $X=x/M$, by (U2). At fraction $v$ along the segment the deficit there is at least $cv\delta^2$. If the segment reaches the upper half, its remaining part has deficit at least $c\delta^2$ there. This gives the bound including times of order $T=O(\delta)$. The same bounds hold for the two exact labels by (I2). Cauchy estimates now bound both sides of (I5) except the time derivative, hence $|P^\delta_T|\le C$ uniformly. Compare with any fixed small positive time and then let that time tend to zero to prove the assertion. This argument needs no estimate (I4) at $T=O(\delta)$.

Take real $x=\delta^2 X_r$ and $t=t_0-\delta^2 A$ with $A$ sufficiently large, $X_r,A$ in a fixed compact set. Then $T=\delta A$ and $Z=sA-iX_r+O(\delta)$ since $Y=s(t_0-t)+O((t_0-t)^{3/2})$. Consequently
$$
 \frac{p^\epsilon}{\delta}\longrightarrow f(sA-iX_r),\qquad
 \delta^{-1}\big[j^\epsilon/u_0+iq(u^\epsilon-u_0)\big]
               \longrightarrow 6ic\,\Omega(\kappa(sA-iX_r)).       \tag{I10}
$$
Here $m^\epsilon=\overline{p^\epsilon}$ on the real slice, so the expression in brackets is $-ip^\epsilon+O(\delta^2)$ by Taylor expansion of the label functions. Since $\xi_\epsilon=\kappa(sA-iX_r)$, this is precisely the half-plane assertion.
