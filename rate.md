# Failure of the proposed sharper error for the saturable equation

We address **Beyond 4(b)** of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) in the normalization of the proposal. We work with the fixed saturable pulses of [datum.md](datum.md), for which the leading profile was obtained in [extension.md](extension.md). The following result concerns a **single fixed value of the scaled argument**. It does not extrapolate a fixed-time expansion to that scale.

Let $\delta=\epsilon^{2/5}$, $d=\delta^2$, and define the unscaled error
$$
 \mathcal D^\epsilon(x,t)=
   \frac{j^\epsilon(x,t)}{u_0}+iq(u^\epsilon(x,t)-u_0)
                         -6ic\,\delta\,\Omega(\xi_\epsilon(x,t)).
$$
The suggested bound is $O(\epsilon^{4/5})=O(\delta^2)$ for this error, equivalently $O(\delta)$ after division by the leading scale. We prove that, for **every sufficiently large fixed $R$**, at $x=0,\ t=t_0-Rd$,
$$
      |\mathcal D^\epsilon(0,t_0-Rd)|\asymp_R
                                \epsilon^{3/5}.                    \tag{F1}
$$
In particular the proposed sharper rate fails already on the compact singleton $\{\kappa sR\}$ in the open sector. This is compatible with the leading limit asked for in the main task.

More precisely let $C_*^{\rm out}>0$ be the constant from [(O10)](outer.md), and put
$$
       C_{\rm sat}=\frac{q C_*^{\rm out}(2r)^{1/4}}
                             {8\Lambda s^{7/4}}>0 .
$$
For all sufficiently large $R$ we have
$$
  \limsup_{\epsilon\to0}\left|
        \delta^{-3/2}\mathcal D^\epsilon(0,t_0-Rd)
                     -i C_{\rm sat}R^{-7/4}\right|
                         \le C R^{-17/4}.                          \tag{F2}
$$
Here $C$ is independent of $R$. In particular the sign of the imaginary discrepancy is fixed for large $R$ and small enough $\epsilon$. For the cubic equation the coefficient from (O10) vanishes. We draw no lower bound for that case.

## Proof

Use [the comparison (J5)](hybrid.md) with $N\ge2$ fixed sufficiently large for [the stability bound (R2)](stability.md), say at $k=4$. Then choose $R$ sufficiently large. The matching in [match.md](match.md) is used in the proof of (J6). The assumptions for (R2) hold by (J1)–(J6) after the fixed changes of units. Indeed $(\ell^2\partial_x)^j(U_c-U_0)$ costs at most $C_N(\epsilon/\ell+\epsilon^2/\ell^4)$ since $h\gtrsim\ell$. The residual and initial bounds are precisely (J6) and the initial estimate following (J5). Choose the constant $c_*$ in (J1) small enough to allow the prescribed strip of the stability lemma. In the scaled time variables its $\Delta$ is $\lambda Rd/M$, a fixed positive multiple of ours. We use $n=2N+2$. At the point in (F1) the exact Grenier fields differ from $U_c$ by at most
$$
           C_N\delta^{3/2} R^{3/4-5(N+1)/2},                       \tag{F3}
$$
with a corresponding bound for their first scaled derivatives. All constants here may depend on the fixed pulse.

At this point $h\asymp\sqrt R\,\delta$ as $\delta\to0$. Both background labels are $O_R(\delta)$ and so are the trial and exact labels. By (B1), (J4)–(J5) and (F3) the true imaginary amplitude has size $O_R(\delta^{3/2})$, and a derivative costs at most $O_R(d^{-1})$. Thus $b^2$ and the velocity correction $\epsilon(a b_x-b a_x)/(a^2+b^2)$ are $O_R(\delta^2)$ or smaller. From the linearization of the physical observables at the critical state,
$$
     j^\epsilon/u_0+iq(u^\epsilon-u_0)=
       -iP_c+O_R(\delta^2)+
                      O_N(\delta^{3/2}R^{3/4-5(N+1)/2}).           \tag{F4}
$$
Here $P_c$ is the first coordinate in (J5). For example $2(\arctan\sqrt{u_0}-\arctan a)=-q(a^2-u_0)+O_R(\delta^2)$ and $j^\epsilon/u_0=w+O_R(\delta^2)$.

The crossed term in $P_c$ is $O_R(\delta^2)$. Also
$$
 \mathcal F_+=-6c\delta\,
   \Omega\big(\kappa (Y+rL^2\rho^2/2)/d\big)-rL\rho
            =-6c\delta\,\Omega(\kappa sR)+O_R(\delta^2),
$$
since $Y=s\rho+O(\rho^{3/2})$, $\rho=Rd$ and the argument stays near a fixed positive value. Subtracting the target expression in (F4), we are left with $-i(\widehat P-S_+^N)$, up to the displayed errors. In other words the full, unexpanded remainder of the Painlevé I profile has canceled. The error (F3) in that cancellation has an extra half-power of $\delta$ relative to the ordinary fixed-multiple estimate.

For the background, $p-F_0^+=O_R(\delta^2)$ by (A3) of [match.md](match.md), since here $g\asymp_R\delta$. For $2\le j\le N$ the estimate (A1) gives
$$
       \epsilon^{2j}|p_j-F^+_j|
          \le C_j\delta^{3/2}R^{3/4-5j/2}.
$$
Their sum and (F3) are bounded by $C_N\delta^{3/2}R^{-17/4}$, uniformly in sufficiently large fixed $R$ as $\delta\to0$.

For $j=1$ the term $p_1$ differs from the physical Madelung coefficient $P_1$ by $O(h^{-3})$ near the terminal point. Indeed the $b^2$ term at this order costs $O(h^{-2})$ and the explicit velocity correction costs $O(h^{-3})$, by (B1) and the bounded-away-from-zero background amplitude. Also $Y+rL^2\rho^2/2=s\rho+O(\rho^{3/2})$, and $b_1=qr^2/(2\Lambda)$. Hence
$$
     F_1^+=\frac{q}{8\Lambda}(s\rho)^{-2}
                                    +O_R(\delta^{-3}).
$$
By [outer.md, §§4 and 6](outer.md), with $z=s\rho$ on this ray,
$$
     -i P_1=-\frac{iq}{8\Lambda}z^{-2}
        \left[1-C_*^{\rm out}(2rz)^{1/4}
                       +O(|z|^{1/2})\right].
$$
The observable-coefficient correction of order $O(|z|^{-3/2})$ is included in this error. Therefore
$$
    -i\epsilon^2(p_1-F_1^+)=
            i C_{\rm sat}\delta^{3/2}R^{-7/4}+O_R(\delta^2).
$$
Since $N$ is fixed, division by $\delta^{3/2}$ and passage to the upper limit yield (F2). Choose $R$ so large that the bound on its right is less than half the magnitude of the displayed leading discrepancy. This proves (F1). No limit with $R$ depending on $\epsilon$ has been used.
