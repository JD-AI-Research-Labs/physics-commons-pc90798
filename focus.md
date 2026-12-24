# Matching the extra inhomogeneous profile for general laws

We work in the setting of [general.md](general.md), with physical coordinates and the actual pulse parameters. Use the same weights, strip and $O_x$ convention as [matching.md](matching.md). The labels of a physical density and velocity are
$$
      P=2(Q_A(\sqrt{u_0})-Q_A(\sqrt u))+iv,\qquad
      M=2(Q_A(\sqrt{u_0})-Q_A(\sqrt u))-iv
$$
with $Q_A(b)=\int_0^b\sqrt{V'(s'^2)}\,ds'$ as in §1 there. Their background values are $p,m$ and the WKB coefficients of degrees $2j$ are $P_j,N_j$. The corresponding Grenier labels use $a,w$ instead of $\sqrt u,v$, and have coefficients $p_j,m_j$. In particular $P_0=p_0=p$ and $N_0=m_0=m$. Write $\beta_j$ for the odd coefficient of $b$ at degree $2j+1$, $D_a=\sqrt{V'(a^2)}$, $S_a=aD_a$, $a_d=\sqrt{u_d}$.

Put $K=1-L$, $s=S_{\sqrt{u_0}}$, $\mu=2\sqrt{sr}$, $\beta=1/(8s)$ and $b_*=rL$. As in [linear.md](linear.md), $L_m,S_m,\beta_m$ denote derivatives in the second label at the critical state, with $S_m=(1-2L)/2$ and $\beta_m=-\beta S_m/s$. Keep the constants $C_i$ of §4 there, including the actual value of $L_m$. In [(In2)](ingress.md) add the full correction and the individual homogeneous terms of [vertical.md](vertical.md). To be precise, with $z=z_\pm=Y\mp ix$ and $\zeta=z+rL^2\rho^2/2$, put
$$
 \begin{split}
 \mathcal B F&=(C_1\sqrt\rho\,\zeta+C_3\rho^{5/2})\partial_z F,\\
 A_\pm&=\mathcal F_\pm+\mathcal B\mathcal F_\pm+
                            C_2\rho^{3/2}+\widehat U_\pm,\\
 A_j^\pm&=F_j^\pm+\mathcal B F_j^\pm+
             {\bf1}_{j=0}C_2\rho^{3/2}+U_j(z_\pm,\rho),\qquad U_0=0 .
 \end{split}                                                       \tag{Fo1}
$$
Here $\mathcal F_\pm,F_j^\pm$ are as in (J3), and $\widehat U_\pm=\delta^{3/2} U(z_\pm/d,\rho/\delta)$ with $\delta=\epsilon^{2/5}$, $d=\delta^2$. The full waves will be used only in their regions of holomorphy. The coefficient estimates are on the entire original precritical strip. There $\operatorname{Re}\zeta>0$, $|\zeta|\asymp h_\pm^2$ and $\rho\le h_\pm$, so (Ve2) applies with uniform constants.

