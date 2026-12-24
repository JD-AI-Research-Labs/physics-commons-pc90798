# A four-fifths bound through the catastrophe for fixed cubic data

For the **globally cubic** equation and the fixed data of [(Gm1)](general.md), including the exact [sech pulse](cubic.md) at every fixed amplitude and width, we obtain
$$
 \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)
       =6ic\epsilon^{2/5}\Omega(\xi_\epsilon)+O_{\mathcal K}(\epsilon^{4/5}),
 \qquad
 \xi_\epsilon\in\mathcal K\Subset\{\operatorname{Re}\xi>p_{\rm pole}\}.
                                                                    \tag{Q1}
$$
This addresses parts of Beyond 4(b,e) for PC-90798. All parameters use the actual pulse, as in (Gm2). The bound is additive and no division by the limit profile is intended. It need not extend to other laws. In fact (P1) and the [positivity argument](positive.md) rule it out for the saturable family. We do not cover the whole conjectured sector or pole neighborhoods.

Here is the last part of the proof, following [sharp matching](matching.md) and [the incoming estimate](ingress.md). An improvement over an estimate with an arbitrarily small loss matters here. For example, the opposite field has a forcing of approximate size $\delta/\sqrt\rho$ on a layer of width $\delta^2$. Even the squared energy gain for that component can give a logarithm. We remove this term using a spatial primitive. A filter acts only on background differences in the two principal fields.

## 1. Scales and filtering

Use the cubic notation of (In1)–(In5), including $K=1-L=1/4$. Thus $d=\delta^2$, $\epsilon^2=\delta^5$, $z_\pm=Y(t)\mp ix$ and $\rho=t_0-t$. Take the strips in [coverage.md](coverage.md) with
$$
         A_1d\le\rho\le T_b\delta,\qquad
         H=Y+a(\rho/\delta)d,\quad a(T_b)=-R_1.
$$
Choose $R_1$ sufficiently large for (In1) and $A_1$ sufficiently large after choosing $R_1$. We have $H\asymp\rho$ and the real parts of the arguments of the two tritronquées remain uniformly to the right of the pole line. Work in physical coordinates. Write $\Pi$ for the filter of (Sm5) at scale $d$ in $x$, with an even real smooth compactly supported symbol equal to one near zero. It acts by convolution from the real line. Polynomial growth of the inputs is allowed.

On the lower half of the strip let
$$
 v=|\operatorname{Re}x|,\quad u=H+\operatorname{Im}x,\quad
 h^2=d+u+v,\quad g^2=\rho+v,\quad
 e=(\delta/h)^5,\quad y=h/\sqrt\rho,\quad D=h+y^3 .
$$
For the upper half reflect the construction. All local estimates are near $x=0,t=t_0$ and include any required fixed number of $x$ derivatives at cost $h^{-2}$ per derivative. We have $h\lesssim g\lesssim\sqrt h$, $\rho\lesssim h$, and $y\lesssim h/\delta$. The two wave lengths in the square-root convention are $l=h,g$ for the plus and minus waves respectively. The opposite wave by itself admits cost $g^{-2}$ per derivative.

Evaluate (Sm5) from the line of imaginary part $\min(0,\operatorname{Im}x+B d)$ for fixed $B>\sup|a|+2$. The input lies inside the background strip with margin at least $d$ after increasing $A_1$. The two lengths in [matching.md](matching.md) there are comparable to $h,g$ at the same real part. We record two consequences for repeated use.

* A product estimate for a filtered input passes to the output, including derivatives, by the Schwartz bound in (Sm5). The weights at horizontal distance $d|v'|$ differ at most by powers of $1+|v'|$. If a product of inputs bounded by weights $L_j$ is filtered, replacing it by the product of their filters costs at most
$$
                    C_n(d/h^2)^n\prod_j L_j                        \tag{Q2}
