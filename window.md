# An algebraically shrinking time gap

For the data of [datum.md](datum.md), the expansions in [wave.md](wave.md) have at most polynomial losses as the observation interval approaches $t_0$. More precisely, for fixed integers $k,l\ge0$ there is $N>0$ such that, if $\Delta>0$ is small and $0<\epsilon\le c\Delta^N$, the expansions of the two observables through order $\epsilon^{2l}$ have errors
$$
     O_{k,l}(\epsilon^{2l+2}\Delta^{-N})
       \quad\text{in }H^k(\mathbb R),\qquad
           0\le \tau\le \tau_*-\Delta.                            \tag{P1}
$$
In particular for some $\alpha>0$ the two observables converge uniformly up to $t_0-\epsilon^\alpha$. Take $k=1$, $l=0$, $\Delta=\lambda\epsilon^\alpha/M$ and $\alpha N<1$. This gives no specific optimal exponent and no conclusion on the $\epsilon^{4/5}$ scale.

## 1. The derivative cost near the end of the strip

Write $\rho=\tau_*-\tau$, $e=\sqrt\rho$ and choose $h=y-c_0\Delta(1+\tau)$ with fixed sufficiently small $c_0>0$. By (S1) in [strip.md](strip.md), $h\gtrsim\rho$ throughout. On $X=x\pm i h$ with $x=\operatorname{Re}X$, the background $U_0=(W,A_s,0)$ and every fixed analytic function $f$ of it regular on a neighborhood of the closure of its range satisfy
$$
      |\partial_X^j f|\le C_j(\rho^2+\Delta+|x|)^{1/2-j},
                   \qquad j\ge1                                      \tag{P2}
$$
near $x=0,\rho=0$. Elsewhere all derivatives stay bounded, with exponential decay in the tails after subtracting the constant at infinity.

To verify (P2) use the auxiliary $Y$ from [strip.md, §§2–5](strip.md). Its inverse is regular away from the terminal point, including on the limiting real line away from zero. By (S9) on discs of radius comparable to $e+|Y|$ about points of the auxiliary strip,
$$
     |X_Y|\lesssim e+|Y|,\qquad |X_{YY}|+|(U_0)_Y|\lesssim1 .
$$
We claim that on the stated two lines **near** $x=0,\rho=0$
$$
                  |X_Y|^2\gtrsim \rho^2+\Delta+|x| .              \tag{P3}
$$
In the region $|Y|\ge K e$ near the origin with $K$ large this follows from $|X_Y|\gtrsim |Y|$ and $|X|\lesssim |Y|^2$ by (S9), since $\Delta\le e^2$ and $|\operatorname{Im}Y|\lesssim e$. On bounded $z=Y/e$ the function $X(ez,\tau)/e^2$ is within $O(e)$ of $\gamma z\sqrt{1+g z^2}$ with all fixed derivatives near the scaled strip. Outside small neighborhoods of $z=\pm i/\sqrt{2g}$ its derivative stays away from zero, again proving (P3).

Near the upper exceptional point we know from the end of §4 of the strip proof that $X_Y(i d)\asymp e^2$. The scaled formula gives
$$
       \partial_v X_Y(i v)\big|_{v=d}=-4\gamma\sqrt g+O(e).
$$
Hence $X_Y$ has a simple zero at $Y_c=i(d+\ell)$, $\ell\asymp e^2$. Indeed the derivative stays strictly negative and bounded on a fixed sufficiently small scaled neighborhood along this imaginary line. Integration gives $\operatorname{Im}X(Y_c)-y\asymp e^4$. On the complex neighborhood $|X_Y|\gtrsim|Y-Y_c|$ and $|X-X(Y_c)|\lesssim|Y-Y_c|^2$, by the simple zero and uniform scaled derivative bounds. This proves (P3) since $X(Y_c)$ is imaginary and $y-h\ge c_0\Delta$. Reflection covers the other exceptional point.

Taylor's formula now gives an inverse on an $X$-disc of radius $c|X_Y|^2$ with $Y$-variation at most $C|X_Y|$, where the derivative is evaluated at the center. Indeed on a $Y$-circle of sufficiently small radius proportional to $|X_Y|$, the bounded second derivative makes the linear term dominate the remainder, so one can apply Rouché's theorem. The variation of $f$ is $O(|X_Y|)$ there. Cauchy's estimate for the difference from the central value gives (P2).

Put $L_0=\rho^2+\Delta$ and let $f_\sigma$ be either boundary value after subtracting its constant at infinity. For every fixed $s\ge0$,
$$
 \int \langle\Delta\xi\rangle^s|\widehat f_\sigma(\xi)|\,d\xi\lesssim_s 1,
 \qquad
 \int |\xi|\langle\Delta\xi\rangle^s|\widehat f_\sigma(\xi)|\,d\xi
                         \lesssim_s L_0^{-1/2}\le \rho^{-1}.       \tag{P4}
