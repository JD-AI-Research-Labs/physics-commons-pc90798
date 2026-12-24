# Reaching and crossing the catastrophe time

We prove the following extension for the family of [datum.md](datum.md). Write
$$
     b_\Sigma=\frac{37}{20}\cos(\pi/5).
$$
The limit in [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) holds on **every compact subset of $\operatorname{Re}\xi>-b_\Sigma$**, in particular at $\xi=0$ and at fixed scaled times just after the catastrophe. More generally one may replace $b_\Sigma$ by any finite $b_0>0$ for which $\Omega$ is holomorphic on $\operatorname{Re}\xi>-b_0$. In [pole.md](pole.md) we obtain the stronger choice $b_0=-p$ for the rightmost pole $p$. The stated $b_\Sigma$ follows directly from the sector and disc in the problem. A point to the left of the imaginary axis outside the sector satisfies $|\operatorname{Re}\xi|\ge|\xi|\cos(\pi/5)$.

The result uses two enlargements of an analytic strip. First we need an extra width of order $\delta^2$ while the time remaining is of order $\delta$. Then we use that width over a final time interval of order $\delta^2$. The loss estimate in [symbol.md](symbol.md) permits the first enlargement. The identification in [inner.md](inner.md) is essential for keeping the amplitude of the error bounded through that step.

## 1. Set-up

Use the constants and **physical** position $x$, time $t$ and $Z,T,Y$ in (I1), and put $d=\delta^2$. We specify widths in physical units. In an estimate for (W2) use $X=x/M$, $\tau=\lambda t/M$ and divide physical heights by $M$. A fixed conversion factor in length or time only changes constants. The Sobolev norm $|\cdot|_5$ and scaled derivatives are those of (G1)–(G5).

Fix
$$
       0<a<b_0/\kappa,\qquad T_b>0,
$$
and take the constants $R_1,A_1$ of [tails.md](tails.md) with margin and $R_1>M$. The latter can always be increased. Take a smooth function $a(T)$, equal to $a$ on $[0,T_b/3]$, equal to $-R_1$ near $T_b$, with values in $[-R_1,a]$. On the interval
$$
     A_1 d\le t_0-t\le T_b\delta
$$
use the physical half-width
$$
             H(t)=Y(t)+a(T)d,\qquad h(\tau)=H(t)/M.               \tag{X1}
$$
This width contains the core (C1). The bound (G1) holds since the speed correction is at most a constant times $\delta$. Let $B=\chi(dD_X)(U_0+\nu U_1)$ be the comparison from [smooth.md](smooth.md), and put $E=U^\nu-B$. The comparison obeys (G2) with the current reference time and has residual of norm $O(\delta)$ in $|\cdot|_5$. All constants in what follows may depend on the fixed choices in (X1).

At the earlier endpoint we have $|E|_5\le C d$. Indeed use [edge.md](edge.md) with deficit strictly less than $R_1d$ in physical units, as in (I2), and use the incoming cutoff estimate of [smooth.md](smooth.md). For clarity, in (T3) after removing the first odd term, the remaining positive orders also have the localized $L^2$ bound for derivative zero because the exponents of $L/\ell$ are then greater than one. Since there $L\asymp\delta$, their joint norm is $O(d)$, as is the remainder. These estimates also give the bound at one or more higher orders if needed.

We shall prove
$$
       |E|_5\le C d \quad\text{throughout (X1)}.                  \tag{X2}
$$
Under a bootstrap (G4) with any fixed $M_1$ the energy bound (G5) already gives (X2) with $C=C(M_1)$. Scaled Sobolev embedding then costs $\delta^{-1}$ and gives a supremum bound $C'(M_1)\delta$ through four scaled derivatives, on the whole closed strip. We need to improve the bound through three derivatives with a constant **independent of** $M_1$.

## 2. A continuation detail

Here and below we use (G5) for exact solutions constructed on the bootstrap interval. We give details to distinguish this from applying the profile identification to frequency truncations.

At fixed small $\delta$ and an initial time with $|E|_5\le C(M_1)d$ and strict room in (G4), project the error equation and its initial value, as in (G3), using the negative comparison residual as forcing. For large cutoff the projected data retain the strict room by scaled Sobolev embedding. Until the bootstrap bound is met, the projected two boundary values of the error remain bounded in $H^5$ and their time derivatives in $H^3$, with constants allowed here to depend on $\delta,M_1$ but independent of the cutoff. Indeed the equation uses at most two derivatives, the moving line adds one first derivative and the denominators are uniformly regular. All products on the lines equal the continuations of the real products. The projection commutes with the line multipliers. Interpolation gives uniform continuity in $H^4$, hence of the suprema in (G4). The finite-band ODE can thus be continued for a positive time uniform in the cutoff and in the starting point for a fixed margin.