$$
  for every fixed positive integer $n$. The same holds for any constant subtractions made before estimating the commutator. Indeed Taylor expand each factor on the input line at the point with the same real part and use the exact polynomial moments of the displaced kernel. The truncated Taylor evaluation at the output is multiplicative through total degree $n-1$. The remainders follow by the derivative bounds on the input and rapid decay. Spatial differentiation commutes with the filter. All statements apply also with the length $g$ alone for inputs controlled at that length. For local estimates, portions of the integral outside a fixed slightly larger neighborhood have arbitrary powers of $d$ to spare, since the inputs and their fixed derivatives have at most polynomial growth in position and $1/d$.
* For a function controlled through the vertical displacement as well, the same Taylor argument bounds $\Pi f-f$ by the corresponding right side for one factor. For square roots, use this only where the displacement stays away from zero and a branch cut. For $l^2\gg d$ this follows from $|\zeta_\pm|\asymp l^2$ in a closed subsector of $|\arg\zeta|<4\pi/5$, where $\zeta_\pm=z_\pm+rL^2\rho^2/2$. Small or negative real parts in this assertion require a large imaginary part. For $l^2=O(d)$ use separate bounds on the exact waves and filtered roots. At the incoming boundary one can apply the Taylor argument directly to the background on the undisplaced contour.

## 2. Waves, primitives and trial fields

Write $A_\pm,A_0^\pm$ as in (In2), with order-zero wave $A_0^\pm=G_0^\pm$ of [matching.md](matching.md). Define
$$
       H_\pm=A_\pm-\Pi A_0^\pm,\qquad
       J_\pm=\partial_x^{-1}H_\pm,\qquad
       D_\pm^e=\partial_t+B_{e,\pm}\partial_x,\quad
       B_{e,\pm}=\mp iY'(t).
$$
These $H_\pm,J_\pm$ replace the ones used before the incoming slice. Take the primitive tending to zero as $\operatorname{Re}z_\pm$ increases to infinity with $\rho,\operatorname{Im} z_\pm$ fixed. The sign in the plus primitive is $J_+=-i\int_0^\infty H_+(z_++b)\,db$, with $\rho$ suppressed. The other is its reflection. Put $e_l=(\delta/l)^5$. Then
$$
 \begin{array}{ll}
 H_\pm=O(l e_l), &D_\pm^e H_\pm=O(e_l(1+l/\sqrt\rho)),\\
 J_\pm=O(l^3 e_l), &D_\pm^e J_\pm=O(l^2 e_l(1+l/\sqrt\rho)).
 \end{array}                                                       \tag{Q3}
$$
Here each wave uses its own derivative cost $l^{-2}$. Indeed $\Pi$ on the unipolar root can be evaluated from any line translated into its own half-plane of analyticity by contour displacement. It commutes with $D_\pm^e$, which is $-\partial_\rho$ at fixed $z_\pm$. For $l^2\gg d$, subtract the leading square root using the differentiated sector estimates of (J4) and the filter property with $n\ge3$. Differentiating the argument shift costs $O(\rho/l^2)$ and differentiating the correction in (In2) additionally costs $O(1/\sqrt\rho)$ relative to the original wave bound. The common constant terms cancel. At bounded scaled arguments the same estimates use the pole margin and the separated input line. Along the integral replace $l^2$ by $l^2+b$, also for large $b$ by the sector estimates. The majorants for $H$ and $D^e H$ are multiples of
$$
    \epsilon^2(l^2+b)^{-2},\qquad
    \epsilon^2\big((l^2+b)^{-5/2}+\rho^{-1/2}(l^2+b)^{-2}\big),
$$
respectively. This proves convergence and all bounds in (Q3).

Use bars for $\Pi$ on the background. With $p,m$ as in (J2) for the cubic law and $\beta_0$ its leading imaginary-amplitude coefficient, set
$$
 \begin{split}
 C_+&=\frac{\beta\epsilon^2}{2s}(A_+)_{xx}
                  +\frac{K r}{2is\mu\sqrt\rho}\,J_+,\qquad
 C_-(x)=\overline{C_+(\bar x)},\\
 P_c&=\bar p+H_++C_-,\qquad M_c=\bar m+H_-+C_+,\\
 b_c&=\epsilon\left(\Pi\beta_0+
             \sigma(\Pi a_d)\partial_x(H_+-H_-)\right).
 \end{split}                                                       \tag{Q4}
