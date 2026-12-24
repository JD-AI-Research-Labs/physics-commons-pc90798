# Dispersive gain in the strip energy

The skew part of (W2) couples the two amplitude components. We use a bounded frequency-dependent change of metric to obtain a strict reduction of the maximal linear growth. At spatial frequency $\delta^{-2}$ it pays for a change of order $\delta$ in the boundary speed, with a bounded integrated cost over times of order $\delta$.

## 1. Statement

Use [the notation of (W2)](wave.md) and put
$$
   \delta=\epsilon^{2/5},\qquad d=\delta^2,\qquad
   \nu=\delta^{5/2}/(\lambda M),\qquad
   \partial=d\partial_X .
$$
Here $d$ is the spatial scale, distinct from the varying deficit used in [edge.md](edge.md). Let $h\ge0$ be a Lipschitz strip height. Put $f_\sigma(x)=f(x+i\sigma h)$ for $\sigma=\pm1$ and
$$
       |f|_k^2=\sum_\sigma\|\langle dD_X\rangle^k f_\sigma\|_2^2 .
$$
Use a reference time $\tau_b=\tau_b(\tau)\in[0,\tau_*]$ with bounded Lipschitz constant, for example the current time or a frozen time. Write $y_b=y(\tau_b)$ and $y'_b=y'(\tau_b)$, the latter evaluated **before** composition with $\tau_b$. Assume
$$
       h'\le y'_b+C_0\delta .                                      \tag{G1}
$$
In particular this allows $h-y_b$ to increase by a fixed multiple of $d$ on an interval of length comparable to $\delta$ when $\tau_b=\tau$.

For an analytic comparison field $B$ with real values on the real axis assume on both boundaries
$$
 \begin{aligned}
 \| B_\sigma-U_0(\cdot+i\sigma y_b,\tau_b)\|_\infty&\le C_0\delta,\\
 |\partial_X^j B_\sigma(x)|&\le C_j(d+|x|)^{1/2-j}
                      &&(1\le j\le6,\quad |x|\le1),\\
 |\partial_X^j B_\sigma(x)|&\le C_j\langle x\rangle^{-2}
                      &&(0\le j\le6,\quad |x|\ge1).
 \end{aligned}                                                     \tag{G2}
$$
Use the continuous background traces at $\tau_b=\tau_*$. The comparison field is assumed bounded throughout the closed strip with the same decay at infinity. These are the bounds used from [smooth.md](smooth.md) for the filtered background $B=\chi(dD_X)(U_0+\nu U_1)$ when $|h-y_b|\le C_0d$. Only (G1)–(G2) are needed for the estimate, so the comparison field may also be frozen if these bounds hold. For $\lambda$ as in [strip.md](strip.md) and $\delta$ sufficiently small the denominator in $H(B)$ is uniformly regular. Indeed the background is bounded uniformly for small $\lambda$, and the boundary suprema control the interior.

For an orthogonal projection $\Pi$ onto a symmetric finite frequency band, let $E=\Pi E$ solve
$$
  E_\tau+\Pi\big(\mathcal B(B+E)-\mathcal B(B)\big)
      =\nu J E_{XX}+\Pi G,\qquad \mathcal B(U)=H(U)U_X .            \tag{G3}
$$
Take the bootstrap assumption
$$
       \max_{\sigma,\,0\le j\le3}\|\partial^j E_\sigma\|_\infty
                         \le M_1\delta.                             \tag{G4}
$$
For each fixed $M_1$ and sufficiently small $\delta$ there is an energy $\mathcal E\asymp |E|_5^2$ satisfying
$$
 \begin{split}
 \tfrac12\mathcal E'+c_1\mathcal T
    &\le C(M_1)\delta^{-1}\mathcal E+C\sqrt{\mathcal E}\,|G|_5,\\
 \mathcal T&=\sum_\sigma\int_{\mathbb R}
      \frac{\nu^2|\xi|^3}{1+\nu^2|\xi|^2}\,
                 \langle d\xi\rangle^{10}|\widehat E_\sigma(\xi)|^2
                      \,\frac{d\xi}{2\pi}.
 \end{split}                                                       \tag{G5}
