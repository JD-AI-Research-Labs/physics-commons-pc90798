# The first singular outer coefficient

Take the pulse in [datum.md](datum.md) and the physical variables and constants $t_0,u_0,q,s,\Lambda,r,c,\kappa$ of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820). Write
$$
   z=s(t_0-t)-ix,\qquad \xi_\epsilon=\kappa\epsilon^{-4/5}z .
$$
Let $U,J_2$ be the coefficients of $\epsilon^2$ in [the precritical expansion](wave.md), so on every fixed earlier interval
$$
  u^\epsilon=u_d+\epsilon^2 U+O(\epsilon^4),\qquad
  j^\epsilon=u_d v_d+\epsilon^2 J_2+O(\epsilon^4).
$$

**Result.** As $(x,t)\to(0,t_0)$ through real points with $t<t_0$,
$$
 \begin{split}
 \frac{u_d v_d}{u_0}+iq(u_d-u_0)&=-i\sqrt{2r z}+O(|z|),\\
 \frac{J_2}{u_0}+iqU&=-\frac{iq}{8\Lambda}z^{-2}
                                   +O(|z|^{-7/4}).
 \end{split}                                                       \tag{O1}
$$
The square root is principal. In particular
$$
 U(0,t)\sim-\frac{1}{8\Lambda s^2(t_0-t)^2},\qquad J_2(0,t)=0 .
$$
More generally, on rays $x=\eta X,\ t=t_0-\eta T$, the coefficients multiplied by $\eta^2$ tend as $\eta\downarrow0$ to
$$
 \left(-\frac{\operatorname{Re}(sT-iX)^{-2}}{8\Lambda},
       \ \frac{u_0q\,\operatorname{Im}(sT-iX)^{-2}}{8\Lambda}\right)
                                                                    \tag{O2}
$$
in the order $(U,J_2)$, uniformly for $(X,T)$ in compact subsets of $T>0$.

These are asymptotics of the **coefficients** obtained by expanding first at fixed earlier times. Section 5 compares them with the large-argument expansion in the problem. Section 6 identifies the next singular power within the same coefficient of $\epsilon^2$. The argument does not estimate the dispersive remainder at $t_0$ or on the proposed $\epsilon^{4/5}$ scale.

## 1. Analyticity needed for the linear hierarchy

The proof will use the two complex incoming characteristics in [strip.md](strip.md). We first justify that the coefficients determined by (W5) can be used there, including on the strip boundaries at each earlier time.

Fix $\tau_1<\tau_*$ in the scaled variables of [wave.md](wave.md). The background is analytic a uniform positive distance beyond the two boundaries $|\operatorname{Im}X|=y(\tau)$ on this time interval. Indeed one has regular inverse charts at the boundary, compactness on bounded regions and uniform analytic tails. Shrink this extra distance so the rational coefficients are also regular. For the linear hierarchy one can replace the width in (W4) by
$$
                   h=y+\delta e^{-L\tau}
$$
for $L$ sufficiently large and $\delta>0$ small. Keep the metric chosen at $y$. By the uniform bounds for one extra spatial derivative, the right side of (W3) can increase by at most $C\delta e^{-L\tau}$. Taking $L>C$ leaves a strictly negative coefficient of $\mathcal D$ in (W4), bounded away from zero on this fixed interval. All other estimates in the linear construction are unchanged. Uniqueness on the narrower strip identifies the coefficients. The same induction applies to any fixed finite order. Here we use only the first two linear problems.

They are jointly analytic in space and time locally around each point of the original closed strip at an interior time. To check this, proceed inductively in (W5) with analytic forcing and analytic background. Cauchy–Kovalevskaya on a small spatial disc gives a local analytic solution with the data at that time. The already constructed solution, continuous in real time on smaller discs, agrees there. In fact continuity follows by truncating the Fourier integrals, since the wider strip gives uniform tail control. The equation then holds on smaller discs by spatial continuation and time integration. For uniqueness of the difference with zero initial data, iterate the time integral of the first-order linear equation, losing a total disc radius $d$ in $n$ equal steps. Cauchy's estimate bounds the result by a local supremum times $(Cn|\tau-\tau_{\rm initial}|/d)^n/n!$, which tends to zero for a sufficiently short interval. This proves the claimed agreement.