$$
Indeed the transform is bounded at low frequency. For $1\le|\xi|\le 1/L_0$ it is $O(|\xi|^{-3/2})$. Integrate by parts once, use (P2) on $|x|\le1/|\xi|$ for the first derivative, and integrate by parts once more outside, including the two boundary terms. Above $1/L_0$ use $O_j(|\xi|^{-j}L_0^{3/2-j})$ from (P2) with $j>s+2$. Integration gives (P4) since $\Delta\le L_0$. At earlier regular times both bounds follow directly from the smooth estimates.

## 2. Scaled Sobolev estimates

Use the proof of (W4) with $\Lambda$ replaced by $\langle\Delta D\rangle$, denoting the resulting strip norms by $|\cdot|_s$ and the energies again by $\mathcal E,\mathcal D$. Then $|E|_s^2\asymp\mathcal E$ and $|E|_{s+1/2}^2\asymp\mathcal E+\Delta\mathcal D$. For the projected linearization, put the entire $\mathcal B'(U_0)E$ on the left, and write $G$ for the remaining forcing apart from $\nu J E_{XX}$. We obtain for $s\ge3$
$$
 \tfrac12\mathcal E'\le -c_0\Delta\mathcal D+C_s\rho^{-1}\mathcal E
                                  +C_s |E|_{s+1/2}|G|_{s-1/2}.     \tag{P5}
$$
In fact the derivative commutator now uses
$$
  |\langle\Delta\xi\rangle^s-\langle\Delta\eta\rangle^s|\,|\eta|
  \le C_s|\xi-\eta|\langle\Delta(\xi-\eta)\rangle^s
                        \langle\Delta\eta\rangle^s .
$$
Both commutators are therefore controlled by (P4). Multiplication by $H'(U_0)[\,\cdot\,]\,(U_0)_X$ costs at most $C_s/\rho$ at the same order by (P4) and convolution. The wrong-sign frequencies cost at most $C/h\lesssim1/\rho$. The metric and its inverse are uniformly bounded, and its time derivative is $O(1/e)$ by the characteristic parameter in (S3). The leading term and the skew cancellation are unchanged. This proves (P5), with all constants independent of the cutoff.

All fixed-order norms of the background grow at most polynomially in $1/\Delta$ by (P2). The same is true of every fixed coefficient $U_j$ from (W5). Indeed in these rescaled norms the product estimate at any fixed index $s>1/2$ costs $C_s\Delta^{-1/2}$ by spatial rescaling, and a derivative costs $\Delta^{-1}$ and one index. Hence by induction the forcing norms have polynomial bounds. Use (P5) with $\nu=0$, Young's inequality and
$$
              \int_0^{\tau_*-\Delta} \rho^{-1}\,d\tau
                       =\log(\tau_*/\Delta)
$$
to obtain only polynomial growth by Gronwall. As in [wave.md](wave.md) these bounds pass to the limits of the projected equations.

For completeness take $m=2l+1$, $V=\sum_{j=0}^m\nu^j U_j$ and use the projected error equation from §3 there. Since the full linearization is on the left, the forcing is
$$
 G=-R-(H(V+E)-H(U_0))E_X
       -(H(V+E)-H(V))V_X+H'(U_0)[E]\,(U_0)_X ,
$$
where $R$ denotes the residual of $V$. For some fixed power $p>0$, increasing it when necessary,
$$
 |G|_{s-1/2}\le C\Delta^{-p}
        \big(|\nu|^{m+1}+(|\nu|+\sqrt{\mathcal E})|E|_{s+1/2}\big)
                                                                    \tag{P6}
$$
if $|\nu|+\sqrt{\mathcal E}\le c\Delta^p$. Indeed the geometric denominator expansion in the scaled algebra converges under such smallness, since the reciprocal at the background is a bounded multiplier by (P4). The residual has the stated order by the hierarchy. Use $|E_X|_{s-1/2}\le\Delta^{-1}|E|_{s+1/2}$ in the transport term. In the last two terms of $G$ the part linear in $E$ at $\nu=0$ cancels, leaving products containing a second error or a factor of $V-U_0$ or its derivative. All fixed coefficient norms and product constants cost only powers of $1/\Delta$.

Choose $c$ small in this bootstrap. The last term of (P6) in the energy estimate then costs at most a small multiple of $\mathcal E+\Delta\mathcal D$. Young's inequality on the residual gives
$$
        \mathcal E'\le C_s\rho^{-1}\mathcal E
                                  +C\Delta^{-2p}|\nu|^{2m+2}.
$$
Gronwall from zero initial error yields $\sqrt{\mathcal E}\le C\Delta^{-q}|\nu|^{m+1}$ for some fixed $q$. Taking $|\nu|\le c'\Delta^{p+q+1}$ after enlarging $p,q$ closes the bootstrap uniformly in the projection. For each $\Delta$ we may now pass to the exact solution as in (W6). Taking $s\ge k+3$ and returning to ordinary Sobolev norms costs only further powers of $1/\Delta$. Substitution in (W7) and the same parity cancellation give (P1) with a single enlarged $N$.
