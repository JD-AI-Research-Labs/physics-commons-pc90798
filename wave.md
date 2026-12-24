# Analytic stability up to every fixed precritical time

Let $A$ be (D1) with the choices of [datum.md](datum.md) and [strip.md](strip.md). For the exact saturable equation in [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820), every $0<t_1<t_0$ and every fixed integer $k\ge0$, we obtain
$$
 \sup_{0\le t\le t_1}\big(
  \|u^\epsilon-u_d\|_{H^k(\mathbb R)}
     +\|j^\epsilon-u_d v_d\|_{H^k(\mathbb R)}\big)=O_{k,t_1}(\epsilon^2).
                                                                    \tag{W1}
$$
This gives Milestone 1 by Sobolev embedding. We also obtain expansions to every finite order in even powers of $\epsilon$. All constants may depend on the chosen pulse. The time $t_1$ is fixed independently of $\epsilon$.

We use a real phase with complex amplitude as in the analytic WKB approach of [Carles and Gallo](https://arxiv.org/pdf/1811.07597v1). To reach the stated time, we need an energy estimate with the **coefficient one** in front of the speed in (S1). A bound by an unspecified multiple would lose the strip too early. Our estimate uses the imaginary part of the transport matrix on the two straight boundary lines of the moving strip. The only change of metric is constant in space, preserving the cancellation of the dispersive term.

## 1. Phase, amplitude and principal matrix

Put $\nu=\epsilon/(\lambda M)$ and $F(s)=s/(1+\lambda^2 s)$. The scaled field $\Psi=\psi^\epsilon/\lambda$ satisfies
$$
 i\nu\Psi_\tau+\tfrac12\nu^2\Psi_{XX}+F(|\Psi|^2)\Psi=0 .
$$
Use $\Psi=(a+ib)e^{i\phi/\nu}$, $\phi_\tau=F(a^2+b^2)-w^2/2$, $\phi(X,0)=0$ and $w=\phi_X$. Here $a,b$ are new variables, both real on the real axis. Direct substitution with $U=(w,a,b)^{\mathsf T}$ gives
$$
 \partial_\tau U+H(U)\partial_X U=\nu J\partial_X^2U,\qquad
 H(U)=\begin{pmatrix}
 w&-2a F'&-2b F'\\
 a/2&w&0\\ b/2&0&w
 \end{pmatrix},\qquad
 J=\frac12\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},          \tag{W2}
$$
with $F'$ evaluated at $a^2+b^2$. The initial vector is $(0,A(MX)/\lambda,0)^{\mathsf T}$. Products in the complex continuation use these same analytic formulas. Conversely a smooth real solution of (W2) reconstructs the phase by integration, since the first equation ensures $w=\phi_X$. No division by the wave is used.

For $\nu=0$ we have $U_0=(W,A_s,0)^{\mathsf T}$ by (D2). Fix $\tau_1=\lambda t_1/M<\tau_*$, choose $\delta>0$ with $h(\tau)=y(\tau)-\delta(1+\tau)>0$ on $[0,\tau_1]$, and put
$$
 \theta(\tau)=\sqrt{B_s(iy,\tau)/A_s(iy,\tau)},\qquad
 S=\operatorname{diag}(1,2\theta,2\theta).
$$
All entries and their inverses and time derivatives are bounded on this interval. In the conjugated matrix $K=SH(U_0)S^{-1}$ the two off-diagonal entries are $-B_s/\theta$ and $\theta A_s$. Consequently, everywhere in the closed strip of height $h$,
$$
 \left\|\frac{K-K^*}{2i}\right\|
 \le|\operatorname{Im}W|+\tfrac12(|B_s|/\theta+\theta|A_s|)
 \le -y'(\tau).                                                     \tag{W3}
$$
Indeed use the maxima on the larger strip of height $y$ in (S1). Here the star is the Hermitian adjoint of the numerical matrix at the point. In addition $SJS^{-1}=J$.

## 2. A boundary energy estimate

Use Fourier transform with phase $e^{-iX\xi}$, and write $\Lambda=\langle D\rangle$ and $|D|$ for the multipliers $\sqrt{1+\xi^2}$ and $|\xi|$. For $\sigma=\pm1$ write $f_\sigma(X)=f(X+i\sigma h)$, with Fourier multiplier $e^{-\sigma h\xi}$ on the original real-axis values. Set
$$
 \|f\|_{h,s}^2=\sum_\sigma\|\Lambda^s f_\sigma\|_2^2 .
