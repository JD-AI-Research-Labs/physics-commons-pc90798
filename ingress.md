# An incoming comparison at order $\epsilon^{4/5}$ for the cubic equation

Use the cubic pulses of [cubic.md](cubic.md), or their deformations under the globally cubic law in [general.md](general.md). We improve the comparison on the incoming slice of [coverage.md](coverage.md). In physical units put
$$
 \delta=\epsilon^{2/5},\quad d=\delta^2,\quad \rho=t_0-t,\quad
      t_{\rm in}=t_0-T_b\delta,\qquad T_b>0\ \text{fixed}.
$$
Let $Y$ be the physical strip height. At $t_{\rm in}$ and height $Y-R_1 d$, for sufficiently large fixed $R_1$, the exact physical Grenier fields $U$ satisfy
$$
 \sum_{\pm}\|\langle dD_x\rangle^4
                (U-V)(\cdot\pm i(Y-R_1d),t_{\rm in})\|_2
                   \le C\delta^3.                                \tag{In1}
$$
The field $V$ is given in (In4) below. All constants may depend on the fixed data and strip parameters. This implies an $O(\delta^2)$ supremum error. In the proof only **one** component needs the improved pointwise residual at each strip edge. The two others benefit from strict damping. Their forcing is estimated by integrating the squared norm inside the strip, which avoids a logarithm at low frequencies.

## 1. Adding the first transport correction

Use [hybrid.md](hybrid.md) with $D_a=1$, $S_a=a$ and the labels
$$
 P=2(s-a)+iw,\quad M=2(s-a)-iw,\quad
 B_+=is-iL P+iK M,\quad B_-=-is+iL M-iK P,
 \qquad L=3/4,\quad K=1-L .
$$
Here $K$ denotes a constant, unrelated to inverse hodograph factors. The exact residuals in these variables are (J2), with pressure differences $b^2$. The other constants include
$$
 \mu=2\sqrt{sr},\qquad \beta=1/(8s),\qquad
 \beta_m=\beta/(4s).
$$
Keep $\mathcal F_\pm,F_j^\pm$ as in (J3), with $z=z_\pm=Y\mp ix$ and $\zeta=z+rL^2\rho^2/2$. Apply separately to each sign the operator
$$
       \mathcal B F=(C_1\sqrt\rho\,\zeta+C_3\rho^{5/2})\partial_z F ,
$$
where $C_i$ are those of [linear.md, §4](linear.md) at $L_m=0$. Explicitly set $b_*=rL$, $\alpha_1=K/\mu^2$, $\alpha_2=2rL\alpha_1/3$ and
$$
 C_1=-2r\mu\alpha_1,\qquad
 C_2=\mu r(2\alpha_1 b_*-\alpha_2),\qquad
 C_3=\mu(\alpha_2 b_*-\alpha_1 b_*^2).
$$
Define the corrected waves by
$$
 \begin{aligned}
 A_\pm&=\mathcal F_\pm+\mathcal B\mathcal F_\pm+C_2\rho^{3/2},\\
 A_j^\pm&=F_j^\pm+\mathcal B F_j^\pm+
                                  {\bf1}_{j=0}C_2\rho^{3/2}.
 \end{aligned}                                                       \tag{In2}
$$
With $n=2N+2$ at a large fixed order use the new sums and tails
$$
   S_\pm=\sum_{j=0}^N\epsilon^{2j} A_j^\pm,\quad
   H_\pm=A_\pm-S_\pm,\quad
   J_\pm=\epsilon^{2N}A_N^\pm+H_\pm .                               \tag{In3}
$$
The coefficients $A_j^\pm$ equal $G_j^\pm$ of [(Cm1)](matching.md), since $C_1=-d_1$. Use the original truncated **Grenier** labels $\widehat P,\widehat M,\widehat b$ in §1 of [hybrid.md](hybrid.md) in cubic units. With $a_d$ the dispersionless amplitude and $\sigma(a)$ the linear Taylor polynomial of $-i/(8a)$ at $s$, set
$$
 \begin{aligned}
   P_c&=\widehat P+H_++\frac{\beta\epsilon^2}{2s}\partial_x^2J_-,\\
   M_c&=\widehat M+H_-+\frac{\beta\epsilon^2}{2s}\partial_x^2J_+,\\
   b_c&=\widehat b+\epsilon\sigma(a_d)\partial_x(H_+-H_-).
 \end{aligned}                                                       \tag{In4}
