# A regular background on both sides of the incoming strip boundary

Use (W2) of [wave.md](wave.md), (I1) of [inner.md](inner.md) and set
$$
 \delta=\epsilon^{2/5},\quad d=\delta^2,\quad
 \nu=\frac{d^{5/4}}{\lambda M},\qquad A_*d\le t_0-t\le T_0\delta .
$$
Here $T_0>0$ is fixed, $A_*$ is a sufficiently large fixed constant and $\epsilon$ is small enough that $y=y(\tau)\ge2d$ throughout. This follows from $y\sim s(t_0-t)/M$. For fixed $0<c_0\le1$ and $C_0>0$ consider all horizontal lines
$$
       X=\xi+i\eta,\qquad |\eta|\le y+C_0d .
$$
Write $D_X=-i\partial_X$, $\|g\|_{H^k_d}=\|\langle dD_X\rangle^k g\|_{L^2(d\xi)}$ on one such line. Bounds hold uniformly in the choice of line and time. Constants can depend on the fixed pulse, $c_0,C_0,T_0$, the cutoff and the indicated differentiation orders.

Choose a real even $\chi\in C^\infty_c(\mathbb R)$ equal to one on $[-1,1]$ and zero outside $[-2,2]$. Define on real $X$ and then by entire continuation
$$
       S_d=\chi(dD_X),\qquad V=U_0+\nu U_1,\qquad B=S_d V .
$$
In particular $U_0=(W,A_s,0)^{\mathsf T}$ and $U_1=(0,0,b_1)^{\mathsf T}$. Put $B=(B_w,B_a,B_b)^{\mathsf T}$ and
$\mathcal R[B]= B_\tau+H(B)B_X-\nu J B_{XX}$.

## 1. Uniform bounds

For $|\xi|\le 1$, $j\ge1$ and $l=d+|\xi|$ we have
$$
 \begin{split}
 |B|&\le C,\qquad |\partial_X^j B|\le C_j l^{1/2-j},
       \qquad |B_\tau|\le C l^{-1/2},\\
 |B_b|&\le C\nu l^{-1/2},\qquad
 |B(\xi+i\eta)-U_0(\xi+i\eta_0)|\le C\delta ,
 \qquad \eta_0=\max(-y,\min(\eta,y)).
 \end{split}                                                        \tag{Sm1}
$$
The last comparison holds globally and one may use any $|\eta_0|\le y$ with $|\eta-\eta_0|\le C_1d$, allowing dependence on $C_1$. Thus for $h=y+O(d)$ it applies with $\eta=\pm h,\ \eta_0=\pm y$. For $|\xi|\ge1$, $B$ and all fixed spatial derivatives, as well as $B_\tau$, are $O_N(\langle\xi\rangle^{-N})$ for each $N$.

In particular, for the functions $G(a)=a,\ a/(1+\lambda^2 a^2)^2,\ a/(1+\lambda^2 a^2)$ corresponding to (S1) of [strip.md](strip.md),
$$
 \begin{split}
 |G(B_a)| &\le G(A_s(iy))+O(\delta),\\
 |\operatorname{Im}B_w|&\le -\operatorname{Im}W(iy)+O(\delta),\\
 |\operatorname{Im}B|+|\operatorname{Im}G(B_a)|&=O(\sqrt\delta).
 \end{split}                                                        \tag{Sm2}
$$
Replacing $B_a^2$ by $B_a^2+B_b^2$ in either denominator gives the same bounds. The small imaginary part holds too for any fixed holomorphic function of $B$ real on real inputs and regular on a neighborhood of the compact range in question. These statements concern the whole strip, including regions of small real amplitude.

For all fixed integers $k\ge0$,
$$
  |(d\partial_X)^k\mathcal R[B]\,(\xi+i\eta)|\le C_k\frac d{d+|\xi|},
       \qquad \|\mathcal R[B]\|_{H^k_d}\le C_k\delta .              \tag{Sm3}
$$
The $L^2(d\xi)$ norm of each displayed derivative on $|\xi|>Qd$ is at most $C_k\delta(1+Q)^{-1/2}$ for $Q\ge0$. At heights $|\eta|\le y-c_0d$ one further has
$$
 |(d\partial_X)^k(B-V)(\xi+i\eta)|\le C_k d^2 (d+|\xi|)^{-3/2},
 \qquad \|B-V\|_{H^k_d}\le C_k d.                                  \tag{Sm4}
$$
The corresponding derivative tail bound is $C_k d/(1+Q)$. In the norm estimate one can replace $V$ by $U_0$ up to an additional $o(d)$, also in the tail bound.

## 2. Proof

Write $\widehat\eta$ for $\eta$ projected onto $[-y+c_0d,y-c_0d]$ and
$$
 K(v)=\frac{1}{2\pi}\int e^{iv\zeta}\chi(\zeta)\,d\zeta .