$$
All constants are independent of the cutoff. The energy equivalence and $c_1>0$ are independent of $M_1$. Thus if $\int |G|_5\,d\tau=O(\delta^2)$, an initial bound $|E|_5=O(\delta^2)$ propagates as $|E|_5\le C(M_1)\delta^2$ on any interval of length $O(\delta)$ satisfying (G4). This follows by integration of the square-root inequality, with regularization at zero. In (G3) the forcing for an approximate solution is the negative of its residual.

## 2. A fixed subspace controlled by the background gap

Use the background functions $A_s,B_s,C,W$ from (S1) at $x+i\sigma y_b,\tau_b$. In this section put
$$
     C_b=C(iy_b,\tau_b),\qquad
     \theta=\sqrt{B_s(iy_b,\tau_b)/A_s(iy_b,\tau_b)},\qquad
     F=(B_s/\theta+\theta\overline{A_s})/2 .
$$
The positive quantities $C_b,\theta$ have uniform upper and lower bounds. With the metric $S_b=\operatorname{diag}(1,2\theta,2\theta)$, write
$$
 K_0=S_b H(U_0)S_b^{-1}
    =\begin{pmatrix} W&-B_s/\theta&0\\ \theta A_s&W&0\\0&0&W\end{pmatrix}.
$$
The Hermitian part of $i\sigma K_0$ has scalar diagonal $-\sigma\operatorname{Im}W$ and first off-diagonal entry $-i\sigma F$. We claim for $g=(w,a,b)^{\mathsf T}\in\mathbb C^3$ that
$$
 \operatorname{Re}\,g^*(y'_b I+i\sigma K_0)g
                    \le -c_2\big(|w+i\sigma a|^2+|b|^2\big)        \tag{G6}
$$
for a uniform $c_2>0$. This controls a fixed subspace even when $F$ is complex.

Indeed $y'_b-\sigma\operatorname{Im}W\le-C_b$ by (S1). Both terms in the average defining $F$ have modulus at most $C_b$. Thus
$$
   C_b^2-|F|^2\ \ge\ |B_s/\theta-\theta\overline{A_s}|^2/4
                   \ \ge\ |\operatorname{Im}F|^2 .
$$
For the second inequality $\operatorname{Im}B_s$ and $\operatorname{Im}A_s$ have the same sign. The function $z\mapsto z/(1+\lambda^2z^2)^2$ is real on the real axis and has derivative with strictly positive real part on the common bounded disc for small $\lambda$. Integrate on a vertical segment.

Where $\operatorname{Re} F<C_b/2$, the gap $C_b-|F|$ is uniformly positive. To check this, the central value of $F$ is $C_b$, and away from $x=0$ the comparison for $|A_s|$ in (S1) is strict, including the terminal real line. This follows from the strict horizontal comparisons in §§3–5 of [strip.md](strip.md) and the strictly increasing map of real parts on each auxiliary horizontal line. The traces are continuous up to the terminal point by (S9) and the inversion there. Compactness and the uniform tails prove the gap. Elsewhere write $F=|F|\omega$ with $|\omega|=1$. Then $|\omega-1|^2\lesssim C_b-|F|$. The deficit on the first two components is at least
$$
        (C_b-|F|)(|w|^2+|a|^2)+|F|\,|w+i\sigma\omega a|^2 ,
$$
which controls $|w+i\sigma a|^2$. The remaining component has gap $C_b$. This proves (G6) at all reference times, without assuming that $\tau_*-\tau_b$ is small.

Use in the energy the metric $S$ given by $S_b$ evaluated instead at $\min(\tau_b,\tau_*-d)$. From (S3), $\|S-S_b\|\lesssim\delta$ and $\|S'\|\lesssim\delta^{-1}$ almost everywhere. The actual matrix $K=SH(B_\sigma)S^{-1}$ satisfies
$$
      \|K-K_0\|_\infty\lesssim\delta,\qquad
      \int |\xi|\,|\widehat K(\xi)|\,d\xi\lesssim\delta^{-1}.       \tag{G7}
$$
The first bound follows from (G2). For the second, the spatial derivative bounds of (G2) hold for $K$ by the chain rule. As in (P4), for $1\le|\xi|\le 1/d$ integrate once by parts and then once more outside $|x|\le1/|\xi|$ to obtain $|\widehat K|\lesssim|\xi|^{-3/2}$. Above $1/d$, three integrations give $|\widehat K|\lesssim|\xi|^{-3}d^{-3/2}$. With the bounded low frequencies this proves (G7).

## 3. The Fourier metric and the linear estimate

Let $P_\sigma$ retain $\sigma\xi<0$ as in (T5). Define
$$
 \begin{split}
 \mu&=\nu|\xi|,\qquad
 m(\xi)=\gamma\frac{\mu}{1+\mu^2},\qquad q_1(\xi)=\mu m(\xi),\\
 R_\sigma&=\begin{pmatrix}0&0&-i\sigma\\0&0&0\\i\sigma&0&0\end{pmatrix},
 \qquad \mathcal M_\sigma=I+m(D_X)R_\sigma ,
 \end{split}
$$
where $0<\gamma<1$ is a small fixed number. Then $\mathcal M_\sigma$ is Hermitian with eigenvalues between $1/2$ and $3/2$, $0\le q_1\le\gamma$ and $m^2\le\gamma q_1$. Put
$$
 \begin{split}
 f_{\sigma,j}&=\binom{5}{j}^{1/2}P_\sigma \partial^j S E_\sigma
                       \quad(0\le j\le5),\qquad
 g_{\sigma,j}=|D_X|^{1/2}f_{\sigma,j},\\
 \mathcal E&=\sum_{\sigma,j}\langle f_{\sigma,j},\mathcal M_\sigma f_{\sigma,j}\rangle,
 \qquad
 \mathcal D=\sum_{\sigma,j}\|g_{\sigma,j}\|_2^2 .
 \end{split}
$$
Use the $L^2$ pairing conjugate-linear in its first argument. The larger boundary weight on each frequency is retained. Thus
$$
 \mathcal E\asymp |E|_5^2,\quad
 \mathcal E+d\mathcal D\asymp |E|_{11/2}^2,\quad
 \sum_{\sigma,j}\|\sqrt{q_1}(D_X)g_{\sigma,j}\|_2^2\asymp\gamma\mathcal T.
$$

First take the linearization $\mathcal B'(B)E$ in (G3) and allow a further forcing $G_1$. Exactly as in (T5), projections drop in the energy pairings and the forcing costs
$$
         C\sqrt{\mathcal E}\,|G|_5+C|E|_{11/2}|G_1|_{9/2}.
$$
The metric $S$ commutes with $J$, and $S'$ costs $O(\mathcal E/\delta)$. The integer derivative commutators and the undifferentiated error in $H'(B)[E]B_X$ have the same energy cost since $d^{j-1}\|\partial_X^j B_\sigma\|_\infty\lesssim\delta^{-1}$ for $1\le j\le6$, and likewise for $K$. The part of the principal transport with opposite input frequencies has this cost by (G7) and $|\eta|\le|\xi-\eta|$ on crossing from $\sigma\eta>0$ to $\sigma\xi<0$.

For a retained term write $f=f_{\sigma,j}$, $g=g_{\sigma,j}$. There $\partial_X=-i\sigma |D_X|$. On moving half of $|D_X|$ through $K$, the error is bounded by $C\|f\|_2^2/\delta$ by (G7) and
$$
   \big|\sqrt{|\xi|}-\sqrt{|\eta|}\big|\sqrt{|\eta|}\le|\xi-\eta|.
$$
The moving boundary, transport and dispersion now contribute to $\tfrac12\mathcal E'$ the sum of
$$
 \operatorname{Re}\langle g,\mathcal M_\sigma
      (h'I+i\sigma K-\nu|D_X|J)g\rangle                             \tag{G8}
$$
up to the errors just bounded. We can replace $h'$ by $y'_b$ in an upper bound at cost $C\delta\|g\|_2^2$ by positivity and (G1). The identity part of the metric then yields (G6) after an $O(\delta\|g\|_2^2)$ perturbation by (G7), since $J$ is skew.

Write $g=(w,a,b)^{\mathsf T}$ and suppress $D_X$ on multipliers. The dispersion contribution from the correction to the metric is exactly
$$
 \begin{split}
 -\operatorname{Re}\langle g,q_1 R_\sigma Jg\rangle
   &=\tfrac12\operatorname{Re}\langle w,i\sigma q_1 a\rangle\\
   &=\tfrac14\|\sqrt{q_1}(w+i\sigma a)\|_2^2
       -\tfrac14\big(\|\sqrt{q_1}w\|_2^2+\|\sqrt{q_1}a\|_2^2\big).
 \end{split}                                                       \tag{G9}
$$
Indeed $(R_\sigma J)_{12}=-i\sigma/2$ is the only nonzero entry. The first term on the last line is absorbed by (G6) when $\gamma$ is small.

For the other terms using $mR_\sigma$, discard the entries of $K$ connecting the first two components to $b$ and conversely. They cost $O(\delta\|g\|_2^2)$ by (G7). Keep the remaining entries of $K$, so their first Fourier moments satisfy (G7). The correction now pairs $b$ with one of $w,a$. We may arrange that $m$ acts on $w$ or $a$, at cost $O(\|f\|_2^2/\delta)$. In fact $m$ is self-adjoint and its commutator with any such coefficient in a pairing between components of $g$ costs this amount by convolution and
$$
      \sqrt{|\xi\eta|}\,|m(\xi)-m(\eta)|\lesssim|\xi-\eta|.
$$
For comparable nonzero magnitudes use $|\xi m'(\xi)|\lesssim1$ on either half-line and evenness. For other magnitudes boundedness suffices. The resulting terms are bounded in modulus by
$$
 C\|b\|_2(\|m w\|_2+\|m a\|_2)
 \le \tfrac{c_2}{2}\|b\|_2^2+
       C'\gamma\big(\|\sqrt{q_1}w\|_2^2+\|\sqrt{q_1}a\|_2^2\big).
$$
Choose $\gamma$ sufficiently small independently of $\delta$. Combining with (G6) and (G9) gives a negative multiple of $\|\sqrt{q_1}g\|_2^2$, including the $b$ component since $q_1\le\gamma$. This proves
$$
 \tfrac12\mathcal E'
      \le -c_3\mathcal T+C\delta\mathcal D+C\delta^{-1}\mathcal E
       +C\sqrt{\mathcal E}\,|G|_5+C|E|_{11/2}|G_1|_{9/2}.          \tag{G10}
$$

## 4. Nonlinear terms and the frequency split

The additional forcing in the linearization of (G3) is
$$
      G_1=-(H(B+E)-H(B))E_X
             -(H(B+E)-H(B)-H'(B)[E])B_X .
$$
We claim the bound linear in the high norm
$$
                 |G_1|_{9/2}\le C(M_1)\frac{\delta}{d}|E|_{11/2}.  \tag{G11}
$$
Work on one boundary at a time. The scaled $H^{9/2}$ norm is equivalent to the sum of scaled $H^{1/2}$ norms after $0$ to $4$ applications of $\partial$. A function and its first scaled derivative bounded in supremum by $b_0$ give a multiplier of norm $O(b_0)$ on scaled $H^{1/2}$ by interpolation of $L^2,H^1$, or directly by rescaling the fractional difference formula.

Expand the matrix differences by Taylor's formula with integral remainder. All coefficients evaluated on $B+tE$, $0\le t\le1$, remain regular by (G2), (G4) and the maximum principle. After extracting $d^{-1}$ and differentiating up to four times with $\partial$, each term is a smooth bounded coefficient in $B,E$ times factors that are scaled derivatives of $B,E$, allowing order zero. There are at least two factors from $E$, and at most five derivatives in total. Keep one $E$ factor of highest derivative order in scaled $H^{1/2}$. Its norm is bounded by the scaled $H^{11/2}$ norm of $E$. Each remaining $E$ factor has at most two derivatives, so contributes multiplier norm $O(M_1\delta)$ by (G4). All other factors have bounded multiplier norms by (G2) through order six and (G4). This proves (G11). In particular no bound on a fourth derivative of $E$ in supremum is needed.

With (G11), the nonlinear term of (G10) costs $C(M_1)(\delta\mathcal D+\delta^{-1}\mathcal E)$. To absorb the derivative part, for any fixed $A>0$ and $b_0>0$ we have
$$
   A\delta |\xi|
      \le b_0\frac{\nu^2|\xi|^3}{1+\nu^2|\xi|^2}
                   + C(A,b_0)\delta^{-1}.
$$
Indeed where the first term on the right is smaller than the left we must have $\nu^2|\xi|^2\lesssim_{A,b_0}\delta$ for small enough $\delta$. Hence $|\xi|\lesssim_{A,b_0}\delta^{-2}$ there. Use this estimate with $b_0$ small enough to leave half the damping in (G10). This proves (G5).
