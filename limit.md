# A convergent second coefficient for analytic focusing laws

Use the data and laws of [general.md](general.md). The full next term on the observation half-plane can be computed by two forced linear equations. The first is (Lin2). For the second we subtract a regularized, explicitly computable dispersionless coefficient before applying the construction in (Lin10). We obtain convergence even at the last incoming time. The sign of this new coefficient need not be the same throughout the half-plane.

Keep $L=L(u_0)$, $K=1-L$, $s,\mu,r,\beta$ of [focus.md](focus.md), $\delta=\epsilon^{2/5}$, $d=\delta^2$, $A=(t_0-t)/d$, $X=x/d$, $z=sA-iX=\xi_\epsilon/\kappa$, $w=\bar z$ on real observations. Write $f(z)=-6c\Omega(\kappa z)$ and
$$
      I(z)=zf(z)-\frac{f(z)^3}{6r}
                      -\frac{\beta f'(z)^2}{2rL},\qquad I'=f .
$$
The identity uses $\beta f''+L f^2/2=rLz$. Then uniformly for $z$ in each compact subset of $\operatorname{Re}z>p_{\rm pole}/\kappa$, including first real derivatives in the scaled coordinates,
$$
 \begin{split}
 \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)
    &=-i\delta f(z)-i\delta^{3/2} U(z,0)
                   +\delta^2\mathcal E(z,w)+o(\delta^2),\\
 \mathcal E(z,w)
    &=-iR(z,0)+\frac{i rL z}{2s}+\frac{i(1+K)}{4s}f(z)^2\\
    &\hspace{9mm}+\frac{iK}{2s}\big(f(z)f(w)-f'(z)I(w)\big).
 \end{split}                                                       \tag{Li1}
$$
The analytic function $R$ will be specified by (Li6) and constructed by (Li11). For the cubic law it agrees with (Se7) of [second.md](second.md) on their common incoming domain. Thus (Li1) then reduces to (Se1). We use the [two-term bound](remainder.md) and the uniqueness argument of §4 of [second.md](second.md). No additional hypotheses on the exact solution are needed.

## 1. Incoming expansion of the transverse label

Now use $\rho=t_0-t=\delta T$, $Z=(Y(t)-ix)/d$, $y=Z+rL^2T^2/2$. We first work on a far right half-plane $\operatorname{Re}Z>R_1$, with the threshold large as in (In1). Fix
$$
 \begin{split}
 P&=f(y)-rLT,\\
 W&=(C_1\sqrt T\, y+C_3 T^{5/2})f'(y)+C_2 T^{3/2}+U(Z,T),\\
 H_\delta&=p^\epsilon/\delta,\qquad
            R_\delta=(H_\delta-P-\sqrt\delta\, W)/\delta .
 \end{split}                                                       \tag{Li2}
$$
Here $p^\epsilon,m^\epsilon$ are the exact Madelung labels with the convention of [focus.md](focus.md), and $p,m$ denote the background labels. Thus the comparison in (Fo1) has plus wave $\delta P+\delta^{3/2} W$. The subscript $0$ in $P_0,W_0,R_\delta^0$ refers to the analogous dispersionless calculation, replacing $p^\epsilon$ by $p$, $f$ by $f_0(y)=\sqrt{2ry}$ and $U$ by zero. The constants $C_i$ stay fixed.

Write $D,E,\alpha,\Gamma_0$ for the inverse quantities of [focus.md, §1](focus.md) and put
$$
 \chi=E_{mm}(0,0)/2,\qquad m_2=-\chi\mu^2/(3\alpha),
 \qquad  m_b=m(-iY,t)=\mu\sqrt\rho+m_2\rho+O(\rho^{3/2}).
$$
Derivatives of $S,L,\beta$ with respect to the second label at the critical state are denoted by subscripts $m$ or $mm$. These functions use the actual law and $\beta(u)=1/(8S(u))$, and depend on the sum of the labels. For fixed $T>0$ the two transverse coefficients are
$$
 \begin{split}
 m^\epsilon-m_b&=\delta^{3/2}N_1+\delta^2N_2+o(\delta^2),\\
 N_1&=-\frac{rZ}{\mu\sqrt T},\qquad
 N_2^0=-\frac{m_2-2rS_m}{2s}Z,\qquad
 N_2=N_2^0+\frac{\beta}{2s}f''(y) .
 \end{split}                                                       \tag{Li3}
$$
These estimates are locally uniform in $(Z,T)$ with all fixed $Z$ derivatives. For the background omit the second term in $N_2$. To check the changes to [transverse.md](transverse.md), $d\rho/dm_b=E_b$ still gives $E_b=\alpha\mu\sqrt\rho-2\alpha m_2\rho+O(\rho^{3/2})$. Along the segment from the edge to $Z$ the estimates of (Fo3) give $E=E_b+O(\delta^{3/2})$ and $S=s+S_m\mu\sqrt\rho+O(\delta)$. Hence integration of $m_Z=-d/(2S E)$ gives the stated background coefficients.

For the other term follow the backward background minus path of (Lin7) as in (Tr3). The pressure in the minus equation is $-i\epsilon^2\partial_x(a_{xx}/(2a))$ where $a=\sqrt{u^\epsilon}$. The speed change term is $o(1)$ on bounded rescaled path segments of duration $d v$, since the speed change is $O(\delta)$ and $m^\epsilon_x=O(\delta^{-1/2})$ there by (Lin6). The pressure tends to $-\beta f'''(y+2sv)$ as before since $a_P=a_M=-1/(4D_a)$ and the product $aD_a$ tends to $s$. These arguments use (Lin6)–(Lin7) with the actual speeds as justified by [general.md](general.md). In particular the majorant $C\epsilon^2(d+d v)^{-5/2}$ for the source is unchanged. Integration in $v$ gives the extra term in (Li3). For $Z$ in a fixed compact subset and $A_1$ sufficiently large, (Tr2) also holds for this law,
$$
        |m^\epsilon-m_b-\delta^{3/2} N_1|
            \le C\delta^2(1+\sqrt\delta\,T^{-3/2})
                  \quad (A_1\delta\le T\le T_b),                   \tag{Li4}
$$
including spatial derivatives on slightly smaller sets. This follows directly by summing (Fo3) and (Lin7) as in §1 of [transverse.md](transverse.md).

## 2. A forced linear equation

On the compact sets used in §1, $R_\delta$ and $R_\delta^0$ are bounded, including each fixed spatial derivative. For $R_\delta^0$ use (Fo2). For $R_\delta$ first take $T\ge T_b$ bounded. The proof of (In1) in the form of [remainder.md, §§2,4](remainder.md) gives error $O(\delta^2)$ in supremum on this region. By (Fo2), each positive order left after subtracting the full plus wave is $O(\epsilon^{2j} h^{2-5j})=O(\delta^2)$ since $h\asymp\delta$ locally. The crossed term has that same bound. In the later range $A_1\delta\le T\le T_b$ use (Q4), (Q7), (Q8) in their form in [remainder.md, §3](remainder.md) and (Fi3). Here too $P_c=\delta P+\delta^{3/2} W+O(\delta^2)$. In both ranges we compare near strictly positive amplitude. The change to exact Madelung coordinates costs $O(\delta^2)$ by (W7) and the imaginary amplitude bounds $O(\epsilon/h)$ for the value and $O(\epsilon/h^3)$ for its derivative. Cauchy's formula gives the spatial derivatives on smaller compact subsets. This is the proof of (Se3) with the extra wave included.

Let $B_+$ be the plus speed in label coordinates, $a=\sqrt{u^\epsilon}$ and $J_\delta=H_\delta+m^\epsilon/\delta$. The exact equation from (Fo7) is
$$
 \begin{gathered}
  (H_\delta)_T+
      \frac{i(B_+(p^\epsilon,m^\epsilon)-B_+(0,m_b))}{\delta}
                         (H_\delta)_Z
       +\partial_Z\big[\beta(u^\epsilon)(J_\delta)_{ZZ}
                         +\delta\,\theta(u^\epsilon)(J_\delta)_Z^2\big]=0,\\
          \theta(u)=\frac{V''(u)}{32 V'(u)^2}.
 \end{gathered}                                                    \tag{Li5}
$$
In this formula $\theta$ is a scalar pressure coefficient, distinct from any energy metric. Indeed $(8a)^{-1}\partial_P(D_a^{-1})=\theta(a^2)$. Define
$$
       L_2=m_2 L_m+\tfrac12\mu^2 L_{mm},\qquad
       \beta_2=m_2\beta_m+\tfrac12\mu^2\beta_{mm},\qquad
       \theta_*=\theta(u_0).
$$
The limiting equation for $R_\delta$ at $T>0$ is
$$
 \begin{split}
 R_T+L(PR)_Z+\beta R_{ZZZ}={}&\mathcal G,\\
 \mathcal G={}&-L W W_Z-\mu\sqrt T\,L_m(PW)_Z+K N_1 W_Z\\
   &+\big[K N_2-\mu\sqrt T\,L_m N_1
                 -\tfrac12 L_m P^2-L_2 T P\big]P_Z\\
   &-\partial_Z\left[\beta (N_2)_{ZZ}
             +\mu\sqrt T\,\beta_m W_{ZZ}
             +(\beta_m P+\beta_2 T)P_{ZZ}+\theta_* P_Z^2\right].
 \end{split}                                                       \tag{Li6}
$$
In fact the speed multiplier in (Li5) expands as
$$
    L H_\delta+
     \sqrt\delta\,(\mu\sqrt T\,L_m H_\delta-K N_1)
     +\delta\big(L_2 T P+\tfrac12 L_m P^2+
                        \mu\sqrt T\,L_m N_1-KN_2\big)+o(\delta).
$$
This uses the speed derivatives $-iL,iK$ at the critical state and their derivatives in the sum of the labels. Also
$$
       \beta(u^\epsilon)=\beta+\sqrt\delta\,\mu\sqrt T\,\beta_m
                 +\delta(\beta_m P+\beta_2 T)+o(\delta).
$$
Since $(N_1)_{ZZ}=0$, the transverse term at the next order inside the pressure is $\beta(N_2)_{ZZ}$. In the quadratic pressure contribution only the leading derivative $P_Z$ enters. Thus subtraction at orders one and $\sqrt\delta$ by the equations for $P,W$ in (Fo5) and its proof, and division by $\delta$, give (Li6) for $R_\delta$ with extra locally uniform $o(1)$ on the right. This gives time equicontinuity, hence compactness and (Li6) for any subsequential limit by integration on compact intervals. Throughout we use convergence of spatial derivatives on slightly smaller sets. For the background use $P_0,W_0,N_2^0$ instead, dropping the entire pressure. Denote the resulting source by $\mathcal G_0$.

At the small-$T$ end the bound we need is
$$
          |(R_\delta)_T|\le C(1+T^{-1/2}+\sqrt\delta\,T^{-3/2}),
                    \qquad A_1\delta\le T\le T_b .                \tag{Li7}
$$
In the cancellation argument just given, use (Li4) in place of (Li3). The error after the order $\sqrt\delta$ transverse term in $m^\epsilon/\delta$ is therefore bounded with its fixed spatial derivatives by $C\delta(1+\sqrt\delta\,T^{-3/2})$, which stays bounded. Thus $\beta(u^\epsilon)$ after the first two terms has error $O(\delta)$, and $(J_\delta)_Z$ is bounded. The speed terms quadratic in $p^\epsilon,m^\epsilon-m_b$ are $O(\delta^2)$ before division by $\delta$. Also $O(\sqrt{\delta T})$ times the transverse increment $\delta^{3/2}N_1$ is $O(\delta^2)$. In the third-derivative terms the affine $N_1$ disappears as before. After the cancellations the term with $N_1$ against $W_Z$ now costs $O(T^{-1/2})$, using the boundedness of $U_Z$ through $T=0$. This accounts for the change from (Se6) and proves (Li7). The constant can be fixed independently of increasing the cutoff $A_1\delta$ at a fixed compact set.

## 3. Explicit dispersionless coefficient

The background comparison can be continued outside the far right region by using the analytic hodograph germ before taking the limit. Write $\varrho(p,m)=t_0-\mathsf t(p,m)$, $H=\sqrt\rho$ and $\mathfrak m(H)=m_b$, so $\varrho(0,\mathfrak m(H))=H^2$. The positive-real choice at small $H>0$ extends analytically through zero since $E_b=\alpha m_b+O(m_b^2)$. Define the germ
$$
 \Phi(p,H)=2r\,S(p,\mathfrak m(H))
       \left[D(p,\mathfrak m(H))
                  -\Gamma_0\big(\varrho(p,\mathfrak m(H))-H^2\big)\right].
$$
Use weights $1,1/2$ for $p,H$. Through degree two, (Fo4) gives
$$
 \Phi(p,H)=p+rL H^2+d_1Hp+d_2 H^3
           +e_0p^2+e_1H^2p+e_2 H^4+\text{higher degrees}.
$$
The $e_j$ here are defined by this Taylor expansion. In particular
$$
              e_0=\chi/\alpha-\Gamma_0/2+S_m/s
$$
by setting $H=0$, since symmetry gives $D_{pp}(0,0)=2\chi$.
With $Q=f_0(y)=P_0+rLT$, set
$$
 R_0=-\frac1Q\left[
      \tfrac12 W_0^2+\sqrt T(d_1P_0+d_2T)W_0
         +\tfrac13e_0P_0^3+\tfrac12e_1T P_0^2+e_2T^2P_0\right].
                                                                    \tag{Li8}
$$
This is the limit of $R_\delta^0$ for fixed positive $T$ on the incoming half-plane. Indeed, along the segment from the edge to a compact such $Z$, one has $p=O(\delta)$, $m_b=O(\sqrt\delta)$ and $m-m_b=O(\delta^{3/2})$. The derivative
$$
       \partial_m(D-\Gamma_0\varrho)
                  =\Gamma D+(\Gamma-\Gamma_0)E=O(\delta)
$$
also on replacing $m$ by any intervening label along the segment to $m_b$. This uses the inverse Taylor expansion $D=\alpha p+O((|p|+|m|)^2)$. Since $D=O(\delta)$, replacing $m$ by $m_b$ in the outside factor $S$ also costs $O(\delta^{5/2})$ in the product. Thus $2r S D=\Phi(p,\sqrt\rho)+O(\delta^{5/2})$ on the constant-time path. Multiply by $p_x$ and integrate as in (Fo4). Since $\int |p_x|\,|dx|\lesssim\delta$, we obtain
$$
        r d Z=\int_0^p \Phi(p',\sqrt\rho)\,dp'+O(\delta^{7/2}).
$$
Insert $p=\delta P_0+\delta^{3/2}W_0+\delta^2 R_\delta^0$. The terms through order $\delta^{5/2}$ cancel by the leading quadratic and (Fo4). At order $\delta^3$ the multiplier of $R_\delta^0$ is $Q$, and the other terms are exactly the bracket of (Li8). This proves the claimed convergence, locally uniform on $T>0$.

It follows from §2 that
$$
          (R_0)_T+L(P_0R_0)_Z=\mathcal G_0 .                      \tag{Li9}
$$
This first holds on the far right and extends by holomorphy in $Z$ wherever $y$ avoids the nonpositive real axis. On the sectors of (Ve2) put $l=(T^2+|Z|)^{1/2}\asymp|\sqrt y|$. From (Li8),
$$
               |\partial_T^j\partial_Z^kR_0|\lesssim l^{2-j-2k}
                         \quad(j=0,1).
$$
Indeed $W_0/\sqrt T$ is a sum of homogeneous algebraic terms of degree one, using degrees one for $T$ and two for $Z$. In (Li8) the factors of $\sqrt T$ occur only in pairs, so the differentiated bound is uniform down to $T=0$.

## 4. A convergent formula on the full half-plane

Fix $a>p_{\rm pole}/\kappa$ and take $b>0$ with $a+b>1$. On $\operatorname{Re}Z>a$ define
$$
 \begin{split}
 R^\flat(Z,T)&=3R_0(Z+b,T)-3R_0(Z+2b,T)+R_0(Z+3b,T),\\
 \mathcal J&=\mathcal G-
   \big(\partial_T R^\flat+L(P R^\flat)_Z+\beta\partial_Z^3R^\flat\big).
 \end{split}
$$
The three fixed shifts keep $R^\flat$ away from the cuts and cancel two spatial Taylor terms. For $l=(T^2+|Z|)^{1/2}$ sufficiently large, $y$ is in a sector of (Ve2) including all the shifted arguments. Hence $R^\flat-R_0=O(l^{-4})$ with cost $l^{-2}$ per spatial derivative and $l^{-1}$ for one time derivative.

For $T>0$ we claim
$$
 \begin{split}
 |\mathcal J|&\le C_a\big((1+l)^{-4}+T^{-1/2}(1+l)^{-7/2}\big),\\
 \|\mathcal J(T)\|_{\rm vert}
     &\le C_a\big((1+T)^{-3}+T^{-1/2}(1+T)^{-5/2}\big).
 \end{split}                                                       \tag{Li10}
$$
Here and below the vertical norm is the supremum of the $L^2(d\operatorname{Im} Z)$ norms on lines in this half-plane, and constants may also depend on $b$.
On bounded sets the only singular factor in $\mathcal G$ as $T\downarrow0$ is $T^{-1/2}$ in $N_1$. For large $l$ use (Li9) to subtract $\mathcal G_0$. With each $Z$ derivative costing $l^{-2}$ we have
$$
   P=O(l),\quad P-P_0=O(l^{-4}),\quad
   W=O(l^{3/2}),\quad W-W_0=O(l^{-7/2}),\quad
   N_2-N_2^0=O(l^{-3}).
$$
These follow from (Ve1) and the large-argument estimates for $f$. In the first line of products in (Li6) each difference costs $O(l^{-4})$ except $K N_1(W-W_0)_Z$, which costs $O(T^{-1/2}l^{-7/2})$. In the next bracket the differences multiply $O(l^{-1})$ and cost $O(l^{-3})$ before that factor. The bracket itself costs $O(l^2)$ and $P_Z-(P_0)_Z=O(l^{-6})$. In the final pressure term $N_2^0$ drops out by affinity, and every differentiated product is $O(l^{-4})$ or smaller. Finally $\partial_Z((P-P_0)R_0)$ and $\partial_Z^3 R_0$ cost $O(l^{-4})$, and replacing $R_0$ by $R^\flat$ in the operator costs $O(l^{-5})$. This proves the first bound of (Li10). Integrating its square on a line gives the second.

Use $P_n=P/(1+P/n)$ and the Airy multiplier $\mathcal K_v$ on vertical lines of [linear.md, §5](linear.md). For sufficiently large integers $n$, $0\le T\le n$, put
$$
 \begin{split}
 D_{n,0}(T)&=-\int_T^n\mathcal K_{v-T}\mathcal J(\cdot,v)\,dv,\\
 D_{n,j+1}(T)&=L\int_T^n
        \partial_Z\mathcal K_{v-T}(P_n(\cdot,v)D_{n,j}(v))\,dv,\\
 R(Z,T)&= R^\flat(Z,T)+\lim_{n\to\infty}
                              \sum_{j=0}^\infty D_{n,j}(Z,T).
 \end{split}                                                       \tag{Li11}
$$
We verify convergence and identification. The integral of the vertical norm in (Li10) is finite on each bounded time interval. Thus the first term has bounded vertical norm even at zero. For fixed $n$, iteration of the kernel bound $C_n(v-T)^{-1/3}$ in (Lin10) gives uniform summability of the vertical norms on $[0,n]$. On each inner line the sum $D_n$ solves the linear equation with coefficient $P_n$, dispersion $\beta$, source $\mathcal J$ and zero terminal value. This follows exactly as after (Lin11), using the equation for $T>0$ and extending the integrals to $T=0$ by (Li10). In particular the same energy estimate gives
$$
     \|D_n(T)\|_{\rm vert}\lesssim_a
         \int_T^n\frac{1+v}{1+T}\|\mathcal J(v)\|_{\rm vert}\,dv
              \lesssim_a (1+T)^{-2}.                              \tag{Li12}
$$
This time the majorant for the derivative on fixed inner compact sets is $C(1+T^{-1/2})$ near zero by the equation and Cauchy estimates. It gives equicontinuity through zero. Every sequence thus admits a locally uniformly converging subsequence, with all fixed spatial derivatives. Each limit satisfies the equation for $T>0$ with $P$ and has (Li12) on the half-plane.

For uniqueness, a difference satisfies the homogeneous equation of §4 of [second.md](second.md) with the line bound of (Se10) on each $T\ge T_1>0$. Its proof uses only the bound $C_{T_1}T^{-2}$ uniformly on far right lines, and (K6) for the actual leading profile with its actual $L,\beta$. In particular the rectangular cutoff in that proof applies without spatial decay of the line norm as the line tends to the right. Thus the difference is zero. This proves convergence in (Li11), and shows that $R$ solves (Li6) with
$$
   \sup_{R'\ge R_*}
   \|(R-R_0)(R'+i\,\cdot,T)\|_2
                      \le C_{T_1} T^{-2}\qquad(T\ge T_1>0) .        \tag{Li13}
$$
Indeed $R^\flat-R_0$ has line norm $O((1+T)^{-3})$ for large $R_*$ by §3. Uniqueness under (Li13) also proves independence of $b$ and consistency as $a$ decreases towards the boundary of holomorphy. Continuity fixes the value at zero.

## 5. Identification of the incoming limit

Let $\widetilde R$ be a subsequential limit from §2. To identify it with (Li11), we verify (Li13) for this limit. Fix $T_1>0$. Use the estimates of [remainder.md, §§2,4](remainder.md) and [ingress.md, §4](ingress.md) ending at $\rho=T_1\delta$. As in the proof of (Se10), the exact and trial Grenier fields differ in physical line norm with four derivatives weighted by $\ell^2=\rho^2+R_{\rm strip}d$ by at most
$$
          C_{T_1}\rho^3(\epsilon\rho^{-5/2})^n,\qquad
                   n=2N+2\ge4 .
$$
Here $R_{\rm strip}$ is fixed. For any fixed $T\ge T_1$ and line $Z=R'+i v$, $R'$ sufficiently large, this holds at $\rho=\delta T$ for sufficiently small $\delta$. First work on a fixed finite segment $|v|\le M$. Passing to the line variable $v$ and dividing the field by $\delta^2$ costs $\delta^{-3}$, giving the bound $C_{T_1}T^{3-5n/2}$. The change to the exact observable label preserves the estimate. Indeed the formula (W7) and the label change have uniformly bounded derivatives as functions of the three fields and their first spatial derivatives multiplied by $\epsilon$, on fixed neighborhoods of the positive critical state with bounded derivative inputs. The fields on each fixed segment are in these neighborhoods for sufficiently small $\delta$. Also $\epsilon/\ell^2$ is bounded, so the estimate after conversion has a constant independent of $T,R',M$.

In the trial Grenier plus label, subtract the background and the difference of the two waves in (Li2) and its dispersionless version. The terms left are
$$
          \sum_{j=1}^N\epsilon^{2j}(p_j-A_j^+)
                 +\frac{\beta\epsilon^2}{2s}\partial_x^2J_- ,
$$
using (In3)–(In4) with (Fo1). By (Fo2), (Ve8) and the wave bounds,
these cost $C h^2(\epsilon h^{-5/2})^{2j}$ for each summand and $C h^2(\epsilon h^{-5/2})^n$ for the last term. The trial conversion itself costs $O(\epsilon^2 h^{-3})$ by (W7).
Here $h^2=\delta^2(T^2+R'+|v|)$ as in §4 of [second.md](second.md). Thus after division by $\delta^2$ all these terms are bounded by $C(T^2+R'+|v|)^{-3/2}$ with line norm $O(T^{-2})$. Take the limit on each finite segment using (Li8), and then exhaust the vertical line. This proves (Li13) for $\widetilde R$ with constants allowed to depend on $T_1$. The homogeneous uniqueness argument gives
$$
      R_\delta\ \longrightarrow\ R
            \quad\text{locally uniformly on } T>0,\quad
                                    \operatorname{Re}Z>R_1.        \tag{Li14}
$$

## 6. Matching to the observation plane

Return to $z=sA-iX$, $w=sA+iX$ and set
$$
       Q_\delta=\delta^{-2}
                  \big(p^\epsilon-\delta f(z)-\delta^{3/2}U(z,0)\big).
$$
By (Re8) and its first derivatives these functions are locally bounded and equicontinuous in the real observations. The calculation before (Re9) shows that each subsequential limit $Q$ satisfies
$$
   2s\partial_{\bar z}Q=K f(w) f'(z)-L f(w) f'(w)
$$
in distributions, using $\beta f'''(w)+L f(w)f'(w)=rL$. Therefore
$$
            Q=G_0(z)-\frac{L}{4s} f(w)^2+
                                      \frac{K}{2s} f'(z)I(w)        \tag{Li15}
$$
for some holomorphic $G_0$ on the observation half-plane. As in §5 of [second.md](second.md), this formula gives convergence along the same subsequence at each fixed sufficiently large $A$ for complex $X$ in $|\operatorname{Im}X|<sA-R_1$. Indeed the proof of (Re8) using (Q4) and (Fi3) at that fixed slice gives the local boundedness there, since $U$ is regular on the relevant compact sets and $\rho/d=A$ is fixed. Holomorphic compactness and the identity on the real axis determine every limit on that strip.

Take a fixed real $z>R_1$ and let $A$ be arbitrarily large but fixed, with $X=i(z-sA)$, $w=2sA-z$. Since $Y'=-s-Km_b+O(m_b^2)$, one has
$$
      T=\delta A,\qquad
      Z=z+\tfrac23 K\mu\delta A^{3/2}+O_A(\delta^2).
$$
Integrate (Li7) at fixed $Z$ from $\delta A$ up to any sufficiently small fixed $T'>0$. This costs at most $C_z(\sqrt{T'}+A^{-1/2})$, with a constant independent of subsequent increases of $A$ since a fixed compact neighborhood of $z$ suffices for all sufficiently small $\delta$. Apply (Li14) at $T'$ and then continuity at zero to obtain
$$
       \limsup_{\delta\downarrow0}
         |R_\delta(Z,\delta A)-R(z,0)|\le C_z A^{-1/2}.
