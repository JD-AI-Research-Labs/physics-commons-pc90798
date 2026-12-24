# Difference estimate through the catastrophe

Use [the strips of (X1) and §5](extension.md), and the [energy notation (G1)–(G10)](symbol.md). Put $\delta=\epsilon^{2/5}$ and $d=\delta^2$. The physical times are
$$
     t_{\rm in}=t_0-T_b\delta,\qquad
     t_e=t_0-A_1d,\qquad t_f=t_0+(a'/s)d ,
$$
where $0<a'<a<-p_{\rm pole}/\kappa$ and $p_{\rm pole}$ is the [rightmost pole](pole.md). All strip parameters are fixed as in [extension.md](extension.md). The physical heights are $H(t)=Y(t)+a(T)d$ until $t_e$, and $H(t_e)-s(t-t_e)$ thereafter, with $T=(t_0-t)/\delta$. We may take $a(T_b)=-R_1$ with $R_1$ as large as needed, then take $A_1$ sufficiently large. In particular these heights stay above a fixed positive multiple of $d$.

Use scaled variables $X=x/M$, $\tau=\lambda t/M$, the scaled height $h$ equal to the physical height divided by $M$ and the triplet $U$ of (W2). Write $\tau_{\rm in},\tau_e,\tau_f$ for the scaled times. In this note let $\partial=d\partial_X$ and
$$
     |g|_j^2=\sum_{\sigma=\pm1}\|\langle dD_X\rangle^j
                       g(\cdot+i\sigma h,\tau)\|_2^2 .
$$
Here $M$ denotes the pulse width. In (G1) use the reference time $\tau_b=\min(\tau,\tau_e)$. Let $B$ be the original filtered comparison before $\tau_e$ and $B_f$ of (X8) afterwards. The bounds available from [extension.md](extension.md) are
$$
             |U-B|_5\le C d,\qquad
           \text{(G1) and (G2) for the corresponding strips and fields}.
                                                                    \tag{L1}
$$
In particular this estimate is already established for the **exact** solution throughout the required interval.

## 1. Statement

Let $V$ be a new analytic comparison on these strips, piecewise smooth in time, with finite spatial Sobolev norms to the orders used below, real on the real axis. Suppose uniformly on each piece
$$
 \|(d\partial_X)^j V_\sigma\|_\infty\le C\delta
                      \qquad(1\le j\le 5),                          \tag{L2}
$$
where $V_\sigma=V(\cdot+i\sigma h,\tau)$. Assume that the segments joining $U$ and $V$ stay in a common bounded region of regularity of $H(\cdot)$, the matrix in (W2). This holds in particular if $V$ differs by $O(\delta)$ in supremum on the two boundaries from $B$, by (L1), scaled Sobolev embedding and the interior maximum principle. We assume analytic extensions with the usual strip traces, so that the interior line norms are controlled by the boundary weights. No spatial localization of the derivatives of $V$ is needed beyond the indicated bounds.

Use a fixed finite number of pieces and let
$$
   G=V_\tau+H(V)V_X-\nu J V_{XX},\qquad \nu=\epsilon/(\lambda M)
$$
on the interiors. Suppose
$$
 |(U-V)(\tau_{\rm in})|_4+
     \int_{\tau_{\rm in}}^{\tau_f}|G|_4\,d\tau+
      \sum_{\text{switches }\tau_j}|V(\tau_j+)-V(\tau_j-)|_4
                                      \le C\delta^{5/2}.            \tag{L3}
$$
Then on the whole interval
$$
 \begin{split}
      |U-V|_4&\le C'\delta^{5/2},\\
      \sup_{|\operatorname{Im} X|\le h}|\partial^j(U-V)|
                            &\le C'\delta^{3/2}\qquad (0\le j\le3).
 \end{split}                                                       \tag{L4}
$$
The statement applies equally with any earlier endpoint in $[\tau_{\rm in},\tau_f]$ in both (L3) and (L4). In [composite.md](composite.md) we stop this estimate at $\tau_e$ and use (X9) thereafter.

The second bound holds for the differences of the polynomial observables (W7) through two scaled derivatives as well, since $\nu/d=O(\sqrt\delta)$ and the fields and their scaled derivatives are bounded. Fixed changes of units only affect the constants. In particular the physical fields are $\lambda U,\lambda V$ and the physical residual is $(\lambda^2/M)G$.

## 2. Estimates for the exact principal matrix

Put $D=U-B$. By (L1) and the embedding cost $d^{-1/2}$, the scaled derivatives $\partial^j D$ for $0\le j\le4$ are $O(\delta)$ in supremum, also on interior lines. In particular the positive scaled derivatives of $U$ through order four are $O(\delta)$ by (G2). Use the same time-dependent metric $S$ as in §2 of [symbol.md](symbol.md) and write
$$
    K=SH(U_\sigma)S^{-1},\qquad K_B=SH(B_\sigma)S^{-1}.
$$
We need the two estimates (G7) for $K$. Its difference from the reference matrix $K_0$ is $O(\delta)$ by (G7) for $K_B$ and the supremum bound on $D$. For the Fourier moment use
$$
 \begin{split}
  \int |\xi|\,|\widehat{K-K_B}(\xi)|\,d\xi
       &\le C d^{-3/2}\|\langle dD_X\rangle^2(K-K_B)\|_2\\
       &\le C d^{-3/2}|D|_2\le C/\delta .
 \end{split}
$$
The first inequality is Cauchy–Schwarz. For the second, write the matrix difference as a bounded coefficient times $D_\sigma$. The first two scaled derivatives of that coefficient are bounded in supremum by the preceding estimates. This proves (G7) for $K$.

All these estimates hold with the same constants on lines of height $h-\zeta$ for $0<\zeta<c d$ with $c$ small. Indeed (L1) for the norm passes by Fourier weights. For the original comparison field the spatial estimates of (G2) hold on the entire strip by (Sm1) and the bounds after (X8). Moving a trace of $B$ by $O(d)$ changes it by $O(\delta)$ by its first derivative bound. Thus the same $K_0$ applies. The shifted height also has the same time derivative as $h$.

## 3. Linear energy and interface bounds

On each time piece the exact difference $E=U-V$ satisfies
$$
 E_\tau+H(U)E_X+C_V E=\nu J E_{XX}-G,\qquad
 C_V e=\int_0^1 H'(V+t(U-V))[e]V_X\,dt .
$$
By (L2) and §2 the coefficient $C_V$ and its first four scaled derivatives are $O(\delta/d)=O(\delta^{-1})$ in supremum. The bounds in (L2) hold on intermediate lines by the maximum principle. Only the derivative of order five falling on $V$ requires that order of (L2).

Apply the **linear** calculation of (G8)–(G10), with the sum through four derivatives. More explicitly use $P_\sigma$ onto $\sigma\xi<0$ and the Hermitian multiplier $\mathcal M_\sigma$ of [symbol.md, §3](symbol.md). Put
$$
    f_{\sigma,j}=\binom{4}{j}^{1/2}P_\sigma\partial^j S E_\sigma,\qquad
    \mathcal E=\sum_{\sigma,j}
           \langle f_{\sigma,j},\mathcal M_\sigma f_{\sigma,j}\rangle,
    \qquad
    \mathcal D=\sum_{\sigma,j}\||D_X|^{1/2} f_{\sigma,j}\|_2^2 .
$$
Here $0\le j\le4$ and we first use the shifted heights from §2. The energy is uniformly equivalent to the squared norm at index four on these lines. For the commutators with $\partial^j$ we need only $\|\partial^l K\|_\infty\lesssim\delta$ at $1\le l\le4$. Indeed after assigning one derivative to $K$ the remaining derivatives on $E$ have total order at most four, with cost $\delta/d$. The term $C_V E$ costs the same. The frequency crossing, half derivative and multiplier commutators use (G7) for $K$ from §2. Hence (G6), (G8) and the dispersive identity (G9) give
$$
 \tfrac12\mathcal E'
    \le -c_1\mathcal T+C\delta\mathcal D+
           C\delta^{-1}\mathcal E+C\sqrt{\mathcal E}\,|G|_4 ,
 \qquad
 \mathcal T=\sum_{\sigma,j}\int
      \frac{\nu^2|\xi|^3}{1+\nu^2|\xi|^2}
                   |\widehat f_{\sigma,j}(\xi)|^2\,\frac{d\xi}{2\pi}.
$$
The forcing uses the original boundary norm, which dominates every inner one. This calculation involves the full difference equation with no projection cutoff. It is justified on the inner lines by the spare strip width, which supplies the additional spatial derivatives, and by the equations in time.

As in the final frequency split of [symbol.md](symbol.md), where $C\delta|\xi|$ exceeds half the damping symbol one has $|\xi|\lesssim\delta^{-2}$. Consequently
$$
          (\sqrt{\mathcal E})'
                \le C\delta^{-1}\sqrt{\mathcal E}+C|G|_4
$$
in the integrated sense, regularizing at zero. The interval length is $O(\delta)$, so the Gronwall factor is bounded. The finitely many switches are controlled by the norm equivalence and the triangle inequality. Letting $\zeta\downarrow0$ yields the first bound of (L4) on the original strips by Fourier convergence. The second follows by scaled Sobolev embedding on each line.

One may relax (L2) at $j=5$ by allowing a sum of a term bounded by $C\delta$ in supremum and one bounded by $C d$ in $L^2$, uniformly on the lines used in the proof. In the only new product the $L^2$ term, after division by $d$, multiplies an undifferentiated $E$ of supremum at most $C\delta^{-1}|E|_4$ at the corresponding height.

## 4. Initial data from the earlier estimate

At $t_{\rm in}$, the comparison in (J5) satisfies the first requirement of (L3) by [(R2)](stability.md). Indeed choose the fixed large physical parameter $R$ in (J1) first and then take $R_1>2c_*R$. At this time $t_0-t_{\rm in}=T_b\delta\gg R d$, the height in (X1) lies inside the one obtained from (R2), and $\ell\asymp\delta$. Thus the scaled norms with weights $\ell^2$ and $d$ are equivalent up to fixed constants, and $\ell^{5/2}\eta^{2N+2}=O(\delta^{5/2})$. The exact solutions agree by the phase uniqueness in [tails.md, §1](tails.md). Any change from that comparison at $t_{\rm in}$ may also be charged as a switch in (L3).