$$
The conjugation in the first line has its usual meaning. $\sigma$ is the linear Taylor polynomial of $-i/(8a)$ at $s$. The linear inverse gives the comparison $V=(w_c,a_c,b_c)$. It is real on the real slice. For either wave
$$
     C_\pm=O(l^2 e_l(1+l/\sqrt\rho)),\qquad
     D_\pm^e C_\pm=
        O(l e_l(1+l/\sqrt\rho)^2+\rho^{-3/2} l^3 e_l).              \tag{Q5}
$$
For the first part of $C_\pm$ differentiate (In2) directly. The second follows from (Q3). In particular $C_\pm=O(h^2 e(1+y))$ on the lower half. At the incoming slice all statements about waves and filters apply through any fixed number of scaled derivatives.

Away from the local neighborhood the filtered background has the usual regular bounds with decay of $w,a,b$ and all their derivatives, as in (Sm5). The unfiltered labels $p,m$ tend to $2s$ at infinity, which is preserved by the filter. The corrections in (Q4) have integrable square, without a cutoff. For $|\operatorname{Re}x|$ bounded below by a fixed positive number, (Q3) and (Q5) hold with $l^2\asymp 1+v$, by the same sector calculation. In particular terms containing $C_\pm$ or a first derivative in time are bounded there by $C\epsilon^2(1+\rho^{-3/2})/(1+v)$, with the same bound for fixed spatial derivatives. Commutators of filtered background products have arbitrary powers of $d$ and integrable decay there. We use the exact unfiltered equations before estimating these commutators.

## 3. Transport on the lower half

The residuals below are precisely those of (J2) with $D_a=1$, pressure correction $b_c^2$ and $a_c=s-(P_c+M_c)/4$. Use the following majorants, locally on the **whole lower half**, with all the fixed derivatives as above,
$$
     E=eD+\rho^{-3/2}\epsilon^2 h^{-2},\qquad
     B=\sqrt\delta\,(\delta/h)^4 .
$$
The assertions will be
$$
                  R_+=O(E),\qquad R_-,R_b=O(E+B).                 \tag{Q6}
$$
Off the local part we can replace $E$ by $C\epsilon^2(1+\rho^{-3/2})/(1+v)$ and omit $B$, as follows from the tail bounds in §2 and the background equations. The upper half uses the same estimates with the two labels interchanged.

For the proof put $A=A_+$, $A_0=A_0^+$, $F=\mathcal F_+$, $N=-rz_+/(\mu\sqrt\rho)$, $m_b=m(-iY,t)$. In particular $\Pi N=N$. By [(Cm2)–(Cm5)](matching.md), on the input line
$$
 \begin{split}
   p=A_0+R,\qquad &R=O(h^2),\qquad
   m=m_b+N+T,\qquad T=O(hD),\\
   p_x=O(1/h),\qquad &m_x=O(1/g),\qquad m-m_b=O(h^2/g),\\
   m_b=\mu\sqrt\rho+O(\rho),\qquad &a_d=s-\mu\sqrt\rho/4+O(h).
 \end{split}                                                       \tag{Q7}
$$
Thus the same bounds hold for the filters of the remainders. The estimate for $a_d$ uses $\rho\lesssim h$. For later references write $P'=\bar p+H_+=A+\bar R$, $M'=\bar m+H_-$. We have
$$
 \begin{gathered}
 P_c=O(h),\quad M_c=O(g),\qquad
 P_c-\bar p,\ M_c-\bar m=O(h e),\\
 P_c-A=O(h^2),\qquad M_c-m_b=O(h),\qquad
 B_{c,+}-B_{e,+}=O(h),\quad B_{c,-}-B_{e,-}=O(g),\\
 B_{c,\mp}-B_{e,\pm}=\mp 2is+O(g).
 \end{gathered}                                                    \tag{Q8}