**Estimates.** For $j\ge1$ we have
$$
 \begin{split}
   P_j,\ p_j&=A_j^++O_x(h^{2-5j}),\\
   N_j,\ m_j&=A_j^-+O_x(h^{2-5j}),\\
   \beta_j&=-\frac{i}{8a_d V'(a_d^2)}
                       \partial_x(p_j-m_j)+O_x(h^{-5j}).
 \end{split}                                                       \tag{Fo2}
$$
The first two lines apply at $j=0$ with respective errors $O_x(h_+^2),O_x(h_-^2)$. The last applies at $j=0$ for all derivatives of positive order, while the value error is $O(1+|\log h|)$ locally. In the last line the reciprocal formula is local near the catastrophe. One may replace its coefficient by its linear Taylor polynomial about $\sqrt{u_0}$. On the lower half locally we also have the bounds in (Cm3) and (Cm5). In particular with $m_b=m(-iY,t)$, $\mathcal N=-rz_+/(\mu\sqrt\rho)$,
$$
 \begin{split}
 m_b&=\mu\sqrt\rho+O(\rho),\qquad m-m_b=O_x(h^2/g),\\
 m-m_b-\mathcal N
   &=O_x\left(h\left[h+\min\{(h/\sqrt\rho)^3,h/\sqrt\rho\}\right]\right),\\
 N_j,\ m_j&=O_x(g^{1-5j}+h^{2-5j})\qquad(j\ge1).
 \end{split}                                                       \tag{Fo3}
$$
The other half follows by reflection. As before all orders are fixed with constants allowed to depend on them.

## 1. The input curve and its expansion

Use the inverse factors $D=-\mathsf t_p$, $E=-\mathsf t_m$ of (O3), keeping their notation distinct from the scalar function $D_a$. With $S=S_{a_d}$ let $\Gamma=L(u_d)/(2S)$ and $\alpha=1/(2sr)$. We have
$$
  D_m=E_p=\Gamma(D+E),\qquad
  p_x=(2i S D)^{-1},\qquad m_x=-(2i S E)^{-1}.
$$
These identities and (A3)–(A5) for general laws are verified in §§3–4 of [general.md](general.md). On the lower half, $D\asymp h$, $E\asymp g$ in absolute value, $p=O_x(h)$ and $m=O_x(g)$. As in (Cm5), $E_x=O_x(g/h+1/g)=O_x(1/g)$, giving $m_{xx}=O_x(g^{-3})$ and $m_{xxx}=O_x(g^{-3}h^{-2})$ since $S_x=O_x(h^{-1})$ and $g^2\lesssim h$. The first line of (Fo3) follows from (O4) at $p=0$ and (A3). If $h\le\sqrt\rho$, then $g\asymp\sqrt\rho$ and
$$
 E=\alpha\mu\sqrt\rho+O_x(g^2+h^2/g),\qquad
 m_x=ir/(\mu\sqrt\rho)+O_x(1+h^2/g^3).
$$
Integrating along the vertical and horizontal segments from the lower endpoint proves the second line of (Fo3) in that range. Otherwise the first line and $|z_+|\lesssim h^2$ suffice.

At the endpoint $D_b=D(0,m_b)$, $E_b=E(0,m_b)$, differentiation of $D_b$ in $\rho$ gives $\Gamma(0,m_b)(1+D_b/E_b)$ as in (Cm6). Write $\Gamma_0=L/(2s)$ and $\Gamma_m$ for its second-label derivative there at the critical state. By (O4),
$$
 D_b=\Gamma_0\rho+
   \frac23\Gamma_0\mu\left(\Gamma_m/\Gamma_0+\Gamma_0/2\right)
                                        \rho^{3/2}+O(\rho^2).
$$
Indeed $D_b=\Gamma_0\rho+O(\rho^{3/2})$, $E_b=\alpha\mu\sqrt\rho+O(\rho)$, and $\mu^2=2/\alpha$. Differentiating $D_m=\Gamma(D+E)$ in $p$ gives $D_p(0,m_b)=\alpha(1+\Gamma_0m_b)+O(\rho)$. Replacing $m$ by $m_b$ in $D$ costs $O_x(h^2)$ as $D_m=O_x(g)$ along the segment. Since $S=s+S_m\mu\sqrt\rho+O_x(h)$, multiplication now gives
$$
 2r S D=(1+d_1\sqrt\rho)p+b_*\rho+d_2\rho^{3/2}+O_x(h^2),           \tag{Fo4}
$$
where
$$
 \begin{split}
 d_1&=\mu(\Gamma_0+S_m/s)=2rK/\mu,\\
 d_2&=\mu b_*\left[S_m/s+(2/3)(\Gamma_m/\Gamma_0+\Gamma_0/2)\right]
                  = b_*d_1/3+2\mu r L_m/3 .
 \end{split}
$$
This uses $\Gamma_m/\Gamma_0=L_m/L-S_m/s$.

As in §1 of [matching.md](matching.md), multiply (Fo4) by $p_x$ and integrate from the lower endpoint. The integrated error is $O_x(h^3)$ since the integral of $|p_x|$ is $O(h)$. Thus
$$
 r z_+=\tfrac12(1+d_1\sqrt\rho)p^2+
                (b_*\rho+d_2\rho^{3/2})p+O_x(h^3).
$$
Subtract the leading quadratic for $F_0^+$, use $p-F_0^+=O_x(gh)$ to control the quadratic remainder, and divide by $Q_+=F_0^++b_*\rho$ of magnitude comparable to $h$. This gives
$$
 p=F_0^+-\frac{\sqrt\rho}{Q_+}
             \left(\tfrac12d_1(F_0^+)^2+d_2\rho F_0^+\right)+O_x(h^2)
      =A_0^++O_x(h^2).
$$
Indeed $C_1=-d_1$, $C_2=d_1b_*-d_2$ and $r C_3=d_2b_*-d_1b_*^2/2$. On the upper half $h_+\asymp g$, so (A3) and $\sqrt\rho\le g$ suffice. This proves the background estimate with all the derivatives by the same differentiated products as in (Cm6).

## 2. The corrected scalar model

Take the plus sign and suppress it. In this section derivatives in $\rho$ hold $z=z_+$ fixed. Put
$$
 F=\mathcal F_+,\quad A=A_+,\quad W=A-F,\quad
 L_e=L+\mu\sqrt\rho\,L_m,\qquad
 \beta_e=\beta+\mu\sqrt\rho\,\beta_m .
$$
Then the full waves satisfy
$$
 \begin{split}
   A_\rho+(L_e A-K\mathcal N)A_z+\beta_e\epsilon^2 A_{zzz}
      ={}& L_e W W_z+\mu\sqrt\rho\,L_m(FW)_z\\
        &-K\mathcal N W_z+\mu\sqrt\rho\,\beta_m\epsilon^2 W_{zzz}.
 \end{split}                                                       \tag{Fo5}
$$
Indeed $F$ satisfies the homogeneous equation in (J11). By the calculation of [linear.md, §4](linear.md) and (Ve9),
$$
 W_\rho+L(FW)_z+\beta\epsilon^2W_{zzz}
       =K\mathcal N F_z-
          \mu\sqrt\rho\big(L_m F F_z+\beta_m\epsilon^2F_{zzz}\big).
$$
Here the extra term in (Ve9) is precisely what must be added after the substitution of $\mathcal B F+C_2\rho^{3/2}$ in this equation. Expansion gives (Fo5). This argument uses only differential identities, including (Ve3)–(Ve4) for the corresponding formal coefficient statement.

Define
$$
     A_*(h,\rho)= h+\min\{(h/\sqrt\rho)^3,h/\sqrt\rho\}
                                      +h^{3/2}/\sqrt\rho .
$$
Each coefficient of degree $2j$ in (Fo5), evaluated on the lower half, is
$$
                      O_x(h^{-5j} A_*(h,\rho)).                   \tag{Fo6}
$$
In fact the coefficient of $W$ is $O_x(h^{3/2-5j})$ by (Ve2) and $\rho\le h$. The first two terms on the right of (Fo5) therefore contribute $O_x(h^{1-5j})$, as does the last by $\sqrt\rho\le\sqrt h$. The term involving $\mathcal N$ contributes at most $O_x(h^{3/2-5j}/\sqrt\rho)$. The same bounds hold for the remainders after all degrees below $n=2N+2$ on the strips (J1), replacing $h^{-5j}$ in (Fo6) by $(\epsilon h^{-5/2})^n$. This follows from (J4) and (Ve8) for the corresponding tails and the finite product expansion, retaining the $\epsilon^2$ factor in the last term as in (In6).

## 3. Comparing coefficients

The crossing arguments of §3 of [matching.md](matching.md) hold unchanged. The speed and derivative bounds are (U1)–(U7) for the actual law, and the paths have (Cm9). In particular $\mathscr L_- \partial_x^k N_j=O(h^{-5j-2k})$ on the lower half, with $\mathscr L_\pm=\partial_t+b_\pm(p,m)\partial_x$. The crossing weight is at least a constant times $g$ at the target, so the estimate there and the integral with $(h')^2\gtrsim h_0^2+v$ give the last line of (Fo3) for $N_j$. Here $v$ denotes backward elapsed time and $h_0$ the target weight.

In the Madelung series write $\mathfrak a=\sqrt u$ as a function of $P,M$. At fixed $z$ the exact formal plus equation replacing (Cm10) is
$$
 P_\rho+i\big(b_+(P,M)-b_+(0,m_b)\big)P_z+
 \frac{\epsilon^2}{8}\partial_z
        \left[\frac1{\mathfrak a}\partial_z
                \left(\frac{(P+M)_z}{D_{\mathfrak a}}\right)\right]=0 .
                                                                    \tag{Fo7}
$$
This follows as in (Cm10) from $\mathfrak a_P=\mathfrak a_M=-1/(4D_{\mathfrak a})$. We prove by induction in $j\ge1$ on the lower half, for $e_j=P_j-A_j^+$,
$$
  \mathscr L_+ e_j+b_{+,p}(p,m)p_x e_j
                             =O_x(h^{-5j} A_*(h,\rho)).             \tag{Fo8}
$$
Compare (Fo7) with (Fo5) at order $2j$ and return to physical time. Here are the details of the new coefficient bounds.

* At the background, write $C(p,m)=i(b_+(p,m)-b_+(0,m_b))$. Its first derivatives at $(0,m_b)$ are $L_e+O(\rho)$ and $-K+O(\sqrt\rho)$. The displacement $(p,m-m_b)$ is $O_x(h)$ and $m-m_b=O_x(h^2/g)$. Taylor expansion therefore gives
$$
       C(p,m)=L_e p-K\mathcal N+O_x(h A_*(h,\rho)),\qquad
       C_p(p,m)=L_e+O_x(h).
$$
  In fact $\sqrt\rho\, h^2/g\le h^2$. The positive-order speed coefficient at order $2l$ has linear contributions $C_p P_l+C_m N_l$ and a remainder $O_x(h^{2-5l})$ by (U1). Here $N_l$ for $l\ge1$ costs $O_x(h^{1-5l}(h+(h/g)^{5l-1}))$ by (Fo3). The factor in parentheses is $O(A_*)$ since $h/g$ is bounded and $g\ge\sqrt\rho$.
* Thus after retaining the two displayed terms acting on $e_j$ one can replace every lower plus coefficient by $A_l^+$ in transport, using (Fo2) at lower orders and the background derivative difference $O_x(1)$. Products of the linear speed discrepancy with a derivative have the stated error size. The same holds for $N_j$ against $p_x$, and for products of nonlinear speed increments since they gain a full power of $h$.
* In the dispersion term a factor with a differentiated background reciprocal gains one power relative to putting that derivative on the label, since a positive derivative of order $k$ of either reciprocal costs $O_x(h^{1-2k})$. A positive-order reciprocal at degree $2l$ similarly costs $O_x(h^{1-5l})$ with any spatial derivatives counted in the usual way. Thus neither kind of term exceeds $O_x(h^{1-5j})$. The undifferentiated background product is $1/(8S_{a_d})=\beta_e+O_x(h)$ by (Fo3). In the remaining third derivative use (Fo2) at the preceding order and the bound on $N_{j-1}$ if $j\ge2$. At $j=1$ the opposite third derivative is $O_x(g^{-3}h^{-2})$, giving relative factor $(h/g)^3=O(A_*)$.

This proves (Fo8) using (Fo6). For clarity the differentiated integration uses
$$
     a_1=b_{+,p}(p,m)p_x,\quad b_\times=b_{+,m}(p,m)m_x,\quad
      \mathscr L_+p_x=-(a_1+b_\times)p_x .
$$
Here $b_\times$ is a local name for the second product. All spatial derivatives of order $l$ of these two functions cost at most $C_l h^{-1-2l}$. Inducting on the spatial order $k$ in (Fo8), just as after (Cm11), puts $(k+1)a_1+k b_\times$ on the left with $\mathscr L_+$. Indeed a speed derivative of order $l\ge2$ against $\partial_x^{k+1-l}e_j$ or a positive derivative of $a_1$ against a lower derivative of $e_j$ costs at most $C h^{1-5j-2k}$. Dividing by $p_x^{k+1}$ now leaves $\mathscr L_+-b_\times$, with uniformly bounded integral of $|b_\times|$ on the lower path by (Cm9) and $|m_x|\lesssim g^{-1}$. In (Cm12), with $n=5j+k$, the only additional term has integral at most
$$
 C\int_0^\infty(h_0+v)^{5/2-n} v^{-1/2}\,dv
                         \le C_n h_0^{3-n}.
$$
Thus multiplication back by $|p_x|^{k+1}$ gives the required $O(h_0^{2-5j-2k})$. This closes both inductions.

On the upper portion of a plus path the estimates following (Cm12) extend to the added coefficient $U_j(z_+,\rho)$. In fact $|\mathscr L_+ z_+|\lesssim g$ and $h_+\asymp g$ there, so (Ve2)–(Ve4) bound its transported $k$th spatial derivative by $C g^{1/2-5j-2k}$. This is within the $O(h^{-5j-2k})$ term of that argument. The extra term $O(h^{1-5j-2k}/\sqrt\rho)$ from differentiating $\sqrt\rho$ in $\mathcal B$ still integrates along the upper part by (Cm9). Thus the comparison with the lower-half value at the crossing proves (Fo2) for $P_j$ throughout. Reflection proves the $N_j$ estimate. Passing to the two Grenier labels by (A9) gives exactly the stated orders in (Fo2) and (Fo3). In the regular compact parts all positive-order terms are bounded and at spatial infinity the added homogeneous terms decay with all fixed spatial derivatives by (Ve2)–(Ve4).

## 4. The odd coefficient

Write $\mathscr D=\partial_t+w_d\partial_x$ for the background velocity $w_d$. Put
$$
       C(a)=2a V'(a^2),\qquad B_j=(w_j)_x/(2C(a_d)),
$$
where $w_j,a_j$ are the physical coefficients of degree $2j$ in $w,a$. Since $p_j-m_j=2i w_j$, $B_j$ is the main term in (Fo2). As in §5 of [matching.md](matching.md), for $j\ge1$ we have
$$
   \mathscr D w_j=C(a_d)(a_j)_x+O_x(h^{-5j}),\qquad
   \mathscr D\beta_j=(a_j)_{xx}/2+O_x(h^{-2-5j}).
$$
Indeed in $\partial_x V(a^2+b^2)$, products of two positive-order real amplitudes cost $O_x(h^{-5j})$ after one derivative, and two odd amplitudes gain a further power by (B1). A derivative on the coefficient of $a_j$ also fits the error by $(a_d)_x=O_x(h^{-1})$. The transport products have exactly the bounds of §5 there. Differentiating the first equation and dividing by $2C(a_d)$ gives $\mathscr D B_j=(a_j)_{xx}/2+O_x(h^{-2-5j})$.

At order zero, with $C,C'$ evaluated at $a_d$,
$$
  (\mathscr D+(w_d)_x/2)(\beta_0-B_0)
     =-\frac{C'}{2C}(a_d)_x^2
       -\frac{a_d C'-C}{4C^2}(w_d)_x^2 .                          \tag{Fo9}
$$
This follows by $\mathscr D a_d=-a_d(w_d)_x/2$ and $\mathscr D w_d=C(a_d)(a_d)_x$. The second term is retained for noncubic laws. In all cases $\mathscr D\partial_x^k(\beta_j-B_j)$ costs at most $C_{j,k}h^{-2-5j-2k}$, using the original $O_x(h^{-1-5j})$ bounds on $\beta_j,B_j$ for commutators. Integration by (B4) gives the asserted bounds since the running squared weight is at least $c(h_0^2+v)$. The case $j=k=0$ gives the logarithm stated above. Replacing the leading coefficient by the linear Taylor polynomial costs $O_x(g^2)=O_x(h)$ before multiplication by the derivative. This leaves every claimed order unchanged. For the filtered order-zero comparison in the analogue of (Q14), the constant term of the remainder cancels by the unit mass of the filter. All positive spatial derivatives have the stated bounds without logarithms.
