# Principal parts of the two universal profiles on approaching the pole

This note concerns the limiting functions, on the side of the pole where [the expansion](normal.md) is defined. Let $p=p_{\rm pole}$. There exist universal real constants $A>0$ and $B$ such that as $t\to0$ in any fixed sector $|\arg t|\le\pi/2-\theta$, $\theta>0$,
$$
 \begin{split}
 \mathcal H(p+t,0)&=A t^{-3}+O_\theta(|t|^{-3/2}),\\
 \mathcal D(p+t,0)&=\tfrac34 A^2 t^{-4}+B t^{-3}
                                            +O_\theta(|t|^{-5/2}).
 \end{split}                                                       \tag{Pl1}
$$
This includes any fixed number of derivatives, with a loss of one power per derivative in each error. The two leading coefficients agree with those of orders one and two in $(t-A\lambda/2)^{-2}$ as a formal series in $\lambda$. This concerns the universal part only. We do not infer meromorphic continuation of the corrections, or uniform small-dispersion asymptotics on windows shrinking towards $p$.

The proof uses the bounds in [edge-law.md](edge-law.md), a comparison for positive time increments at fixed $y$ and an elementary singular ordinary differential equation. Write $H(y,\tau)=\mathcal H(y,\tau)$ and $D(y,\tau)=\mathcal D(y,\tau)$ in **untranslated** coordinates throughout. The line estimates needed from [edge-law.md](edge-law.md) give holomorphic continuation for $0\le \tau\le1$ to $\operatorname{Re}y>p$, locally bounded uniformly in time, and
$$
     |H(p+t,\tau)|\le C(\operatorname{Re}t)^{-3},\qquad
     |D(p+t,\tau)|\le C(\operatorname{Re}t)^{-4},
                       \qquad 0<\operatorname{Re}t\le1 .           \tag{Pl2}
$$
It suffices to have these bounds on the real axis together with positivity of the inverse Laplace transforms. The continuations depend continuously on $\tau$ on compact subsets with all spatial derivatives by local boundedness and uniqueness from the common smaller half-plane. The equations (Lin13) and (Al1) in integrated time form hold throughout by holomorphic uniqueness.

## 1. Comparing different incoming times

On any line $\operatorname{Re}y=R>p+6$ use the Fourier transform in $\operatorname{Im}y$ as in [positive.md](positive.md). For $0\le h\le1$ we claim for $F=H,D$,
$$
      0\le \widehat{F(\cdot,h)-F(\cdot,0)}
          \le\sqrt h\,\widehat{F(\cdot,1)-F(\cdot,0)} .             \tag{Pl3}
$$
All inequalities hold almost everywhere. We include the proof since positivity of $F$ at each time would not on its own control increments.

Use a running time $\tau\ge0$. Compare the three fields $F(y,\tau+j)$, $j=0,h,1$, in the common moving coordinate $Z=y-6(\tau+1)^2$, $\operatorname{Re}Z>a>p$. Each solves the translated equation of [alternation.md](alternation.md) with the same coefficient
$$
      B_1(Z,\tau)=-12\big(\Omega(Z+6(\tau+1)^2)+\tau+1\big).
$$
For $H$ its source is $\sqrt{\tau+j}\,\Omega'''(y)$. For $D$ it is
$$
    \sqrt{\tau+j}\,H_{yyy}(y,\tau+j)
                       +6\partial_y\big(H(y,\tau+j)^2\big).
$$
The line norms for each field are bounded by $C_a(1+\tau)^{-2}$ or better on this half-plane, by (Pos6), (Al4) and its preceding estimate. These estimates apply at the shifted times since the lines have moved to the right in their respective natural coordinates. By (Lin11) in normalized units and the estimate before (Al3), the corresponding source norms are at most $C_a(1+\tau)^{-7/2}$.

For any fixed linear combination, a nonpositive Fourier transform of its source on every inner line at each running time gives a nonnegative Fourier transform of the combination. In fact repeat (Pos5)–(Pos7) with the cutoff coefficient evaluated at $\tau+1$ and the given source unchanged. The bounds on the real part and derivative in (Pos5) still hold since $1+\tau+1\ge1+\tau$. The proof of (Pos6) gives uniform line norm $O_a((1+\tau)^{-5/2})$ for the bounded-coefficient approximations. The positivity argument of (Pos7) applies with the negative of the transformed source. The limit is the given combination by the homogeneous uniqueness proof following (Se10) on far right lines, with time replaced by $\tau+1$. That proof uses only the interval from any fixed initial time to infinity. Weak convergence on each inner line passes the sign to the limit.

Put $a_j=\sqrt{\tau+j}$. We have
$$
        0\le a_h-a_0\le\sqrt h\,(a_1-a_0)
$$
by rationalizing both increments, and $\Omega'''$ has negative transform on the negative frequencies by (Pos2). Thus the comparison gives (Pl3) for $H$ at the three running times on every common inner line, with $\tau+j$ in place of $j$. For $D$ use the same order on the transformed $H$. For nonnegative factors satisfying these increment inequalities, their product satisfies the same inequalities by writing
$$
       u_h v_h-u_0 v_0=(u_h-u_0)v_h+u_0(v_h-v_0)
$$
and using $v_h\le v_1$. This applies to multiplication by $a_j$ and to the convolution in the second source term, with all transforms integrable on inner lines. The derivative multipliers on the supported frequencies are nonpositive for orders one and three. Hence comparison gives the same increment bounds for $D$, proving (Pl3) at $\tau=0$.