$$
This kernel is Schwartz on bounded horizontal strips by integration by parts. Its mass is one and its positive integer moments vanish on the real axis. The mass also equals one on every fixed horizontal line by contour displacement. For each analytic input below,
$$
  (S_d g)(\xi+i\eta)=\int_{\mathbb R}
  K\left(v+i\frac{\eta-\widehat\eta}{d}\right)
                g(\xi-dv+i\widehat\eta)\,dv .                       \tag{Sm5}
$$
Indeed, the real-axis convolution defines the entire function. Shift its input contour at each fixed $d$ using the analytic strip and decay of the inputs. The imaginary shift in the final kernel is bounded by $1+C_0$. Differentiation in time commutes with $S_d$ before shifting the line, so the moving choice of $\widehat\eta$ contributes no time derivative here.

Use (U1)–(U2) of [uniform.md](uniform.md) for the background, and (B1) of [amplitude.md](amplitude.md) for $U_1$. On the input line
$$
 |\partial_X^j U_0|\lesssim_j l^{1/2-j}\quad(j\ge1),
 \qquad |\partial_X^j U_1|\lesssim_j l^{-1/2-j}\quad(j\ge0).
                                                                    \tag{Sm6}
$$
These bounds are global and any extra factor $\langle\xi\rangle^{-N}$ is allowed by the regular and tail estimates. The bounded undifferentiated $U_0$ has the same tail property. The weights at $\xi-dv$ and $\xi$ differ by at most powers of $1+|v|$ in either direction. Thus (Sm6) passes to $S_d U_0$ and $S_d U_1$, and $\nu\lesssim d\le l$ gives the spatial derivative estimates for $B$. For the time derivative use (W2) at degree zero and
$$
 b_{1,\tau}+W b_{1,X}+\tfrac12 W_X b_1=\tfrac12 A_{s,XX},            \tag{Sm7}
$$
so $|\partial_\tau U_0|\lesssim l^{-1/2}$, $|\partial_\tau U_1|\lesssim l^{-3/2}$ locally, with the indicated decay away from the origin.

By mass one and the first derivative bound the difference of $S_d U_0$ and $U_0(\xi+i\widehat\eta)$ costs $O(d l^{-1/2})$. The term $\nu S_d U_1$ costs $O(\nu l^{-1/2})$. For an additional vertical change of the background over distance $O(d)$ use its bound by $C(\rho^2+y-|\operatorname{Im}X|+|\xi|)^{-1/2}$ for the derivative near the terminal point, where $\rho=\tau_*-\tau$. This integrates to $O(\sqrt d)$ even up to an edge. Integration from the real axis similarly costs $O(\sqrt y)=O(\sqrt\delta)$. The regular regions obey these bounds by bounded derivatives. This proves (Sm1) and then (Sm2) by (S1). In particular all rational coefficients are uniformly regular since the arguments stay close to a bounded real set. No positivity of the convolution kernel was needed.

We use the exact identity
$$
 \mathcal R[B]=S_d\mathcal R[V]+H(B)B_X-S_d(H(V)V_X).
                                                                    \tag{Sm8}
$$
On the input line, cancellation through order one in $\nu$ gives
$$
 \begin{split}
 \mathcal R[V]={}&(H(V)-H(U_0)-\nu H'(U_0)[U_1])U_{0,X}\\
       &+(H(V)-H(U_0))\nu U_{1,X}-\nu^2 J U_{1,XX}.
 \end{split}
$$
Thus the three terms are bounded near the origin by $C\nu^2$ times $l^{-3/2},l^{-2},l^{-5/2}$ respectively. The same estimates hold after any fixed number of $d\partial_X$ derivatives by (Sm6) and $d\le l$. The regular tail estimates and (Sm5) give a global bound $C_k(d/l)^{5/2}$ for the first term of (Sm8) including these derivatives.

For the other terms put $V_v=V(\xi-dv+i\widehat\eta)$. Subtract inside (Sm5), giving the integrand $(H(B)-H(V_v))\partial_\xi V_v$ times the kernel. For some finite exponents $n_k$,
$$
 |(d\partial_\xi)^k(B-V_v)|\le C_k d l^{-1/2}(1+|v|)^{n_k},
 \qquad |(d\partial_\xi)^k\partial_\xi V_v|
                \le C_k l^{-1/2}(1+|v|)^{n_k}.
$$
For $k=0$ the first bound uses mass one and horizontal integration of the first derivative. For $k>0$ bound the differentiated terms separately using (Sm6). The same first bound follows for $H(B)-H(V_v)$ by the difference formula and the product rule. Indeed all intervening straight segments remain uniformly close to a bounded real set. This yields $C_kd/l$ after integration, proving (Sm3). For (Sm4) use (Sm5) with no shift and Taylor expansion through first order. The first moment vanishes and $|(d\partial_X)^k\partial_X^2 V|\lesssim_k l^{-3/2}$ on this line. All the norm and tail bounds follow by integration, using also
$$
       \|\nu U_1\|_{H^k_d}\lesssim_k \nu\sqrt{1+|\log d|}=o(d)
$$
from (Sm6) and spatial decay.
