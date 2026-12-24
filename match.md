# Matching every fixed order on the whole incoming strip

We use physical coordinates as in [hybrid.md](hybrid.md). The pulse, strip and critical constants are those of [datum.md](datum.md), [strip.md](strip.md) and [outer.md](outer.md). Set
$$
 \rho=t_0-t,\quad Y(t)=M y(\lambda t/M),\quad
 h_\pm^2=\rho^2+Y(t)\pm\operatorname{Im}x+|\operatorname{Re}x|,
 \quad h=\min(h_+,h_-),\quad g=\sqrt{\rho+|\operatorname{Re}x|}.
$$
Here $M$ in the expression for $Y$ is the pulse width. We work on $0\le t<t_0$, $|\operatorname{Im}x|\le Y(t)$, **including both edges**. The weight $h$ is comparable to the one in [uniform.md](uniform.md) by fixed changes of units. Write $O_x(B)$ for a bound by $C_k B h^{-2k}$ on each derivative $\partial_x^k$, $k\ge0$ fixed. The same convention applies to scaled spatial derivatives $\partial_X^k$ after changing the constants. Use $L=L(u_0)$ and $b_j$ from (M1) of [orders.md](orders.md), and put
$$
 Q_\pm=(2r(Y\mp ix)+r^2L^2\rho^2)^{1/2},\qquad
 F_0^\pm=Q_\pm-rL\rho,\qquad F_j^\pm=b_j Q_\pm^{1-5j}\quad(j\ge1)
$$
with principal square roots. The coefficients below use powers of **$\epsilon$**, including the fixed conversion from $\nu=\epsilon/(\lambda M)$ in (W5).