Consequently $U,J_2$ from (W7) and the coefficient $V_2=(J_2-v_d U)/u_d$ of $v^\epsilon=j^\epsilon/u^\epsilon$ are analytic in a neighborhood of each point of the incoming segments sufficiently close to the catastrophe, excluding their common endpoint. The background density stays close to $u_0>0$ there by (S7)–(S9) and the inversion on the imaginary axis. No complex nonvanishing assertion on the exact dispersive solution is needed.

## 2. Coordinates that remove the singular linear coefficients

Write $u=u_d,\ v=v_d$ when no superscript is given. Use the functions
$$
 Q(u)=\arctan\sqrt u,\quad q(u)=2Q'(u),\quad S(u)=\sqrt{uV'(u)},\quad
 L(u)=\frac{3V'(u)+uV''(u)}{4V'(u)},\quad
 K=\frac{1}{2iS},\qquad \Gamma=\frac{L}{2S}.
$$
Their values at $u_0$ carry a subscript zero, with $q_0=q$, $S_0=s$ and $L_0=\Lambda/(4V'_0)$. Below $p,m$ denote independent complex labels,
$$
     p=2(Q(u_0)-Q(u))+iv,\qquad m=2(Q(u_0)-Q(u))-iv.
$$
They are conjugates at real precritical points. Write $b_\pm=v\pm iS$. Direct differentiation gives
$$
 u_p=u_m=-1/(2q(u)),\qquad b_{+,p}=-iL,\qquad b_{-,m}=iL .
$$
The inverse physical functions $\mathsf x,\mathsf t$ are analytic in the labels near $(0,0)$ by §3 of [datum.md](datum.md). Set $D=-\mathsf t_p,\ E=-\mathsf t_m$. The inverse equations and their compatibility give
$$
 \mathsf x_p=-b_-D,\qquad \mathsf x_m=-b_+E,\qquad
 D_m=E_p=\Gamma(D+E),\qquad
 \partial_x=K(D^{-1}\partial_p-E^{-1}\partial_m).
                                                                    \tag{O3}
$$
The last formula is used where $DE\ne0$.

At the origin $D=E=0$ and $D_p=E_m=a$ by reflection. Since $\mathsf t_{pm}=0$ there and $\mathsf t_{vv}=-f_{vvv}/u_0$, one has
$$
       a=\tfrac12\mathsf t_{vv}(u_0,0)=\frac{1}{2sr}>0
$$
where the derivative in $v$ is at fixed $u$ at the critical state. With $\sigma=|p|+|m|$ this gives
$$
 \begin{split}
 \mathsf t&=t_0-\tfrac a2(p^2+m^2)+O(\sigma^3),\\
 \mathsf x&=\tfrac{isa}{2}(p^2-m^2)+O(\sigma^3),\\
 D&=a(p+\tfrac12\Gamma_0 m^2)+O(|p|\sigma+|m|^3),\\
 E&=a(m+\tfrac12\Gamma_0 p^2)+O(|m|\sigma+|p|^3).
 \end{split}                                                       \tag{O4}
$$
The coefficients of $m^2$ in $D$ and $p^2$ in $E$ follow by differentiating (O3). On the real branch $z=sa p^2+O(|p|^3)$. Since $p$ is positive on the earlier central ray close to the endpoint, continuity on the real precritical neighborhood yields $p=\sqrt{2rz}+O(|z|)$. Indeed $|\arg z|<\pi/2$ separates the two roots uniformly as fractions of their modulus. This proves the first line of (O1).

Let $P,N$ denote the coefficients of $\epsilon^2$ in the two labels evaluated on the dispersive fields. Thus
$$
                    P=-q(u)U+iV_2,\qquad N=-q(u)U-iV_2 .
$$
Write
$$
                  G=\partial_x\left(\frac{u_{xx}}{4u}
                                     -\frac{u_x^2}{8u^2}\right).
$$
On any fixed real precritical compact set the density is bounded away from zero for all sufficiently small $\epsilon$. The exact Madelung equations there are the two equations of the problem with $\epsilon^2 G[u^\epsilon]$ added to the right of the velocity equation. This follows by substituting the local polar representation of the wave. In the $p,m$ equations the right sides therefore have signs $+i$ and $-i$ times this term. Equating coefficients gives
$$
 (\partial_t+b_+\partial_x)P+(b_{+,p}P+b_{+,m}N)p_x=iG,
 \qquad
 (\partial_t+b_-\partial_x)N+(b_{-,p}P+b_{-,m}N)m_x=-iG .
$$
The coefficient comparison is justified by (W6)–(W7) in arbitrarily high spatial regularity, taking the time derivative distributionally. These identities continue analytically where the background inverse and the coefficients are regular.

Put
$$
                Z=D P/K,\qquad H=-E N/K,\qquad F=2SDEG.
$$
In the inverse coordinates the two characteristic derivatives above are $-E^{-1}\partial_m$ and $-D^{-1}\partial_p$. By the product rule and (O3),
$$
     Z_m=F+K b_{+,m}(Z-H),\qquad
     H_p=F+K b_{-,p}(Z-H).                                         \tag{O5}
$$
For instance $(D/K)_m=b_{+,m}D-b_{+,p}E$. Thus the coefficients of the unknowns in (O5) are regular even at the corner.

## 3. Where the incoming data come from

For small positive real $p,m$, the state has real $u$, imaginary $v$ and real time. It lies on the imaginary spatial segment between the two incoming characteristics. Here are details, including the behavior on the two axes.

In the labels of [datum.md](datum.md) one has
$$
 p=2\lambda(\cosh B-\cos\alpha),\qquad
 m=2\lambda(\cosh B-\cos\beta).
$$
In particular the axes $m=0$ and $p=0$ locally represent the upper and lower curves of §1 of [strip.md](strip.md), respectively. The other label increases from zero along each curve as one goes backwards. On the nonnegative quadrant near zero, both $D$ and $E$ are positive except at the origin by (O4). A nearby fixed-time level set in this quadrant is a decreasing arc joining the axes. Indeed time decreases in either variable and (O4) bounds both labels by a constant times $\sqrt{t_0-t}$. We may take the initial square small enough that the entire arc through each of its points stays in the chart. Along the arc at fixed time, $\mathsf x$ is imaginary by reflection and conjugation, and its derivative in $p$ is $2iS D$. The diagonal gives the real central state. Continuation from there identifies the whole arc with the strip solution because the Jacobian never vanishes along it. Section 1 therefore gives analytic coefficients in a neighborhood of every point of the nonnegative square except its corner. This also proves (O5) there by continuation from the real solution.

Fix a small $b>0$. We can use $Z(p,b)$ and $H(b,m)$ as bounded holomorphic data near the real intervals $[0,2b]$ of their free variables. For comparison with the physical solutions we need complex sectors as well. Choose
$$
              \pi/4<\theta<\pi/3 .
$$
For independent labels in $|\arg p|,|\arg m|<\theta$ of sufficiently small moduli,
$$
        |D|\asymp d:=|p|+|m|^2,\qquad
        |E|\asymp e:=|m|+|p|^2 .                                  \tag{O6}
$$
In fact the two displayed leading monomials in either derivative in (O4) can differ in argument by at most $3\theta<\pi$, and $\Gamma_0>0$. The error is a uniformly small fraction of their combined magnitudes.

For each variable use a common simply connected open set consisting of a narrow sector of radius $2b$ around the positive real interval and the full sector of half-angle $\theta$ of a possibly much smaller radius. The origin is excluded. We choose both widths so the incoming data are bounded there. To integrate from $b$ to a label $\zeta$, go along the positive real axis to $|\zeta|$, then along the short circular arc to $\zeta$. These paths have length $O(b)$ and intermediate modulus at least $|\zeta|/2$. Integrals of holomorphic functions are independent of this choice.

## 4. Integration of the singular source

In this product region the source has the expansion
$$
 F=\mathcal B_0\left(\frac{E}{D^4}-\frac{D}{E^4}\right)
              +O\left(\sigma(e d^{-4}+d e^{-4})\right),
 \qquad
 \mathcal B_0=\frac{6s}{4u_0}\left(-\frac1{2q}\right)K_0^3 a^2
                      =-\frac{3i a^2}{32s^3}.                      \tag{O7}
$$
To verify it, apply the last operator in (O3) three times to $u$. The terms with five reciprocal factors and no cross derivative are
$$
       3K^3\big(u_p D_p^2/D^5-u_m E_m^2/E^5\big).
$$
Indeed each differentiation contributes one reciprocal factor and can add one more by hitting an existing reciprocal. To reach five both later derivatives must do so. Any mixed term of degree five then contains $D_m$ or $E_p$, each $O(\sigma)$. All terms of degree at most four, including those from $u_xu_{xx}$ and $u_x^3$ in $G$, are bounded by $C\sigma(d^{-5}+e^{-5})$ since $d,e\lesssim\sigma$. Replacing the leading numerators by their central values and multiplying by $2SDE$ yields (O7), using $u_0 q=s$.

We record the integral estimates explicitly. In the first equation of (O5) hold $p$ fixed, set $x_1=|p|$, $x_2=|m|$, and let $t$ denote the integration variable's modulus. In the following bounds a subscript $t$ means
$$
             d_t=x_1+t^2,\qquad e_t=t+x_1^2 .
$$
For $j>1$ the integrals of $d_t^{-j}$ and $e_t^{-j}$ along the path in §3, using absolute arclength, are bounded by $C_j d^{1/2-j}$ and $C_j e^{1-j}$ respectively. On the radial portion use $t\ge x_2/2$ and scale by $\sqrt d$ and $e$, respectively. On the arc use its length $O(x_2)$. It follows that
$$
 \begin{split}
 \int e_t d_t^{-4}&\lesssim d^{-3},\\
 \int (x_1+t)e_t d_t^{-4}&\lesssim d^{-5/2},\\
 \int d_t e_t^{-4}&\lesssim x_1 e^{-3}+e^{-1}.
 \end{split}                                                       \tag{O8}
$$
For the first two use $e_t\lesssim\sqrt{d_t}$ and $x_1+t\lesssim\sqrt{d_t}$. For the third use $d_t\le x_1+e_t^2$. The other equation has the exchanged estimates.

Integrate (O5) from the respective data lines. By (O7)–(O8) the integrated sources and data are bounded by $C(d^{-3}+e^{-3})$. With the supremum norm on holomorphic pairs divided pointwise by $d^{-3}+e^{-3}$, the integral operator on the unknowns has norm $O(b)$ since this weight along each path is at most a constant times its value at the endpoint. Thus for small enough $b$ the equations have a unique solution in this space, with
$$
                       |Z|+|H|\lesssim d^{-3}+e^{-3}.
$$
The contraction constant uses only the regular coefficients and the path bound. In particular it is independent of the widths of the data neighborhoods. On any positive real rectangle bounded away from the axes and including the two base coordinates $b$, uniqueness of the same integral equations in the ordinary supremum norm identifies this solution with the previously constructed pair there. The holomorphic germs therefore agree at the positive diagonal. At nearby real physical points $m=\bar p$ and $p=\sqrt{2rz}+O(|z|)$ lie in the small sectors by $\theta>\pi/4$. On a sufficiently small connected precritical rectangle, analytic continuation from a neighborhood of the central ray identifies the constructed pair with the physical coefficients throughout.

For the first component compare with the explicit singular term
$$
                       Z_*=-\frac{\mathcal B_0}{3\Gamma_0}D^{-3}.
$$
By (O3),
$$
 (Z_*)_m=\mathcal B_0\frac{\Gamma}{\Gamma_0}\frac{D+E}{D^4}.
$$
Hence $|F-(Z_*)_m|\lesssim \sigma e d^{-4}+d e^{-4}+d^{-3}$. Integrate the difference from $m=b$, where $Z_*$ is bounded by (O6). Incorporating the bounded-coefficient term of (O5) by the preceding estimate for the pair gives
$$
      |Z-Z_*|\lesssim 1+d^{-5/2}+|p|e^{-3}+e^{-1}+e^{-2}.
$$
On the physical slice put $\rho=|p|=|m|$. Then $d,e\asymp\rho$ and $D=ap+O(\rho^2)$. We obtain
$$
 P=\frac{K Z}{D}
   =-\frac{K_0\mathcal B_0}{3\Gamma_0 a^4}p^{-4}+O(\rho^{-7/2})
   =\frac{q}{8\Lambda}z^{-2}+O(|z|^{-7/4}).                       \tag{O9}
$$
The last simplification uses $z=sa p^2+O(\rho^3)$ and $V'_0=sq$. In particular both $U$ and $V_2$ are $O(\rho^{-4})$ because $P=-q(u)U+iV_2$ on the real slice. Now
$$
         \frac{J_2}{u_0}+iqU
          =-iP+O(\rho)(|V_2|+|U|).
$$
This proves (O1)–(O2). The exact zero in the current coefficient at the center follows from reflection.

## 5. Comparison with the tritronquée asymptotics

Use the equation and sector asymptotics for $\Omega$ specified in [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820), following [Dubrovin, Grava and Klein, §5](https://arxiv.org/pdf/0704.0501v3). On $|\arg \xi|\le\pi/2$ at infinity they imply
$$
             \Omega(\xi)=-\sqrt{\xi/6}
                             -\frac1{48}\xi^{-2}+o(|\xi|^{-2}).
$$
Indeed the initial $o(|\xi|^{1/2})$ error can be differentiated twice by Cauchy's estimate in a slightly larger closed subsector. Divide $\Omega''=6(\Omega-\sqrt{\xi/6})(\Omega+\sqrt{\xi/6})$ by the large factor $6(\Omega-\sqrt{\xi/6})$ and use $(-\sqrt{\xi/6})''=\xi^{-3/2}/(4\sqrt6)$.

For the positive roots in the problem, $6c^2\kappa=2r$ and $c/\kappa^2=q/\Lambda$. Consequently, as $|\xi_\epsilon|\to\infty$ in this sector,
$$
 6ic\,\epsilon^{2/5}\Omega(\xi_\epsilon)
       =-i\sqrt{2rz}
        -\frac{iq}{8\Lambda}\epsilon^2 z^{-2}
        +o(\epsilon^2|z|^{-2}).
$$
Both terms agree with the leading singular behavior at their respective orders in (O1). This comparison allows regular background terms of size $O(|z|)$ in the dispersionless observable. It gives no estimate for bounded $\xi_\epsilon$.

**A consequence using [the shrinking time estimate](window.md).** Taking $k=l=1$ in (P1) and $\eta=\epsilon^\alpha$ for sufficiently small fixed $0<\alpha<4/5$, one can replace $(U,J_2)$ in (O2) by
$$
  \epsilon^{-2}\big(u^\epsilon-u_d,\ j^\epsilon-u_d v_d\big).
$$
Indeed for a compact set of $(X,T)$ as in (O2) take $\Delta=\lambda\eta\min T/M$ in (P1). With $\alpha N<1$ its smallness condition holds and the additional error after rescaling is $O(\eta^2\epsilon^2\Delta^{-N})=o(1)$ by Sobolev embedding. This only uses points well before the proposed transition scale.

## 6. A further term specific to the constitutive law

The error power for the combined coefficient in (O1) can also be evaluated. Define
$$
 \gamma=\Gamma_0/2,\qquad
 R_*^{\rm out}=\sqrt{u_0}\,\frac{4+u_0}{3+u_0},\qquad
 C_*^{\rm out}=\frac{3\pi R_*^{\rm out}}{16\sqrt\gamma} .
$$
Then the refined formula on the same real precritical region is
$$
 \frac{J_2}{u_0}+iqU
   =-\frac{iq}{8\Lambda} z^{-2}
          \left[1-C_*^{\rm out}(2r z)^{1/4}
                       +O(|z|^{1/2})\right].                       \tag{O10}
$$
This describes the singularities of a single outer coefficient. Extrapolating the new power into the transition region would require additional estimates on the rest of the expansion.

For the proof, retain the exact numerators
$$
   \mathcal B_p=-\frac{3iD_p^2}{32 S^3},\qquad
   \mathcal B_m=-\frac{3iE_m^2}{32 S^3}
$$
where the subscripts on $\mathcal B$ label the two terms. Each mixed term with five reciprocal factors in §4 has at least one of each type and contains $D_m$ or $E_p$. Inserting $\Gamma(D+E)$ cancels one reciprocal. The full source thus satisfies
$$
 F=\mathcal B_p\,E D^{-4}-\mathcal B_m\,D E^{-4}
                       +O(e d^{-3}+d e^{-3}).
$$
Put
$$
  A=-\mathcal B_p/(3\Gamma)=iD_p^2/(16 S^2 L),\qquad
  \chi=K b_{+,m}=\frac{1-L}{2S},\qquad Z_1=Z-A D^{-3}.
$$
These are local symbols in this section. Differentiating gives
$$
 (Z_1)_m=(\chi A-A_m-\mathcal B_p)D^{-3}
       -\mathcal B_m D E^{-4}+\chi(Z_1-H)
                          +O(e d^{-3}+d e^{-3}).                   \tag{O11}
$$
At the origin $D_{pm}=\Gamma_0 a$ by (O3). Thus the first numerator in (O11), divided by $A$, has central value
$$
 \left.\left(\chi+3\Gamma-\frac{A_m}{A}\right)\right|_0
 =\left.\left(\frac{3-4L}{2S}+\frac{\partial_m L}{L}\right)\right|_0
 =R_*^{\rm out}.
$$
Here $2S_m=1-2L$ and the final equality uses $L=(3+u)/(4(1+u))$ and $u_m=-1/(2q(u))$. For the cubic constitutive law the middle expression would vanish because $L=3/4$ is constant.

Take the integration endpoints on the physical slice $|p|=|m|=\rho$. By §4, on the whole path
$$
 \begin{split}
 |Z_1|&\lesssim 1+d^{-5/2}+|p|e^{-3}+e^{-1}+e^{-2},\\
 |H|&\lesssim e^{-3}+|m|d^{-3}+d^{-2}.
 \end{split}
$$
For the first bound $A-A(0,0)=O(\sigma)$, with $\sigma\lesssim\sqrt d$, so one can use the estimate for $Z-Z_*$ directly. For the second, interchange the variables in that argument, using the opposite sign of the principal source and absorbing the lower powers of $e^{-1}$ and $d^{-1}$. These bounds have integrals $O(\rho^{-2})$ by (O8) and the preceding single-power estimates. The same holds for the $D E^{-4}$ term and the remainder in (O11). In the first term one can freeze the numerator at zero and replace $D$ by $a(p+\gamma m^2)$ with integrated error $O(\rho^{-2})$. Indeed (O4) gives relative error $O(\sigma)$ in the denominator by the sector separation, and the integral of $\sigma d^{-3}$ is $O(\rho^{-2})$.

The remaining integral has the explicit leading part
$$
 \int_b^m (p+\gamma w^2)^{-3}\,dw
       =-\frac{3\pi}{16\sqrt\gamma}\,p^{-5/2}
         +O(\rho^{-2}).
$$
The path may go through zero for this integrand, by the angular separation. Its portion from zero to $m$ costs $O(\rho^{-2})$. Extending the other portion to positive infinity costs $O(1)$. For positive real $p$ use $w=\sqrt{p/\gamma}\tan t$ and $\int_0^{\pi/2}\cos^4 t\,dt=3\pi/16$. The identity continues holomorphically to the sector. All powers use the principal branch.

We conclude that
$$
       Z=\frac{A(0,0)}{a^3}
          \left(p^{-3}-C_*^{\rm out} p^{-5/2}\right)
              +O(\rho^{-2}).
$$
Multiplying by $K/D$ and using $p=\sqrt{2rz}+O(|z|)$ as in (O9) proves (O10). The replacement of the physical observable coefficient by $-iP$ costs $O(\rho^{-3})$, as allowed in (O10).
