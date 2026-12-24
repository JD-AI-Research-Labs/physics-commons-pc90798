# A comparison field retaining the full inner tail

We work in **physical units**, so $\epsilon$ denotes the dispersion parameter, the real amplitudes and phase gradient are $\lambda$ times those of [wave.md](wave.md), and $x,t$ are physical coordinates. Our purpose is to estimate the difference between the true field and a comparison field combining a **finite** WKB sum with a rescaled Painlevé I remainder. The latter is not expanded into an infinite series.

Use the pulse from [datum.md](datum.md), the constants of (I1) and $V(u)=u/(1+u)$. The proof will be used only **before** the catastrophe. Put
$$
 \rho=t_0-t,\quad d=\epsilon^{4/5},\quad
 \Delta=Rd,\quad \ell=(\rho^2+\Delta)^{1/2},\quad \eta=\epsilon\ell^{-5/2},
$$
where $R$ is a sufficiently large fixed constant. We use $0\le t\le t_0-\Delta$, with $R$ chosen after all fixed expansion and differentiation orders. Choose $0<c_*<1$ small enough that the lines with
$$
       |\operatorname{Im}x|\le Y(t)-c_*\Delta                       \tag{J1}
$$
include the real axis with margin. Put
$$
 h_\pm^2=\rho^2+Y(t)\pm\operatorname{Im}x+|\operatorname{Re}x|,
 \quad h=\min(h_+,h_-),\quad g=\sqrt{\rho+|\operatorname{Re}x|},
 \quad \eta_h=\epsilon h^{-5/2}.
$$
Near the terminal point $h\lesssim g\lesssim\sqrt h$. The convention $O_k(B)$ below means an absolute bound by $C_k B$ including spatial derivatives through order $k$, each additional derivative costing a factor $h^{-2}$ there. We can take $k$ arbitrarily large but fixed. Away from the terminal point all estimates can use unit weights in place of $h,g$ and fixed-order spatial derivatives, with spatially integrable tails for the errors. We give those tail details below.

## 1. Physical equations and truncation

For $U=(w,a,b)$ set
$$
       P=2(\arctan\sqrt{u_0}-\arctan a)+iw,\quad
       M=2(\arctan\sqrt{u_0}-\arctan a)-iw,\quad
       D_a=\frac{1}{1+a^2},\quad S_a=aD_a .
$$
Here $P,M$ are the labels of the real part of the Grenier amplitude. The letter $M$ in this note does not denote the fixed pulse width. These analytic changes and their inverses are regular with bounded derivatives on a uniform neighborhood of the entire background range for the small pulses in use, including at $a=0$. In particular $a_P=a_M=-1/(4D_a)$. Put $B_\pm=w\pm iS_a$, $D_*=\sqrt{V'_0}$, $s=S_{\sqrt{u_0}}$, $\beta=1/(8s)$ and $L=\Lambda/(4V'_0)$. The residuals of the three exact equations are
$$
 \begin{split}
 R_+&=P_t+B_+P_x-\epsilon D_a b_{xx}
                    -i\partial_x[V(a^2+b^2)-V(a^2)],\\
 R_-&=M_t+B_-M_x-\epsilon D_a b_{xx}
                    +i\partial_x[V(a^2+b^2)-V(a^2)],\\
 R_b&=b_t+w b_x+\tfrac12 b w_x-\tfrac{\epsilon}{2}a_{xx}.
 \end{split}                                                       \tag{J2}
$$
Indeed $w_t+w w_x=\partial_x V(a^2+b^2)$ and $a_t+w a_x+a w_x/2=-\epsilon b_{xx}/2$. The residuals in $(w,a,b)$ are obtained by applying the bounded inverse differential of the change of variables to (J2).

Write the formal expansions from (W5) in these variables, truncating $P,M$ at degree $2N$ and $b$ at degree $2N+1$, for $N\ge1$.
$$
 \widehat P=p+\sum_{j=1}^N \epsilon^{2j}p_j,\qquad
 \widehat M=m+\sum_{j=1}^N \epsilon^{2j}m_j,\qquad
 \widehat b=\sum_{j=0}^N\epsilon^{2j+1}\beta_j.
$$
Here $p,m$ denote the background labels. Evaluate $a,w$ on the truncated pair using the exact inverse. This avoids mixing the Taylor remainders of several different coordinate systems. In (J2) the truncated residual then has no terms below degree $n=2N+2$ at fixed earlier points. The $b$ equation has no terms below degree $n+1$ by odd parity.

## 2. Waves to add