$$
Here $B_{c,\pm}=B_\pm(P_c,M_c)$, $B_{e,+}=is+iK m_b$ and $B_{e,-}=-B_{e,+}$. For example $H_-=O(g e_g)=O(h e(h/g)^4)$, and $e(1+y)\lesssim1$. All positive derivatives of the labels and $\Pi a_d$ of order $j$ cost $O(h^{1-2j})$ by (Q7), (Q3) and (Q5). In particular $|\partial_x^j b_c|\lesssim_j\epsilon h^{-1-2j}$ by (B1). These imply (L2) on both boundaries. The nonconstant fields of (Q4) differ from the filtered background of [smooth.md](smooth.md) by $O(\delta)$ in supremum, choosing the same filter after change of units. This also follows directly by (Sm1), since convolution of the affine labels gives the labels of the convolution.

### 3.1 The plus label

Let $D_\pm^c=\partial_t+B_{c,\pm}\partial_x$. We first prove
$$
             D_+^c P'= -i\beta_e\epsilon^2 A_{xxx}+O(E),
       \qquad \beta_e=\beta+\mu\sqrt\rho\,\beta_m .                 \tag{Q9}
$$
In the speed acting on $P'$ replace $(P_c,M_c)$ by $(P',\bar m)$. The cost is bounded by
$$
 C\left(h e(1+y)+e(h/g)^4\right)\lesssim eD
$$
by (Q8), the derivative bound on $P'$ and $h y\lesssim h+y^3$. With the speed so replaced we can subtract (In5) for $A_0$ under $\Pi$ from (In5) for $A$ and add the filtered equation for $p$. More explicitly define
$$
 \mathcal L_0(U)=D_+^e U-iL U U_x+iK N U_x .
$$
In these coordinates (In5) gives
$$
 \mathcal L_0(A)+i\beta_e\epsilon^2 A_{xxx}=-\mathcal R(A),
 \qquad
 \mathcal L_0(A_0)=-\mathcal R_0 ,
$$
where $\mathcal R(A)$ is the right side of (In5), and $\mathcal R_0$ uses order zero and omits the dispersion. The difference $\mathcal R(A)-\Pi\mathcal R_0$ is $O(he)$. Indeed $W=A-F$ and $W_0=A_0-F_0^+$ have size $O(\sqrt\rho\, h)$, with $W-\Pi W_0=O(\sqrt\rho\,h e)$ by the same calculation as (Q3). Thus $WW_z$, $NW_z$ are respectively $O(\rho)$ and $O(h)$, their differences from the corresponding filtered products gain $e$ by (Q2), and the last term is $O(\rho e)$.

It remains to compare the changes in the transport terms. In the background, the self-interaction after subtraction is
$$
     p p_x-A_0(A_0)_x= R p_x+A_0 R_x.
