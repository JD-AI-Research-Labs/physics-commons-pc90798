# The fixed cubic sech pulse

This is a partial result for Beyond 4(e) of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820). It concerns the fixed data in [Dubrovin, Grava, Klein and Moro, §6.3](https://arxiv.org/pdf/1311.7166) and the profile in [Dubrovin, Grava and Klein, §5](https://arxiv.org/pdf/0704.0501v3). We prove the leading limit on a half-plane. The larger pole-free region and the sharper error in the original conjecture remain outside this result.

Let $\lambda,M>0$ be arbitrary fixed numbers and take
$$
     i\epsilon\psi_t+\tfrac12\epsilon^2\psi_{xx}+|\psi|^2\psi=0,
     \qquad \psi(x,0)=\lambda\operatorname{sech}(x/M).
$$
Use the same density, current and tritronquée as in the problem. Put
$$
 \begin{aligned}
  t_0&=M/(2\lambda), & u_0&=2\lambda^2, & s&=\sqrt2\,\lambda,\\
  q&=1/s, & \Lambda&=3, & r&=2\sqrt2\,\lambda^2/M,\\
  c&=\left(\frac{4\sqrt2\,\lambda^3}{27M^2}\right)^{1/5},
  &\kappa&=\left(\frac{12\sqrt2\,\lambda^4}{M}\right)^{1/5}.
 \end{aligned}
$$
With $\xi_\epsilon=\kappa\epsilon^{-4/5}(s(t_0-t)-ix)$, the conclusion is
$$
   \epsilon^{-2/5}\left(\frac{j^\epsilon}{u_0}
                              +i q(u^\epsilon-u_0)\right)
             =6ic\,\Omega(\xi_\epsilon)+o(1)
$$
uniformly on each compact subset of $\operatorname{Re}\xi_\epsilon>p_{\rm pole}$ where $p_{\rm pole}$ is the [rightmost pole of $\Omega$](pole.md), within $4.1\cdot10^{-6}$ of $-770766/323285$. In particular this covers $M=1$, all positive amplitudes and the catastrophe point itself. No subsequence in the dispersion parameter is imposed.

## 1. Cubic specialization

We detail the substitutions and the hypotheses of the estimates used for the half-plane. Keep
$$
       X=x/M,\quad\tau=\lambda t/M,\quad
       \nu=\epsilon/(\lambda M),\quad\Psi=\psi/\lambda .
$$
Separate the coefficient of saturation in scaled units from the positive amplitude $\lambda$. In the functions of the scaled equations write $F(n)=n/(1+\mu n)$, $C(R)=\sin(2\sqrt\mu R)/(2\sqrt\mu)$ and $A_s(R)=\tan(\sqrt\mu R)/\sqrt\mu$. Here $\mu$ denotes only this saturation parameter and is unrelated to the local Fourier variable in [symbol.md](symbol.md). The cubic case has $\mu=0$ exactly. Thus
$$
       F(n)=n,\qquad A_s=B_s=C=R,\qquad
       R=\sqrt{u}/\lambda,\qquad W=v/\lambda .
$$
This is direct substitution in the equation at fixed $\epsilon$, with no interchange of a saturation limit and a dispersion limit.

The analytic pulse belongs to $H^\infty$. The solution for each fixed $\epsilon>0$ is unique and smooth. For completeness, the free group is unitary in $H^k$ and the cubic term is locally Lipschitz there for integer $k\ge1$ by the algebra estimate. This gives local existence and uniqueness by contraction of the integral equation. Mass and the energy
$$
    \tfrac12\epsilon^2\|\psi_x\|_2^2-\tfrac12\|\psi\|_4^4
$$
are conserved by taking the real pairings of $\psi$ with $\psi_t$ and of the variational derivative with $\psi_t$, respectively. Since $\|\psi\|_4^4\le 2\|\psi\|_2^3\|\psi_x\|_2$, these control $H^1$ for fixed $\epsilon$. For higher orders use $\||\psi|^2\psi\|_{H^k}\le C_k\|\psi\|_{H^k}\|\widehat\psi\|_1^2$ by placing the Fourier weight on each of the three factors in turn. The bound $\|\widehat\psi\|_1\lesssim\|\psi\|_{H^1}$ and Gronwall give global continuation.

The dispersionless equations are precisely the cubic system (D2) with the explicit map (D5) in [datum.md](datum.md). Its branch and strip are the undeformed ones proved there and in [strip.md](strip.md). In formulas referring to the cubic base at parameter zero, only $\mu$ is zero here. In (D6) one has $B=\operatorname{arsinh}1$, $\tau_*=1/2$, $k=1$ and $R_*=\sqrt2$. The potential obtained by integrating the closed form in §3 of [datum.md](datum.md) satisfies
$$
      f_{uu}=0,\qquad f_{uv}=-t_0,\qquad
      f_{vvv}=-\frac{u_0 M}{4\lambda^3}=-\frac{M}{2\lambda}
$$
at $(u_0,0)$. Indeed $dR/du=C/(2u)$ and $\lambda^2 C^2=u$ in that calculation. The chart is analytic on a state disc about the umbilic and describes the solution on a sufficiently small precritical spacetime neighborhood. With $M$ sufficiently large depending on $\lambda$, it also satisfies the common-radius convention of (H2) by the final paragraph there. Only the local chart is needed for the limit. The derivatives just computed give $r=-1/(qf_{vvv})$ and the displayed fifth roots by the definitions in the problem.

## 2. Transfer of the estimates

In (W2) the derivative of $F$ is now one. The skew matrix and (W7) retain their values, and the metric of (W3) is the constant $\operatorname{diag}(1,2,2)$. The strip and tail bounds, the projection construction of [wave.md](wave.md) and the spatial derivative and Fourier bounds (P2)–(P4) of [window.md](window.md) therefore apply. The analyticity requirements for matrix coefficients become polynomial bounds. The diagonalization used on regular parts in [amplitude.md](amplitude.md) has constant diagonal conjugation.

For the physical labels in [outer.md](outer.md) use
$$
 Q(u)=\sqrt u,\quad q(u)=1/\sqrt u,\quad
 S(u)=\sqrt u,\quad L(u)=3/4 .
$$
In particular $Q(u_d)=\lambda R$. The characteristic speeds are $v\pm i\sqrt u$ and $b_{+,p}=-3i/4$, $b_{+,m}=i/4$. The formulas (O3)–(O5) follow with these values by the same differentiation, since $u_p=u_m=-\sqrt u/2$ and the quantum pressure is independent of the constitutive law. The local inverse and the edge signs required for (U2)–(U3) thus hold with $a=1/(2sr)>0$ and $\Gamma_0=3/(8s)>0$. The background amplitude has no finite zeros on the strip by the cubic branch argument in [uniform.md, §1](uniform.md), and in the tails it still has a simple zero in the exponential coordinate. These are precisely the inputs used for the hierarchy (M6) and estimates (U1)–(U7). They use bounded analytic coefficients near the terminal state and the three spatial derivatives in the quantum pressure. The phase difference equation (B2) and the coefficient bounds (B1) then apply as written. The extra saturation-dependent calculation of [outer.md, §6](outer.md) is not used.

Consequently [edge.md](edge.md) gives the incoming estimates with the same powers of $\delta=\epsilon^{2/5}$. In [inner.md](inner.md), $4sL=\Lambda/q$ still holds, and $1/(8s)=Lq/(2\Lambda)$. Hence the limiting equation and the identification by [uniqueness.md](uniqueness.md) have exactly the stated normalization. In [tails.md](tails.md) the required speed margin has $2L-1=1/2>0$. In [smooth.md](smooth.md) the cutoff estimates only require the same hierarchy bounds and smoothness of $H$. For (G6) in [symbol.md](symbol.md) the off-diagonal average is now $\operatorname{Re}R$ and the strict comparisons are the cubic ones. The dispersive coupling (G9) is unchanged. The two strip arguments through (X9) in [extension.md](extension.md) therefore apply and prove the limit.

As a check, from the pulse of amplitude and width one the physical observables scale by $\lambda^2$ and $\lambda^3$ respectively, with dispersion $\nu$. The normalized complex combination including $\epsilon^{-2/5}$ is multiplied by $\lambda^{3/5}M^{-2/5}$, exactly the scaling of $c$. The factor multiplying $s(t_0-t)-ix$ in the scaled argument includes $(\lambda M)^{4/5}/M$, exactly the scaling of $\kappa$. Thus arbitrary fixed amplitudes and widths also follow from any one such pulse by the exact cubic scaling.

## 3. A qualification about the common radius

The common radius in the problem's formal (H2) matters when comparing with the unit-width example in its discussion of the cubic case. In fact **at $M=1$ the literal common-radius condition cannot hold**. We give the short check to distinguish it from the usual local hodograph hypothesis. As shown above, sufficiently wide pulses do meet it and the exact scaling gives the profile even at width one.

Suppose (H2) holds with radius $\rho$ and $M=1$. The inverse at the centerline near the catastrophe has $a=0$ in (D5), hence $u=\lambda^2(1+p^2)$ and $t=p/(\lambda(1+p^2))$ with $p=\sinh b$. On an interval of $u$ ending at $u_0$ it follows that $f_v(u,0)=-ut=-\sqrt{u-\lambda^2}$. The squared identity continues throughout the real diameter of the state disc. This forces $\rho\le\lambda^2$, since a squared real number is nonnegative.

Now take the limit $x\uparrow\rho,\ t\uparrow t_0$ within the specified rectangle. The state must lie in the closed disc in the limit. The cubic branch (D5) is continuous there. At this point write $p=\sinh b\in(0,1)$, $z=\sin a>0$. Setting $\tau=1/2$ gives
$$
 z=\frac{1-p}{\sqrt{1+p^2}},\qquad
 \rho=\operatorname{arctanh}z-pz,\qquad
 u=2\lambda^2 p,\qquad v=-2\lambda p z .
$$
If $p<1/2$ then $u_0-u>\lambda^2\ge\rho$. Otherwise $z\le1/\sqrt5$, so
$$
 \rho\le(1-p)z+\frac{z^3}{3(1-z^2)}<2z^2.
$$
This gives
$$
 \frac{(u-u_0)^2+v^2}{\rho^2}
       \ge 4(1-p)^2+4p^2z^2/\rho
       > 4(1-p)^2+2p^2 \ge 4/3 .
$$
Both cases contradict the closed-disc requirement. This qualification concerns only the imposed equality of the spacetime and state radii.