Set
$$
 z_\pm=Y(t)\mp ix,\qquad
 Q_\pm=(2r z_\pm+r^2L^2\rho^2)^{1/2},\qquad
 F^\pm_0=Q_\pm-rL\rho,\qquad F^\pm_j=b_j Q_\pm^{1-5j}\quad(j\ge1)
$$
using the coefficients of (M1), with $b_0=1$, and principal roots. The exact waves, truncations, tails and last-order extensions are
$$
 \begin{split}
 \mathcal F_\pm&=-6c\epsilon^{2/5}
        \Omega\big(\kappa (z_\pm+rL^2\rho^2/2)/d\big)-rL\rho,\\
 S_\pm^{N}&=\sum_{j=0}^N\epsilon^{2j} F^\pm_j,\qquad
 H_\pm=\mathcal F_\pm-S_\pm^{N},\qquad
 J_\pm=\epsilon^{2N} F^\pm_N+H_\pm .
 \end{split}                                                       \tag{J3}
$$
For brevity use $S_\pm^N$ only for the truncations and $S_a$ for the physical sound speed. The large-argument estimates in [orders.md, §1](orders.md), with one further term and Cauchy estimates in slightly larger closed subsectors, give
$$
      H_\pm=O_k(h_\pm\eta_\pm^n),\quad
      J_\pm=O_k(h_\pm\eta_\pm^{n-2}),\qquad
                  \eta_\pm=\epsilon h_\pm^{-5/2}.                 \tag{J4}
$$
Each derivative here can even use its own factor $h_\pm^{-2}$. These bounds follow from $|Q_\pm|\asymp h_\pm$ and the real part of the argument of $\Omega$ being at least a constant times $R$. In differentiating at **fixed $z_\pm$**, a $\rho$ derivative of either tail costs at most $C h_\pm^{-1}$ by the same bounds, since only the argument shift depends on $\rho$ and $\rho\le h_\pm$. Equivalently $\partial_t+B_{\pm,e}\partial_x$ has that cost, where
$$
                B_{+,e}=-iY',\qquad B_{-,e}=iY' .
$$
For example $(\partial_t+B_{+,e}\partial_x)z_+=0$.

Let $\sigma(a)$ be the **linear Taylor polynomial** of $-i/(8 S_a D_a)$ at $a=\sqrt{u_0}$. Its use avoids any division by the small background amplitude in the far tails. With $a_d$ the dispersionless physical amplitude, define the trial fields by
$$
 \begin{split}
 P_c&=\widehat P+H_++\frac{\beta\epsilon^2}{2s}\partial_x^2J_-,\\
 M_c&=\widehat M+H_-+\frac{\beta\epsilon^2}{2s}\partial_x^2J_+,\\
 b_c&=\widehat b+\epsilon\sigma(a_d)\partial_x(H_+-H_-).
 \end{split}                                                       \tag{J5}
$$
Let $U_c=(w_c,a_c,b_c)$ be the inverse image. The two crossed terms remove dispersive forcing in the opposite label. They have bounds $O_k(h^2\eta_h^n)$ by (J4). The last correction is $O_k(h^{3/2}\eta_h^{n+1})$. All fields are analytic in (J1) and $U_c$ is real on the real slice by reflection. The correction to the background is $O_k(h\eta_h^2+h^{3/2}\eta_h)$ using (B1). At $t=0$ the difference from the prescribed datum is $O(\epsilon^n)$ in any fixed strip Sobolev norm in (J1).

**Claim.** On each horizontal line in (J1) the residual of $U_c$ in the physical form of (W2) has norm
$$
      \|\langle\ell^2 D_x\rangle^k\mathcal R[U_c]\|_2
        \le C_{k,N}\ell\,\eta^n
                     \left(\sqrt\ell+\frac{\ell}{\sqrt\rho}\right).
                                                                    \tag{J6}
$$
The second term allows for the two edges meeting near the real observations. Its integral in time has the same scaling as that of the first term in the estimate we need.

## 3. Estimates for the interaction of the edges

In the rest of the proof work near the terminal point. By reflection it suffices to take $\operatorname{Im}x\le0$. There $h=h_+$, $h_-\asymp g$. In a product of terms we shall discard contributions bounded by
$$
                  O_k\big((\sqrt h+h/g)\eta_h^n\big) .              \tag{J7}
$$
This symbol denotes an absolute error. In particular it need not be small compared with $\eta_h^n$ at the very last times. We will not discard the terms with two derivatives more than one can afford by a simple product estimate.

