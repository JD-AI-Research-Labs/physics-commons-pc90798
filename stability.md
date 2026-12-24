# Stability with a more accurate residual

We use the same fixed saturable pulse and scaled variables as in [(W2)](https://github.com/JD-AI-Research-Labs/physics-commons-pc90798/blob/1b2f4d8d7dae8702838ebd1ba02e508732fcd3e5/wave.md). The energy method and estimates (T1)–(T5) refer to [the fixed-multiple estimate](https://github.com/JD-AI-Research-Labs/physics-commons-pc90798/blob/1b2f4d8d7dae8702838ebd1ba02e508732fcd3e5/edge.md). We estimate the difference between the exact Grenier fields already constructed there and a new comparison field $V$. This allows the principal matrix to be evaluated on the exact solution and keeps its growth bound independent of the order used in $V$.

## 1. Statement

Let $k\ge3$ be a fixed integer. Put
$$
 \delta=\epsilon^{2/5},\quad \nu=\epsilon/(\lambda M),\quad
 \Delta=R\delta^2,\quad \rho=\tau_*-\tau\ge\Delta,\qquad
 \ell=(\rho^2+\Delta)^{1/2},\quad r_0=\ell^2,\quad
 \eta=\nu\ell^{-5/2}.
$$
We take $R$ sufficiently large and $\Delta$ sufficiently small. For a height $h=y(\tau)-d$ use the norm
$$
 |g|_{k,h}^2
   =\sum_{\sigma=\pm1}\|\langle r_0D_X\rangle^k
              g(\cdot+i\sigma h,\tau)\|_2^2 .
$$
Fix a sufficiently small $c_0>0$ so $y(\tau)-2c_0\Delta\gtrsim\rho$ on this interval. Let $p=2N+2$. We assume $V$ is analytic in space on the strip of height $y-c_0\Delta$, real on the real axis, smooth in time and with finite spatial Sobolev norms there to the orders used below. It suffices to have these properties through each fixed endpoint $\rho=\Delta>0$, without uniformity in $\Delta$. Let
$$
  G=V_\tau+H(V)V_X-\nu J V_{XX},\qquad
  Q=\nu/\ell+\nu^2/\ell^4 .
$$
Suppose uniformly for $c_0\Delta\le d\le 2c_0\Delta$ that
$$
 \begin{aligned}
 \sup_{|\operatorname{Im} X|\le h}
      |(r_0\partial_X)^j(V-U_0)|&\le C_N Q &&(0\le j\le k+1),\\
 |G|_{k,h}&\le C_N\ell\eta^p
                   \left(\sqrt\ell+\frac{\ell}{\sqrt\rho}\right),\\
 |(U-V)(0)|_{k,h(0)}&\le C_N\epsilon^p .
 \end{aligned}                                                    \tag{R1}
$$
In the last line the argument zero denotes initial time, $U$ is the exact solution and $h(0)=y(0)-d$ at that time. The same result holds on starting at a fixed later time strictly before $\tau_*$, with the corresponding initial bound.

For all sufficiently large fixed $N$ depending on $k$ and then all sufficiently large $R$ depending also on $N$, we have at $h_*=y-2c_0\Delta$
$$
 \begin{aligned}
 |U-V|_{k,h_*}&\le C_N\ell^{5/2}\eta^p ,\\
 \sup_{|\operatorname{Im} X|\le h_*}
       |\partial_X^j(U-V)|&\le C_N\ell^{3/2-2j}\eta^p
                              &&(0\le j< k).
 \end{aligned}                                                    \tag{R2}
$$
The constants in the conclusion are uniform in $R,\Delta$ if those in (R1) are. Fixed parameters of the pulse, $c_0$, the initial time and $k$ are implicit in the constants.

## 2. Linear equation for the exact difference

Take (T1), (T1a) at a **fixed** sufficiently high order depending on $k$ only, on a wider strip. This is possible by taking the parameter called $\Delta$ there to be a sufficiently small fixed multiple of the present $\Delta$ and increasing the lower bound for $R$. In particular the earlier result covers the required time interval and its length parameter is comparable to $\ell$. By (T3) and the remainder bounds,
$$
  \|(r_0\partial_X)^j(U-U_0)\|_\infty\lesssim Q\qquad(0\le j\le k+1)
                                                                    \tag{R3}
$$
on the strip used here. On either boundary the corresponding $L^2$ estimates are $O(\ell Q)$ for $j=1,2$ and $O(Q)$ for $j=0$. Indeed the contribution of the old remainder at degree $p_0-1$ is $O(\ell^2\eta^{p_0})$ in the scaled $L^2$ norms, with fixed $p_0\ge2$ and $Q\ge\ell\eta^2$. The zeroth-order bound for the old finite series uses its supremum bound on bounded intervals and exponential decay in the tails. These estimates on intermediate lines follow from the larger boundary weights for the remainder and the local estimates used in (T3) for the finite series.

In particular for the metric $S$ of (W3) and $K=SH(U)S^{-1}$, the proof of (T4) gives
$$
   \int |\xi|\,|\widehat {K_\sigma}(\xi)|\,d\xi\lesssim1/\ell,
   \qquad
   \left\|\frac{K_\sigma-K_\sigma^*}{2i}\right\|_\infty
                               \le-y'+C Q .
$$
Here $K_\sigma=K(\cdot+i\sigma h,\tau)$. The second inequality follows from (W3) and (R3). Also the positive scaled derivatives of $U,V$ through order $k+1$ are $O_k(\ell)$, with constants **independent of $N$**. For the background use (P2) in the proof of (T3). For $V$ increase $R$ until $C_N Q\le\ell$, possible since
$$
        Q/\ell=\sqrt\ell\,\eta+\eta^2,\qquad
        \eta\le \eta_{\max}=(\lambda M R^{5/4})^{-1}.
$$
The denominators stay uniformly regular, including on the segments between $U$ and $V$.

Write $E=U-V$. It satisfies exactly
$$
 E_\tau+H(U)E_X+C_V E=\nu J E_{XX}-G,\qquad
 C_V e=\int_0^1 H'(V+t(U-V))[e]V_X\,dt .
$$
The coefficient $C_V$ and its first $k$ scaled derivatives are $O_k(1/\ell)$ by the preceding estimates. Apply the proof of (T5) with this zeroth-order term in place of $H'(V)[E]V_X$. In detail, for $P_\sigma$ the projection onto $\sigma\xi<0$, use
$$
 f_{\sigma,j}=\binom{k}{j}^{1/2} (r_0\partial_X)^j S E_\sigma,\qquad
 \mathcal E=\sum_{\sigma,j}\|P_\sigma f_{\sigma,j}\|_2^2,\qquad
 \mathcal D=\sum_{\sigma,j}\||D_X|^{1/2}P_\sigma f_{\sigma,j}\|_2^2 .
$$
The index $j$ runs from zero to $k$. The energy is equivalent to $|E|_{k,h}^2$. The derivative of $r_0$ contributes nonpositively. The metric derivative costs $O(\rho^{-1/2})=O(1/\ell)$, and $S$ commutes with the skew matrix $J$. The differentiated transport commutators cost $O_k(\mathcal E/\ell)$ by the scaled derivative estimates. The opposite input frequencies and the half-derivative commutator on the retained frequencies have the same bound by the Fourier moment of $K_\sigma$, exactly as in (T5). The retained principal term uses $\partial_X=-i\sigma|D_X|$ and the Hermitian bound above. This yields
$$
 \tfrac12\mathcal E'
     \le (-d'+C Q)\mathcal D
       +C_k\mathcal E/\ell+C_k\sqrt{\mathcal E}\,|G|_{k,h}.         \tag{R4}
$$
All pairings may be taken directly on the solution on a slightly inner strip, with no truncation of the exact equation.

## 3. Integration across the two time scales

Start with $d=3c_0\Delta/2$ and set $d'=C Q$ with the constant of (R4). The integral of $Q$ is at most
$$
 C'\big(\nu\log(1/\Delta)+\nu^2\Delta^{-3/2}\big)
  =O\big(\Delta\eta_{\max}\Delta^{1/4}\log(1/\Delta)
                       +\Delta\eta_{\max}^2\big) .
$$
Thus $d\le2c_0\Delta$ as required for large $R$. Integrating (R4) for the square root, first regularized at zero, gives for some $a_k$ independent of $N$
$$
 \sqrt{\mathcal E(\tau)}
 \le C_N\ell(\rho)^{-a_k}
 \left[\epsilon^p+\nu^p\int_{\rho}^{\tau_*}
       \ell(v)^{a_k+1-5p/2}
          \left(\sqrt{\ell(v)}+\frac{\ell(v)}{\sqrt v}\right)\,dv\right],
                                                                    \tag{R5}
$$
where $\ell(v)=\sqrt{v^2+\Delta}$. Indeed the Gronwall factor from gap $v$ to gap $\rho$ is at most $(2\ell(v)/\ell(\rho))^{a_k}$ by integrating $1/\ell$.

Take $5p/2>a_k+5/2$. Above $\sqrt\Delta$ both terms in parentheses in the integral are $O(\sqrt v)$, so that portion of the integral is bounded by $C_N\ell(\rho)^{a_k+5/2-5p/2}$. Below $\sqrt\Delta$ put $b=\sqrt\Delta$. Then $\ell(v)\asymp b$ and
$$
     \int_0^b(\sqrt b+b/\sqrt v)\,dv=3b^{3/2}.
$$
Hence that portion, when present, satisfies the same bound. The initial term is also admissible since $\ell$ is bounded and $\epsilon/\nu$ fixed. This proves the first inequality of (R2) at the moving height, hence at $h_*$ by the Fourier weights. Fourier inversion on the closed strip with Cauchy–Schwarz costs at most $C_k\ell^{-1-2j}$ at $j<k$, proving the second inequality.

## 4. Application to the comparison in (J5)

In this paragraph $M$ is the pulse width. To use [the physical comparison](hybrid.md) set $x=MX$, $t=M\tau/\lambda$, $V(X,\tau)=U_c(x,t)/\lambda$. For clarity put a subscript $\mathrm{ph}$ on the parameters in (J1). The corresponding choices in (R1) are
$$
 \rho=\lambda\rho_{\rm ph}/M,\quad
 \Delta=\lambda\Delta_{\rm ph}/M,\quad R=\lambda R_{\rm ph}/M,
 \quad c_0=c_*/\lambda,\quad p=n .
$$
Choose $c_*$ small enough initially. Then $M(y-c_0\Delta)=Y-c_*\Delta_{\rm ph}$, and the final height $M(y-2c_0\Delta)$ still includes the real line. The two length parameters $\ell$ and $\ell_{\rm ph}$ are comparable, as are $\eta$ and $\eta_{\rm ph}$. In (J1) the local weight $h$ there is bounded below by a fixed multiple of $\ell_{\rm ph}$ near the terminal point. Thus the bound following (J5), taken through derivative $k+1$, implies the first line of (R1). Indeed $h\eta_h^2=\epsilon^2/h^4$ and $h^{3/2}\eta_h=\epsilon/h$. In the regular region use the unweighted bounds. The physical residual is $(\lambda^2/M)G$ by (W2), so (J6) gives the second line of (R1) after fixed changes of units in the norm. The initial bound following (J5) gives the last line.

At $t=t_0-R_{\rm ph}\delta^2$, $\ell\asymp\sqrt{R_{\rm ph}}\,\delta$. The supremum estimate for the undifferentiated error in physical units is therefore
$$
                 O_N\big(\delta^{3/2}R_{\rm ph}^{3/4-5p/4}\big) .
$$
The same estimate holds for the errors in the two polynomial observables (W7) evaluated at $U$ and $V$ there, since each explicit $\nu\partial_X$ costs the bounded factor $\nu/\ell^2=\sqrt\ell\,\eta$ on the scaled bounds.