$$
This is equivalent with absolute constants to $\|e^{h|D|}\Lambda^s f\|_2^2$ after squaring the latter norm. These definitions apply first to band-limited functions. Finite norm gives an analytic function on the interior strip by Fourier inversion. Conversely the decaying analytic background and its derivatives have these bounds up to height $y$ by contour translation and Plancherel. All rational coefficients at the background have the same bounds after subtraction of their constant value at infinity. Indeed $R$ stays uniformly bounded by the strip construction and $\lambda$ is small, so the denominators are bounded away from zero.

Let $\Pi_N$ cut off to $|\xi|\le N$. For any fixed integer $s\ge3$, consider a band-limited error $E=\Pi_N E$ with
$$
  E_\tau+\Pi_N(H(U_0)E_X)=\nu J E_{XX}+\Pi_N G .
$$
Use
$$
 f_\sigma=\Lambda^s S E_\sigma,\qquad
 \mathcal E=\sum_\sigma\|f_\sigma\|_2^2,\qquad
 \mathcal D=\sum_\sigma\||D|^{1/2}f_\sigma\|_2^2.
$$
With constants independent of $N,\nu$, we claim
$$
 \tfrac12\mathcal E'\le -\delta\mathcal D+C\mathcal E
               + C\|E\|_{h,s+1/2}\|G\|_{h,s-1/2}.                 \tag{W4}
$$
The last product follows by Cauchy–Schwarz. The derivative of $S$ costs $C\mathcal E$ and the dispersive term has zero real pairing by skew symmetry. The projection drops from each pairing. The commutator of $\Lambda^s$ with $K_\sigma$ applied to the first derivative costs $C\mathcal E$ in the pairing. In Fourier variables use
$$
 |\langle\xi\rangle^s-\langle\eta\rangle^s|\,|\eta|
          \le C_s\langle\xi-\eta\rangle^{s+1}\langle\eta\rangle^s
$$
and convolution by the weighted absolute transform of $K_\sigma$, integrable uniformly by the higher derivative bounds.

The remaining contributions to $\tfrac12\mathcal E'$ come from $-K_\sigma\partial_X f_\sigma+i\sigma h'\partial_X f_\sigma$. In them one may replace $\partial_X f_\sigma$ by $-i\sigma |D| f_\sigma$ at cost $C\mathcal E$. The difference is supported on $\sigma\xi>0$ where $|\xi| e^{-h|\xi|}$ is uniformly bounded because $\min h>0$. Move half a derivative in the first pairing, again at cost $C\mathcal E$, using
$$
   \big|\sqrt{|\xi|}-\sqrt{|\eta|}\big|\sqrt{|\eta|}
                        \le|\xi-\eta|.
$$
Thus the upper bound on the leading contribution is $(h'-y')\mathcal D=-\delta\mathcal D$ by (W3). This proves (W4). Throughout, $\mathcal E$ and $\mathcal E+\mathcal D$ are uniformly equivalent to the squared norms of $E$ at indices $s$ and $s+1/2$, respectively.

## 3. Linear hierarchy and existence on the whole interval