Here are the input bounds. By (U2)–(U3) and [the matching estimates](match.md) we have
$$
 \begin{split}
 p&=F^+_0+O_k(h^{3/2}),\qquad
             m=m_b+O_k(h^2/g),\\
 p_j&=F^+_j+O_k(h^{3/2-5j}),\qquad
 m_j=F^-_j+O_k(h^{3/2-5j})\quad(1\le j\le N),\\
 \beta_j&=-\frac{i}{8sD_*}\,\partial_x(F^+_j-F^-_j)
                         +O_k(h^{-1/2-5j})\quad(0\le j\le N).
 \end{split}                                                       \tag{J8}
$$
For $m-m_b$ integrate the first derivative, bounded by $C/g$ on the lower half, from $-iY$ vertically and then horizontally. The vertical length is at most $C h^2$ and $\lesssim\rho$, and the horizontal integral costs $C|\operatorname{Re}x|/g$. Combining the vertical cost $C(Y+\operatorname{Im}x)/\sqrt\rho$ with the horizontal one gives $C h^2/g$, using the cases $|\operatorname{Re}x|\le\rho$ and $|\operatorname{Re}x|>\rho$. Higher derivatives follow from the inverse-factor bounds in (U2), starting with $m_x=-K/E$. In particular $p=O_k(h)$, $m=O_k(g)$, $a_d-\sqrt{u_0}=O_k(g)$, and
$$
     B_+(p,m)-B_{+,e}+iL F_0^+=O_k(h^{3/2}+h^2/g).
                                                                    \tag{J9}
$$
Indeed expand at $(0,m_b)$, use $B_+(0,m_b)=B_{+,e}$ and $B_{+,P}(0,0)=-iL$. We also have
$$
  |B_-(p,m)-B_{-,e}|\lesssim g,\qquad
  |B_\pm(p,m)\mp is|\lesssim g ,
$$
including scaled spatial derivatives. All these estimates are in the analytic label change of (J2).

A positive-degree $m$ correction has a gain absent for the background itself. For $1\le j\le N$,
$$
     \epsilon^{2j}m_j=O_k\big(h(\sqrt h+h/g)\eta_h^{2j}\big).
$$
This follows by $|Q_-|\asymp g$ and $5j-1\ge1$. In particular it holds for $\epsilon^{2j}F^-_j$ as well. The same kind of gain applies to $H_-$ with degree $n$ and $J_-$ with degree $n-2$. For the derivative of $H_-$ use also the stronger estimate
$$
       |\partial_x H_-|\lesssim_k g^{-1}(\epsilon g^{-5/2})^n
$$
including further derivatives at cost $h^{-2}$ each. All gains are uniform because $\eta_h$ is bounded by an arbitrarily small constant at large $R$.

## 4. The truncated residual

For a polynomial or analytic series in $\epsilon$ let $[\,\cdot\,]_{\ge n}$ retain powers of degree at least $n$, evaluated at the actual parameter. This operation is used only on the finite hierarchy and analytic functions thereof, never on a tritronquée remainder. In particular the residual evaluated at the hats is equal to its part of degrees $\ge n$.

Modulo (J7) the residuals of the truncated fields in the lower half are
$$
 \begin{split}
 R_+(\widehat{\ })&=
   -iL[S_+^N\partial_x S_+^N]_{\ge n}
       +i\beta\epsilon^{2N+2}\partial_x^3 F_N^+,\\
 R_-(\widehat{\ })&=
       i\beta\epsilon^{2N+2}\partial_x^3 F_N^+,\qquad
 R_b(\widehat{\ })=0 .
 \end{split}                                                       \tag{J10}
$$
The arguments of $R$ here are the three hatted fields, not linearized residuals.

To justify taking these degree tails with constants uniform in space and time, temporarily replace $\epsilon$ by $z h^{5/2}$ at the point, **after** spatial and time differentiation. On a sufficiently small fixed circle in $z$, the positive-degree additions to $P,M$ are $O_k(h)$ and $\widehat b=O_k(h^{3/2})$ by (B1) and (J8). The analytic changes of variables remain regular. For any expression bounded there by $B$, Cauchy's estimate makes the power tail of degree at least $n$ bounded by $C_{N,k} B\eta_h^n$ at the actual parameter. Here $R$ is large enough that the evaluation radius is less than half the chosen circle radius. Apply this argument separately to each scaled derivative. Linear time derivatives of the hats have no high powers.

