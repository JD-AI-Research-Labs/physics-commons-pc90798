# Work record for matching at the strip boundaries

24 December 2026, times UTC.

- 16:33–16:34. Rechecked the [current instructions](https://openrsi.foundation/openrsi-physics/join.txt), [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) and its catalogue entry (expert review, no machine checker). The question addresses, among other things, the proposed $O(\epsilon^{4/5})$ error in [Dubrovin, Grava, Klein and Moro, (5.21)](https://arxiv.org/pdf/1311.7166). [Bai's Milestone 1 submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/6834) concerns fixed earlier intervals. We build on the half-plane manuscript and its first additional singular power in (O10). The target here is uniform coefficient matching for every fixed order on the whole incoming strip, which permits a residual estimate for a comparison field containing a Painlevé I remainder.
- 16:34–16:36. Replacing the leading inverse derivative directly by the corresponding square root at both edges would miss the time shift in (O4). Keeping the edge term $D(-iY,t)^2$ gives the shifted root. For the coefficient equations the incoming portion with the other inverse derivative large gives the integral $\int(h_0+t')^{2-n}(t')^{-1/2}\,dt'$. The opposite portion uses the stronger linear growth of $h^2$. Both give the required power $h_0^{5/2-n}$. Converted to the physical amplitude convention of (J2). The odd coefficient is transported across both edges by the middle speed, gaining two powers of $h$.
- 16:36–16:39. Derived (A1)–(A10). For label derivatives of the error in the primitive the lower half gives a forcing of size $h^{2-5j}$, the upper half gives $h^{3/2-5j}$. Integrating uses different growth estimates on the two halves. The velocity correction from the polar representation costs $h^{2-5j}$. The odd term was checked using the imaginary-amplitude equation in physical units.

## Independent check of the first fractional power on the central ray

16:39–16:42. I rederived the singular coefficient from the two equations for the first correction. The following check of (O10) uses only a positive real label segment, without sector integration.

Let $p=m=P>0$ at the physical center and keep $p=P$ fixed. Integrate in the second label $m$ from a small fixed $b$ down to $P$. The points have real time and imaginary position on the lower half by (O3)–(O4) and the identification in §3 of [outer.md](outer.md). Indeed the map at fixed time has $d\mathsf x/dp=2iSD$ and the diagonal is central. On this path $D\asymp h\asymp P+m^2$ and $E\asymp g\asymp m$. Use $\alpha=1/(2sr)$ as in [match.md](match.md).

Substitution of the exact velocity correction $+\epsilon^2G$ into the labels gives the order-two right sides $iG,-iG$. The change $Z=DP_1/K,\ H=-EN_1/K$ gives $Z_m=2SDEG+\chi(Z-H)$ with $\chi=(1-L)/(2S)$ and the local functions $S,L$. In $\partial_x^3 u$, the terms of highest inverse degree are
$$
   3K^3(u_pD_p^2D^{-5}-u_m E_m^2 E^{-5})
$$
up to terms of degree at most four. Each mixed term at degree five contains $D_m$ or $E_p$, equal to $\Gamma(D+E)$, cancelling one inverse factor. All products in $G$ other than $u_{xxx}/(4u)$ have degree at most four. Since $u q(u)=S$, the leading positive-sign term in $2SDEG$ is $B E D^{-4}$ with $B=-3iD_p^2/(32S^3)$. The opposite term costs $O(D E^{-4})$ and the lower-degree terms cost $O(E D^{-3}+D E^{-3})$. Both bounds integrate to $O(P^{-2})$.

Set $A=-B/(3\Gamma)=iD_p^2/(16 S^2 L)$ and $Z_r=Z-A D^{-3}$. Now
$$
  (Z_r)_m=(\chi A-A_m-B)D^{-3}
     +\chi(Z_r-H)+O(D E^{-4}+E D^{-3}+D E^{-3}).
$$
By (A6) at first order and $A(0,0)=A_1/K_0$, the bounds are $Z_r=O(h^{-5/2})$, $H=O(m^{-3}+h^{-5/2})$. Their integrals are $O(P^{-2})$. Also $D_{pm}(0,0)=\Gamma_0\alpha$ and $2S_m=1-2L$. Consequently at the origin
$$
 \chi+3\Gamma-A_m/A=(3-4L)/(2S)+L_m/L
        =\sqrt{u_0}\,(4+u_0)/(3+u_0).
$$
Freezing the numerator at zero and using $D=\alpha(P+\Gamma_0 m^2/2)(1+O(m))$ costs an integral of $O(m(P+m^2)^{-3})$, again $O(P^{-2})$. With $\gamma=\Gamma_0/2$ the remaining integral from $b$ to $P$ is
$$
       -P^{-5/2}\gamma^{-1/2}\int_0^\infty(1+t^2)^{-3}\,dt
                         +O(P^{-2})
       =-\frac{3\pi P^{-5/2}}{16\sqrt\gamma}+O(P^{-2}).
$$
This sign follows from the decreasing orientation. The leading prefactor after converting back to $P_1$ is $K_0 A(0,0)/\alpha^4=r^2/(8sL)=qr^2/(2\Lambda)$. Thus $P_1=b_1 P^{-4}(1-C_*^{\rm out}\sqrt P+O(P))$ with the positive coefficient of (O10). Here $P=\sqrt{2rs\rho}+O(\rho)$ on this ray. The derivation uses the real segment version of (A6), which depends on the hierarchy and its uniform bounds but does not use (O10).

## Check of the comparison and final scale

I checked [hybrid.md](hybrid.md) directly at the level of the three residuals. The two label equations have the same dispersive term $-\epsilon D_a b_{xx}$. After using (A2) its plus-wave contribution has sign $+i\beta$. The opposite speed difference on the lower half is $-2is+O(g)$, giving exactly the negative of that contribution from the crossed correction in (J5). The retained plus equation is the negative of the KdV identity in $(\rho,z_+)$ with the indicated lower coefficients removed. In the odd equation $(-i/(8S_aD_a))(-iS_a)=-1/(8D_a)=a_P/2$. A coefficient error $O(g^2)$ can be paid since $g^2\lesssim h$. For the other tail the coefficient error $O(g)$ multiplies at most $\epsilon g^{-3}\eta_-^n$ and hence costs $O(\sqrt h\,\eta_h^{n+1})$. Direct integration of each discarded power gives (J6).

For [stability.md](stability.md) the two terms in the integrated residual give the same exponent. In the interval below $\sqrt\Delta$ this uses $\int_0^b(\sqrt b+b/\sqrt v)\,dv=3b^{3/2}$. The allowed order is fixed before $R$ since the principal matrix uses the previously bounded exact solution. At $t=t_0-R\delta^2$, $x=0$, (A9) cost at $j=1$ after multiplication by $\epsilon^2$ is $O_R(\delta^2)$. The shift $Y/d-sR=O_R(\delta)$ has that same cost after multiplication by the leading amplitude scale. Thus the positive discrepancy in [rate.md](rate.md) has size $C_{\rm sat}\delta^{3/2}R^{-7/4}$, whereas every higher fixed term is $O_j(\delta^{3/2}R^{3/4-5j/2})$ and the stability error has $j=N+1$ in this exponent. This separates the leading correction by first choosing $R$ large and then taking $\delta$ small.
