# Sharp matching through both edges for the cubic equation

Use physical units and the globally cubic equation with the family [(Gm1)](general.md), including the exact sech pulses of [cubic.md](cubic.md). All constants of the catastrophe refer to the chosen datum. This note sharpens the estimates of [match.md](match.md) by an additional half power after subtracting the explicit cubic correction. It is an estimate on **each fixed WKB coefficient**, with no summability assumption. The bound will apply up to both edges of the precritical complex strip, at every strictly earlier time.

Write $\rho=t_0-t$, $Y=Y(t)$,
$$
 z_\pm=Y\mp ix,\qquad
 h_\pm^2=\rho^2+Y\pm\operatorname{Im}x+|\operatorname{Re}x|,
 \quad h=\min(h_+,h_-),\quad g=\sqrt{\rho+|\operatorname{Re}x|}.
$$
We work on $0\le t<t_0$, $|\operatorname{Im}x|\le Y(t)$, locally near $(0,t_0)$ unless specified otherwise. As in (A1), $O_x(B)$ bounds the value by $CB$ and every fixed $\partial_x^k$ by $C_k B h^{-2k}$. Estimates for $k\ge1$ only will be specified separately. Constants can depend on the fixed pulse and the orders. In particular $h\lesssim g\lesssim\sqrt h$. The symbol $h$ always refers to the minimum of the two weights.

Use
$$
   L=3/4,\quad \beta=1/(8s),\quad \mu=2\sqrt{sr},\quad
   b_*=rL,\quad d_1=\frac{r}{2\mu},\quad d_2=\frac{b_*d_1}{3}.
$$
The background physical labels are $p=2(s-\sqrt{u_d})+iv_d$ and $m=2(s-\sqrt{u_d})-iv_d$. Their coefficients through the Madelung hierarchy are $P_j,N_j$ at degree $2j$ in $\epsilon$, with $P_0=p$, $N_0=m$. Their Grenier versions $p_j,m_j$ are the same coefficients for $2(s-a)\pm iw$ with $(w,a,b)$ from (J2) specialized to the cubic law. The coefficient $\beta_j$ is that of $\epsilon^{2j+1}$ in the imaginary amplitude $b$.

With $b_j$ from [(M1)](orders.md) and $b_0=1$, put
$$
 \begin{split}
 \zeta_\pm&=z_\pm+rL^2\rho^2/2,\qquad
 Q_\pm=(2r\zeta_\pm)^{1/2},\qquad f_j(\zeta)=b_j(2r\zeta)^{(1-5j)/2},\\
 F_j^\pm&=f_j(\zeta_\pm)-b_*\rho\,1_{j=0},\\
 V_j^\pm&=(-d_1\sqrt\rho\,\zeta_\pm+C_3\rho^{5/2})f_j'(\zeta_\pm)
                                    +C_2\rho^{3/2}1_{j=0},\\
 C_2&=\tfrac23 b_*d_1,\qquad
 C_3=-b_*^2 d_1/(6r),\qquad G_j^\pm=F_j^\pm+V_j^\pm .
 \end{split}                                                       \tag{Cm1}
$$
These are the cubic coefficients of $\mathcal V$ in [linear.md, §4](linear.md) at physical scale. In particular $V_j^\pm$ and its $k$th spatial derivative have bounds $C_{j,k}\sqrt\rho\,h_\pm^{1-5j-2k}$. All square roots have positive real part.

**Result.** For all $j\ge1$,
$$
 \begin{split}
   P_j,\ p_j&=G_j^+ +O_x(h^{2-5j}),\\
   N_j,\ m_j&=G_j^- +O_x(h^{2-5j}) .
 \end{split}                                                       \tag{Cm2}
$$
Here and below paired left sides indicate the estimate for each of the two quantities. At $j=0$ replace $h^2$ in the two errors by $h_+^2$ and $h_-^2$, respectively, retaining the derivative cost $h^{-2}$ throughout. On the lower half of the strip, with $m_b=m(-iY,t)$, define
$$
        A(h,\rho)=h+\min\{(h/\sqrt\rho)^3,h/\sqrt\rho\} .
$$
Then
$$
 \begin{split}
 m_b&=\mu\sqrt\rho+O(\rho),\qquad
 m-m_b=-\frac{r z_+}{\mu\sqrt\rho}+O_x(h A(h,\rho)),\\
 m-m_b&=O_x(h^2/g),\qquad
 N_j,\ m_j=O_x(g^{1-5j}+h^{2-5j})\quad(j\ge1).
 \end{split}                                                       \tag{Cm3}