For transport, a speed term quadratic in the positive-degree increments costs $O_k(h^2)$ and the first label derivative costs at most $O_k(h^{-1})$. A linear speed term times the background derivative has degree below $n$. Thus the only products to retain have one positive-degree term from each factor. The opposite-label increment or derivative supplies a gain $O(\sqrt h+h/g)$. Freezing the first speed derivative at the terminal state costs $O_k(g)$ and replacing the remaining increments by $F_j^+$ costs the gain $\sqrt h$ by (J8). This gives the first term of (J10) and no transport term in the second row.

The pressure difference in (J2) after differentiation costs $O_k(h)$ on the circle. In the $\epsilon D_a b_{xx}$ term, whose full size there is $O_k(1)$, freezing $D_a$ at $D_*$ costs $O_k(g)$. Then only the last odd term contributes and (J8) gives the common dispersion term in (J10). The contribution of $F_N^-$ is within (J7). In the $b$ equation, the terms with a positive-degree speed increment times a derivative of $\widehat b$ and the product $\widehat b\,\widehat w_x$ are already $O_k(\sqrt h)$ on the circle. The background transport has no tail of degree $\ge n$. In $\epsilon\widehat a_{xx}$ the background and linear terms in the expansion of the inverse map have degree below $n$, and the remaining quadratic terms cost $O_k(h^{5/2}h^2 h^{-4})=O_k(\sqrt h)$. This proves (J10).

## 5. Residual of the trial field

Continue to work modulo (J7). The change in the common dispersive term $-\epsilon D_a b_{xx}$ of the first two equations from adding the corrections is
$$
                   i\beta\epsilon^2\partial_x^3 H_+ .
$$
Indeed the correction to $D_a$ is $O_k(h\eta_h^n)$, $\epsilon\widehat b_{xx}=O_k(\eta_h^2)$ and in the remaining change one may freeze $D_a,\sigma(a_d)$ at the terminal values. The freezing cost, including derivatives that land on $\sigma$, is $O_k(g\eta_h^{n+2})$. The opposite wave has the gain of §3. Terms with $b^2$ again incur an extra power of $h$.

Write $C_\pm=\beta\epsilon^2\partial_x^2J_\pm/(2s)$, so $P_c-\widehat P=H_++C_-$, $M_c-\widehat M=H_-+C_+$. From (J4) the change in the minus equation due to transporting $C_+$ is
$$
 (\partial_t+B_-(P_c,M_c)\partial_x)C_+
                 =-i\beta\epsilon^2\partial_x^3 J_+
                       \qquad\bmod\ \text{(J7)} .
$$
Indeed the operator with speed $B_{+,e}$ costs $O_k(h\eta_h^n)$ and the difference of the two speeds is $-2is+O_k(g)$. This cancels the entire retained dispersion in that equation. The transport of $C_-$ in the plus equation costs only (J7), by the opposite-wave gain. The minus transport of $H_-$ costs at most $C(\epsilon g^{-5/2})^n$ by (J4) and $B_-(P_c,M_c)-B_{-,e}=O_k(g)$, also within (J7). The change of minus speed times $\widehat M_x$ is harmless since the former is $O_k(h\eta_h^n)$ and
$$
      \widehat M_x=O_k(g^{-1}+h^{-1}\sqrt h)
$$
by (J8). This finishes the minus equation.

Consider the plus equation. By (J8)–(J9) we have
$$
 \begin{split}
 \widehat P_x&=\partial_x S_+^N+O_k(h^{-1/2}),\\
 B_+(P_c,M_c)-B_{+,e}
       &=-iL\mathcal F_++O_k\big(h(\sqrt h+h/g)\big),\\
 B_+(P_c,M_c)-B_+(\widehat P,\widehat M)
       &=-iL H_++O_k\big(h(\sqrt h+h/g)\eta_h^n\big).
 \end{split}
$$
In the last identity expand along the increment, with derivative differing from its terminal value by $O_k(g)$. The opposite-label increment has the gain of §3. Adding (J10) gives for $R_+(U_c)$
$$
 \begin{split}
 &(\partial_t+B_{+,e}\partial_x)H_+\\
 &\quad-iL\big\{[S_+^N\partial_x S_+^N]_{\ge n}
                 +\mathcal F_+\partial_x H_++H_+\partial_x S_+^N\big\}
                 +i\beta\epsilon^2\partial_x^3 J_+ .
 \end{split}                                                       \tag{J11}
$$
This expression vanishes exactly. In variables $\rho,z_+$, (J3) satisfies
$$
 (\mathcal F_+)_\rho+
     L\mathcal F_+(\mathcal F_+)_{z_+}
             +\beta\epsilon^2(\mathcal F_+)_{z_+z_+z_+}=0 ,