Pass to the limit by local compactness as in [wave.md, §3](wave.md), including the two moving traces. At every time weak limits of the traces are identified by their Fourier weights tested first on bounded frequency intervals, using the real-axis limit. The strict margin can be preserved with half its size on a sufficiently short interval by the same uniform continuity. The integrated upper estimate for $\sqrt{\mathcal E}$ from (G5) passes by lower semicontinuity at each time and strong convergence of the initial projections. The metric in that estimate is fixed by the prescribed path and time and is the same when restarting. Thus the integrated exponential factors concatenate without any fixed loss at a restart. In particular the resulting bound $C(M_1)d$ on the whole bootstrap interval can be fixed in advance from the initial norm and residual bound. The solution agrees with the one from the core by [tails.md, §1](tails.md). Analytic uniqueness then gives agreement on each common strip. This construction needs only the indicated short intervals at fixed $\delta$, with a uniform positive lower bound on their lengths when the margin stays fixed.

## 3. Compactness at the two edges

Consider any sequence $\delta\downarrow0$, and times anywhere on exact bootstrap intervals with (X2) for some fixed finite constant. Take a subsequence so that $T\to T_c\in[0,T_b]$, $Y/d\to D_c\in[2R_1+10,\infty]$. Real-on-real symmetry allows consideration of just the lower boundary. Take points $x_n=u_n-iH(t)$ there, $u_n$ real, and shift vertically to the anchor
$$
           x_n^0=u_n-iY(t)+i(R_1+2)d .
$$
Here and below the small parameters on the right are those of the sequence. Use on this translated scale the analytic functions
$$
          \mathcal U_n(z)=
            \frac{U^\nu(x_n^0+d z,t)-U_0(x_n^0,t)}{\delta},        \tag{X3}
$$
where evaluation of the scaled fields in physical variables is understood. The strips for $z$ contain a fixed disc around zero. Their lower boundaries tend to $\operatorname{Im} z=-(R_1+2)-a(T_c)$, their upper boundaries to $\operatorname{Im} z=2D_c+a(T_c)-(R_1+2)$.

On every bounded part of these strips the functions and their first four derivatives are bounded. At the anchor use (C2). For the derivatives use (X2) and (G2) with Sobolev embedding and the interior bounds on the filtered background. Integrating a first derivative gives the bound on values. Thus one may extract an analytic limit in the open limiting strip with convergence through three derivatives also at the moving lower edge. The latter assertion follows by taking points a small fixed distance inside and using the next derivative bound to pass to the edge. The bounds for compactness can depend on the bootstrap constant.

If $|u_n|/d\to\infty$, the limit vanishes identically. Indeed on a fixed small disc around zero (C3) applies and the scaled variation of $U_0$ tends to zero there by the bound $C/\sqrt{|u_n|}$ for the derivative near the terminal point, and regularity elsewhere. The identity theorem proves the assertion on the entire limiting strip.

Otherwise pass to $u_n/d\to u\in\mathbb R$. Write
$$
      Z_c=R_1+2-iu-iz,\qquad Z_a=R_1+2-iu .
$$
On the same small disc, the limit of $p^\epsilon/\delta$ is, by (I8)–(I9),
$$
      f(Z_c+rL^2T_c^2/2)-rLT_c .
$$
The background label at the anchor divided by $\delta$ tends to
$$
      P_0(Z_a,T_c)=\sqrt{2r Z_a+r^2L^2 T_c^2}-rLT_c.              \tag{X4}
$$
For $T_c>0$ this is (I3). For $T_c=0$ use the formula for $D^2$ in [uniform.md, §1](uniform.md) with $t_0-t=o(\delta)$. The squared endpoint derivative is $o(d)$ and $2srD-p=O(t_0-t+|u_n|)=o(\delta)$. This proves (X4) with the same principal branch.


If $D_c=\infty$, the second label contributes zero in the limit of (X3). In fact the background $m$ varies by $O(d/\sqrt{t_0-t})=o(\delta)$ from the anchor by (U2). The proof of (I4) still applies when $T\to0$ provided $Y/d\to\infty$. For each fixed backward duration $B' d$ the path stays in the lower half, the deficits gain at least $s B' d$ and the estimates on a surrounding neighborhood use (C2). The earlier endpoint has $t_0-t\gg d$, so (I2) applies with $R=sB'$. This also explains why no control through the opposite edge is needed in this case.

