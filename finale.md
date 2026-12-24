# Difference estimate with a larger residual in two components

This is the cubic version of [coverage.md](coverage.md) used for [the sharper error](sharp.md). We work from $t_{\rm in}=t_0-T_b\delta$ to $t_e=t_0-A_1d$, in physical units. Keep the notation there for $H$ and in [(Q2)–(Q5)](sharp.md) for
$$
 \delta=\epsilon^{2/5},\quad d=\delta^2,\quad \rho=t_0-t,\quad
      v=|\operatorname{Re}x|,\quad u=H+\operatorname{Im}x,\quad h^2=d+u+v
$$
on the lower half of the strip. In particular $H\asymp\rho$. Let $|E|_4$ be the combined $L^2$ norm on the two boundaries with weight $\langle dD_x\rangle^4$.

## 1. Estimate

Use the exact Grenier fields $U$ of (L1) and an analytic comparison $V$ satisfying the regularity conditions there and (L2). Assume
$$
                       |U-V|_4(t_{\rm in})\le C\delta^3 .
$$
Let $R_+,R_-,R_b$ be its residuals in the coordinates (J2) for the cubic law. Suppose that on the lower boundary
$$
   \int_{t_{\rm in}}^{t_e}
             \|\langle dD_x\rangle^4 R_+(\cdot-iH,t)\|_2\,dt
                                            \le C\delta^3 .        \tag{Fi1}
$$
In the entire lower half assume the pointwise bounds
$$
 \begin{split}
 \big|(d\partial_x)^j(R_-,R_b)\big|
       &\le C\sqrt\delta\,(\delta/h)^4+M_j(v,u,t),\quad 0\le j\le4,\\
 \sup_{0\le u\le H}\|M_j(\cdot,u,t)\|_2&\le B(\rho),\qquad
    \int_{A_1d}^{T_b\delta}\big(B+\delta^{-3}\rho B^2\big)\,d\rho
                                                  \le C\delta^3 .
 \end{split}                                                       \tag{Fi2}
$$
Use the reflected hypotheses exchanging the labels on the upper half. This requires only pointwise majorants. There is no assumption of an analytic decomposition of any residual. Then uniformly on this time interval
$$
 |U-V|_4\le C'\delta^3,\qquad
 \max_{j\le3}\sup_{|\operatorname{Im}x|\le H}
               |(d\partial_x)^j(U-V)|\le C'\delta^2.              \tag{Fi3}
$$

For example one may take
$$
 M_j\le C\left[
    (\delta/h)^5\big(h+(h/\sqrt\rho)^3\big)
           +\frac{\epsilon^2}{\rho^{3/2}h^2}
           +\frac{\epsilon^2(1+\rho^{-3/2})}{1+v}\right].
                                                                    \tag{Fi4}
$$
Indeed the $L^2$ norms of $h^{-4},h^{-2}$ are bounded by $C\delta^{-3},C\delta^{-1}$ respectively. Thus $B=C'(\delta^2+\delta^4\rho^{-3/2})$ suffices. Its integral is $O(\delta^3)$ and $\rho B\le C''\delta^3$, giving the other condition. The same choice bounds the integrated norm in (Fi1) if the first component has (Fi4) as its majorant.

## 2. Retaining the transverse damping

Use the proof of [coverage.md, §3](coverage.md), with the projections, energies $\mathcal E,\mathcal T$ and metric $\mathcal M_\sigma=I+m(D)R_\sigma$ used there. Fixed unit changes multiply spatial scales and frequencies by fixed factors and do not affect these inequalities. In physical units take $S_0=\operatorname{diag}(1,2,2)$, $P_\sigma$ onto $\sigma\xi<0$ and
$$
 f_{\sigma,j}=\binom4j^{1/2}P_\sigma(d\partial_x)^j S_0 E_\sigma,\qquad
 v_{\sigma,j}=\binom4j^{1/2}P_\sigma(d\partial_x)^j S_0 G_\sigma .