By tilting from one common line, (Pl3) and (Pl2) imply for $F=H,D$ and $m=3,4$ respectively
$$
     |F(p+t,h)-F(p+t,0)|\le C\sqrt h\,(\operatorname{Re}t)^{-m}
                            \qquad(0<\operatorname{Re}t\le1).      \tag{Pl4}
$$
Indeed the inverse transform of the nonnegative majorant is bounded there by $\sqrt h\,F(p+\operatorname{Re}t,1)$. Moving to the left is justified by [edge-law.md](edge-law.md), or by the positive moment series as after (Pos3) using holomorphy on the half-plane. For any spatial derivative of order $k$ use a Cauchy circle of radius $\operatorname{Re}t/2$ and an additional factor $C_k(\operatorname{Re}t)^{-k}$. The same bounds hold near any fixed positive real part of $t$ with changed constants.

## 2. A time average on the dispersive scale

Write $F_0(y)=F(y,0)$ and $\langle F\rangle=b^{-1}\int_0^b F(y,\tau)\,d\tau$ with $0<b\le1$. Denote $F(y,b)-F(y,0)$ by $\Delta_b F(y)$ and put $\mathscr L=\partial_y^2-12\Omega(y)$. On integrating (Lin13) and (Al1) we have
$$
 \begin{split}
 \partial_y\big(\mathscr L\langle H\rangle
                -\tfrac23\sqrt b\,\Omega''\big)
                       &=-b^{-1}\Delta_b H,\\
 \partial_y\big(\mathscr L\langle D\rangle
        -6\langle H^2\rangle-\langle\sqrt\tau\,H_{yy}\rangle\big)
                       &=-b^{-1}\Delta_b D.
 \end{split}
$$
Integrate in $y=p+t$ from $t=1$ along a bounded arc and a radius in the stated sector. Values of the brackets at the starting point are uniformly bounded. Thus each bracket is $O_\theta(b^{-1/2}|t|^{1-m})$ by (Pl4). Replacing either average in $\mathscr L$ by its value at zero costs $O_\theta(\sqrt b\,|t|^{-m-2})$ by (Pl4) and $\Omega(p+t)=t^{-2}+O(t^2)$. In the second bracket, replacing $\langle H^2\rangle$ by $H_0^2$ costs $O_\theta(\sqrt b\,|t|^{-6})$. The terms with $\Omega''$ and $H_{yy}$ cost at most $C_\theta\sqrt b\, |t|^{-4}$ and $C_\theta\sqrt b\,|t|^{-5}$ respectively.

Now choose $b=|t|^3$ after these estimates at fixed $b$. With $\mathscr L_0=\partial_t^2-12t^{-2}$ we obtain
$$
   \mathscr L_0 H_0(p+t)=O_\theta(|t|^{-7/2}),\qquad
   \mathscr L_0 D_0(p+t)=6 H_0(p+t)^2+O_\theta(|t|^{-9/2}).       \tag{Pl5}
$$
The replacement of the potential uses (Pl2) and the displayed Laurent estimate from [pole.md](pole.md).

For $F=F(p+t)$ one has
$$
       \big(t^{-6}(t^3 F)'\big)'=t^{-3}\mathscr L_0 F.
$$
Apply this first to $H_0$ and integrate from a fixed point to obtain $(t^3H_0)'=O_\theta(|t|^{1/2})$. Hence $t^3H_0$ has a limit $A$ with error $O_\theta(|t|^{3/2})$. The limit is independent of the ray since the bound for the derivative can also be integrated along a circular arc shrinking to zero. Now $(\mathscr L_0 t^{-4})=8t^{-6}$, so (Pl5) gives
$$
   \mathscr L_0\big(D_0-\tfrac34 A^2 t^{-4}\big)
                                =O_\theta(|t|^{-9/2}).
$$
The same integration gives the second line of (Pl1), this time with $(t^3(D_0-\tfrac34 A^2 t^{-4}))'=O_\theta(|t|^{-1/2})$. Both limits are real by reflection. The differentiated estimates follow by Cauchy's formula in slightly larger closed subsectors.

## 3. Strict positivity of the leading constant

For real $y>p$, (Pl3) gives $H_\tau(y,0)\ge0$ by the right derivative in the equation. Thus $(\mathscr L H_0)'=-H_\tau(y,0)\le0$. Since $\mathscr L H_0$ tends to zero at positive infinity by (Ve1) and the asymptotic of $\Omega$, it is nonnegative.

For $t>0$ small put $\phi(t)=-\Omega'(p+t)+t^2+C t^3$. For all $C\ge0$ this is positive and $\mathscr L\phi\le0$ on a common interval $(0,t_0]$. In fact $\mathscr L(-\Omega')=1$, $\mathscr L(t^2)=-10+O(t^4)$ and $\mathscr L(t^3)=-6t+O(t^5)$. Fix $C$ large enough that $\phi'(t_0)>0$. Now
$$
   (H_0'\phi-H_0\phi')'=\phi\mathscr L H_0-H_0\mathscr L\phi\ge0 .
$$
The bracket is strictly negative at $t_0$ by (Al2). Hence $H_0/\phi$ is decreasing on the whole interval and bounded below there by its positive value at $t_0$. Since $t^3\phi\to2$, (Pl1) has $A>0$.