$$
On the upper half interchange the two labels and $z_+,z_-$. Moreover
$$
 \beta_j=-\frac{i}{8a_d}\partial_x(p_j-m_j)+O_x(h^{-5j}),
                 \qquad a_d=\sqrt{u_d},                             \tag{Cm4}
$$
for $j\ge1$. At $j=0$ the same derivative estimates hold for $k\ge1$. The undifferentiated remainder at $j=0$ is bounded by $C(1+\log_+(g/h))$, with $\log_+ r=\max(0,\log r)$.

## 1. The background to the next order

Use $D=-\mathsf t_p$, $E=-\mathsf t_m$, $\alpha=1/(2sr)$ and $S=s-(p+m)/4$ as in [(O3)–(O4)](outer.md). In particular
$$
   D_m=E_p=\Gamma(D+E),\quad \Gamma=L/(2S),\quad
   p_x=K/D,\quad m_x=-K/E,\quad K=1/(2iS).
$$
On the lower half $|D|\asymp h$, $|E|\asymp g$ by [(A4)](match.md). We have $p=O_x(h)$, $m=O_x(g)$, $m-m_b=O_x(h^2/g)$, $m_x=O_x(1/g)$ from (A3) and the inverse derivatives. In addition
$$
     E_x=O_x(g/h+1/g)=O_x(1/g),\qquad
     m_{xx}=O_x(g^{-3}),\qquad m_{xxx}=O_x(g^{-3}h^{-2}).           \tag{Cm5}
$$
Indeed $E_p=O_x(g)$, $E_m=O_x(1)$ and $K_x=O_x(h^{-1})$. Use $g^2\lesssim h$ after differentiating $m_x$.

At the edge $p=0$, so $m_b=\mu\sqrt\rho+O(\rho)$ follows from (O4) and positivity. If $h\le\sqrt\rho$, then $g\asymp\sqrt\rho$ and
$$
          E=\alpha\mu\sqrt\rho+O_x(g^2+h^2/g),\qquad
          m_x=\frac{ir}{\mu\sqrt\rho}+O_x(1+h^2/g^3).
$$
For the second formula use $m_x=-K/E$ and the reciprocal bound on $E$. Integrate first vertically from $-iY$, then horizontally, with total length $O(h^2)$ and $g\asymp\sqrt\rho$ on the path. This proves (Cm3) for the background, including the derivatives by the formula for $m_x$. If $h>\sqrt\rho$, use the cruder bound $O_x(h^2/g)$ and $|z_+|\lesssim h^2$.

We now compute $p$ on the lower half. At the edge write $D_b=D(0,m_b)$ and $E_b=E(0,m_b)$. Since $d\rho/dm_b=E_b$,
$$
       \frac{dD_b}{d\rho}=\Gamma(0,m_b)(1+D_b/E_b).
$$
Use $D_b=\Gamma_0\rho+O(\rho^{3/2})$, $E_b=\alpha m_b+O(\rho)$, $\mu^2=2/\alpha$, and $\Gamma(0,m_b)=\Gamma_0(1+m_b/(4s)+O(\rho))$. Thus
$$
  D_b=\Gamma_0\rho+
       \frac23\Gamma_0\mu\left(\frac1{4s}+\frac{\Gamma_0}2\right)
                              \rho^{3/2}+O(\rho^2).
$$
Taylor expansion of $D_p(0,m_b)$ by the compatibility equation gives $\alpha(1+\Gamma_0m_b)+O(\rho)$. Replacing $m$ by $m_b$ in $D(p,m)$ costs $O_x(h^2)$ since $D_m=O_x(g)$ throughout the intervening segment. The Taylor remainders with respect to the labels obey the indicated derivative bounds by analyticity and the estimates for $p,m$ above. Hence
$$
     2r S D=(1+d_1\sqrt\rho)p+b_*\rho+d_2\rho^{3/2}+O_x(h^2).       \tag{Cm6}
$$
Indeed $\Gamma_0=3/(8s)$ and $S=s-\mu\sqrt\rho/4+O_x(h)$, giving $d_1=\mu(\Gamma_0-1/(4s))$ and $d_2=b_*\mu[(2/3)(1/(4s)+\Gamma_0/2)-1/(4s)]$.