$$
Here $E=U-V$, $G$ is the physical residual of $V$ in the three Grenier fields, and the subscript $\sigma$ on either field denotes the line at imaginary part $\sigma H$. Use the unitary splitting $\parallel,\perp$ of [ingress.md, §4](ingress.md), with $j=0,\ldots,4$.

The calculation of (G8)–(G10), followed by the frequency split of (L4), gives
$$
 \tfrac12\mathcal E'+c(\mathcal T+\mathcal D_\perp)
     \le C\delta^{-1}\mathcal E+
         \left|\sum_{\sigma,j}
           \langle\mathcal M_\sigma f_{\sigma,j},v_{\sigma,j}\rangle\right|,
 \qquad
 \mathcal D_\perp=\sum_{\sigma,j}
                 \||D_x|^{1/2}(f_{\sigma,j})_{\perp,\sigma}\|_2^2.
                                                                    \tag{Fi5}
$$
To retain $\mathcal D_\perp$, reserve one quarter of (G6). The term from the first square of (G9) is absorbed using at most another quarter by choosing $\gamma$ small. The mixed products in that argument use half of the third-component gap. The remaining dispersive weight controls $\mathcal T$ as in (G10). The frequency split uses only a fraction of $\mathcal T$. In particular by $m^2\le\gamma q_1$,
$$
  \sum_{\sigma,j}\||D_x|^{1/2}
            (\mathcal M_\sigma f_{\sigma,j})_{\perp,\sigma}\|_2^2
                           \lesssim \mathcal D_\perp+\mathcal T.
$$
This takes account of the mixing between components in the forcing pairing.

## 3. Frequency division at the reciprocal width

The parallel component of the projected forcing has $L^1_tL^2_x$ norm $O(\delta^3)$ by (Fi1). For the perpendicular component on $|\xi|\le 1/\rho$, use the outer line itself. The first term in (Fi2) there has $L^1_x$ norm $O(\delta^{5/2})$. More explicitly, on the line one can bound the size of the low-frequency projection in $L^2$ by
$$
                         C\big(\delta^{5/2}/\sqrt\rho+B(\rho)\big).
$$
Indeed split the unprojected forcing pointwise in the ratio of the two majorants, use the frequency interval length and the $L^1$ to $L^\infty$ Fourier bound on the first piece, and Plancherel on the second. Its integral in time is $O(\delta^3)$.

On $|\xi|>1/\rho$ we claim
$$
 \int_{t_{\rm in}}^{t_e}\sum_{\sigma,j}
   \big\||D_x|^{-1/2}{\bf1}_{|D_x|>1/\rho}
                    (v_{\sigma,j})_{\perp,\sigma}\big\|_2^2\,dt
                                \lesssim\delta^6 .                 \tag{Fi6}
$$
In this range $|\xi|^{-1}\lesssim\int_0^H e^{-2u|\xi|}\,du$ since $H\asymp\rho$. As in (In11), move the full analytic residual inward by $u$, then use (Fi2) there. The inner spatial integral followed by the $u$ integral is bounded by
$$
      C\delta^9\int_0^\infty\!\int_0^\infty(d+u+v)^{-4}\,du\,dv+
                                     C\rho B(\rho)^2
                  \le C'\big(\delta^5+\rho B(\rho)^2\big).
$$
The interval length is $O(\delta)$, so (Fi6) follows. The projected forcing bounds also hold on the slightly inward shifted lines used to justify (Fi5) in (L4), since this further shift multiplies the projected Fourier transforms by $e^{-\zeta|\xi|}$ for shift distance $\zeta>0$. Thus (Fi1) on the original boundary suffices.

Pair the part of (Fi6) with the half derivative in §2 and apply Young's inequality, leaving half the damping. Pair the other parts with the energy directly. Gronwall in (Fi5) on this interval of length $O(\delta)$ gives, for $Z=\sup_t\sqrt{\mathcal E(t)}$,
$$
                     Z^2\le C(\delta^6+\delta^3Z).
$$
Here the initial energy contributes $O(\delta^6)$. Hence $Z\lesssim\delta^3$. Letting the auxiliary shift go to zero, using norm equivalence and applying the scaled Sobolev embedding with cost $C/\delta$ proves (Fi3).