If $D_c<\infty$, then $T_c=0$ and the second label's limit and anchor value are given by
$$
          f(2D_c-Z_c),\qquad \sqrt{2r(2D_c-Z_a)}
$$
respectively. This follows by reflection and (I9), (X4) at the reflected points. For (X4) when the anchor is above the center, one can also use (O4) directly, since both labels there are $O(\delta)$, the compact core stays a fixed scaled distance from the edges, and the leading square roots are selected from the positive real center by continuity. The relation between the labels uses $m^\epsilon(x)=\overline{p^\epsilon(\bar x)}$ and the reality of $f$ on the real part of its domain, following by uniqueness of the normalized tritronquée and reflection.

Thus on the small disc the limit in (X3) is the linearized inverse from the two label differences just computed to $(w,a)$ at the terminal state, with zero third component. Indeed (C3) applies to $b^\nu$, and the derivative correction from $w$ to physical velocity after conversion is $O(\nu\delta/d)=o(\delta)$. The label differences are of size $O(\delta)$ even if the second background label itself is larger, and the common base state tends to the terminal one. More explicitly for the divided differences $P',N'$ of the labels the linear map is
$$
            (P',N')\mapsto
     \left(\frac{P'-N'}{2i\lambda},
        -\frac{P'+N'}{4q\lambda\sqrt{u_0}},0\right).               \tag{X5}
$$
This uses $u_p=u_m=-1/(2q)$ at the terminal state and $a=\sqrt{u}/\lambda$ to leading order.

The identified functions are holomorphic in the entire limiting strip, also across the lower edge. Indeed both arguments of $f$ have real part at least $-a$ there when present, and $\kappa a<b_0$. Holomorphic uniqueness determines the limit up to that edge. Moreover the limits and their first three derivatives at the lower boundary point $z=-i(R_1+2+a(T_c))$ have **uniform** bounds independent of $u,T_c,D_c$ and the original compactness bound. To check this for the first label, compare $f$ at the indicated argument with the square root in (X4). The arguments differ by a bounded translation. On bounded sets use holomorphy with a fixed margin, as well as positivity of the real part inside the square root at the anchor. At infinity use $f(z)=\sqrt{2rz}+O(|z|^{-2})$ and Cauchy estimates in slightly larger closed subsectors of $|\arg z|<4\pi/5$. The argument for the second label is identical, including arbitrarily large finite $D_c$.

## 4. Closing the estimate

At every anchor $|U_0(x_n^0,t)-B(x_n^0,t)|\le C\delta$ by the cutoff bounds. Hence the comparison field in (X3) with $B$ in place of $U^\nu$ is uniformly bounded at the indicated boundary point through three derivatives by (G2), since the scaled distance to the anchor is bounded. The preceding compactness argument therefore gives a fixed $C_*$ such that, for each fixed $M_1$, along all exact bootstrap intervals,
$$
     \limsup_{\delta\to0}\quad
        \delta^{-1}\max_{\sigma,\,0\le j\le3}
           \|(d\partial_X)^j E_\sigma\|_\infty\le C_* .          \tag{X6}
$$
The supremum includes time. Otherwise choose times and boundary points violating the bound with fixed positive slack and apply the subsequence argument to them. The case $|u_n|/d\to\infty$ was needed for precisely this step. No uniformity of (X2) as $M_1\to\infty$ is being assumed.

Take $M_1>4C_*+1$, increasing it also to dominate four times the initial bound from §1 and Sobolev embedding. At sufficiently small $\delta$ the exact solutions on the bootstrap intervals then satisfy (G4) with half the constant. By §2 they cover (X1), proving (X2).

At $t_e=t_0-A_1d$, for $x=d X_r$ with $X_r$ **complex**, we have in particular
$$
          p^\epsilon(x,t_e)/\delta\longrightarrow f(sA_1-iX_r)
                  \quad (|\operatorname{Im}X_r|<sA_1+a),          \tag{X7}
$$
locally uniformly. In fact (X2) and the filtered bounds give locally bounded divided labels everywhere on this scaled strip by comparison with their values at its center. Apply (I9) on its central part and holomorphic uniqueness. This is the finite-$D_c$ case of the same argument.


## 5. The final time interval

Keep $\tau_e=\lambda t_e/M$ as the reference time in [symbol.md](symbol.md). Choose $0<a'<a$. Stop at $t=t_0+(a'/s)d$, with the physical strip width
$$
      H_f(t)=H(t_e)-s(t-t_e).