$$
Then $V=(w_c,a_c,b_c)$ is obtained with the exact linear inverse. The two signs are related by conjugation and reflection in the real axis.

For the proof use $0\le t\le t_{\rm in}$ and the strips in (J1), with $\Delta=Rd$ and fixed sufficiently small $c_*>0$. Take $R$ sufficiently large after $N$. Put $\ell=(\rho^2+\Delta)^{1/2}$ and $\eta=\epsilon\ell^{-5/2}$. The exact solution on slightly larger strips is supplied by (T1), (T1a) as in [stability.md, §2](stability.md). The waves are analytic on the specified strips. All the trial fields have the bounds following (J5) there. Indeed the correction to each tail in (J4) is $\mathcal B$ applied to that tail, costing $O(\sqrt\rho)$ relative to its bound, since $|\zeta|\asymp h_\pm^2$ and $\rho\le h_\pm$ with the weights of (J1). In particular $V-U_0$ and its first five derivatives scaled by $\ell^2$ are bounded by $C_N(\epsilon/\ell+\epsilon^2/\ell^4)$, by (B1) and the tail bounds. At time zero the norm required in (R1) is $O_N(\epsilon^n)$, since the finite hierarchy agrees with the prescribed data and the tails have this order with integrable decay.

## 2. A scalar identity

Suppress the plus sign in $F=\mathcal F_+$, $A=A_+$ and $S=S_+$. At fixed $z=Y-ix$ put
$$
 W=A-F,\quad \mathcal N=-\frac{rz}{\mu\sqrt\rho},\quad
 \beta_e=\beta+\mu\sqrt\rho\,\beta_m,\qquad
 \mathcal L(D)=D_\rho+LD D_z-K\mathcal N D_z
                               +\beta_e\epsilon^2D_{zzz}.
$$
The exact identity is
$$
   \mathcal L(A)=LWW_z-K\mathcal N W_z+
                       \mu\sqrt\rho\,\beta_m\epsilon^2 W_{zzz}.     \tag{In5}
$$
In fact $F_\rho+LFF_z+\beta\epsilon^2F_{zzz}=0$ by (J11). The linear equation for $W$ is
$$
 W_\rho+L(FW)_z+\beta\epsilon^2 W_{zzz}
        = K\mathcal N F_z-\mu\sqrt\rho\,\beta_m\epsilon^2 F_{zzz}.
$$
This follows from (Cm7), equivalently the computation following (Lin9), since $\mathfrak R=0$ in the cubic case. In the correspondence $T=\rho/\delta,\ Z=z/d$ the two fields are $\delta P(Z,T)$ and $\delta^{3/2}\mathcal V[f](Z,T)$. The identity also holds coefficientwise as a formal identity with the $F_j^+$ and $A_j^+$ by the same differentiated relations of [orders.md](orders.md), or by uniqueness of the asymptotic coefficients on fixed earlier points.

We work locally near the terminal point on the lower half of (J1). Put
$$
 h=h_+,\quad h_\pm^2=\rho^2+Y\pm\operatorname{Im}x+|\operatorname{Re}x|,
 \quad g=\sqrt{\rho+|\operatorname{Re}x|},\quad
 \eta_h=\epsilon h^{-5/2},\qquad \Theta=h/\rho\ge1 .
$$
Here $h\lesssim g\asymp h_-\lesssim\sqrt h$. The notation $O_x(B)$ includes each required fixed number of spatial derivatives at cost $h^{-2}$ per derivative. We keep track of fixed powers of $\Theta$ since $h$ can be larger than $\rho$ even on the edge.

In (In5) the terms $W,\mathcal N$ have sizes $O_x(\sqrt\rho\,h)$ and $O_x(h^{3/2}\Theta^{1/2})$ respectively. For instance the term $C_2\rho^{3/2}$ fits the first bound. In the formal series for $W$ each positive term of degree $2j$ costs an extra $\eta_h^{2j}$, while its remainder after $N$ costs an extra $\eta_h^n$ by (J4). Thus the right side of (In5) minus its terms of degree below $n$ is
$$
                           O_x(h\Theta^2\eta_h^n).                 \tag{In6}
