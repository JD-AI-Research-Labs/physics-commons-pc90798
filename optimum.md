# The cubic rate cannot be improved on any open observation window

We use the [four-fifths estimate](sharp.md) for the globally cubic family (Gm1). On **every** compact $\mathcal K\subset\{\operatorname{Re}\xi>p_{\rm pole}\}$ with nonempty interior one has
$$
   \sup_{\xi_\epsilon\in\mathcal K}
      \left|\frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)
                        -6ic\,\epsilon^{2/5}\Omega(\xi_\epsilon)\right|
                      \asymp_{\mathcal K}\epsilon^{4/5}.             \tag{Op1}
$$
This is a uniform-norm result. It does not assert a nonzero discrepancy at every prescribed point. We also obtain the nonholomorphic part of the next coefficient without choosing any subsequence.

## 1. The derivative of the error

Write $\delta=\epsilon^{2/5}$, $x=\delta^2 X$, $t=t_0-\delta^2 A$ in physical units. Use
$$
   z=sA-iX,\quad w=sA+iX=\bar z,\quad
   \partial_{\bar z}=\frac1{2s}\partial_A-\frac i2\partial_X,\quad
   f(z)=-6c\,\Omega(\kappa z).
$$
Here $w$ is a complex coordinate only. The physical constants are $s=\sqrt{u_0}$, $q=1/s$, $L=3/4$, $\beta=1/(8s)$. Define
$$
   E_\delta(z)=\delta^{-2}\left[
              \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)+i\delta f(z)\right]
$$
at the corresponding real observation $(X,A)$. We claim that, locally uniformly for $\operatorname{Re}z>p_{\rm pole}/\kappa$,
$$
  \partial_{\bar z}E_\delta(z)=
         \frac{i}{8s}\big(f(z)f'(\bar z)-f'(z)f(\bar z)\big)
                                      +O(\delta).                  \tag{Op2}
$$

For the proof put $a=\sqrt{u^\epsilon}$, $v=j^\epsilon/u^\epsilon$ and use the exact Madelung labels $p=2(s-a)+iv$, $m=2(s-a)-iv$. In this note they denote the **dispersive** labels. The local bounds giving (Q1) imply
$$
        p=\delta f(z)+O(\delta^2),\qquad
        m=\delta f(w)+O(\delta^2)                                  \tag{Op3}
$$
with the same bounds for the remainders after any of the first three $X$ derivatives. In fact (Q1) separates on the real slice into estimates on both real observables, with $u^\epsilon$ bounded away from zero there. The analytic spatial version on a small fixed $X$ neighborhood, together with reflection, gives the same estimates with derivatives by Cauchy's formula. The linear part of the observable is $-ip$, and $f$ has real reflection symmetry. Alternatively the Grenier estimates transfer directly by (W7) with $b=O(\delta^{3/2})$ on the scaled neighborhoods, since $\epsilon/\delta^2=\delta^{1/2}$.

As in (Cm10), the exact equation in these variables is
$$
  (\partial_A-is\partial_X)p=
    (-iL p+i(1-L)m)p_X+
           \frac{i\delta}{8}\partial_X\left(\frac{(p+m)_{XX}}{a}\right).
                                                                    \tag{Op4}
$$
Indeed $a=s-(p+m)/4$, the quantum pressure is $\partial_x(a_{xx}/(2a))$ and the characteristic speed is $v+ia$. The factor in the pressure after multiplying by $\delta^2$ is $\epsilon^2\delta^{-4}=\delta$. Equation (Op4) and its conjugate also give (Op3) for the first $A$ derivative, since each right side is $O(\delta^2)$ and the leading terms solve the homogeneous equations. Substituting (Op3) in (Op4), using $\partial_X z=-i$, $\partial_X w=i$, now gives
$$
 2s\,\partial_{\bar z}\frac{p-\delta f(z)}{\delta^2}
       =-L f(z)f'(z)+(1-L)f(w)f'(z)
                -\beta f'''(z)+\beta f'''(w)+O(\delta).
$$
By the rescaled Painlevé I equation,
$$
                 \beta f''(z)+\tfrac12 L f(z)^2=rL z .
$$
Thus the displayed right side equals $(1-L)f(w)f'(z)-L f(w)f'(w)+O(\delta)$.

Expanding the observable with its first derivatives using (Op3) gives
$$
  E_\delta(z)=
     -i\,\frac{p-\delta f(z)}{\delta^2}
       +\frac{i}{16s}\big(5 f(z)^2+2 f(z)f(w)-3 f(w)^2\big)
       +O(\delta).
$$
Here the quadratic terms come from expanding $a^2v/s^2+i(a^2-s^2)/s$ with $v=(p-m)/(2i)$. In the $\bar z$ derivative, the coefficient of $f(w)f'(w)$ cancels since $L=3/4$. The other two terms give (Op2).

## 2. A lower bound and the remaining freedom

Let $B(z)$ denote the main term on the right of (Op2). It cannot vanish on an open disc. Otherwise on a smaller disc avoiding zeros of $f$, the holomorphic logarithmic derivative $f'/f$ would be real-valued by reflection and hence constant. This would give $f(z)=C e^{a_1 z}$ there, impossible by $\beta f''+L f^2/2=rLz$ with $rL>0$. For instance if $a_1\ne0$, differentiating twice would give a vanishing linear combination of two distinct exponentials with nonzero coefficient on the second one.

Choose a disc inside $\mathcal K/\kappa$ on which $B$ is nonzero and a nonzero smooth nonnegative cutoff $\chi$ compactly supported there. Integrating (Op2) against $\chi\bar B$ in planar area and integrating by parts gives
$$
   \|E_\delta\|_{L^\infty(\mathcal K/\kappa)}
       \int |\partial_{\bar z}(\chi\bar B)|
           \ \ge\ \int \chi |B|^2 - O(\delta) .
$$
The second integral is strictly positive and the first is finite and independent of $\delta$. This proves the lower bound in (Op1), and (Q1) gives the upper bound. The same test with Hölder's inequality gives two-sided bounds for each fixed $L^p$ norm in the scaled area variable, $1\le p\le\infty$.

Finally (Op3) and its first derivatives show local uniform boundedness and equicontinuity of $E_\delta$. For any holomorphic primitive $\mathcal I'=f$ on the half-plane, every locally uniform subsequential limit has the form
$$
       H(z)+\frac{i}{8s}\big(f(z)f(\bar z)-f'(z)\mathcal I(\bar z)\big),
                                                                    \tag{Op5}
$$
where $H$ is holomorphic there. Indeed the displayed explicit part has $\bar z$ derivative $B$. Subtraction and (Op2) give the homogeneous Cauchy–Riemann equation in distributions, or equivalently zero contour integrals on every compact triangle by Green's formula. This calculation alone leaves $H$ undetermined.

## Audit note

24 December 2026. Checked (Op4) in physical variables before inserting the profiles. Its dispersion multiplier has opposite signs on $f(z)$ and $f(w)$ because the third $X$ derivatives have factors $i$ and $-i$. Independently expanding the flux and density with $a=s-(p+m)/4$ gives the quadratic coefficients $(5,2,-3)/(16s)$ after removing $i$. These cancel the $f(w)f'(w)$ term in (Op2). The area test uses a fixed disc of the scaled observation plane and only a nonzero test integral there. It makes no claim about individual points on the real $z$ axis, where $B$ vanishes.