$$
It is positive with minimum at least $(a-a')d/2$ for small $\delta$. Indeed $Y(t_e)=sA_1d+O(\delta^3)$. This width satisfies (G1) since $-Y'(t_e)=s+O(\delta)$. Let $B_e=B(\tau_e)$ and on this last interval use the comparison
$$
             B_f=B_e-(\tau-\tau_e)H(B_e)\partial_X B_e,          \tag{X8}
$$
where $H(B_e)$ denotes the **matrix** in (W2). The correction avoids a logarithmic loss from the first derivative over the spatial range $d\ll|X|\ll1$.

Here are the bounds needed for (G5). The filtered field at the endpoint satisfies the derivative and tail estimates (G2) to all fixed orders on every line in its strip of height $O(d)$. It is within $O(\delta)$ of the corresponding outer trace $U_0(\cdot+i\sigma y(\tau_e),\tau_e)$ even on the smaller heights, by the first derivative bound and the width. Since $|\tau-\tau_e|=O(d)$, the correction in (X8) and its $j$th derivatives have size at most $C_j d(d+|x'|)^{-1/2-j}$ on $|x'|\le1$ with $x'=\operatorname{Re}X$, and decay as $C_j d\langle x'\rangle^{-2}$ elsewhere. This proves (G2) also for $B_f$. In the residual, time differentiation cancels the undisturbed first-order term. For clarity write $Q_d=d+|x'|$. The remaining terms near zero have bounds, also through five **scaled** derivatives,
$$
 \begin{split}
 |H(B_f)\partial_X(B_f-B_e)|&\lesssim d Q_d^{-3/2},\\
 |(H(B_f)-H(B_e))\partial_X B_e|&\lesssim d Q_d^{-1},\\
 |\nu J\partial_X^2 B_f|&\lesssim \nu Q_d^{-3/2}.
 \end{split}
$$
These follow directly by the product rule and $d\le Q_d$. Thus their scaled norm $|\cdot|_5$ is $O(1)$, including the decaying tails. The time integral is $O(d)$.

From (G5) and (X2) we have $|U^\nu-B_f|_5\le C d$ to the end. Indeed for any bootstrap constant $M_f$ the exponential factor is at most $\exp(C(M_f)d/\delta)$, tending to one. The norm equivalence constants and the coefficient of the residual in (G5) are independent of $M_f$. Choose it large enough for a strict improvement after Sobolev embedding, then take $\delta$ small enough and apply §2.

Throughout this interval take $x=d X_r$ and $t=t_0-d A$. In the interior of the limiting strip $|\operatorname{Im} X_r|<sA+a$ the scaled labels are locally bounded, including at the endpoint times. Indeed the background in (X8) differs by $O(\delta)$ from the terminal state on these bounded scaled windows by (O4), (U2)–(U3) and (G2). The error bound and scaled derivative estimates give the same order for the actual fields, with $O(\nu\delta/d)=o(\delta)$ velocity correction. The exact label transport equation from [outer.md, §2](outer.md) becomes
$$
        P_f^\delta(X_r,A)=p^\epsilon(dX_r,t_0-dA)/\delta,\qquad
        -\partial_A P_f^\delta+
          b_+(p^\epsilon,m^\epsilon)\partial_{X_r}P_f^\delta
                            =i\delta\,\epsilon^2 G[u^\epsilon].
$$
The forcing is $O(\delta)$ by Cauchy estimates on interior sets, just as in (I5), and the speed tends to $is$. Hence any subsequential limit, obtained by local compactness in space and time, obeys $P_A=isP_{X_r}$. By (X7),
$$
                  P(X_r,A)=f(sA-iX_r).                           \tag{X9}
$$
Indeed follow the straight characteristic to $A_1$, along which $sA-iX_r$ is fixed and the other edge recedes. The path stays strictly inside the scaled strip. This proves uniqueness of the limit and local uniform convergence, also when the terminal times are included.

On real $X_r$ use the Taylor expansion of (I10). For $A\ge A_1$ on bounded sets (I10) already applies, increasing $A_1$ initially if necessary. Since $a'<a<b_0/\kappa$ are arbitrary, this proves the half-plane assertion. In particular with $\epsilon$-independent data the proposed observable at the catastrophe itself is determined by the value $\Omega(0)$.

The argument does not provide continuation around intervening poles. Nor do we have the needed incoming strip and speed bounds for arbitrary data satisfying only (H). Those are limitations of the theorem.