Write $\mathcal B(U)=H(U)U_X$ and define $U_j$, $j\ge1$, with zero initial data by the recursion
$$
 (\partial_\tau + \mathcal B'(U_0)) U_j =
  J\partial_X^2 U_{j-1}-
  [z^j]\mathcal B\left(\sum_{l=0}^{j-1}z^l U_l\right).             \tag{W5}
$$
The bracket extracts a Taylor coefficient. Here $\mathcal B'(U_0)E=H(U_0)E_X+H'(U_0)[E]\,(U_0)_X$. The second term has order zero. We claim all these functions exist uniquely among smooth solutions bounded in every norm $\|\cdot\|_{h,s}$ uniformly on our interval.

Solve the linear equation first with all right sides and spatial terms projected by $\Pi_N$ and unknown supported in that band. This is a linear ODE of bounded operators on a closed subspace of $L^2$. The forcing in (W5) is bounded in every norm by induction. Indeed products in the indicated spaces satisfy the usual $H^r$ algebra estimate for $r>1/2$ on the two boundary lines separately, with the values of the product there given by multiplying analytic extensions. This last assertion follows by Fourier convolution with the exponential weights, or by approximation. The rational coefficients at $U_0$ were bounded in §2. By (W4) with $\nu=0$, absorbing a fraction of $\mathcal D$ for the lower-order term and the forcing and using Gronwall gives uniform bounds at every fixed order.

For clarity, these bounds give genuine solutions on the line. Time derivatives in each real-axis Sobolev norm are bounded by the equation and the higher norms. Restricting to compact intervals and using local compactness and equicontinuity gives a diagonal subsequence converging locally in space, uniformly in time with every fixed number of spatial derivatives. In testing the equations one can move $\Pi_N$ to the smooth test and remove it in $L^2$ by the uniform global bounds on the terms. The analytic bounds at **each** time pass by weak lower semicontinuity at that time, since the local limit identifies every weak accumulation point. The equations then give strong real-axis continuity and differentiability in every Sobolev space. Indeed the right sides are bounded in all such spaces and so first give Lipschitz continuity by integration, then are continuous there. For uniqueness apply (W4) to the projection of a difference of solutions. Terms involving the discarded tail are forcing of norm tending uniformly to zero by the bounds at higher orders, using $\|(1-\Pi_N)E\|_{h,s}\le N^{-1}\|E\|_{h,s+1}$. The retained order-zero term is controlled as before. This proves the claim and completes the induction.

Now fix a truncation degree $m\ge0$ and put $V=\sum_{l=0}^m\nu^l U_l$. Its residual
$$
    R=\partial_\tau V+\mathcal B(V)-\nu J V_{XX}
$$
has norm $O(|\nu|^{m+1})$ in $\|\cdot\|_{h,s}$ for each fixed $s$. This follows from (W5) and the convergent geometric expansion of the denominator about its nonvanishing background in the boundary algebra with constants adjoined, for sufficiently small $|\nu|$. In §3 and below $V,R$ are local notation for the approximation and residual.

For the projected error equation of §2 take zero initial data and
$$
 G=-R-(H(V+E)-H(U_0))E_X-(H(V+E)-H(V))V_X .
$$
For each $N$ this is locally solvable by the Banach space ODE theorem. Differentiation is bounded in the band, and the real-axis rational expression is smooth there on real data. Realness is preserved by the cutoffs. With $s\ge3$ fixed, as long as $\mathcal E$ and $|\nu|$ are sufficiently small,
$$
 \|G\|_{h,s-1/2}\le C\big[
   |\nu|^{m+1}+\mathcal E^{1/2}
      +(|\nu|+\mathcal E^{1/2})\|E\|_{h,s+1/2}\big].
$$
Use the algebra estimate at $s-1/2$, the same geometric expansion and $\|V-U_0\|_{h,s}=O(|\nu|)$. For the analytic extension of rational products one can take the same smallness bound on every inner line by Fourier inversion. Inserting in (W4), use smallness to absorb the quadratic term in $\|E\|_{h,s+1/2}$ and Young's inequality for the others. This gives
$$
 \mathcal E'+c_\delta\mathcal D\le C_\delta(\mathcal E+|\nu|^{2m+2}).
$$
Gronwall closes the smallness assumption by continuity for sufficiently small $|\nu|$, uniformly in $N$, allowing continuation through $\tau_1$. The positive minimum of $h$ supplies all higher real-axis bounds even with $s$ fixed. The same compactness argument as for (W5) passes through the nonlinearities and the skew second derivative. We obtain a real solution of (W2) with
$$
    \sup_{0\le\tau\le\tau_1}\left\|U-\sum_{l=0}^m\nu^l U_l\right\|_{h,s}
                 \le C_{m,s,\tau_1}|\nu|^{m+1}.                    \tag{W6}
$$
The reconstructed wave belongs to every real-axis Sobolev space for each fixed $\nu\ne0$, by the phase equation, the bounds on $w$ and the amplitude product rule. It has exactly the prescribed initial value. Uniqueness for the original Schrödinger equation identifies this wave for all truncations and choices of the time interval. No uniqueness for the nonlinear phase decomposition is needed.

## 4. Observables

In physical units the reconstructed quantities are
$$
 u^\epsilon=\lambda^2(a^2+b^2),\qquad
 j^\epsilon=\lambda^3\big((a^2+b^2)w+\nu(a b_X-b a_X)\big).         \tag{W7}
$$
The formal system (W2) is invariant under $\nu\mapsto-\nu$, $b\mapsto-b$, keeping $w,a$ fixed. By uniqueness in (W5), the $w,a$ series have even powers and the $b$ series has odd powers. Both observables in (W7) therefore have only even powers. The leading terms are $\lambda^2 A_s^2=u_d$ and $\lambda^3 A_s^2 W=u_d v_d$. Taking $m=1$ in (W6), with one extra spatial derivative for (W7), proves (W1). Taking $m=2l+1$ gives the expansion through order $\epsilon^{2l}$ with remainder $O(\epsilon^{2l+2})$ in the same topology. On every fixed compact spatial interval the velocity has such an expansion too, since the continuous $u_d$ has positive minimum there through $t_1$.

The proof needs $\min h>0$ and a positive slack $\delta$. It gives no bound uniform up to $t_0$ and makes no inference about the Painlevé profile.
