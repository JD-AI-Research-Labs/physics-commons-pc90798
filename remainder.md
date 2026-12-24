# Optimal remainder after the first correction for analytic focusing laws

Use the analytic germ and the pulses in [(Gm1)](general.md). For any compact $\mathcal K\subset\{\operatorname{Re}\xi>p_{\rm pole}\}$ we obtain
$$
 \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)=
    6ic\epsilon^{2/5}\Omega(\xi_\epsilon)
      -i\epsilon^{3/5} U(\xi_\epsilon/\kappa,0)
      +O_{\mathcal K}(\epsilon^{4/5}),\qquad \xi_\epsilon\in\mathcal K.
                                                                    \tag{Re1}
$$
The linear function of the coefficient $\mathfrak R$ here is the solution $U$ of (Lin2). For every such $\mathcal K$ with nonempty interior the error after these two terms has order **exactly** $\epsilon^{4/5}$ in every fixed $L^p$ norm of the scaled observation plane, $1\le p\le\infty$. No pointwise lower bound is asserted. For the cubic equation $U=0$ and [the cubic proof](sharp.md) suffices. For the saturable equation the result retains the nonzero term in (P1). Thus this estimate is for a modified formula with respect to Beyond 4(b).

We give the changes needed in the proof of (Q1). In particular the inner correction has different tails, the characteristic speeds are nonlinear and the metric no longer diagonalizes the physical label change at every spatial point. The estimates below account for these three changes. Notation involving a bar in the filter calculation still denotes the spatial filter unless conjugation is indicated explicitly.

## 1. Waves and the scalar equation