$$
as in (K3), by differentiating the rescaled Painlevé I equation. With the opposite overall sign this is the operator in (J11), since $\partial_x=-i\partial_{z_+}$ and the moving derivative is $-\partial_\rho$. Subtract the vanishing formal coefficients of degrees below $n$, given by (M1). This subtraction is legitimate by direct formal differentiation of the squared identity in [orders.md](orders.md), or by uniqueness of the fixed-order asymptotic coefficients at fixed $z_+,\rho$. The unexpanded difference is exactly (J11).

It remains to check $R_b$. Its potentially large corrections, of size $O_k(\epsilon h^{-3}\eta_h^n)$, are
$$
 \epsilon\sigma(a_d)\left[
    (w_c-B_{+,e})\partial_x^2 H_+-
    (w_c-B_{-,e})\partial_x^2 H_-\right]
       -\frac{\epsilon}{2}a_P(p,m)\partial_x^2(H_++H_-).          \tag{J12}
$$
All discarded terms cost $O_k(\sqrt h\,\eta_h^{n+1})$. To see this, $\partial_x a_d,\partial_t a_d$ and their scaled spatial derivatives cost $O_k(h^{-1})$ by (W2) and (U2). Thus a derivative on the coefficient of $\epsilon\partial_x H_\pm$ gains one power of $h$ compared with two spatial derivatives of the tail. The same holds for the moving derivative of $\partial_x H_\pm$ by (J4). The velocity change times $\widehat b_x$ costs $O_k(h\eta_h^n h^{-1/2}\eta_h)$, and the changes in the product $b w_x$ obey that same bound. In the inverse map, replacing $a_c-\widehat a$ by $a_P(p,m)(H_++H_-)$ costs $O_k(h^2\eta_h^n)$ since the hats differ from the background by $O_k(h\eta_h^2)$ in the labels. Two derivatives followed by multiplication by $\epsilon$ give the stated gain. Differentiating $a_P$ itself also gains at least one power.

For the first tail in (J12) use $w_c-B_{+,e}=-i S_{a_d}+O_k(h)$ by (J9). For the second use $w_c-B_{-,e}=i S_{a_d}+O_k(g)$. The latter error multiplies $\epsilon\partial_x^2H_-$, bounded by $C\epsilon g^{-3}\eta_-^n$, so its product is at most $C\sqrt h\,\eta_h^{n+1}$. On this neighborhood
$$
        \sigma(a_d)=-i/(8 S_{a_d}D_{a_d})+O_k(g^2),
        \qquad g^2\lesssim h .
$$
Since $a_P=-1/(4D_{a_d})$, the retained terms in (J12) cancel. This proves the claimed gain for all three equations.

## 6. Integration

The estimates are symmetric on the upper half-strip by reflection. The inverse differential to the $(w,a,b)$ residual preserves (J7) by the scaled bounds on the fields. In the terminal neighborhood, $h^2\gtrsim\ell^2+|\operatorname{Re}x|$ on all the specified lines and $g\ge\sqrt\rho$. Thus for $b=1/2,1$,
$$
   \| h^b\eta_h^n \|_{L^2(d\operatorname{Re}x)}
       \lesssim_{N}\ell^{1+b}\eta^n .
$$
This is the integral of a power, using $5n/2-b>1$, and the same estimates hold after $k$ derivatives weighted by $\ell^{2k}$. This gives the two terms in (J6).

For completeness, away from the terminal neighborhood the hats have the regular and tail estimates of (B1). At large $|\operatorname{Re}x|$ the background labels approach a common constant, their positive derivatives and all positive orders decay exponentially. Thus the Taylor tail in (J2) costs $O_k(\epsilon^n)$ with exponential decay, using the degree cancellations and uniform bounds on a fixed parameter circle. In (J4) the weights $h_\pm$ are bounded from below here and grow as $|\operatorname{Re}x|^{1/2}$ at infinity. The time derivative can use the moving derivative plus a bounded speed times one spatial derivative. Hence all added label corrections, the added $b$ term and their required derivatives are $O_k(\epsilon^n)$ with integrable polynomial decay, since $n\ge4$. For $\epsilon^2\partial_x^2J_\pm$ this uses the two extra spatial derivatives and degree $n-2$ in $J_\pm$. All changes of variables are regular in this region and $\sigma$ is a polynomial. These observations also justify the asserted initial bound. The regular contributions fit (J6), since $\ell$ is bounded above. This proves the claim.