$$
In the last term of (In5) use the truncation through degree $n-4$ before multiplying by $\epsilon^2$. Products use the finite sum and its bounded remainder. In particular no convergent series for $F$ is required.

## 3. Residual on the lower half

Write $R_+,R_-,R_b$ for the three residuals of $V$ in (J2). We will show
$$
       R_+=O_x(h\Theta^2\eta_h^n),\qquad
       R_-,R_b=O_x(\sqrt h\,\Theta^2\eta_h^n).                     \tag{In7}
$$
The following estimates are from [(Cm2)–(Cm4)](matching.md), with (A9) for the switch to Grenier labels. Here $p_j,m_j$ denote the coefficients in $\widehat P,\widehat M$ and $p=p_0,m=m_0$, $m_b=m(-iY,t)$. We use
$$
 \begin{aligned}
 p_j-A_j^+ &= O_x(h^{2-5j}) &&(j\ge0),\\
 m_j &= O_x(h^{2-5j}+g^{1-5j}) &&(j\ge1),\\
 m-m_b-\mathcal N &= O_x(h^2\Theta^2),\qquad
                    m_b=\mu\sqrt\rho+O(\rho),\\
 \beta_j&=\sigma(a_d)\partial_x(p_j-m_j)+O_x(h^{-5j}) &&(j\ge1).
 \end{aligned}                                                       \tag{In8}
$$
For the third bound, $h(h/\sqrt\rho)^3=h^{5/2}\Theta^{3/2}\lesssim h^2\Theta^2$. For the last bound $a_d=s-(p+m)/4$, and replacing the exact reciprocal by its linear Taylor polynomial costs $O_x(g^2)=O_x(h)$. At $j=0$ we use only $\beta_0=O_x(h^{-1})$ from (B1). Also $m_x=O_x(1/g)$ by (U2).

In particular for $j\ge1$
$$
 \epsilon^{2j}m_j=O_x(h^2\Theta^2\eta_h^{2j}),\qquad
 \sigma(a_d)=-i\beta_e+O_x(h\Theta^2).
$$
Indeed $(h/g)^{5j-1}\lesssim_j(h/g)^4\le h^2\Theta^2$, and the second estimate follows from (In8). For $k\ge1$ we also have $h^{2k}|\partial_x^k\sigma(a_d)|\lesssim_k h$ by (U1). All local weights multiply after differentiation.

We give the residual calculation to distinguish errors with and without the extra half power. A bracket $[\,\cdot\,]_{\ge n}$ retains powers of degree at least $n$ of a polynomial in $\epsilon$. It acts at fixed $x,t$. Let $\widehat V$ be the physical field corresponding to the hats. Its residuals begin at degree $n$ and $R_b(\widehat V)$ at degree $n+1$ by the hierarchy. For the first label,
$$
 R_+(\widehat V)=
     -iL[S\partial_x S]_{\ge n}
       +i\beta_e\epsilon^n\partial_x^3 A_N^+
                +O_x(h\Theta^2\eta_h^n).                           \tag{In9}
$$
Indeed the high-degree transport products have two positive orders. In them replace $p_j$ by $A_j^+$ and drop $m_j$ by (In8), losing at most the stated error. For terms with two errors one may use the original bound $O_x(h^{1-5j})$ on the second factor. The term $-i\partial_x\widehat b^2$ of high degree costs $O_x(h\eta_h^n)$ by (B1). In $-\epsilon\widehat b_{xx}$ only the last coefficient contributes. By (In8) with $N\ge1$ it gives the displayed third derivative to the indicated accuracy.

For the other label the high-degree transport always has a positive-order $m$ factor differentiated. Keeping the dispersion gives
$$
 R_-(\widehat V)=i\beta\epsilon^n\partial_x^3 A_N^+
                         +O_x(\sqrt h\,\Theta^2\eta_h^n).
$$
Here we have replaced $\beta_e$ by $\beta$ at cost $O(\sqrt h)$ in the coefficient. Finally in the $b$ equation the high-degree terms have one positive-degree velocity factor and one odd amplitude, sharing one derivative. They cost $O_x(\sqrt h\,\eta_h^{n+1})$ by (B1). The inverse to $a$ is affine, so the dispersive term there has no tail of degree at least $n$.

