# Transition from Kerr to weak saturation

Consider a fixed unit pulse and a real constitutive parameter $b$,
$$
      \psi(x,0)=\operatorname{sech}x,\qquad V_b(u)=\frac{u}{1+b u}.
$$
We use the law only on the bounded state range of the construction. For $b<0$ it can be smoothly cut off outside a larger fixed interval, well before its singularity. Both signs remain focusing on the required range. We consider the local catastrophe hypotheses. The unit-width caveat about the literal common radius is in [cubic.md](cubic.md).

In this note coefficients with subscript $b$ refer to the **actual** equation and its own first catastrophe. Subscript zero denotes the cubic equation, not the dispersionless approximation. In particular write $u_{*,b}$ for the critical density, $t_{*,b}$ for the time, and
$$
 \begin{split}
 \xi&=\kappa_b \epsilon^{-4/5}\big(s_b(t_{*,b}-t)-ix\big),\\
 D_b^\epsilon(\xi)&=
 \frac{j^\epsilon}{u_{*,b}}+i q_b(u^\epsilon-u_{*,b})
                         -6ic_b\epsilon^{2/5}\Omega(\xi).
 \end{split}
$$
This centers the predictions anew when the medium changes, including in the comparison below. Let $p=p_{\rm pole}$. Let $iF_*(\xi)$ denote the full cubic coefficient (Se2) at $z=\xi/\kappa_0$, $w=\bar z$. Thus $F_*$ is real for real arguments. Put
$$
          C_*=\frac{6c_0\mu_0}{\sqrt{\beta_0\kappa_0^3}}
                              \frac{4s_0}{3}>0 .
$$
Here $\beta_0=1/(8s_0)$ is a dispersion coefficient. Let $\mathcal H$ be the function in (P1), with the normalization in [profile.md](profile.md).

**Transition.** As $b\to0$, $\epsilon\downarrow0$, one has
$$
 D_b^\epsilon(\xi)= i\epsilon^{3/5}
             \left[C_* b\,\mathcal H(\xi,0)+O(b^2)\right]
       + i\epsilon^{4/5}\left[F_*(\xi)+o(1)\right] .                \tag{Cr1}
$$
This holds on every fixed compact subset of $\operatorname{Re}\xi>p$, including in the real $C^1$ norm there. In particular if $b/\epsilon^{1/5}\to\lambda\in\mathbb R$, the divided discrepancy $\epsilon^{-4/5} D_b^\epsilon$ tends to
$$
                 i\big(F_*(\xi)+\lambda C_* \mathcal H(\xi,0)\big).
                                                                    \tag{Cr2}
$$
This is a varying-medium consequence of the fixed-data results. It makes no claim that arbitrary data depending on dispersion satisfy the conjecture.

## 1. Uniformity at the cubic law

We give details justifying the joint limit since two consecutive limits would not prove it. Use [the normalization of the initial curve](general.md) with $Q_b(v)=\int_0^v(1+b z^2)^{-1}dz$ and $\lambda_b=Q_b(1)$. For $b$ sufficiently close to zero these functions converge to the identity with all derivatives on any of the fixed discs used there. Their inverses use a common smaller disc and $\lambda_b$ stays bounded above and away from zero. The normalized law $V_b(\lambda_b^2 n)/\lambda_b^2$ converges in the same topology to $n$. Thus the small parameter used to obtain this closeness need not be the physical pulse amplitude in this problem. The same observation applies if the initial unit amplitude is replaced by $G(\operatorname{sech}x)$ with $G$ tending to the identity in (Gm1).

For precision consider any sequence of such curves and laws tending to the cubic unit pulse. The following uniform choices give convergence of the second coefficient along that sequence.