$$
Its filtered version differs from $\bar R(P')_x+A\bar R_x$ by $O(he)$, since each product has size $O(h)$, (Q2) gives $e$ and the remaining increments are $H_+$ and its derivative. The transverse change is
$$
         (m-m_b)p_x-N(A_0)_x=T p_x+N R_x .
$$
The same argument compares its filter to $\bar T(P')_x+N\bar R_x$ at cost $O(eD)$ because $N=O(h y)$ and $T=O(hD)$. This proves (Q9).

The additional $D_+^c C_-$ costs at most $O(E)$ by (Q5). In detail the derivative across characteristics costs $O(e_g(1+g/\sqrt\rho))$ and the derivative in (Q5) costs
$$
       O\big(g e_g(1+g/\sqrt\rho)^2+
                          \rho^{-3/2}\epsilon^2 g^{-2}\big).
$$
For $h\le\sqrt\rho$ use $g\asymp\sqrt\rho$, $e_g\lesssim e y^5$. For $h>\sqrt\rho$ use $g\asymp h$ and $y>1$. Both give the stated bound.

### 3.2 The minus label

Now calculate $D_-^c M'$. By (Q2) the filtered background transports with speed $B_-(\bar p,\bar m)$ up to $O(eD)$. To see this for $m m_x$, subtract $m_b$ in the first factor, giving size $O(h^2/g^2)$. When $h\le\sqrt\rho$ this alone gives only two powers of $y$. Also subtract the constant $ir/(\mu\sqrt\rho)$ from the second factor. By (Q7) the resulting product has size $O((h/g)D)$. Use the same subtraction in $p m_x$, obtaining $O(D)$. This argument works on both ranges. Each product gains $e$ in the commutator. For $D_-^c H_-$ use (Q3) and (Q8), obtaining $O(e_g(1+g/\sqrt\rho))=O(eD)$. In the speed change multiplying $\bar m_x$, the terms containing $H_-$ or a $C_\pm$ cost $O(eD)$ by (Q3), (Q5). The term containing $H_+$ gives
$$
 D_-^c M'=-iK H_+\bar m_x+O(eD)
          =\frac{K r}{\mu\sqrt\rho}H_++O(eD).                    \tag{Q10}
$$
For $D_-^c C_+$, the $D_+^e$ derivative in (Q5) is $O(E)$ and the difference of the speeds is $-2is+O(g)$. Indeed $\partial_x C_+=O(e+y e)$ and $g y\lesssim h(1+y)$, using $g\lesssim\sqrt\rho+h$. Thus $g|\partial_x C_+|\lesssim\sqrt h\,e+h(1+y)e\lesssim B+E$. The constant part gives
$$
 D_-^c C_+=-i\beta\epsilon^2 A_{xxx}
                 -\frac{K r}{\mu\sqrt\rho}H_++O(E+B).
$$
This cancels (Q10). Since $(\beta_e-\beta)\epsilon^2 A_{xxx}=O(\sqrt\rho\,e)=O(B)$ we have the same dispersive term as in (Q9), with error $O(E+B)$.

## 4. Dispersion and imaginary amplitude

The leading dispersion matches both labels. To see it, write $\sigma_e=-i\beta_e$. On the input line $-i/(8a_d)=\sigma_e+O(h)$ with our derivative costs, by (Q7). The order-zero statement of (Cm4) gives
$$
     \partial_x^2\beta_0
         =\sigma_e p_{xxx}+O(h^{-5}D).                             \tag{Q11}
$$
In fact the differentiated remainder costs $O(h^{-4})$. Replacing the coefficient costs $O(h^{-4})$ even after the derivatives are distributed by the product rule. Finally $m_{xxx}=T_{xxx}=O(h^{-5}D)$ as $N$ is affine. The same coefficient replacement is valid for $\sigma(\Pi a_d)$ directly on the output. The wave $\partial_x^3 H_-$ costs $O(g^{-5}e_g)$ and $\bar p+H_+=A+\bar R$, with $\bar R_{xxx}=O(h^{-4})$. Consequently
$$
     \epsilon (b_c)_{xx}
             =-i\beta_e\epsilon^2 A_{xxx}+O(eD).
$$
Also $(b_c^2)_x=O(\epsilon^2 h^{-4})=O(eh)$. This proves (Q6) for the labels.

For $R_b$ take the exact background equation
$$
       (\partial_t+w_d\partial_x)\beta_0+
          \tfrac12\beta_0(w_d)_x=\tfrac12(a_d)_{xx}.
$$
With $D_c=\partial_t+w_c\partial_x$, the filtered equation gives
$$
  D_c(\Pi\beta_0)+\tfrac12(\Pi\beta_0)(w_c)_x
        =\tfrac12(\Pi a_d)_{xx}+O(e h^{-2}).
$$
Indeed in commutators one can subtract the constant boundary speed $w_d(-iY,t)$ from $w_d$, leaving $O(h)$ by (Q7). Use (Q2), $\beta_0=O(h^{-1})$ and $w_c-\Pi w_d=O(he)$ with derivative cost $h^{-2}$. The change $a_c-\Pi a_d$ is $-(H_++H_-+C_++C_-)/4$. Inserting (Q4), it remains to estimate
$$
 \sum_\pm\left[
    \pm D_c\big(\sigma(\Pi a_d)(H_\pm)_x\big)
           +\tfrac18 (H_\pm)_{xx}\right]
        +O(e h^{-2}(1+y))                                        \tag{Q12}
$$
in $R_b/\epsilon$. Here (Q5) controlled the second derivatives of $C_\pm$, and the extra product with $(w_c)_x$ costs $O(e h^{-2})$.

Since $D_c(\Pi a_d)=O(1/h)$ by the background equations, the derivative of the coefficient is admissible in (Q12). The contribution of $\partial_x D_\pm^e H_\pm$ is also within that error, by (Q3). For the remaining second derivatives, the coefficients are
$$
          \pm\sigma(\Pi a_d)(w_c-B_{e,\pm})+\tfrac18=O(l).
$$
Indeed $w_c-B_{e,\pm}=\mp i a_c+O(l)$ by (Q8), $a_c-\Pi a_d=O(he)$, and the Taylor error in $\sigma$ is $O(g^2)=O(h)$. Thus the remaining products are $O(e_l/l^2)$. This proves (Q6), since
$$
          \epsilon e h^{-2}(1+y)\lesssim
               \sqrt\delta\,(\delta/h)^6\lesssim B .
$$

## 5. Joining the incoming and outgoing estimates

At $\rho=T_b\delta$ work directly on the two incoming lines $|\operatorname{Im}x|=Y-R_1 d$. Compare (Q4) to (In4). The two label differences have bounds
$$
                         O(h^2 e(1+y)).                            \tag{Q13}
$$
For the plus label, the difference at order zero is $(\Pi-I)(p-A_0^+)$, which is $O(h^2 e)$ by (Q7) and the Taylor argument in §1. For the minus label on the same line the zeroth order estimate $m-A_0^-=O(g^2)$ alone would not give this. Instead $(m-A_0^-)_x=O(1)$ with all derivative costs by (A3) of [match.md](match.md) and $\sqrt\rho/g=O(1)$. The Taylor remainder through degree two therefore costs $O(d^3 h^{-4})=O(h^2 e)$, since $d=\delta^2$ and $h\ge\delta$. At each positive order the difference is bounded by (Cm2), since $\epsilon^{2j}h^{2-5j}=h^2 e^j$. Each crossed term in (In4) is $O(h^2e)$ by its wave estimates, while (Q5) supplies the indicated bound for those of (Q4).

For the imaginary amplitude it suffices to bound the difference by $C\epsilon e$. Let $H^{\rm old}_\pm$ denote (In3). Then
$$
 H_\pm-H^{\rm old}_\pm
      =(I-\Pi)A_0^\pm+\sum_{j=1}^N\epsilon^{2j} A_j^\pm .
$$
The two remainders in $\beta_j-\sigma(a_d)\partial_x(A_j^+-A_j^-)$ for $j\ge1$ cost $O(h^{-5j})$ by (Cm2), (Cm4) and $g^2\lesssim h$. For the filtered order zero we have
$$
  (\Pi-I)\beta_0-\sigma(a_d)\partial_x(\Pi-I)(A_0^+-A_0^-)=O(e).
                                                                    \tag{Q14}
$$
Here the remainder in (Cm4) is used only after differentiation, by Taylor subtraction with the filter. For the replacement of $-i/(8a_d)$ by $\sigma(a_d)$ its $O(h)$ error multiplies $O(1/h)$ before filtering. The commutator with $\sigma(a_d)$ also costs $O(e)$ by (Q2) after subtracting the constant $\sigma(s-m_b/4)$, since the nonconstant part is $O(h)$. Finally $(p-A_0^+)_x=O(1)$, and $(m-A_0^-)_x=O(1)$ with all derivative costs by (A3) of [match.md](match.md) and $\sqrt\rho/g=O(1)$. Applying the filter remainder estimate to their difference proves (Q14). The replacement of $\sigma(a_d)$ by $\sigma(\Pi a_d)$ in front of $\partial_x(H_+-H_-)$ is harmless by (Q7), (Q3). Away from the central region all the differences just used cost $O(\epsilon^2)$ with square-integrable decay by (Q3)–(Q5), (B1), the sector estimates and the filter bounds. In this last estimate compare the original fields using their actual tails. No separate decay of the growing square root is needed.

Now (Q13) and $\epsilon e$ have $L^2$ norms $O(\delta^3)$ or smaller including scaled derivatives. Indeed $y\lesssim h/\delta$ so $h^2 e(1+y)\lesssim\delta^4 h^{-2}$ and $\|h^{-2}\|_2=O(1/\delta)$. The triangle inequality and (In1) give the required initial estimate in [(Fi1)–(Fi3)](finale.md). The residual bounds (Q6) have exactly the form (Fi4), including the regular parts. Thus (Fi3) gives an $O(\delta^2)$ supremum difference from (Q4) with scaled derivatives through order three on the entire strip up to $t_e=t_0-A_1d$.

## 6. The observations

Use $x=dX$, $\rho=d A_r$ with $A_r$ real and $X$ in bounded complex sets. Choose $A_1$ larger than all the $A_r$ needed in (Q1). At $A_r=A_1$ on compact subsets of $|\operatorname{Im}X|<sA_1+a$ both lengths are of order $\delta$. In (Q4),
$$
      P_c=A_++\Pi(p-A_0^+)+C_-=A_++O(\delta^2)
$$
by (Cm2) on the input line, (Q2) and (Q5). On this bounded set $\sqrt\rho=O(\delta)$, $Y=s\rho+O(\rho^{3/2})$, and (In2) gives
$$
      A_+=\delta f(sA_1-iX)+O(\delta^2),\qquad f(z)=-6c\Omega(\kappa z).
$$
The imaginary amplitude $b_c$ and its first scaled derivative are $O(\epsilon/\delta)=O(\delta^{3/2})$. By (Fi3) the same holds for the exact imaginary amplitude. Locally the density stays separated from zero. The change to the exact Madelung label costs $O(\delta^2)$ by the current formula (W7), since $\epsilon/d=\sqrt\delta$. Thus
$$
     p^\epsilon(dX,t_0-dA_1)=\delta f(sA_1-iX)+O(\delta^2).
$$
Reflect for $m^\epsilon$. This use of the filter does not lose a power when passing to an enlarged strip.

On the final interval of [extension.md, §5](extension.md) the two exact Madelung labels are $O(\delta)$ on compact scaled neighborhoods by that result and reflection. With the same compact margins, Cauchy's inequalities and the equation preceding (X9) give
$$
  (\partial_{A_r}-is\partial_X)p^\epsilon=O(\delta^2).
$$
Indeed the divided label has bounded derivatives, its speed differs from $is$ by $O(\delta)$ and the right side for that divided label is $O(\delta)$. The characteristic to $A_1$ fixes $sA_r-iX$. As in (X9), by taking $a'<a<-p_{\rm pole}/\kappa$ sufficiently large and leaving strict margins this proves locally uniformly on complex neighborhoods of all requested observations
$$
 p^\epsilon=\delta f(sA_r-iX)+O(\delta^2),\qquad
 m^\epsilon=\delta f(sA_r+iX)+O(\delta^2).
$$
The errors have the same bounds after any fixed number of $X$ derivatives on smaller neighborhoods. Taylor expansion of the current and density now gives (Q1). The accompanying [lower bound](optimum.md) shows that the power is optimal on windows with nonempty interior.