Set
$$
       C_\pm^{\rm cr}=\frac{\beta\epsilon^2}{2s}\partial_x^2J_\pm ,
            \qquad B_{\pm,e}=\mp iY'.
$$
Equations (In3) and (J4) give
$$
 H_+=O_x(h\eta_h^n),\quad C_\pm^{\rm cr}=O_x(h^2\eta_h^n),\qquad
 H_-=O_x(h^2\Theta^2\eta_h^n).
$$
For $H_-$ use $(h/g)^{5n/2-1}\lesssim(h/g)^4$. A derivative of either tail $H_\pm,J_\pm$ with $\partial_t+B_{\pm,e}\partial_x$ costs at most $C/\rho$ times the **original** corresponding bound in (J4). In fact this is differentiation at fixed $z_\pm$, with the extra coefficients in $\mathcal B$ costing at most $C/\rho$ times their bounds. Spatial derivatives can still be counted at cost $h_\pm^{-2}$ each. In particular the moving derivative of $C_\pm^{\rm cr}$ costs at most $C h\Theta\eta_h^n$.

The change in either common dispersion term $-\epsilon b_{xx}$ is
$$
                  i\beta_e\epsilon^2\partial_x^3H_+
                                +O_x(h\Theta^2\eta_h^n)
$$
by the estimate of $\sigma(a_d)$, with the positive derivative bounds on it, and the gain in $H_-$. Both changes of $\partial_x b^2$ cost $O_x(h\eta_h^n)$. To compute the plus transport write
$$
 \begin{aligned}
 (\widehat P)_x&=S_x+O_x(1),\\
 B_+(P_c,M_c)-B_{+,e}
             &=-iL A+iK\mathcal N+O_x(h^2\Theta^2),\\
 B_+(P_c,M_c)-B_+(\widehat P,\widehat M)
             &=-iL H_++O_x(h^2\Theta^2\eta_h^n) .
 \end{aligned}
$$
These follow from (In8), $B_+(0,m_b)=B_{+,e}$ and the affine speeds. The transport of $C_-^{\rm cr}$ by the plus speed costs $O_x(h\Theta^2\eta_h^n)$, since the nonmoving part is bounded by $C\epsilon^2g^{-5}(\epsilon g^{-5/2})^{n-2}$ and $(h/g)^{5n/2}\lesssim h^2\Theta^2$. Thus apart from the first error in (In7), $R_+$ equals
$$
 \begin{aligned}
   &(\partial_t+B_{+,e}\partial_x)H_+
       -iL\big\{[S\partial_xS]_{\ge n}
                   +A\partial_x H_++H_+\partial_x S\big\}\\
   &\hspace{12mm} +iK\mathcal N\partial_x H_+
                          +i\beta_e\epsilon^2\partial_x^3J_+ .
 \end{aligned}
$$
Since $\partial_x=-i\partial_z$ and the moving derivative is $-\partial_\rho$, this expression is the negative of (In5) after subtraction of all terms of degree below $n$. This proves the first assertion by (In6).

For $R_-$ the transport of $C_+^{\rm cr}$ by the minus speed cancels the leading dispersion. Indeed the speed difference from $B_{+,e}$ is $-2is+O_x(g)$, giving $-i\beta\epsilon^2\partial_x^3J_+$ up to the second error in (In7). In transporting $H_-$ itself the speed difference from $B_{-,e}$ is $O_x(g)$, so the cost is bounded by $C(g/\rho+1)(\epsilon g^{-5/2})^n$. This fits the second error since $g/\rho=\Theta(g/h)$ and $(h/g)^{5n/2-1}\lesssim h/g\le \sqrt h\,\sqrt\Theta$. The changed speed multiplying $(\widehat M)_x$ costs at most $C h\eta_h^n$ times $O_x(g^{-1}+\Theta^2)$, admissible since $h/g\le\sqrt h\,\sqrt\Theta$.