1. The tail discs, bounded inverse rectangles and neighborhoods of the first maximum in §§1–2 of [general.md](general.md) can be fixed throughout a small neighborhood of the cubic data. The Cauchy majorants on the rectangles and the implicit functions at the maximum give convergence of the inverse and all its required derivatives, including the derivatives at the endpoint in (Cm6) and (Se9). The nonzero factors after division by the displayed vanishing powers in the strip estimates retain strict bounds at the limiting cubic curve. The quadratic inverse bounds, path inequalities and energy metric bounds therefore have uniform constants. In this one-parameter family the Cauchy integrals and implicit functions also depend analytically on $b$ near zero. In particular $s_b,r_b,c_b,\kappa_b$ are their cubic values plus $O(b)$.
2. In choosing the orders in the precritical energy bounds and in (In10)–(In11), first bound the growth exponents using these uniform background constants, then choose the finitely many required orders, then the deficit parameter on the incoming slice. The finite Taylor estimates use common analytic discs. The strict metric and speed inequalities persist by the preceding point. The known profiles have common estimates on any slightly enlarged compact observation set since the pole margin can be chosen strictly. In (Lin2) the normalized solution is a fixed universal function times the scalar in (P1), with arguments scaled by positive constants tending to their cubic values. In particular the linear correction tends to zero locally uniformly with spatial derivatives. The large-argument bounds in [vertical.md](vertical.md) are uniform as well, using the same positive lower bound on $L\sqrt{r/2}$ and common sector and half-plane margins.
3. For the compactness arguments of [the incoming identification](inner.md) and [the extension](extension.md), a violation of the uniform estimate along a sequence tending to the cubic data would give the same extracted profiles for the **limiting** constants. In the first argument the vertical bounds use only the estimates of the previous point, so uniqueness gives the cubic profile. In the continuation argument keep the real translations used in (X3). Bounded translated windows are identified by that same incoming limit and holomorphic uniqueness. For translations escaping the window, the speed gain in [tails.md](tails.md) has a common lower constant since $2L-1$ stays bounded below and the strip comparisons in point 1 are uniform. The proof of (X6) thus gives the same fixed bound on the bootstrap intervals, and the final constant-speed step retains a common margin. This proves the availability of (L1) uniformly. All inequalities in (Re2)–(Re8) now have common constants. In particular, after subtracting the first **two** profiles the divided exact labels are locally bounded, including fixed spatial derivatives.
4. To identify the limit after division by $\delta^2$, $\delta=\epsilon^{2/5}$, use the incoming remainder (Li2) of [limit.md](limit.md). On fixed compact sets of $T>0$ the equations (Li6) for the limiting profiles reduce to (Se5) at the cubic parameters, and the incoming equations converge to this same equation. Indeed (Li3) uses (Tr3) with the common integrable bound $C(1+v)^{-5/2}$, and the terms involving the extra $U$ tend to zero. The background trace (Li8), reducing to (Se9), uses only finitely many continuous inverse coefficients. The bound (Li13), corresponding to (Se10), on the difference of the incoming and dispersionless remainders follows with common constants from the same argument using (Fo2), (Ve8) and the incoming comparison in [remainder.md](remainder.md). In estimating the difference all terms of the extra wave are included in both the trial and the subtraction. The new tails of degree $3/2-5j$ therefore do not weaken that bound. The rectangle uniqueness argument of [second.md, §4](second.md) identifies every subsequential limit with the cubic (Se7). To join to the observations, the bound (Li7) permits the additional integrable term $C/\sqrt T$ from $N_1 U_Z$. Its integral over $(0,T')$ vanishes with $T'$. At $T=\delta A$ the change of $U(Z,T)$ from $U(z,0)$ is $O_A(\delta)$ with the indicated margins, by (Lin2) and the $O_A(\delta)$ coordinate shift. Thus it contributes $O_A(\sqrt\delta)$ to the divided remainder. The identification in §5 of [second.md](second.md) applies to that remainder, and gives (Se2) at the limiting unit pulse. The argument also covers derivatives. Spatial Cauchy bounds on a common inner neighborhood give compactness with spatial derivatives, and the exact transport equation used in (Re9) gives convergence of the first scaled time derivative from these. This proves joint convergence without exchanging two successive limits.

For the specified $V_b$, direct differentiation in (Gm3) gives
$$
        \mathfrak R_b=
          b\sqrt{u_{*,b}}\frac{4+b u_{*,b}}{3+b u_{*,b}}
                  =\tfrac43 s_0 b+O(b^2).
$$
Combining this with (P1) and the second-coefficient limit proves (Cr1).

## 2. Consequences on the symmetry axis

For $b\ge0$, uniformly on every compact subinterval of $\xi\ge0$ on the real axis,
$$
          |D_b^\epsilon(\xi)|\asymp
                       b\epsilon^{3/5}+\epsilon^{4/5}
                   \qquad(b\to0,\ \epsilon\downarrow0).
$$
Both terms have strictly positive imaginary part there when present, by (Pos1) and (Se13). This rules out a loss from cancellation even in the transition range. In the opposite direction there is an exact cancellation at the catastrophe for a parameter depending on dispersion. Specifically for all sufficiently small $\epsilon$ there exists $b_\epsilon<0$ with
$$
         D_{b_\epsilon}^\epsilon(0)=0,\qquad
 \frac{b_\epsilon}{\epsilon^{1/5}}\longrightarrow
           -\frac{F_*(0)}{C_*\,\mathcal H(0,0)}.                   \tag{Cr3}
$$
Indeed at the center the current vanishes by reflection and the discrepancy is purely imaginary. It is continuous in $b$ at fixed $\epsilon$ on the small parameter interval. For example take a smooth cutoff of the law outside the common bounded state range. For fixed $\epsilon$, semilinear Schrödinger evolution with that cutoff depends continuously on the parameter in $H^1$ by the Duhamel formula, the one-dimensional product bound and Gronwall on bounded time intervals. The uniform bounds in §1 keep the cutoff inactive until the observation. The evaluation time is continuous in $b$. Choose two fixed negative ratios bracketing the right side of (Cr3). The uniform convergence in (Cr2) gives opposite signs at those endpoints. An intermediate zero exists, and every such selection in that bracket converges in ratio to the displayed value. This sign change concerns the signed correction to the leading law, with the local focusing assumption preserved.

## 3. Motion of the exact agreement point

For every fixed $\lambda\le0$, the limiting discrepancy in (Cr2) has exactly one real zero $\xi_\lambda$ in $(p,\infty)$. It is a real analytic function of $\lambda$ continuing through zero, with
$$
   \xi_0=\xi_*(0)\in(-0.048,-0.041),\qquad
   \frac{d\xi_\lambda}{d\lambda}
     =-\frac{C_*\mathcal H(\xi_\lambda,0)}
                   {F_*'(\xi_\lambda)+\lambda C_*\,\mathcal H_\xi(\xi_\lambda,0)}
                  <0 .                                             \tag{Cr4}
$$
In particular $\xi_\lambda=0$ at the ratio in (Cr3). For any $b/\epsilon^{1/5}\to\lambda$ there is exactly one real agreement point of the **original** observable with the leading prediction on any fixed compact real interval in $(p,\infty)$ containing $\xi_\lambda$ in its interior, for all sufficiently small $\epsilon$. It is locally unique also in the observation plane, and occurs at
$$
 x=0,\qquad
 t=t_{*,b}-\frac{\epsilon^{4/5}}{\kappa_b s_b}
                                     \big(\xi_\lambda+o(1)\big).
$$
For small positive $\lambda$ the conclusions about the agreement point and derivative hold on any such interval fixed first around $\xi_0$, with smallness depending on that interval.

In fact by [the cubic sign calculation](real.md), $F_*'>0$ on this real axis and is bounded below by a positive constant for $\xi\ge0$. At the left endpoint $F_*$ tends to $-\infty$. Use (Pos1) and boundedness of $\mathcal H$ to the right of zero to obtain strict increase and both signs for the sum in (Cr2) when $\lambda\le0$. The implicit function theorem gives (Cr4). At the limiting zero the antiholomorphic derivative vanishes by (Op2) and holomorphy of $\mathcal H$. The real differential is therefore invertible. Now use real $C^1$ convergence, reflection and the segment estimate of [real.md, §4](real.md). On a fixed compact interval strict bounds on the derivative and the two endpoint signs persist for sufficiently small positive ratios.

## 4. Fixed laws after removing the first correction

There is also a fixed-data consequence. Let $V$ be any one of the germs in [general.md](general.md) and take (Gm1). On a fixed compact real interval $J\subset(p,\infty)$ containing $\xi_*(0)$ in its interior, choose $G$ sufficiently close to the identity and $a>0$ sufficiently small, then fix them and $M>0$. Subtract **both** displayed terms of (Gm2) from the exact observable. For all sufficiently small $\epsilon$ this corrected discrepancy has just one real zero in $J$, locally unique in two dimensions. Its scaled location converges to the unique real zero of (Li1)'s coefficient there, which approaches $\xi_*(0)$ as $(G,a)$ approaches $(\mathrm{id},0)$. At the critical center, and uniformly on each prescribed compact real interval in $[0,\infty)$ for sufficiently close data, the corrected discrepancy has positive imaginary part of exact order $\epsilon^{4/5}$.

To see this put $X=x/M$, $\tau=at/M$ and divide the field by $a$. The new equation has dispersion $\nu=\epsilon/(aM)$, law $V(a^2 u)/a^2$ tending to $u$ on every fixed disc, and amplitude $G(\operatorname{sech}X)$. Use primes for quantities in this equation. Then
$$
  u_0=a^2 u'_0,\quad j=a^3 j',\quad q=q'/a,\quad
  s=as',\quad r=a^2 r'/M,\quad
  \kappa=(a^4/M)^{1/5}\kappa',\quad \xi=\xi'.
$$
The scale for $r$ follows also by scaling the quadratic relation between the spatial coordinate and the leading label in the inverse map. The observable and its first two terms are $a$ times their primed counterparts. The four-fifths coefficient thus scales by the positive factor $a/(aM)^{4/5}$. In primed variables the coefficient in (Li1) converges in real $C^1$ on compact sets to $iF_*$ by §1. Indeed apply the joint limit there along a diagonal choosing $\nu$ for each fixed datum small enough to approximate its coefficient by (Li1), with the actual first correction removed. For fixed data the same derivative argument as in §1 applies to (Li1). The assertions now follow by strict positivity, reflection and local injectivity as in §3. For noncubic germs at sufficiently small fixed amplitude, the **unsubtracted** first correction is nonzero throughout $J$ by (Pos1) and (Gm3).