Let $P_j,N_j$ be the order $2j$ coefficients of the two physical Madelung labels as in (U1). Denote by $p_j,m_j$ the order $2j$ coefficients of
$2(\arctan\sqrt{u_0}-\arctan a)\pm i w$, using the physical fields $(w,a,b)$ of (J2). Thus $P_0=p_0=p$, $N_0=m_0=m$. Write $\beta_j$ for the coefficient of $\epsilon^{2j+1}$ in $b$, and put $D_*=\sqrt{V'_0}$.

**Matching estimates.** On the entire strip, for every fixed $j\ge1$,
$$
 \begin{split}
 P_j=F_j^++O_x(h^{3/2-5j}),\qquad & N_j=F_j^-+O_x(h^{3/2-5j}),\\
 p_j=F_j^++O_x(h^{3/2-5j}),\qquad & m_j=F_j^-+O_x(h^{3/2-5j}).
 \end{split}                                                       \tag{A1}
$$
For $j\ge0$ the odd coefficient satisfies
$$
 \begin{split}
 \beta_j
    &=-\frac{i}{8sD_*}\partial_x(p_j-m_j)+O_x(h^{-1/2-5j})\\
    &=-\frac{i}{8sD_*}\partial_x(F_j^+-F_j^-)+O_x(h^{-1/2-5j}).
 \end{split}                                                       \tag{A2}
$$
For the background, locally near $x=0,\ t=t_0$,
$$
 \begin{split}
 p-F_0^+&=O_x(g h_+),\qquad &m-F_0^-&=O_x(g h_-),\\
 \partial_x(p-F_0^+)&=O_x(g/h_+),&
 \partial_x(m-F_0^-)&=O_x(g/h_-).
 \end{split}                                                       \tag{A3}
$$
Moreover on the lower half locally, $m_b=m(-iY,t)$ satisfies $m-m_b=O_x(h^2/g)$. On the upper half interchange the labels and use the reflected endpoint. These are estimates of individual coefficients. No convergence of a formal series is assumed.

## 1. The two inverse derivatives and the shifted roots

All local arguments take place sufficiently near the terminal point. Use $D=-\mathsf t_p$, $E=-\mathsf t_m$, $K=1/(2iS)$ and $\Gamma=L(u)/(2S)$ of (O3). Write $\alpha=1/(2sr)$ for the inverse derivative constant denoted by $a$ in (O4). Subscript zero on $K,\Gamma$ denotes evaluation at the critical state. By (U2)–(U3) and $Y\asymp\rho$,
$$
 |D|\asymp h_+,\quad |E|\asymp h_-,\quad
 |p|+|m|\asymp\max(h_+,h_-)\asymp g,\qquad h\lesssim g\lesssim\sqrt h .
                                                                    \tag{A4}
$$
Write $O_*(B)$ for bounds by $C_\beta B h^{-|\beta|}$ on all fixed label derivatives $\partial_p^{\beta_1}\partial_m^{\beta_2}$ of the local analytic germs. Products multiply the weights. This notation estimates derivatives of the indicated functions without differentiating their real weights. A regular function of the labels vanishing at zero is $O_*(g)$ and $D^{\pm1}=O_*(h_+^{\pm1})$, $E^{\pm1}=O_*(h_-^{\pm1})$. By (O3) each spatial derivative costs at most $h^{-2}$ in this notation. In particular $O_*(B)$ implies $O_x(B)$.

We claim
$$
        D/\alpha-Q_+=O_x(g h_+),\qquad E/\alpha-Q_-=O_x(g h_-).       \tag{A5}
$$
First consider the lower half. At the lower edge $p=0$, so (O4) gives
$$
       m_b^2=2\rho/\alpha+O(\rho^{3/2}),\qquad
       D(-iY,t)=\Gamma_0\rho+O(\rho^{3/2}).
$$
Here $\Gamma_0/\alpha=rL$. The squared-derivative calculation of [uniform.md, §1](uniform.md) gives
$$
 \partial_x(D^2)=-i\alpha/s+O(g).
$$
Integrate vertically from the edge and then horizontally, with $g$ no larger on the path than at the endpoint. Thus $D^2/\alpha^2=Q_+^2+O(g h_+^2)$. On the upper half, $h_+\asymp g$, and (O4) gives
$$
 D/\alpha=p+O(g^2),\qquad p^2=2r(s\rho-ix)+O(g^3)
                                    =Q_+^2+O(g^3)
$$
using $Y=s\rho+O(\rho^{3/2})$. The same squared estimate follows there. Since $|Q_+|\asymp h_+$, continuity from the positive lower endpoint selects the root close to $D/\alpha$ throughout. This proves the undifferentiated estimate for $D$.

Direct differentiation gives $\partial_x Q_+=K_0/(\alpha Q_+)$, and each spatial derivative of $Q_+^{\pm1}$ costs at most $h_+^{-2}$. By (O3)–(O4),
$$
 \partial_x(D/\alpha-Q_+)=
    -\frac{K_0}{D Q_+}(D/\alpha-Q_+)+O_*(g/h).
$$
Indeed $D_p=\alpha+O_*(g)$, $D_m=O_*(g)$ and $K=K_0+O_*(g)$. Induction in the number of spatial derivatives now gives (A5) for $D$ since $g/h\le g h_+ h^{-2}$. Reflection gives the second estimate.

By (O4), $p=O(h_+)$ because $g^2\lesssim h_+$. Hence
$$
 D/\alpha-p=\tfrac12\Gamma_0 m^2+O(|p|g+g^3)
             = rL\rho+O(g h_+).
$$
This proves the value estimate for $p$ in (A3). For its derivatives use $p_x=K/D$, (A5) and the displayed derivative of $Q_+$. Reflection proves the other estimates. Lastly in the lower half $m_x=-K/E=O_x(1/g)$. In the vertical-then-horizontal integral for $m-m_b$, the length of the vertical segment is $Y+\operatorname{Im}x\lesssim\rho$, and the horizontal integral costs $O(|\operatorname{Re}x|/g)$ by integration of $(\rho+|\operatorname{Re}x|)^{-1/2}$. When $|\operatorname{Re}x|\le\rho$ the vertical cost is $O((Y+\operatorname{Im}x)/g)$. Otherwise it is $O(\sqrt\rho)=O(|\operatorname{Re}x|/g)$. This proves the last assertion of (A3), with the derivative estimates following directly from $m_x$.

## 2. Subtracting the principal terms in the coefficient equations

We prove for $c_j=1-5j$, $A_j=b_j\alpha^{-c_j}$, $j\ge1$,
$$
     P_j=A_jD^{c_j}+O_*(h^{c_j+1/2}),\qquad
     N_j=A_jE^{c_j}+O_*(h^{c_j+1/2}).                              \tag{A6}
$$
This strengthens (M5) in a different domain. The argument follows actual incoming characteristics and does not require the complex labels to belong to the sectors in (M4).

Fix $j$ and assume (A6) at the preceding positive orders. In (M6) put
$$
 Z_j=DP_j/K,\quad H_j=-EN_j/K,\quad
 Z_j^*=(A_j/K_0)D^{2-5j},\quad H_j^*=-(A_j/K_0)E^{2-5j}.
$$
By (U6)–(U7) the true $Z_j,H_j$ are $O_*(h^{2-5j})$ and the forcing $R_j$ of the plus label is $O_*(h^{-5j})$. On the **lower** half we claim
$$
 \begin{split}
 R_j&=R_j^0 D^{-5j}
             +O_*\big(h^{-5j}(\sqrt h+h/g)\big),\\
 R_j^0&=\frac{\alpha^3}{64s^4}
       c_{j-1}(c_{j-1}-2)(c_{j-1}-4) A_{j-1}
       +\Gamma_0\alpha\sum_{l=1}^{j-1} A_l c_{j-l}A_{j-l}.
 \end{split}                                                       \tag{A7}
$$
This is the coefficient of (M7). We verify the derivative version here because the relative sizes of $D,E$ can vary all the way to the edges.

In this half $h_+=h$ and $h_-\asymp g$. Thus
$\partial_xD=K_0\alpha/D+O_*(h^{-1}\sqrt h)$.
Using this identity in (A6) shows, for $0\le l<j$, $1\le k\le3$,
$$
 \partial_x^kP_l
  =A_l(K_0\alpha)^k\prod_{i=0}^{k-1}(c_l-2i)D^{c_l-2k}
                           +O_*(h^{c_l-2k+1/2}).
$$
For $l=0$ start with $p_x=K/D$, using $A_0=1/\alpha$ only in this differentiated formula. Each positive-order $N_l$ with $l<j$ has size $O_*(h^{c_l}(\sqrt h+h/g))$ because $c_l\le-4$ and $|E|\asymp g$. Similarly $m_x=O_*(h^{-1}h/g)$. Further spatial derivatives preserve these gains at cost $h^{-2}$ each.

The forcing is the order $2j$ coefficient of $i\epsilon^2 G-b_+\partial_x p$ with the label series truncated after $j-1$. A Taylor product of $v$ positive-order label factors at total order $2l$ has size $O_*(h^{v-5l})$. A differentiated background function with $k\ge1$ derivatives has size $O_*(h^{1-2k})$ by using one exact derivative first. In the quantum pressure every term with two differentiated density factors or an additional positive-order factor from a reciprocal therefore gains at least one power of $h$. In the remaining linear term one may freeze the coefficients at the terminal state at a cost $O_*(g)$ relative to the power count. Differentiating a coefficient instead of a positive-order label gains a power as well. This leaves $i u_p(0,0)\partial_x^3P_{j-1}/(4u_0)$ to the precision of (A7), including $j=1$ by starting then with $u_x=u_p p_x+u_m m_x$. In transport, all higher Taylor products similarly gain one power, including those multiplying $p_x$ at order $2j$. The only remaining contribution is
$-b_{+,p}(0,0)\sum_{l=1}^{j-1}P_l\partial_xP_{j-l}$.
Since $-iK_0^3/(8s)=1/(64s^4)$ and $-b_{+,p}(0,0)K_0=\Gamma_0$, this proves (A7) with every fixed number of label derivatives.

By the recurrence (M1), equivalently (M8),
$$
              (2-5j)\Gamma_0 A_j=-R_j^0.
$$
Since $D_m=\Gamma(D+E)$, the part of $(Z_j^*)_m$ involving $E$ cancels the leading part of $-DE R_j/K$ in (M6), up to a relative $O_*(g)$ in the power count. The remaining contributions from these terms on the lower half cost
$$
 O_*\big(h^{1-5j}g(\sqrt h+h/g)\big)=O_*(h^{2-5j}).
$$
The term involving $D$ instead of $E$ and the bounded-coefficient term $K b_{+,m}(Z_j-H_j)$ have this last bound as well. On the upper half use the unsplit forcing bound and $|DE|\lesssim gh$. The trial derivative is $O_*(g^{2-5j})$ there since $|D|\asymp g$, $D_m=O_*(g)$. We obtain
$$
 \partial_m(Z_j-Z_j^*)=
 \begin{cases}
       O_*(h^{2-5j}),&\operatorname{Im}x\le0,\\
       O_*(h^{3/2-5j}),&\operatorname{Im}x\ge0 .
 \end{cases}                                                       \tag{A8}
$$

To see the gain after integration, put $n=5j+k$ and differentiate (A8) $k$ times in $p$. Integrate backwards in physical time $t'$ along the plus path to the fixed earlier slice in [uniform.md, §2](uniform.md). There $p$ is constant along the path and $dm/dt'=1/E$. The fixed initial values of all these derivatives are bounded by analyticity. If $h_0$ is the weight at the target, (U4) gives $h(t')\gtrsim h_0+t'$ throughout. On the lower portion $|E|\gtrsim\sqrt{\rho+t'}$. Its integral costs at most
$$
      C\int_0^\infty(h_0+t')^{2-n}(t')^{-1/2}\,dt'
                            \lesssim_n h_0^{5/2-n}.
$$
On the upper portion $|E|\asymp h$ and $h(t')^2\gtrsim h_0^2+t'$. Its integral costs at most
$$
      C\int_0^\infty(h_0^2+t')^{(1/2-n)/2}\,dt'
                            \lesssim_n h_0^{5/2-n}.
$$
Both estimates hold from $n=5$ on. For any order-$k$ derivative involving at least one $m$ derivative, apply $k-1$ further derivatives to (A8) directly. Hence $Z_j-Z_j^*=O_*(h^{5/2-5j})$. By reflection, $H_j-H_j^*$ has the same bound. Multiplication by $K/D,-K/E$ gives (A6) since $K-K_0=O_*(g)=O_*(\sqrt h)$. This closes the induction. In particular no derivative of a characteristic exit time was taken.

By (A5) and $c_j<0$,
$$
 A_j D^{c_j}-b_jQ_+^{c_j}=O_x(g h_+^{c_j})
                          =O_x(h^{c_j+1/2}).
$$
This follows by factoring the difference of the integer powers, using the derivative bounds for the reciprocals in §1. The reflected estimate gives the first line of (A1).

## 3. The physical amplitude and phase gradient

Use $a_j,w_j$ for the physical coefficients of $\epsilon^{2j}$ in $a,w$, so $a_0=\sqrt{u_d}$, $w_0=v_d$. In these units (B1) of [amplitude.md](amplitude.md) reads
$$
     a_j,w_j=O_x(h^{1-5j})\quad(j\ge1),\qquad
                  \beta_j=O_x(h^{-1-5j})\quad(j\ge0).
$$
Near the terminal state the background density is uniformly separated from zero. The physical velocity and density use the formal expressions
$$
        w+\epsilon\frac{a b_x-b a_x}{a^2+b^2},
                  \qquad a^2+b^2
$$
from (W7). At degree $2j\ge2$ the $b^2$ term costs $O_x(h^{3-5j})$. The velocity correction costs $O_x(h^{2-5j})$ by counting one derivative of $b$ and using the regular reciprocal. Indeed a positive order $2l$ of a regular function of $a,b^2$ is $O_x(h^{1-5l})$ by the product rule, and $(a_0)_x=O_x(h^{-1})$. Thus
$$
       P_j-p_j,\ N_j-m_j=O_x(h^{2-5j})\qquad(j\ge1).                \tag{A9}
$$
This gives the second line of (A1).

Inverting the two labels of (J2) gives $w_j=(p_j-m_j)/(2i)$, and
$a=\tan(\arctan\sqrt{u_0}-(P+M)/4)$, where $P,M$ now denote the full label series of (J2). Put $\mathfrak a=-1/(4D_*)$. At positive orders the linear coefficient in each label is $\mathfrak a+O_x(g)$, since $a_0-\sqrt{u_0}=O_x(g)$. Higher Taylor products gain a power of $h$. In particular
$$
    a_j=\mathfrak a(F_j^++F_j^-)+O_x(h^{3/2-5j}) \qquad(j\ge1).
$$
For $j=0$ the analogous differentiated estimate follows from (A3) and the exact first derivative of the inverse. In both cases
$$
       (a_j)_{xx}
        =\mathfrak a\,\partial_x^2(F_j^++F_j^-)+O_x(h^{-5/2-5j}).
                                                                    \tag{A10}
$$

To prove (A2), take
$$
          B_j=\frac{i\mathfrak a}{2s}\partial_x(F_j^+-F_j^-).
$$
For $j\ge0$,
$$
      \partial_t\partial_x F_j^\pm
       =\pm i(Y'-r L^2\rho)\partial_x^2 F_j^\pm ,
$$
since the terms independent of position disappear. Now $Y'=-s+O(\sqrt\rho)$ by the endpoint velocities and $\sqrt\rho\lesssim\sqrt h$. Therefore
$$
            (B_j)_t=\tfrac12(a_j)_{xx}+O_x(h^{-5/2-5j}).
$$
Here $B_j=O_x(h^{-1-5j})$. In the last equation of (J2), extracting order $2j+1$ gives
$$
 (\partial_t+w_0\partial_x)\beta_j
   =\tfrac12(a_j)_{xx}-\tfrac12(w_0)_x\beta_j
      -\sum_{l=1}^j\left(w_l(\beta_{j-l})_x+
                              \tfrac12(w_l)_x\beta_{j-l}\right).
$$
The products on the right cost $O_x(h^{-2-5j})$ by (B1) and $(w_0)_x=O_x(h^{-1})$. Also $w_0=O_x(g)$, so $w_0(B_j)_x=O_x(h^{-5/2-5j})$. It follows that
$$
 |(\partial_t+w_0\partial_x)\partial_x^k(\beta_j-B_j)|
                   \lesssim_{j,k}h^{-5/2-5j-2k}.
$$
Indeed the commutator terms with $k$ derivatives cost only $O(h^{-2-5j-2k})$ by the unrefined bounds on the factors. By (B4), on the backward $w_0$ path $h(t')^2\gtrsim h_0^2+t'$ until a fixed earlier time or the regular spatial boundary of the neighborhood, where all data are bounded. The integral of the right side is at most
$$
 C_{j,k}\int_0^\infty(h_0^2+t')^{-5/4-5j/2-k}\,dt'
                         \lesssim_{j,k}h_0^{-1/2-5j-2k}.
$$
This proves the second expression in (A2). The first follows by (A1), and at $j=0$ by (A3).

The estimates (A1)–(A2) extend to the remaining bounded regions by regularity as in (U1) and (B1). At large $|\operatorname{Re}x|$, the positive-order coefficients and the differentiated background decay exponentially. For the explicit terms $|Q_\pm|\asymp h\asymp\sqrt{|\operatorname{Re}x|}$ and each spatial derivative costs $O(h^{-2})$. Thus (A1)–(A2) also hold in the tails. In these regions the original exact coefficients can still be estimated directly by their exponential decay.