At fixed time $\partial_x z_+=2SD\,p_x$. Integrate (Cm6) multiplied by $p_x$ from the edge. Since $\int |p_x|\,|dx|\lesssim h$ along the vertical and horizontal segments by $|D|\asymp h$ with the running weight, we get
$$
 r z_+=\tfrac12(1+d_1\sqrt\rho)p^2+
             (b_*\rho+d_2\rho^{3/2})p+O_x(h^3).
$$
The derivative assertion follows before integration from the differentiated error $O_x(h)$. Use $p-F_0^+=O_x(gh)$ from (A3), $g^2\lesssim h$, and $|F_0^++b_*\rho|=|Q_+|\asymp h$. Subtract the quadratic equation for $F_0^+$ and divide by $Q_+$. This gives
$$
    p=F_0^+-
       \frac{\sqrt\rho}{Q_+}\left(\frac{d_1}2(F_0^+)^2+
                               d_2\rho F_0^+\right)+O_x(h^2).
$$
The subtracted term with its sign is $V_0^+$ upon expanding $F_0^+=Q_+-b_*\rho$. Thus the lower-half assertion of (Cm2) for $p$ follows.
On the upper half $h_+\asymp g$, so (A3) and the size of $V_0^+$ already give $O_x(h_+^2)$. Reflection completes the background case.

## 2. A scalar model with a full power of accuracy

Use $z=z_+$ in this section. Derivatives in $\rho$ hold $z$ fixed. The following calculations work for finite orders in the formal parameter $\epsilon^2$. The differential identity in the middle also holds for the full rescaled Painlevé I solution on a pole-free domain.

Write $f=\sum_{j\ge0}\epsilon^{2j}f_j$, $F=f(\zeta)-b_*\rho$, $\zeta=z+rL^2\rho^2/2$. Let $V$ denote the series given by $V_j^+$ and $G=F+V$. The recurrence (M1) is equivalent by differentiation to $Lff'+\beta\epsilon^2 f'''=rL$ with the prescribed normalization. In particular
$$
     F_\rho+L F F_z+\beta\epsilon^2 F_{zzz}=0 .
$$
For the cubic values,
$$
  V_\rho+L(FV)_z+\beta\epsilon^2 V_{zzz}
     =-\frac{d_1 z}{2\sqrt\rho}\,F_z
       -\frac{\beta\mu\sqrt\rho}{4s}\epsilon^2 F_{zzz}.             \tag{Cm7}
$$
Indeed in coordinates $\rho,\zeta$ the linear operator becomes
$\partial_\rho+\mathcal A$ with $\mathcal A v=L(fv)'+\beta\epsilon^2 v'''$. It sends $f'$ to zero, $1$ to $L f'$ and $\zeta f'$ to $rL+2\beta\epsilon^2 f'''$. The equality follows from
$$
 \tfrac32 C_2=d_1 rL,\qquad
 LC_2+\tfrac52 C_3=d_1rL^2/4,\qquad
 2d_1=\mu/(4s).
$$
The last equality matches the first change of the quantum pressure coefficient. It is the cancellation particular to the cubic calculation in (Lin9).

Consequently at order $2j$ the expression
$$
 G_\rho+\left(LG+\frac{d_1 z}{2\sqrt\rho}\right)G_z
            +\left(\beta+\frac{\beta\mu\sqrt\rho}{4s}\right)
                                  \epsilon^2 G_{zzz}               \tag{Cm8}
$$
is $O_x(h^{1-5j})$ on the lower half. In fact only $L V V_z$, $d_1 z V_z/(2\sqrt\rho)$ and $(\beta\mu\sqrt\rho/(4s))\epsilon^2 V_{zzz}$ remain. Since $|z|\lesssim h^2$, $\rho\le h$ and $V_j^+=O_x(\sqrt\rho\,h^{1-5j})$, each estimate follows, including when $\rho\ll h^2$.

## 3. Crossing the strip