Finally the proof of (J12) applies with the modified waves. More explicitly the changes involving differentiated coefficients, the changed velocity multiplying $\widehat b_x$, the product $b w_x$ and the second derivatives of $C_\pm^{\rm cr}$ times $\epsilon$ all cost $O_x(\sqrt h\,\eta_h^{n+1})$. This uses the original coarse estimates for $P_c-p,M_c-m$ of $O_x(h\eta_h^2)$, the change in either hatted label of $O_x(h\eta_h^n)$, and $(a_d)_t,(a_d)_x=O_x(h^{-1})$. The moving derivatives of $\partial_x H_\pm$ times $\epsilon$ cost at most $C\sqrt h\,\Theta\eta_h^{n+1}$. The term $\epsilon\partial_x^2 H_-$ already has the desired gain by the bound on $H_-$. For $\epsilon\partial_x^2H_+$ the multiplying coefficient is
$$
     \sigma(a_d)(w_c-B_{+,e})+1/8=O_x(h).
$$
Indeed $w_c-B_{+,e}=-ia_d+O_x(h)$ by $p=O_x(h)$, $m-m_b=O_x(h^2/g)$, and $\sigma(a_d)=-i/(8a_d)+O_x(h)$. This proves (In7).

On the upper half interchange the two labels by reflection. On regular compact pieces and in the far tails the residual has bounds $C_{N,k}\epsilon^n(1+\rho^{-1/2})$ in each fixed spatial Sobolev norm. The proof in [hybrid.md, §6](hybrid.md) applies, with at most $\rho^{-1/2}$ from differentiation of $\sqrt\rho$ in the new terms. All added terms are finite remainders with integrable polynomial decay there.

## 4. A half derivative for the other two components

We detail the modification to (R4) of [stability.md](stability.md). The physical and scaled norms are equivalent up to fixed constants as in §4 there. In this section frequencies, lengths and times refer to physical variables. Put $H=Y-D$ with $c_*\Delta\le D\le2c_*\Delta$. In particular $H\gtrsim\rho$ since $Y\gtrsim\rho$ and $\rho\ge T_b\delta\gg\Delta$ for sufficiently small $\epsilon$. For an expression on the strip let its subscript $\sigma$ denote the line at imaginary part $\sigma H$. Let $P_\sigma$ project onto $\sigma\xi<0$ and use
$$
 f_{\sigma,j}=\binom4j^{1/2}P_\sigma(\ell^2\partial_x)^j S_0 E_\sigma,\qquad
 S_0=\operatorname{diag}(1,2,2),\qquad E=U-V .
$$
Here $0\le j\le4$. Use $\mathcal E=\sum_{\sigma,j}\|f_{\sigma,j}\|_2^2$ and $\mathcal D=\sum_{\sigma,j}\||D_x|^{1/2}f_{\sigma,j}\|_2^2$. The first is uniformly equivalent to the squared boundary norm with weight $\langle\ell^2D_x\rangle^4$.

For a three-vector $v$ put
$$
       v_{\perp,\sigma}=((v_1+i\sigma v_2)/\sqrt2,v_3),\qquad
       v_{\parallel,\sigma}=(v_1-i\sigma v_2)/\sqrt2 .
$$
On the lower line, if $G$ is the physical residual vector in $(w,a,b)$, the components of $(S_0G)_{\perp,-}$ are $iR_-/\sqrt2,2R_b$ and its remaining component is $-iR_+/\sqrt2$. On the upper line interchange the roles of the labels. For the cubic equation the inequality (G6) of [symbol.md](symbol.md) holds on these inner lines with the **original** $Y'$ and a uniform gap on $v_{\perp,\sigma}$. In detail, for the background velocity $w_d$ and amplitude $a_d$ the two diagonal real growth rates in this basis, before adding $Y'$, are $-\sigma\operatorname{Im}w_d\pm\operatorname{Re}a_d$. The plus sign belongs to the parallel component. By (S1) one has $-\sigma\operatorname{Im}w_d\le -Y'-a_d(iY)$ throughout the strip, $\operatorname{Re}a_d\ge0$ by the cubic branch and $\lvert a_d\rvert\le a_d(iY)$, with $a_d(iY)$ bounded away from zero. The third rate is $-\sigma\operatorname{Im}w_d$. This proves the claimed gap.

Set
$$
 \mathcal D_\perp=\sum_{\sigma,j}
           \||D_x|^{1/2}(f_{\sigma,j})_{\perp,\sigma}\|_2^2 .
