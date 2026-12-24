# The unique real zero of the cubic correction

Let $\xi=\xi_\epsilon$, $p=p_{\rm pole}$ and use the analytic cubic family of [(Se1)](second.md). Define the dimensionless constants and functions
$$
 \eta=s\lambda_*+\tfrac12,\qquad
 h(\xi)=-\Omega(\xi),\qquad
 J(\xi)=\xi h-2h^3-\tfrac12(h')^2.
$$
Thus $h''=\xi-6h^2$, $J'=h$. The exact sech data have $\eta=0$. The following assertions hold for each datum of (Se1) with $|\eta|\le1/100$.

1. For real $\xi>p$ the imaginary part of the four-fifths coefficient is strictly increasing with strictly positive derivative. It has exactly one zero $\xi_*(\eta)$, with $p<\xi_*(\eta)<0$. This zero decreases analytically as a function of $\eta$. For the sech pulse,
$$
                     -0.048<\xi_*(0)<-0.041.                      \tag{Ax1}
$$
2. On any compact real interval inside $(p,\infty)$ containing $\xi_*(\eta)$ in its interior, the **actual** difference of the observable from the leading prediction has, for all sufficiently small $\epsilon$, exactly one zero. It is also locally the only zero in the two-dimensional observation plane. Its physical position and time are
$$
       x=0,\qquad t=t_0-\frac{\epsilon^{4/5}}{\kappa s}
                                      \big(\xi_*(\eta)+o(1)\big).   \tag{Ax2}
$$
On compact intervals avoiding the zero the error after the leading term has uniform two-sided bounds by positive constants times $\epsilon^{4/5}$. We make no assertion about zeros elsewhere in the complex plane or at arguments approaching the pole.

The proof of strict increase on a short interval and the enclosure (Ax1) use [check_real.py](check_real.py), which requires only standard Python 3. Run `python3 check_real.py` from this directory. The interval calculation is detailed below.

## 1. Reduction and signs

Using $f(z)=6c h(\xi)$, $I(z)=6c J(\xi)/\kappa$, $r=3c^2\kappa$, $z=\xi/\kappa$, (Se1) gives at real $\xi$
$$
 \mathcal E(z,z)=\frac{36ic^2}{280s} F_\eta(\xi),\qquad
 F_\eta=(37+80\eta)h^2-(36+40\eta)h'J+(85/2-50\eta)\xi .
$$
For $\xi>p$, the positive Laplace density in [(Pos2)](positive.md) gives
$$
                h'>0,\quad h''<0,\quad h'''>0,\quad h^{(4)}<0 .
$$
In particular $h(0)>0$ since $6h^2>\xi$ and $h$ is positive at large positive arguments. Hence $J(0)<0$ and $F_\eta(0)>0$. As $t=\xi-p$ decreases to zero from above, $h\sim-t^{-2}$, $h'\sim 2t^{-3}$, $J\sim t^{-1}$ and $F_\eta\sim-35t^{-4}$. It remains to show
$$
       F_\eta'=(38+120\eta)hh'-(36+40\eta)h''J+85/2-50\eta>0.      \tag{Ax3}
$$

## 2. A finite check near the pole

Set $t_*=13/10$ and $\xi_b=p+t_*$. We prove
$$
 \begin{split}
   t^5 F_\eta'(p+t)&>1/10\qquad (0<t\le t_*),\\
   h(\xi_b)&>-0.42,\quad h'(\xi_b)<1.1,\quad
   J(\xi_b)>-0.01,\quad h''(\xi_b)>-2.15 .
 \end{split}                                                       \tag{Ax4}
$$
Use the Laurent expansion and bounds of [pole.md](pole.md), based on [Adali and Tanveer, (8)–(9), Theorem 2.3 and (15)](https://arxiv.org/pdf/1412.3782v2), with
$$
 \begin{gathered}
   h=-t^{-2}+t^2\sum_{n\ge0}a_n t^n,\qquad
   |p+770766/323285|\le4.1\cdot10^{-6},\\
   |a_n|\le0.30(4/7)^n,\qquad
   |a_2-19949/321055|<0.00012.
 \end{gathered}
$$
For the signed estimate on $a_2$, keep the polynomial coefficient itself when applying Cauchy's formula as in §1 of that note. Thus for $e=4.1\cdot10^{-6}$ the error is bounded by
$(1-e)^{-5}-1+0.7\,(2.35\cdot10^{-5})/(0.7-e)^5<0.00012$.

Evaluate the three quantities
$$
 \begin{split}
 H=t^2 h&=-1+t^4\sum a_n t^n,\\
 V=t^3 h'&=2+t^4\sum(n+2)a_n t^n,\\
 D=tJ&=1-14 a_2 t+t^4\sum a_n t^n/(n+3).
 \end{split}
$$
The last expression follows by integrating $J'=h$. Substituting in $J=\xi h-2h^3-(h')^2/2$ gives the integration constant $-6a_2-8a_2$. With $N=44$ take terms through $n=N-1$, enclosing the coefficients by the recurrence of [pole.md](pole.md). Put $q_*=4t_*/7$ and $u=0.30(4/7)^N/(1-q_*)$. The errors of the three sums after factoring out $t^N$ are bounded respectively by
$$
                   u,\qquad u(N+2+q_*/(1-q_*)),\qquad u/(N+3)
$$
by geometric summation. Use Horner evaluation starting at the symmetric interval of the corresponding error. On each of the 384 equal closed subintervals of $[0,t_*]$ the expression
$$
  (38+120\eta)HV-(36+40\eta)\big(t^4(p+t)-6H^2\big)D
                                 +(85/2-50\eta)t^5
$$
has lower bound greater than $1/10$, including the entire interval $|\eta|\le1/100$ at once. This expression is $t^5 F_\eta'(p+t)$. A separate evaluation at $t_*$ gives the four endpoint inequalities in (Ax4). The script uses exact rational operations and rounds interval endpoints outwards to multiples of $2^{-64}$. All divisions of intervals are by exact positive scalars.

## 3. Extending the derivative bound and locating the zero

For $\xi_b\le\xi\le0$, concavity puts $h$ above the chord from $-0.42$ to zero on this interval. Hence $J(\xi)>-0.01-0.42(1.09)/2>-0.24$, since $-\xi_b<1.09$. For $\xi\ge0$ this still holds because $J'=h>0$. By (Ax4) and the derivative signs, on the whole interval $\xi\ge\xi_b$ we have
$$
   h h'\ge-0.42(1.1),\qquad h''J\le 2.15(0.24).
$$
Thus (Ax3) is bounded below by
$42-39.2(0.42)(1.1)-36.4(2.15)(0.24)>0$.
This proves existence and uniqueness. At any such zero,
$$
     \partial_\eta F_\eta
       =80h^2-40h'J-50\xi
       =\frac{1400 h^2-3500\xi}{36+40\eta}>0 ,
$$
by the zero equation. The analytic implicit function theorem now proves the stated dependence.

For (Ax1) the script starts from the same enclosures for $h,h'$ at $\xi_b$ and uses steps $e_1=1/1000$. On a step beginning at $\xi$, $h''$ stays between $h''(\xi)$ and $h''(\xi)+e_1 h'''(\xi)$ by the derivative signs. Enclose this range by an interval $D_2$ using $h''=\xi-6h^2$, $h'''=1-12hh'$. A valid simultaneous update is
$$
       h_{\rm new}\in h+e_1 h'+\tfrac12 e_1^2 D_2,\qquad
       h'_{\rm new}\in h'+e_1D_2.
$$
This follows by integrating the second derivative with positive weights. Evaluate $F_0$ with the algebraic formula for $J$ at steps 1037 and 1043. The first value is negative at a point greater than $-0.048$ and the second is positive at a point less than $-0.041$. This proves (Ax1).

## 4. A zero of the exact discrepancy

In the two-dimensional scaled plane the discrepancy divided by $\delta^2$ converges locally in $C^1$ to the coefficient in (Se1). To justify this strengthening, take $Q_\delta$ of [second.md, §5](second.md). Its spatial derivatives through order two are locally uniformly bounded by (Op3). Local uniform convergence therefore implies convergence of the first $X$ derivative, by a difference quotient with uniform remainder. Equation (Op4) after division by $\delta^2$ then gives convergence of its $A$ derivative, since its right side has the expansion after (Op4) with locally uniform remainder. The observable expansion there has error $O(\delta)$ with the same first-derivative bounds. This proves the claimed $C^1$ convergence.

On the real $\xi$ axis the discrepancy is purely imaginary by evenness of the density, oddness of the current and reflection of $f$. On the stated compact interval, the imaginary part of the scaled discrepancy therefore has positive derivative for sufficiently small $\epsilon$ and opposite signs at the two ends. Its unique zero tends to $\xi_*(\eta)$. At the limiting zero the $\bar\xi$ derivative of the limit vanishes by (Op2), so the real differential is multiplication by a nonzero complex number by (Ax3). On a sufficiently small fixed disc the differential of the scaled discrepancy differs from that constant linear map by less than half its least singular value for all small $\epsilon$. Integrating along segments proves injectivity there. This yields (Ax2) and the local two-dimensional uniqueness.