We recall the path estimates used below. Write $\mathscr L_\pm=\partial_t+b_\pm(p,m)\partial_x$ with background speeds $b_\pm=v_d\pm i\sqrt{u_d}$. In the local region of [uniform.md, §2](uniform.md), on any backward path with elapsed physical time $u$ from a target of weight $h_0$, the weight $h'$ there satisfies
$$
      h'\gtrsim h_0+u,\qquad
      (h')^2\gtrsim h_0^2+u
      \ \text{on the upper part of a plus path or lower part of a minus path}.
                                                                    \tag{Cm9}
$$
The second part starts at the target, if present. The strict sign of the imaginary velocity shows that on crossing the real axis the path stays in its new half locally. We may choose a fixed earlier slice as in that proof for the endpoint of the integration. On the lower portion of a plus path $\int |m_x|\,du\lesssim\int du/\sqrt{\rho+u}$ is uniformly bounded.

First, the positive orders of the opposite Madelung label in the lower half obey the last bound of (Cm3) independently of improved matching. For $j\ge1$ and $k\ge0$, (U1), (U7) and the differentiated transport equation imply
$$
             \mathscr L_-\partial_x^k N_j=O(h^{-5j-2k}).
$$
The undifferentiated speed times the highest derivative has already been moved to the left. All remaining products have this bound since a positive derivative of order $l$ of a background speed costs $O(h^{1-2l})$. Integrate backwards in this half with the stronger estimate of (Cm9). The integral costs $C h_0^{2-5j-2k}$. At a crossing of the real line the weight is at least a constant times the original $g$. Indeed at crossing it is comparable to $\sqrt{\rho+u+|\operatorname{Re}x'|}$, and the displacement is at most $Cu$ by bounded velocity. Thus the original estimate there is at most $C g^{1-5j-2k}$, giving (Cm3). A bounded value at the fixed earlier slice also suffices.

## 4. Matching the hierarchy

The cubic pressure has an especially simple expression. If $P,N$ denote the full label series and $\mathfrak a=s-(P+N)/4$, the exact formal plus equation in the coordinates of §2 is
$$
 P_\rho+\left(L P-(1-L)(N-m_b)\right)P_z
      +\frac{\epsilon^2}{8}\partial_z
                    \left(\frac{(P+N)_{zz}}{\mathfrak a}\right)=0. \tag{Cm10}
$$
Here $m_b$ is only the background edge value. Indeed $b_+(P,N)-b_+(0,m_b)=-iL P+i(1-L)(N-m_b)$, $b_+(0,m_b)=-iY'$ and $\partial_x=-i\partial_z$. In the Madelung pressure of (O5) one has $u_{xx}/(4u)-u_x^2/(8u^2)=\mathfrak a_{xx}/(2\mathfrak a)$. The sign in (Cm10) follows by moving the pressure to the left and multiplying the equation by $-1$.

Assume the plus matching already proved at every order $l<j$ for some $j\ge1$, with all fixed spatial derivatives. On the lower half put $e_j=P_j-G_j^+$. We claim
$$
    \mathscr L_+ e_j-iL p_x e_j
                  =O_x\left(h^{-5j} A(h,\rho)\right).             \tag{Cm11}
$$
We compare the coefficient of order $2j$ in (Cm10) to that of (Cm8), then change sign back to physical time. The part acting on $e_j$ is as displayed. The term in $N_j$ multiplying $p_z$ costs at most $C h^{-5j}(h+(h/g)^{5j-1})$ by §3. Since $g\ge\sqrt\rho$ and $h/g$ is bounded, this is admissible. All estimates below include the indicated spatial derivatives by the product rule.

* In transport, replace every undifferentiated or differentiated $P_l$ for $l<j$ by $G_l^+$ with relative power gain $h$ in the count $h^{1-5l}$, losing $h^{-2}$ for each derivative. The same replacement for the derivative of the background in the linear term against $G_j^+$ is valid by §1. Each positive-order $N_l$ contributes an extra factor bounded by $C(h+(h/g)^{5l-1})$. Replacing $-(1-L)(m-m_b)$ by $d_1 z/(2\sqrt\rho)$ costs $O_x(h A(h,\rho))$ by (Cm3) and $d_1/2=(1-L)r/\mu$. This proves the claimed error for transport.
* For dispersion, the background reciprocal satisfies
$$
       \frac1{8a_d}=\beta+\frac{\beta\mu\sqrt\rho}{4s}+O_x(h).
$$
Indeed $m=\mu\sqrt\rho+O_x(h)$ by the cruder bound in (Cm3) and $h\lesssim g$. Also $p=O_x(h)$ and $g^2\lesssim h$. A positive-order reciprocal coefficient at order $2l$ has size $O_x(h^{1-5l})$ by the product estimate of (U7). Hence any such coefficient gives a full extra power against a third derivative of order $2(j-1-l)$. The terms with a derivative on the reciprocal give the same gain, since the first derivative of the background reciprocal costs $O_x(h^{-1})$. The opposite-label third derivative at positive orders gains $h+(h/g)^{5l-1}$, and at order zero gains $(h/g)^3$ by (Cm5). Finally replace the remaining order-$(2j-2)$ plus label by $G_{j-1}^+$ using the induction hypothesis. This proves (Cm11) by (Cm8).

To integrate (Cm11), induct on the spatial order $k\ge0$. With $a=-iL p_x$ and $b=i(1-L)m_x$,
$$
 \left(\mathscr L_+ +(k+1)a+k b\right)\partial_x^k e_j
                   =O\left(h^{-5j-2k}A(h,\rho)\right).
$$
For $k>0$ the additional terms contain fewer derivatives of $e_j$. For example, a speed derivative of order $l\ge2$ against $\partial_x^{k+1-l} e_j$ costs at most $C h^{1-5j-2k}$ using the lower derivative bound. All differentiated terms from $a$ have this bound as well. Since $\mathscr L_+ p_x=-(a+b)p_x$, division by $p_x^{k+1}$ converts the left side to $(\mathscr L_+-b)(\partial_x^k e_j/p_x^{k+1})$. Here $|p_x|\asymp h^{-1}$ and $b$ has uniformly bounded integral in absolute value on this path. With $n=5j+k\ge5$ the needed integral is
$$
 \int (h')^{1-n}A(h',\rho+u)\,du\lesssim h_0^{3-n}.                \tag{Cm12}
$$
The first term follows by integrating $(h_0+u)^{2-n}$. For the minimum in $A$, on $0<u<h_0^2$ use $C h_0^{2-n}u^{-1/2}$ and on $u\ge h_0^2$ use $C h_0^{4-n}u^{-3/2}$, by (Cm9). Both integrals have the required order, without a logarithmic loss. The data on the fixed earlier slice are bounded. Multiplying back by $|p_x|^{k+1}$ at the target proves $|\partial_x^k e_j|\le C h_0^{2-5j-2k}$. This closes both inductions on the lower half.

For completeness extend the comparison to a plus label in the upper half. There $h_+\asymp g$ and $|\mathscr L_+ z_+|\lesssim g$. The latter follows since $\mathscr L_+ z_+=-i(b_+-b_+(0,m_b))$ and the labels are $O(g)$. For every $j\ge1$,
$$
    |\mathscr L_+\partial_x^k G_j^+|
       \lesssim h^{-5j-2k}+h^{1-5j-2k}/\sqrt\rho .
$$
This follows directly from (Cm1), with the first term covering the shift of $\zeta_+$ and the second allowing for the derivative of $\sqrt\rho$. The true $P_j$ satisfies the first bound alone as in §3. By the upper-segment estimate in (Cm9) these two powers integrate to $O(h_0^{2-5j-2k})$, using $1/\sqrt{\rho+u}\le1/\sqrt u$. At the real-line crossing the estimate already proved on the lower half applies and the crossing weight is at least $c h_0$. This gives the full result for $P_j$ and reflection gives that for $N_j$. Passing to the Grenier versions uses [(A9)](match.md), which has precisely the desired order. It also gives (Cm3) for $m_j$.

## 5. The odd coefficients

Write $w_j,a_j$ for the physical coefficients of degree $2j$ in $w,a$, $w_0=v_d$, $a_0=a_d$, and $\mathscr D=\partial_t+w_0\partial_x$. The comparison in (Cm4) is with $B_j=(w_j)_x/(4a_d)$. We use the cubic Grenier equations
$$
      w_t+w w_x=(a^2+b^2)_x,\qquad
      b_t+w b_x+\tfrac12 b w_x=\tfrac{\epsilon}{2}a_{xx}
$$
and $\mathscr D a_d=-a_d(w_0)_x/2$. For $j\ge1$ the original bounds in [(B1)](amplitude.md) imply
$$
  \mathscr D w_j=2a_d(a_j)_x+O_x(h^{-5j}),\qquad
  \mathscr D\beta_j=\tfrac12(a_j)_{xx}+O_x(h^{-2-5j}).
$$
Indeed $w_j(w_0)_x$ has the first error size, as do terms containing $(a_d)_x a_j$ or one derivative of a product of two positive-order coefficients of $a,w$. The terms from $(b^2)_x$ gain another power. In the second equation a positive-order $w_l$ multiplying $(\beta_{j-l})_x$ has the second error size, and the same holds with the derivative on $w_l$ and for $\beta_j(w_0)_x$. Differentiating the first equation and dividing by $4a_d$ gives $\mathscr D B_j=(a_j)_{xx}/2+O_x(h^{-2-5j})$ by $(w_0)_x,(a_d)_x=O_x(h^{-1})$. At $j=0$ the exact identity is
$$
   (\mathscr D+\tfrac12(w_0)_x)(\beta_0-B_0)
                                  =-\frac{(a_d)_x^2}{2a_d}.
$$
Thus for all $j,k\ge0$,
$$
      |\mathscr D\partial_x^k(\beta_j-B_j)|
                      \lesssim h^{-2-5j-2k}.
$$
Here derivatives falling on $w_0$ in commuting $\mathscr D$ past $\partial_x^k$ obey the same bound using the unrefined estimates $\beta_j,B_j=O_x(h^{-1-5j})$.

Along the backward $w_0$ path $(h')^2\gtrsim h_0^2+u$ by [(B4)](amplitude.md). Integrating to a regular boundary or an earlier slice gives $C h_0^{-5j-2k}$ as long as $5j+2k>0$. For $j=k=0$ the exact identity above has an integrating factor bounded in both directions since $|(w_0)_x|\lesssim h^{-1}$. Put $g_0$ equal to the weight $g$ at the target. Up to elapsed time $C_0 g_0^2$ the forcing has integral bounded by $C(1+\log_+(g_0/h_0))$. For later elapsed time we use the even background amplitude and the odd background velocity. Along the path $|x'|\le C |x_0|$ with $x_0$ the target position. In fact $|w_0(x,t)|\lesssim |x|/h$ locally. For $|x|\ge c\rho$ with small fixed $c>0$ this follows from $|w_0|\lesssim g$ and $h\lesssim g$. Otherwise $h\asymp\sqrt\rho$ along the segment from zero to $x$ and one integrates the first derivative. Gronwall now proves the path bound. As $|x_0|\lesssim g_0^2$, at $u\ge C_0 g_0^2$ for a suitably large fixed $C_0$, the whole segment from zero to $x'$ lies where $h'\asymp\sqrt{\rho+u}$. There $(a_d)_x$ vanishes at zero and the second derivative is bounded by $C(\rho+u)^{-3/2}$. The remaining integral therefore costs at most
$$
             C g_0^4\int_{C_0 g_0^2}^\infty u^{-3}\,du\le C .
$$
This proves (Cm4) and its stated qualification.

In (Cm4) one can replace $-i/(8a_d)$ by its linear Taylor polynomial about $s$ because the error is $O_x(g^2)=O_x(h)$. For $j\ge1$ one can also replace $p_j,m_j$ by $G_j^+,G_j^-$ by (Cm2). The differentiated background replacement for $j=0$ on the opposite side requires care because an $O_x(h_-^2)$ value error alone need not control a derivative at cost $h_-^{-2}$ when $h\ll h_-$. The order-zero statement (Cm4) itself uses the actual background derivatives.

The estimates above are local near the terminal point. On compact regular regions the precritical coefficients and their derivatives have the bounds in (U1) and (B1). At large $|\operatorname{Re}x|$ the added explicit terms for $j\ge1$ have integrable decay with all fixed spatial derivatives since $|Q_\pm|\asymp\sqrt{|\operatorname{Re}x|}$. In particular (Cm2) for $j\ge1$ extends to the whole strip. For division by $a_d$ in (Cm4) only the terminal neighborhood is used.

## 6. Dependence on the pulse

These arguments apply to the entire cubic specialization of (Gm1) for every fixed amplitude and width. We detail the inputs to distinguish the matching estimates from a formal substitution of the sech values. Sections 1–3 of [general.md](general.md) give the same symmetric analytic inverse, with $D_p=E_m=\alpha>0$ at the critical state, the incoming zero-label edge with $m_b>0$, and the derivative, path and tail estimates (U1)–(U7), (B1), (B4) and (A3) with the actual constants. In particular $E_b=\alpha m_b+O(m_b^2)$ and $d\rho/dm_b=E_b$, so the leading coefficient $\mu$ in (Cm3) uses only $\alpha$. Higher derivatives of the inverse at the critical state can depend on the pulse. In (Cm6) the term of order $\rho^{3/2}$ in $D_b$ is computed from its edge differential equation, independently of the quadratic correction in $E_b$. The term linear in $m_b$ in $D_p(0,m_b)$ is fixed by the same compatibility equation. All remaining pulse-dependent Taylor terms in that calculation are $O_x(h^2)$ on the lower half. The identities (Cm7) and (Cm10) use the exact cubic pressure, linear speeds and $\Gamma_0=3/(8s)$. The final integral for the imaginary amplitude uses only evenness of the density and oddness of the velocity. No higher-order shape parameter or explicit formula for the sech inverse enters the estimates.