Keep $L=L(u_0)$, $K=1-L$, $s=S(u_0)$, $D_a=\sqrt{V'(a^2)}$, $S_a=aD_a$ and the label convention of [general.md, §3](general.md). There is no conflict with the pair of hodograph factors, which will not be used here. If $a$ is obtained by inverting the two physical labels $P,M$ then
$$
 a_P=a_M=-1/(4D_a),\qquad w=(P-M)/(2i),\qquad B_\pm=w\pm i S_a .
$$
Write $\sigma$ for the linear Taylor polynomial of $-i/(8 S_aD_a)$ at $\sqrt{u_0}$. These formulas apply to the real part of the Grenier amplitude in the exact system (J2). In the observable labels the argument is instead the square root of the density.

In (In2) let $\mathcal B,C_2$ use the constants $C_1,C_2,C_3$ of [linear.md, §4](linear.md) with the actual $L,L_m$. Add
$$
                   \delta^{3/2} U(z_\pm/d,\rho/\delta)
$$
to the wave $A_\pm$, and add $U_j(z_\pm,\rho)$ of [(Ve3)](vertical.md) to each $A_j^\pm$ at positive orders. Thus $A_0^\pm$ uses the corrected constants and no $U$ term. Use [the corrected matching estimates](focus.md) with these waves. For one sign suppress its index and put $z=z_\pm$, $F=\mathcal F_\pm$, $W=A-F$,
$$
  L_e=L+\mu\sqrt\rho\,L_m,\qquad
  \beta_e=\beta+\mu\sqrt\rho\,\beta_m,\qquad
  N=-r z/(\mu\sqrt\rho).
$$
Here $\beta_m=-\beta S_m/s$. The exact identity replacing (In5) is
$$
\begin{split}
 A_\rho+L_e A A_z-KN A_z+\beta_e\epsilon^2 A_{zzz}
     ={}&L WW_z+(L_e-L)(A A_z-F F_z)\\
       &-K N W_z+(\beta_e-\beta)\epsilon^2 W_{zzz}.
\end{split}                                                        \tag{Re2}
$$
The derivative in $\rho$ is at fixed $z$. This follows by adding (Lin9) in physical variables to the equation for $F$. The identity also holds at order zero without dispersion, and through each fixed order as a formal coefficient identity by (Ve3). Thus higher matching uses the actual correction, including the contribution from $U$.

## 2. Incoming estimate

First use the incoming ranges and lengths of (In1)–(In8) with $\Theta=h/\rho$. Keep the comparison (In3)–(In4), using the exact inverse on the new labels and the new $\sigma$. By [(Ve1)](vertical.md), for $l=h_\pm$ the added term in $A_\pm$ and its remainder after order $N$ have local sizes
$$
                 O(l^{3/2}\eta_l^2),\qquad O(l^{3/2}\eta_l^n),
           \qquad \eta_l=\epsilon l^{-5/2},\quad n=2N+2.
$$
This uses the homogeneity of $U_j$. Each spatial derivative costs $l^{-2}$ and a moving derivative at fixed $z_\pm$ costs $l^{-1}$. These are upper bounds for the added terms only. The estimates of $H_\pm,J_\pm$ and moving derivatives following (In9) consequently persist. In particular $W=O(h^{3/2})$ on the lower half for the plus wave, with respective factors $\eta_h^{2j}$ at positive orders, $\eta_h^n$ for the remainder. For the terms on the right of (Re2) the sizes before truncation are
$$
           O(h),\quad O(\sqrt\rho\sqrt h),\quad
           O(h^{3/2}/\sqrt\rho),\quad O(\sqrt\rho\sqrt h\,\eta_h^2).
$$
The error after retaining degrees below $n$ gains a factor $\eta_h^n$ relative to $h\Theta^2$, by finite products as in (In6), using two fewer degrees in the last factor with explicit $\epsilon^2$. The new $h^{3/2}/\sqrt\rho$ term is $h\sqrt\Theta$.

We justify (In7) for this comparison. With $a_e$ the amplitude at the lower endpoint $(0,m_b)$ in label coordinates, we have
$$
 \begin{split}
 a_d-a_e&=O_x(h),\qquad D_{a_d}\sigma(a_d)=-i\beta_e+O_x(h),\\
 B_+(P,M)-B_{e,+}
     &=-iL_e P+iK(M-m_b)+O_x(h^2\Theta^2)
 \end{split}                                                       \tag{Re3}
$$
when $P=O_x(h)$ and $M-m_b=O_x(h^2/g+h^2\Theta^2)$ with also $M-m_b=O_x(h)$. Indeed $p=O_x(h)$ and $m-m_b=O_x(h^2/g)$. At the endpoint the derivatives of the velocity are $-i(L_e+O(\rho))$ and $i(K+O(\sqrt\rho))$ by $m_b=\mu\sqrt\rho+O(\rho)$. The quadratic remainder is $O_x(h^2)$ and $\sqrt\rho/g\le1$. The inverse amplitude and $D_a$ have bounded derivatives in the relevant ranges. In replacing $M-m_b$ by $N$ the corrected matching bounds of [focus.md](focus.md) have cost $O_x(h^2\Theta^2)$. The same bounds give all of (In8) for the corresponding coefficients with the new $\sigma$.

Here are the changes in the incoming residual calculation.

* In the hatted transport products use the analytic truncation argument of [hybrid.md, §4](hybrid.md), with $\epsilon$ replaced by $\lambda' h^{5/2}$ after taking spatial derivatives and with $\lambda'$ on a small fixed circle. Positive-order increments in either label are $O_x(h)$ there. Those in the second label are also $O_x(h^2\Theta^2)$ by (In8). Speed terms at least quadratic in the increments therefore cost $O_x(h)$ after multiplying by the gradient, before extracting the degree tail. The linear speed change multiplying a background derivative has degree below $n$. In the remaining products freeze the plus derivative at $-iL_e$ at cost $O_x(h)$ by (Re3). For the second equation each surviving transport product contains a positive-order differentiated opposite label or a quadratic speed remainder. The pressure difference $V(a^2+b^2)-V(a^2)$ costs $O_x(h^3)$ before its derivative, because $\widehat b=O_x(h^{3/2})$ on the circle. Freezing $D_a$ at $D_{a_d}$ in $\epsilon D_a b_{xx}$ costs $O_x(h)$, while the remaining highest coefficient uses (Re3). All errors with the circle bound gain $\eta_h^n$ by Cauchy's estimate.
* In the $b$ equation, besides the products in (In9), the inverse amplitude in $\epsilon a_{xx}/2$ now has a degree tail. The affine Taylor terms in the label increments have degrees at most $2N$ before multiplication by $\epsilon$. The nonlinear remainder is $O_x(h^2)$ on the circle. After two spatial derivatives and multiplication by $\epsilon$ this costs $O_x(\sqrt h)$ there. Odd parity gives degree at least $n+1$ and hence a factor $\eta_h^{n+1}$.
* For the changes from hatted to full fields, the plus-speed increment is $-iL_e H_++O_x(h^2\Theta^2\eta_h^n)$ by (Re3) and the tail bounds. Apply the integral first derivative formula on the label segment, so the error carries the tail factor. The transported $H_+$ has the full speed in (Re3). The common dispersion changes by $i\beta_e\epsilon^2\partial_x^3 H_+$ to the accuracy of (In7), using $D_{a_c}-D_{\hat a}=O_x(h\eta_h^n)$ and (Re3). The pressure difference changes with the same extra factor $\eta_h^n$ in its bound. This gives exactly the high-degree part of (Re2) with the sign in (In9). The crossed term in the other label still has coefficient $\beta/(2s)$, since an $O(\sqrt h)$ error in its cancellation is allowed. In the $b$ equation the inverse amplitude change is $-(H_++H_-)/(4D_{a_d})+O_x(h^2\eta_h^n)$ by the same Taylor estimate. Its positive coefficient derivatives cost $O_x(h)$ after scaling by $h^2$ per derivative. The remaining cancellation is now
$$
       \sigma(a_d)(w_c-B_{e,+})+1/(8D_{a_d})=O_x(h)
$$
  by $w_c-B_{e,+}=-iS_{a_d}+O_x(h)$ and the Taylor error of $\sigma$. The remaining moving derivatives and small opposite wave satisfy the estimates of [ingress.md, §3](ingress.md).

This proves (In7). On regular parts the tail estimates used there apply with the extra homogeneous coefficient of degree $3/2-5j$. Its decay for $j\ge1$ and (Ve1) give square-integrable tails with all required derivatives. At the initial time the corrections to the data are still $O(\epsilon^n)$ in the strip norm. We give the modification of the energy argument in §4 below.

## 3. The extended strip

We verify the replacement for (Q6) using the scales and notation of [sharp.md](sharp.md). In (Q4) now use the waves of §1, $K=1-L$, $a_c$ the exact inverse, and $b_c$ with $\sigma(\Pi a_d)$ as written. Take
$$
     D'=h+y^3+\sqrt h\, y,\qquad
     E'=eD'+\rho^{-3/2}\epsilon^2 h^{-2},\qquad
     B=\sqrt\delta\,(\delta/h)^4,\qquad y=h/\sqrt\rho .
$$
We will show on the lower half
$$
                R_+=O(E'),\qquad R_-,R_b=O(E'+B),                \tag{Re4}
$$
including derivatives with the convention of §1 of [sharp.md](sharp.md). The same statement with the two labels interchanged holds on the upper half.

### 3.1 The filtered fields

The estimates (Q3) continue to hold locally. Indeed by (Ve1) and bounded-argument regularity the added wave and its moving derivative cost $C l^{3/2} e_l$ and $C l^{1/2} e_l$, including derivatives with the indicated costs. For the primitive replace $l^2$ by $l^2+b$ and integrate as in (Q3). At infinity this additional primitive is $O(\epsilon^2(1+v)^{-3/4})$, since the added wave there is $O(\epsilon^2(1+v)^{-7/4})$. Its moving derivative is $O(\epsilon^2(1+v)^{-5/4})$ after integration. These estimates also give (Q5) locally. Off the central region use the square-integrable majorant
$$
                   C\epsilon^2(1+\rho^{-3/2})(1+v)^{-3/4}          \tag{Re5}
$$
for the residual and its derivatives, by the background equations, the wave estimates just given and the regular input estimates of (Sm6). In particular the difference between applying a smooth analytic coefficient to a filtered background and filtering the coefficient itself is rapidly small in $d$ on the regular part with rapid spatial decay. This follows by the same Taylor argument as (Q2), first subtracting any spatial constant at infinity.

Equations (Q7)–(Q8) hold with $T$ in (Q7) denoting the opposite remainder, distinct from the time variable. In those formulas use the full edge speed $B_{e,+}=B_+(0,m_b)$ in place of its cubic expression and replace $D$ by $D'$. In fact the background still satisfies the bound with $h+y^3$. For example, Taylor expanding $S$ at the endpoint in $B_+$ gives the bounds on the speed differences in (Q8). Moreover the filtered labels differ from the edge pair $(0,m_b)$ by $O(h)$ with our derivative costs, by (Q7). The difference from the reference in (L1) is $O(\delta)$ in supremum on the two boundaries. For the nonlinear inverse use (Sm1) or the first derivative bound and $O(d)$ displacement of the input, then the bounded differential of the inverse. The derivatives for (L2) follow from (Q8), and the region of regularity is the one in [general.md](general.md).

For clarity, the following filter estimate also applies to the analytic velocities and the inverse amplitude in this section. Put $q_0=(p,m)$, $q_e=(0,m_b)$ and let $G$ be one of these analytic functions. On the contour used in (Q2), $q_0-q_e=O(h)$. Thus
$$
                  \Pi G(q_0)-G(\bar q_0)=O(h^2 e).
                                                                    \tag{Re6}
$$
Subtract the affine Taylor polynomial at $q_e$. For degree at least two the proof of (Q2) works by Taylor expansion of the input in the spatial displacement, followed by composition. The constant and linear terms have canceled identically. Every surviving spatial Taylor product retains at least two factors from the increments or their derivatives, giving $h^2$ before counting derivatives. Equivalently use Taylor's formula with bounded higher differentials on the local state disc, separately for the two spatial Taylor evaluations. The remainder at spatial order three gains $(d/h^2)^3\le e$. The nonlocal part of the integral has arbitrary powers of $d$ by the Schwartz bound. This proof includes all required differentiated estimates. The same calculation gives $O(h^2 e)$ for the analytic remainder after subtracting another affine polynomial with coefficients depending on time only.

### 3.2 Transport and dispersion

In the plus equation expand the speed as
$$
 B_+(P,M)=B_{e,+}-iL_e P+iK(M-m_b)+J(P,M).
$$
For the input and output pairs in (Q7)–(Q8), $J=O(h^2)$ including spatial derivatives. This uses $M-m_b=O(h^2/g)$ on the input. On the output use also
$$
 \sqrt\rho\, |H_-|\lesssim h^2,\qquad
 \sqrt\rho\, |C_+|\lesssim h^2 .
$$
For the first inequality use $\sqrt\rho\,g e_g\le g^2 e_g\le h^2$. The derivatives of $J$ with respect to the pair have bounds $O(h)$ and $O(\sqrt\rho+h)$ respectively. Thus the product of $J$ with the differentiated label changes by $O(eD')$ when replacing the filtered background by the output and comparing with the filtered product. In detail the filter errors use (Re6) and (Q2), costing $O(he)$, and the plus change has size $O(h e)$. For the opposite label
$$
 (\sqrt\rho+h)\big(|H_-|+|C_+|\big)
     \lesssim h^2 e(1+y),
$$
by $|H_-|\lesssim h e(h/g)^4$ and (Q5). Multiplication by $C/h$ gives the required bound since $h(1+y)\lesssim D'$. The gradient change itself is $O(e/h)$ and $J=O(h^2)$ on the segment. All estimates use the same spatial derivative convention.

For the affine part of the speed the proof of (Q9) now applies with $L_e$ for $L$ in the transport. We detail the error in using (Re2) in place of (In5). Locally $W=O(h^{3/2})$, and $W-\Pi W_0=O(h^{3/2}e)$ by §3.1 and (Q3), where $W_0=A_0^+-F_0^+$. In the four terms on the right of (Re2), differences from their filtered order zero are bounded respectively by
$$
       C he,\qquad C\sqrt{\rho h}\,e,\qquad
       C\sqrt h\,y e,\qquad C\sqrt{\rho h}\,e .
$$
For the nonlinear products use (Q2) with the individual increments as in (Q9). All fit $O(eD')$. In particular the term involving $N$ explains the extra summand in $D'$. This proves (Q9) to accuracy $O(E')$.

In the opposite equation replace the affine speed in (Q10) by the true one. The filter error in the speed is $O(h^2 e)$ and its product with the filtered gradient costs $O(he)$ by $g\gtrsim h$. For the product commutator subtract $B_-(0,m_b)$ in the speed and $ir/(\mu\sqrt\rho)$ in the gradient, leaving $O(h)$ and $O(D'/h)$ before gaining $e$ as in (Q10). In the change from the filtered pair to the full trial pair the derivatives may be frozen at the critical state at cost $O(g)$, giving a residual of size $O(ghe/g)=O(he)$. The frozen coefficient against $H_+$ is $-iK$, so the same primitive cancels the leading term. The relative velocity of the two waves is unchanged to $O(g)$ and the differentiated crossed terms have precisely the bounds in §3.2 of [sharp.md](sharp.md).

For the common dispersion term use
$$
       D_{a_c}=D_{a_e}+O(h),\qquad
       D_{a_e}\sigma(a_d)=-i\beta_e+O(h)
$$
on the respective lines, with the latter estimate also for $\sigma(\Pi a_d)$. The derivative statement of [(Fo2)](focus.md) at order zero now gives (Q11) with the left side multiplied by $D_{a_e}$. The error $O(h)$ in the exterior coefficient contributes $O(he)$ to the dispersion. The second derivative of $\Pi\beta_0$ is bounded independently by $C h^{-5}$ using (B1). The derivative of the analytic pressure difference is $O(\epsilon^2 h^{-4})$ by (Q8). These facts give (Re4) for the labels.

### 3.3 Imaginary amplitude and joining

Use the filtered order-one equation of §4 of [sharp.md](sharp.md), which has the identical form for all these laws with the actual $a_d,w_d$. Replace the affine identity for $a_c$ there by
$$
             a_c-\Pi a_d=
                -\frac{H_++H_-}{4D_{\Pi a_d}}
                         +O(h^2 e(1+y)).
$$
Indeed expand at the filtered pair and use (Re6) and (Q5), retaining the two linear wave increments. The positive derivatives of the coefficient cost $O(h)$ after scaling by $h^2$ per derivative. The remaining second-derivative coefficients of (Q12) are
$$
        \pm\sigma(\Pi a_d)(w_c-B_{e,\pm})+
                           \frac1{8D_{\Pi a_d}}=O(l).
$$
Use $w_c-B_{e,\pm}=\mp i S_{a_c}+O(l)$ with its own length $l$ and $a_c-\Pi a_d=O(he)$. The Taylor remainder in $\sigma$ is $O(g^2)$. This proves the last assertion of (Re4).

For the initial comparison (Q13)–(Q14), the corrected positive-order matches and the differentiated background match are supplied by [focus.md](focus.md). The filter commutator with $\sigma(a_d)$ uses the constant $\sigma(a_e)$ on the lower line, and the nonlinear inverse takes label differences to field differences with bounded scaled derivatives. The squared tail norm still converges by (Re5). At $\rho=T_b\delta$ the terms in the **field**, without a time derivative, need only the factor $1+\rho^{-1/2}$ in place of $1+\rho^{-3/2}$ in (Re5). Thus the comparison with (In4) still costs $O(\delta^3)$ in the norm at that slice.

## 4. Energy estimates with a variable amplitude coordinate

Use the same physical unit conversions as in (L4). In (In10) replace $S_0$ by the metric
$$
          S_{\rm ref}=\operatorname{diag}(1,2\theta,2\theta),
               \qquad \theta=D_{a_e}.
$$
The two edge amplitudes agree by symmetry. For the later estimate (Fi5) use the same choice at the reference time in [symbol.md](symbol.md), equal to the current time throughout the interval needed here for small enough $\delta$. Its logarithmic derivative costs $O(\rho^{-1/2})$, admissible in both estimates. The commutator and exact principal-coefficient bounds in (R4), (G7) and §§2–3 of [coverage.md](coverage.md) were verified for these laws in [general.md](general.md). In the incoming estimate, the required bound on positive scaled derivatives of the trial with constants independent of $N$ is obtained as in (R3) by increasing the initial deficit parameter $R$ after $N$. The added tails are smaller than the majorants there. For (Fi5) these bounds follow from (L1) and (L2).

For (In10) we need (G6) on recessed lines with $Y'$ unchanged. The bounds of (S1) hold throughout the original strip. Thus the two modulus bounds and same-sign argument in (G6) are unchanged. Where the real part of its off-diagonal average is less than $C_b/2$, the gap in modulus is uniform by compactness, strict horizontal comparison on either outer boundary and the maximum modulus principle inside. The tails are uniformly small, and at the terminal collapsed line the only point of equality is the center, where that average equals $C_b$. Thus (In10) holds with this metric. In (Fi5) the crest comparison is made on the original boundary as in (G7), using the $O(\delta)$ bound for the difference between the exact and reference fields on the enlarged lines. The metric still commutes with the skew matrix $J$ in (W2). Hence the frequency argument retaining both kinds of damping in (Fi5) is unchanged.

One more change is needed on the forcing side. In physical variables let $G$ be the residual in the field coordinates $(w,a,b)$. Its relation to (J2) is
$$
 R_\pm=-2D_{a_c}G_a\pm i G_w,\qquad R_b=G_b.
$$
Thus the parallel component of $S_{\rm ref}G$ on the lower line is $-iR_+/\sqrt2$ plus a multiple of
$$
               (D_{a_c}-D_{a_e})(R_++R_-)/D_{a_c}.                \tag{Re7}
$$
This coefficient is $O_x(h)$ in the local region by (Re3) or (Q7)–(Q8), including the derivative costs. In the incoming argument this retains the first bound of (In7) for the parallel component. In the later estimate the extra mixing of $B$ costs $O(h B)$, with $L^2$ norm $O(\delta^{5/2})$ on the boundary and $O(\delta^{7/2})$ after time integration. Away from the central region all the coefficients are bounded with fixed derivatives. For the perpendicular component the transformation uses only bounded coefficients with bounded scaled derivatives on the inner half-strip, so the sum of the two residual bounds suffices. Apply the shift argument of (In11) and (Fi6) to the **actual analytic field residual** after the spatially constant change of metric and differentiation. This avoids commuting the spectral projections with variable coefficients. Reflection gives the estimates on the other side.

The new term $e\sqrt h\,y$ in $E'$ has spatial norm at most $C\delta^{5/2}\rho^{-1/2}$ uniformly on inner lines, by integrating $\delta^{10}h^{-7}/\rho$. The time integral of this norm is $O(\delta^3)$ and the integral of its square times $\rho$ is $O(\delta^6)$. The alteration in (Re5) also satisfies both integral bounds since the spatial weight is still square-integrable. Equations (In10)–(In11) and (Fi1)–(Fi6) now prove the same initial and final estimates, with supremum error $O(\delta^2)$ up to $t_e$.

## 5. Upper and lower bounds on the observation windows

At $t_e$ the extra wave in §1 contributes
$$
        \delta^{3/2} U(s A_1-iX,0)+O(\delta^{5/2})
$$
on the compact sets of [sharp.md, §6](sharp.md). Indeed the scaled argument differs by $O(\delta)$ and $T=A_1\delta$, with bounded derivatives of $U$ on compact subsets by (Lin2). All other steps there use the same estimates, with the physical inverse of §1 here. In particular the conversion from the two comparison labels to the exact Madelung labels costs $O(\delta^2)$, and (X9) propagates the two analytic profiles with an error of that same order over the last interval. Write $A_r=(t_0-t)/d$, $X=x/d$, $z=sA_r-iX$, $w=sA_r+iX$. The exact Madelung labels $p,m$ in this section satisfy
$$
  p=\delta f(z)+\delta^{3/2}U(z,0)+O(\delta^2),\qquad
  m=\delta f(w)+\delta^{3/2}U(w,0)+O(\delta^2) .                   \tag{Re8}
$$
These estimates include any fixed number of $X$ derivatives on smaller complex neighborhoods. Their first $A_r$ derivatives also satisfy them by the two equations with $O(\delta^2)$ right sides after subtracting their constant transport speeds. The linear part of the observable is $-ip$, proving (Re1).

For the lower bound define $E_\delta$ by dividing the error in (Re1) by $\delta^2$. As in [optimum.md](optimum.md), on the real slice $\partial_{\bar z}=(2s)^{-1}\partial_{A_r}-(i/2)\partial_X$. With $a=\sqrt{u^\epsilon}$, the exact plus equation is
$$
  2s\partial_{\bar z} p=(B_+(p,m)-is)p_X
                  -\frac{i\delta}{2}\partial_X(a_{XX}/a).
$$
Here $B_+-is=-iL p+iK m+O(\delta^2)$, $a=\sqrt{u_0}-(p+m)/(4D_*)+O(\delta^2)$, $D_*=\sqrt{V'(u_0)}$. The two subtracted terms of $p$ in (Re8) are holomorphic in $z$. Consequently
$$
  2s\partial_{\bar z}
    \frac{p-\delta f(z)-\delta^{3/2} U(z,0)}{\delta^2}
       =-rL+K f(w) f'(z)+\beta f'''(w)+O(\sqrt\delta)
$$
by $\beta f''+L f^2/2=rLz$. The observable through second degree is
$$
          -ip+\frac{i}{4s}\big((1+K)p^2+2Kpm-Lm^2\big).
$$
To check the coefficient, the quadratic term in $u$ is $(1-u_0 V''_0/V'_0)(p+m)^2/(16 V'_0)$ by differentiating the amplitude coordinate, and $1-u_0 V''_0/V'_0=4K$. All cubic remainders retain their order under the indicated first derivatives. This yields
$$
   \partial_{\bar z}E_\delta=
        \frac{iK}{2s}\big(f(z)f'(\bar z)-f'(z)f(\bar z)\big)
                                      +O(\sqrt\delta).             \tag{Re9}
$$
In the admissible range $K>0$. The fixed test on an interior disc in [optimum.md, §2](optimum.md) therefore proves the lower bound, including $p=1$ and $p=\infty$ for the norm exponent. This proof determines the nonholomorphic part of any subsequential second-order limit. The calculation in [limit.md](limit.md) fixes its holomorphic part by incoming matching.