$$
Apart from the forcing, (R4) improves to
$$
 \tfrac12\mathcal E'\le
 (-D'+C Q)\mathcal D-c\mathcal D_\perp+C_0\ell^{-1}\mathcal E ,
       \qquad Q=\epsilon/\ell+\epsilon^2/\ell^4 .                  \tag{In10}
$$
In fact the exact principal coefficient is evaluated at $U$, within $C Q$ of the background by (R3). The derivative commutators and zeroth-order coefficient estimates in (R4) are unchanged, since the assumed derivative bounds there were verified after (In4), and the height choice affects only the scalar speed. The constants in (In10) are independent of $N$ after the lower bound on $R$ is increased as in (R3). Choose $D$ starting at $3c_*\Delta/2$ with $D'=C Q$. As in §3 of [stability.md](stability.md) its total increase is at most $c_*\Delta/2$ at large $R$.

For the projected forcing put
$$
             v_{\sigma,j}=\binom4j^{1/2}
                   P_\sigma(\ell^2\partial_x)^j S_0 G_\sigma,
                  \qquad e_\rho=\epsilon\rho^{-5/2}.
$$
We claim
$$
 \begin{aligned}
 \sum_{\sigma,j}\|(v_{\sigma,j})_{\parallel,\sigma}\|_2^2
               &\le C_N\rho^4 e_\rho^{2n},\\
 \sum_{\sigma,j}\|(|D_x|+\rho^{-1})^{-1/2}
                           (v_{\sigma,j})_{\perp,\sigma}\|_2^2
               &\le C_N\rho^5 e_\rho^{2n}.
 \end{aligned}                                                       \tag{In11}
$$
We allow the constants here to depend on $R,T_b$. In particular $\rho\le\ell\le C_{R,T_b}\rho$. For the first bound discard the projection and integrate the first estimate in (In7) squared along the edge, with $h^2\gtrsim\ell^2+|\operatorname{Re}x|$. For the second, take a fixed $b_0>0$ with $b_0\rho\le H$. Then
$$
  (|\xi|+\rho^{-1})^{-1}
                  \lesssim_{b_0}\int_0^{b_0\rho}e^{-2u|\xi|}\,du .
$$
On the retained frequencies this exponential is exactly the squared multiplier for moving the boundary trace inward by $u$. Thus the left side in the second line of (In11) is bounded by the integral of the unprojected squared norms of those components on the indicated inner lines. There $h^2\gtrsim\ell^2+u+|\operatorname{Re}x|$ using the weight on the appropriate half. With $v=|\operatorname{Re}x|$ the contribution near the origin is bounded by
$$
 C_N\epsilon^{2n}\rho^{-4}
       \int_0^\infty\!\int_0^\infty
            (\rho^2+u+v)^{(5-5n)/2}\,du\,dv
     \le C'_N\rho^5 e_\rho^{2n}.
$$
The first bound uses just the one-dimensional integral with exponent $(6-5n)/2$. The regular and tail contributions from §3 fit both bounds, since $n\ge4$. This proves (In11).

Pair the parallel forcing with the energy directly. The perpendicular part costs at most
$$
 C_N(\mathcal D_\perp+\rho^{-1}\mathcal E)^{1/2}
                      \rho^{5/2}e_\rho^n .
$$
Apply Young's inequality to both terms, absorbing half of $c\mathcal D_\perp$ in (In10) and paying a constant times $\rho^{-1}\mathcal E$. Since $\ell\ge\rho$, we have
$$
            \mathcal E'\le a_*\rho^{-1}\mathcal E+
                                      C_N\rho^5 e_\rho^{2n} ,
$$
where $a_*$ is independent of $N$ and $R$. Choose $5n>a_*+6$. Integrating from the initial error $O_N(\epsilon^{2n})$ in squared norm gives $\mathcal E\le C_N\rho^6e_\rho^{2n}$. This follows by integrating $v^{a_*+5-5n}$ from $\rho$ to $t_0$ and multiplying by $\epsilon^{2n}\rho^{-a_*}$.

At $t_{\rm in}$ we have $\rho=T_b\delta$, $\ell^2\asymp d$ and $e_\rho=T_b^{-5/2}$. The stated height is inside the estimated one for $R_1\ge 2c_*R$. Fourier weights on the two lines give (In1), and the supremum bound follows by the scaled embedding with cost $C/\delta$.