$$
In (Li2) the contribution of
$\delta^{-1/2}(U(Z,\delta A)-U(z,0))$ tends to zero by the bounded derivatives of $U$. The remaining terms therefore give
$$
 Q=R(z,0)-rLA+
       \left(\tfrac23 K\mu A^{3/2}-d_1\sqrt A\,z\right)f'(z)
                           +O_z(A^{-1/2}).
$$
On the other hand $I(w)=\tfrac23\sqrt{2r}\,w^{3/2}+O(w^{-1})$ and $f(w)^2=2rw+O(w^{-3/2})$ as $w\to+\infty$. Substitution in (Li15) gives the same expression with $G_0(z)+rL z/(2s)$ in place of $R(z,0)$, since $d_1=K\mu/(2s)$. Letting $A$ tend to infinity gives $G_0(z)=R(z,0)-rL z/(2s)$ first for each such real $z$ and thus everywhere by holomorphy. All subsequential limits agree. Finally use the quadratic observable expansion in [remainder.md, §5](remainder.md). The terms containing $f(w)^2$ cancel and the result is (Li1).

For the derivative statement, (Re8) bounds the second $X$ derivative of $Q_\delta$ on slightly larger compact windows. Hence the first $X$ derivatives converge locally uniformly by a difference quotient with uniform remainder. The displayed equation for $2s\partial_{\bar z}Q_\delta$ before (Re9) gives convergence of the $A$ derivatives as well, since $2s\partial_{\bar z}=\partial_A-is\partial_X$. The first derivative bounds in (Re8) then give the same conclusion for the quadratic observable expansion.
