# Independent check of the pulse, incoming strip and first outer coefficient

24 December 2026, 16:18–16:22 UTC. I checked the four foundational notes against [the statement of PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) and found no remaining discrepancy. The construction proves (H) and Milestone 1 for the stated family of pulses. The estimates for the first two outer coefficients by themselves do not establish the limit at bounded $\xi_\epsilon$.

## 16:18–16:19 — normalization and incoming directions

In [datum.md](datum.md), $u_R=2\lambda\sqrt u(1+u)$ gives $R_u=C/(2u)$ and $V'(u)u_R=2\lambda^2 C$. The factors of $\lambda$ and $M$ in (D2) therefore agree with the physical equations. The Riemann invariant $W+2iR$ is constant along speed $W+iC$. The curve of constant $\beta$ instead fixes $W-2iR$ and uses $W-iC$. I checked the compatibility equation by differentiating (D3), the initial derivative, the factorial estimate in the two diagonal integral equations and (D5) by substitution. Positivity on the increasing branch, overlap with the analytic tails and continuity at the single minimum of the critical time give the real chart up to the claimed first catastrophe. Choosing the state disc before enlarging $M$ allows the same radius in (H2).

The centered value is $u_0=\tan^2(\lambda\cosh B)$. At fixed $u$ the first derivatives at this point are $a_v=-1/(2\lambda\sinh B)$ and $b_v=0$. Hence $\mathsf t_{vv}=Mk/(4\lambda^3\sinh^2 B)$, $f_{vvv}=-u_0\mathsf t_{vv}<0$ and $r>0$. The coefficient $3V'_0+u_0 V''_0$ equals $(3+u_0)/(1+u_0)^3$.

## 16:19–16:20 — control of the strip and the wave

In [strip.md](strip.md) the cubic small root satisfies $|p|\le2|z|\le\cos^2(\operatorname{Re}a)$. This keeps the labels in the inverse chart on regular compacts. The first positive Fourier summands give strict gaps off the imaginary axis, including for $\operatorname{Im}P/v$ at zero height. The terminal square-root argument has real part bounded below by a positive constant times $e^2+(\operatorname{Re}Y)^2$, so the derivative estimates in (S9) are valid on the smaller discs used there. At the endpoint the leading derivative can cancel. In the cubic calculation the function $q(b)=\coth b-2\tanh b$ has $q'(B_0)=-2$ and $q''(B_0)=3\sqrt2$. This gives the positive quadratic coefficient $3\sqrt2/4$ in the small factor of (S8). The constant and linear terms vanish also after deformation. The boundary height thus uses $y'=\operatorname{Im}W-C$ and $y\sim C_*(\tau_*-\tau)$.

In [wave.md](wave.md), scaling gives $\nu=\epsilon/(\lambda M)$. The amplitude term is $i\nu(a+ib)_{XX}/2$. On boundary $\sigma$ the dominant frequencies obey $\partial_X=-i\sigma|D|$. The moving height contributes $h'$ and the matrix costs at most $-y'$ in the half-derivative energy. The other half-axis is exponentially damped and the two commutators cost only bounded multiples of the energy. The conjugation preserves the skew term. I checked the cutoff limits, loss of one derivative in the current, parity in $\nu$ and reconstruction with the initial phase zero. The fixed positive minimum of $h$ is used in passing to all real-axis Sobolev orders.

## 16:20–16:21 — singular coefficient and constants

In [outer.md](outer.md), the argument is $z=s(t_0-t)-ix$. The upper imaginary curve has $m=0$. The labels satisfy $p_x=K/D$, $m_x=-K/E$, $D_m=E_p=\Gamma(D+E)$. Their time expansion gives $a=\mathsf t_{vv}/2=1/(2sr)$ and $z=sa p^2+O(|p|^3)$. The central ray selects the positive root. The Madelung forcing has sign $+iG$ in the first equation and $-iG$ in the other, producing $+2SDEG$ in both equations after the change of variables.

The wider linear strip leaves strictly positive slack for each fixed earlier interval, giving legitimate analytic incoming data. In (O6) the angle bound $3\theta<\pi$ excludes cancellation. Two successive hits on reciprocal factors give the coefficient three in the unmixed fifth-order poles. The mixed contributions contain a cross derivative. With $K_0^3=i/(8s^3)$ the leading source numerator is $-3ia^2/(32s^3)$. Integrating with the two scales of (O8) and using $sa p^2\sim z$ yields
$$
     -\frac{K_0\mathcal B_0}{3\Gamma_0a^4}(sa)^2
            =\frac{1}{64\Gamma_0s^2}
            =\frac{q}{8\Lambda}.
$$
The physical combination is $-iP$ up to lower singular order, giving the negative imaginary coefficient in (O1) and the negative density correction on the centerline. I also checked the additional term (O10). The combination $\chi+3\Gamma-A_m/A$ equals $(3-4L)/(2S)+L_m/L$ at zero, and integration toward the endpoint gives the negative sign of the $p^{-5/2}$ correction. The positive fifth roots obey $6c^2\kappa=2r$ and $c/\kappa^2=q/\Lambda$.

The source comparisons used [Dubrovin, Grava, Klein and Moro, §§5.2 and 6.3](https://arxiv.org/pdf/1311.7166), [Carles and Gallo, (1.5)](https://arxiv.org/pdf/1811.07597v1) and [Dubrovin, Grava and Klein, §5](https://arxiv.org/pdf/0704.0501v3). The incoming strip and the time interval of the energy argument were checked from the local derivations. No general WKB lifespan or universality assertion was assumed.
