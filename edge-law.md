# The universal corrections at the real pole

Let $p=p_{\rm pole}$ in [pole.md](pole.md). We estimate the limiting functions $\mathcal H,\mathcal D$ of (Lin13), (No1) as their argument tends to $p$. In particular these bounds remove restrictions on the choice of compact interval in two conclusions of [crossover.md](crossover.md). All small-dispersion limits for the physical equation still refer to **fixed compact sets** in the open half-plane. No estimate here transfers the physical expansion uniformly to a moving neighborhood of the pole.

We prove the following extension. At any fixed $\tau\ge0$ both functions continue in their original spatial argument $y$ to $\operatorname{Re}y>p$, even though (Lin13) and (No1) only require them on $\operatorname{Re}y>p+6\tau^2$. For any finite $M>0$, any integer $j\ge0$ and $0<t\le1$, uniformly for $0\le\tau\le M$,
$$
 \begin{split}
 \sup_{\operatorname{Re} y=p+t}|\partial_y^j\mathcal H(y,\tau)|
                         &\le C_{M,j} t^{-3-j},\\
 \sup_{\operatorname{Re} y=p+t}|\partial_y^j\mathcal D(y,\tau)|
                         &\le C_{M,j} t^{-4-j}.
 \end{split}                                                       \tag{Ed1}
$$
The extended vertical lines have inverse Fourier representations with nonnegative integrable densities. We use a comparison on frequency intervals of width one. The leading convolution for $\mathcal H$ is critical at degree two, requiring a lower-order adjustment to the comparison function.

## 1. Removing the exponential of the pole

The density of (Pos2) satisfies, for some $\eta>0$,
$$
  e^{-pv}\rho(v)=v+O(e^{-\eta v})\quad(v\ge1),\qquad
                   0<\rho(v)\lesssim v^{-3/2}\quad(0<v\le1).
                                                                    \tag{Ed2}
$$
The second bound was proved there. For the first one, there is a positive gap to the real parts of all other poles. Indeed bounded real parts and unbounded imaginary parts are in the asymptotic sectors about the positive ray, and the remaining compact part uses discreteness and [pole.md](pole.md) including its disc and sector argument on $\operatorname{Re} y=p$. Thus
$$
      -\Omega'''(y)-24(y-p)^{-5}
$$
is holomorphic on $\operatorname{Re} y\ge p-\eta$ for a sufficiently small $\eta$, by the Laurent expansion. It is $O(|y|^{-5/2})$ at infinity there with real part bounded, by differentiated sector estimates. Its inverse Laplace integral on a positive vertical line gives $v^3\rho(v)-v^4 e^{pv}$ by (Pos2). Move that line to $p-\eta$, using absolute integrability and the horizontal decay, to prove (Ed2).

Fix $a>p$ and a vertical line $\operatorname{Re}Z=R>a$, with $Z=y-6\tau^2$. As in [positive.md](positive.md) and [alternation.md](alternation.md), apply the bounded-coefficient constructions of (Pos7) and (Al3)–(Al4), with terminal time $n$ and density cutoff $1/n$. Use $d_n(s,\tau)$ for the nonnegative Fourier transform divided by $2\pi$ on frequency $-s$, extended by zero to $s<0$, for either approximation. Let
$$
 m(\tau)=\min(\tau^2,M^2),\qquad
 \phi_n(s,\tau)=e^{(R-p+6m(\tau))s}d_n(s,\tau),\qquad
 k(v,\tau)=12\rho(v)e^{-(p+6(\tau^2-m(\tau)))v}.
$$
Each finite frequency interval is a closed system as in §3 of [positive.md](positive.md), so the change of weight is legitimate there. In backward time $u=n-\tau$ its equation is
$$
 \partial_u\phi_n=
  -[s^3+s(b_n+6m'(\tau))]\phi_n
   +s\int_{1/n}^\infty k(v,\tau)\phi_n(s-v,\tau)\,dv+G .
                                                                    \tag{Ed3}
$$
Here $b_n=B(a,\tau)+\int_{1/n}^\infty k(v,\tau)e^{-(a-p+6m(\tau))v}\,dv$ as in (Pos7). For the first profile the source is
$$
      G_H(s,\tau)=\sqrt\tau\,s^3 \rho(s)e^{-(p+6(\tau^2-m(\tau)))s}.
$$
For the second, writing $\phi_H$ for the similarly weighted density of the **limiting first profile**, the source from (Al1) is
$$
      G_D(s,\tau)=\sqrt\tau\,s^3\phi_H(s,\tau)
                        +6s(\phi_H*\phi_H)(s,\tau).
$$
Indeed $12\mathcal H\mathcal H_y=6\partial_y(\mathcal H^2)$ and the exponential weight is multiplicative in convolution. These equations are used first on $s\le S$ for each finite $S$ and hold almost everywhere in time, which suffices at the corner of $m$.

## 2. A comparison on unit frequency intervals

Define $F_n(s,\tau)=\int_{s-1}^s\phi_n(r,\tau)\,dr$, with the same convention $F_n=0$ on negative arguments. Put $\overline G(s,\tau)=\int_{s-1}^s G(r,\tau)\,dr$. For $s\ge2$,
$$
 \begin{split}
 \partial_u F_n(s)\le{}&
     [-(s-1)^3+C s]F_n(s)+\overline G(s)\\
    &+s\int_{1/n}^1 k(v,\tau)[F_n(s-v)-F_n(s)]\,dv\\
    &+s\int_1^s k(v,\tau) F_n(s-v)\,dv .
 \end{split}                                                       \tag{Ed4}
$$
All constants here are independent of $n,s,\tau$. Indeed $m'\ge0$, $B(a,\tau)$ is bounded, and
$\int_0^1 k(v,\tau)|1-e^{-(a-p+6m(\tau))v}|\,dv$ is bounded by (Ed2). For $0<v<1$ the remaining diagonal and integral parts on this range use
$$
 \int_{s-1}^s (r-s)[\phi_n(r-v)-\phi_n(r)]\,dr
                           \le v F_n(s).
$$
To check it, shift the integration variable in the first term. The part left of $s-1$ is nonpositive, the coefficient on the overlap is $v$, and on $[s-v,s]$ the sole remaining coefficient $s-r$ is at most $v$. Since $\int_0^1 v k(v,\tau)\,dv$ is uniformly bounded, this gives the first two lines of (Ed4). The large-$v$ part follows by dropping its nonpositive diagonal and using $r\le s$. This argument avoids an error proportional to the divergent integral of $k$ at zero.

Use nondecreasing weights on $s\ge0$,
$$
      W_H(s)=\max\{1,s^2-s^{3/2}\},\qquad W_D(s)=(1+s)^3 .
$$
For either weight $W$, put
$$
       \mathcal B W= [-(s-1)^3+C s]W(s)
                       +s\int_1^s k(v,\tau)W(s-v)\,dv .
$$
Uniformly for large $s$,
$$
 \mathcal B W_H\le -\tfrac{13}{35}s^{9/2}+O(s^4),\qquad
 \mathcal B W_D\le -\tfrac25s^6+O(s^5).                             \tag{Ed5}
$$
In fact $k(v,\tau)\le12v+C e^{-\eta v}$ on this range. Use $W_H(x)=x^2-x^{3/2}+O(1)$ and $W_D(x)=x^3+O((1+x)^2)$. In the leading convolution
$$
           12s\int_0^s v(s-v)^m\,dv
                  =\frac{12s^{m+3}}{(m+1)(m+2)} .
$$
The multiplier is one for $m=2$, $48/35$ for $m=3/2$, and $3/5$ for $m=3$. This proves (Ed5).

For the first equation $\overline G_H(s,\tau)\le C(1+\tau)^{-1}s^4$ when $s\ge2$, by (Ed2) and the large-time exponential. On any fixed interval $0\le s\le S_0$, (Pos6) and Cauchy–Schwarz give $F_n(s,\tau)\le C_{S_0}(1+\tau)^{-5/2}$, since the finite-interval weight is bounded. We now have the global comparison
$$
              F_n(s,\tau)\le C_H(1+\tau)^{-1}W_H(s).
$$
Indeed choose $S_0$ sufficiently large by (Ed5), then $C_H$ large enough to dominate the forcing and the known values on $s\le S_0$. The proposed bound has nonnegative backward derivative and the small-$v$ term of (Ed4) on it is nonpositive. It dominates the zero initial data at $u=0$. On $S_0\le s\le S$ for any finite $S$ apply the diagonal integrating factor to the difference inequality. The off-diagonal kernels are nonnegative and have bounded total norm for each fixed $n,S$. The supremum of the positive part is therefore bounded by a constant times its own backward-time integral and vanishes by Gronwall. The functions $F_n$ are continuous in $s$, absolutely continuous in time on bounded intervals by the $L^2$ equation (Ed3), so this argument applies to all endpoints. Let $S$ increase and pass to the limit by the weak line convergence of [alternation.md, §2](alternation.md), testing on each weighted unit interval. This proves
$$
           \int_{s-1}^s\phi_H(r,\tau)\,dr
                       \le C_H(1+\tau)^{-1}W_H(s).                \tag{Ed6}
$$

For the second profile the mass of $\phi_H*\phi_H$ on $[s-1,s]$ is bounded by $C(1+\tau)^{-2}(1+s)^5$. Indeed restrict the first variable to successive unit intervals on $[0,s]$. The second then ranges in an interval of length at most two and both masses use (Ed6). Thus $\overline G_D(s,\tau)\le C s^6$ for $s\ge2$, including the first term by $\sqrt\tau/(1+\tau)\le1$. The line estimate preceding (Al4) gives the low-frequency bound on each finite interval. The identical comparison using the second inequality of (Ed5) now yields
$$
           \int_{s-1}^s\phi_D(r,\tau)\,dr\le C_D W_D(s),           \tag{Ed7}
$$
where $\phi_D$ is the weighted density of the limiting second profile.

For $0\le\tau\le M$ Fourier inversion on the original line reads
$$
             \mathcal F(y,\tau)=
                \int_0^\infty e^{-(y-p)s}\phi_F(s,\tau)\,ds,
                 \qquad (\mathcal F,F)=(\mathcal H,H),(\mathcal D,D).
                                                                    \tag{Ed8}
$$
By (Ed6)–(Ed7) it continues to $\operatorname{Re}y>p$, absolutely and locally uniformly with all spatial derivatives. Summing the differentiated bound on successive unit intervals gives (Ed1). On each finite frequency interval the weighted density is weakly continuous in $L^2$. To see this, the original line functions are locally uniformly continuous with uniform line norm bounds, so one may approximate an arbitrary test function in $L^2$ by compactly supported ones and then use Plancherel. The weights on a finite interval vary continuously in supremum norm. The uniformly small tails on inner half-planes and weak continuity on the finite intervals imply joint continuity of (Ed8) and its spatial derivatives. The original equations then hold throughout the extension by integrating first in time at $\operatorname{Re}y>p+6M^2$ and using holomorphic uniqueness for the time integral. On the new lines we only need the $L^1$ densities following from (Ed6)–(Ed8). These nonnegative densities have positive mass by (Al2), so all the strict sign and vertical maximum statements of (Al2) hold on this extension as well.

## 3. Corrected discrepancies for fixed laws

We strengthen [crossover.md, §4](crossover.md). Keep the general analytic law fixed as there. Take the amplitude sufficiently small and the curve sufficiently close to the identity in (Gm1), with the width fixed. Then **one choice of this neighborhood works on the whole real axis $\xi>p$ for the limiting coefficient** in (Li1). Its imaginary part is strictly increasing with strictly positive derivative, with exactly one real zero, strictly between $p$ and zero. The same holds for any normalized analytic laws and curves sufficiently close to the unit cubic data in the topology used for (Cr1).

Indeed use the normalization to the unit pulse of §4 there, which only changes the coefficient by a positive factor. In those units write $h=-\Omega$, $J=\xi h-2h^3-(h')^2/2$ as in [real.md](real.md). The real-axis coefficient of (Li1) satisfies
$$
   \frac{280s}{36ic^2}\mathcal E(\xi/\kappa,\xi/\kappa)
       =d_1 h^2+d_2 h'J+d_3\xi+d_4\mathcal D(\xi,0).              \tag{Ed9}
$$
In this formula $d_j$ are scalar parameters. By (No2)–(No3) they are continuous in the critical data, with $d_4=280s g^2/(6c\nu_*)$ in that notation. By (Se2) their values at the unit cubic pulse are $(37,-36,85/2,0)$. Here we used $f=6ch$, $I=6cJ/\kappa$ and $rz=3c^2\xi$.

The derivatives of all four functions on the right of (Ed9) are bounded by $C(1+(\xi-p)^{-5})$ by (Ed1), (Al2), the Laurent series at $p$ and the differentiated asymptotics at positive infinity. By (Ax3) the derivative of their limiting combination $F_0$ is bounded **below** by a positive constant times that same weight. Near the pole use (Ax4), and beyond it use §3 of [real.md](real.md). The strict lower bound with a smaller constant persists in a fixed neighborhood. The value at zero stays positive by (Se13), and the lower derivative bound forces divergence to negative infinity at $p$. This proves the assertion. Consequently once the data are fixed in the stated neighborhood, the conclusions about the actual corrected discrepancy in §4 of [crossover.md](crossover.md) apply on each compact interval containing the new zero in its interior, including local uniqueness in two dimensions. Smallness of $\epsilon$ can depend on that interval. On any fixed compact interval avoiding that zero the corrected discrepancy has exact order $\epsilon^{4/5}$ in modulus, by (Li1).

## 4. Positive transition ratios can give three agreement points

This section uses [(Pl1) and §3 of pole-next.md](pole-next.md), which use only §§1–2 above from this note. We describe the real zeros for **positive** ratios $\lambda$ in [(Cr2)](crossover.md). Write
$$
     F_*(\xi)=\frac{36 c_0^2}{280s_0} F_0(\xi),\qquad
     H_0(\xi)=\mathcal H(\xi,0),\qquad x_*=\xi_*(0).
$$
Here $F_*$ is restricted to the real axis, and $F_0$ is from (Ax3) with $\eta=0$.

* For each $\lambda>0$ the limiting discrepancy has at least one sign-changing real zero after division by $i$. There is exactly one real zero for sufficiently small positive ratios, and also for sufficiently large ratios.
* Outside a finite set of positive ratios the number of real zeros is finite and odd, all of them simple. On some nonempty open interval of ratios there are **at least three** simple real zeros.
* For each such nonexceptional ratio and any $b/\epsilon^{1/5}\to\lambda$, the same number of real agreement points holds for the exact discrepancy on every fixed compact subinterval of $(p,\infty)$ containing all those limiting zeros in its interior, for all sufficiently small $\epsilon$. Every point is locally unique also in the observation plane. Its time has the formula following (Cr4) with the corresponding limiting zero.

Indeed the zeros of $F_*+\lambda C_* H_0$ are all in $(p,x_*)$ by (Ax3) and (Al2). They solve
$$
       Q(\xi)=\lambda,\qquad
       Q(\xi)=-\frac{F_*(\xi)}{C_* H_0(\xi)}>0
                       \quad (p<\xi<x_*).                         \tag{Ed10}
$$
This real analytic function extends through $x_*$ with value zero and strictly negative derivative. At the other end (Pl1) and the Laurent expansion yield, for $t=\xi-p\downarrow0$,
$$
      Q(p+t)\sim B_* t^{-1},\qquad
      Q'(p+t)\sim-B_* t^{-2},\qquad
      B_*=\frac{35\cdot36 c_0^2}{280s_0 C_* A}>0,                 \tag{Ed11}
$$
where $A$ is the constant in (Pl1). It follows that $Q'$ has only finitely many zeros, all in a compact subinterval. Take their images under $Q$ as the exceptional set. Monotonicity near each endpoint, continuity and the signs show the first assertion. Every nonexceptional level has only transversal crossings and their number is odd. At any positive level, including exceptional ones, at least one crossing changes sign.

The key to multiplicity is that $Q'$ is **positive** somewhere. At $x_1=p+9/10$ the sign test of [check_real.py](check_real.py) gives
$$
       F_0(x_1)<-40,\qquad F_0'(x_1)<15,\qquad
                                \Omega(p+1)>4/5 .                \tag{Ed12}
$$
These are evaluations of the three scaled Laurent sums of [real.md, §2](real.md) at the singletons $t=9/10,1$, with the same error enclosures. In particular $x_1<x_*$. On $[x_1,p+1]$ one has $\Omega>4/5$ by (Pos2). From §3 of [pole-next.md](pole-next.md),
$H_0''\ge12\Omega H_0\ge9H_0$ there. Since $H_0'<0$, integration and convexity give
$$
       -H_0'(x_1)\ge0.9 H_0(p+1)
             \ge0.9\big(H_0(x_1)+0.1 H_0'(x_1)\big).
$$
Hence $-H_0'/H_0\ge0.9/1.09>15/40>F_0'/(-F_0)$ at $x_1$. This proves $Q'(x_1)>0$. Each level in the image of a sufficiently small increasing interval about that point is also attained to the left and to the right by the endpoint limits. Removing the finite exceptional set leaves a nonempty open subinterval, proving the multiplicity claim. This argument gives a lower bound of three and does not specify the maximal number.

Finally the real $C^1$ convergence of (Cr2) stabilizes all simple crossings on a fixed compact interval, with the complement of small crossing neighborhoods bounded away from zero. The exact discrepancy on this axis is purely imaginary by reflection. At each simple crossing the limiting antiholomorphic derivative vanishes by (Op2) and holomorphy of $\mathcal H$. Apply the segment argument of [real.md, §4](real.md) in disjoint fixed discs to obtain the local two-dimensional uniqueness. For an exceptional ratio the same convergence in value gives at least one actual zero near each sign-changing limiting zero, with no assertion of uniqueness.

## 5. Splitting into a mirror pair of off-center points

There is a specific change between real and nonreal agreement points. The function $Q$ of (Ed10) has a unique critical point $x_R$ in $(p+0.9,x_*)$. This point is a nondegenerate maximum on that interval. Let $\lambda_R=Q(x_R)$. For every fixed $\lambda$ sufficiently close to $\lambda_R$ on either side, the limiting discrepancy of (Cr2) has exactly two zeros in a small fixed neighborhood of $x_R$ in the complex $\xi$ plane. For $\lambda<\lambda_R$ these are both real, and for $\lambda>\lambda_R$ they are a conjugate pair off the real axis. The same description holds for the **exact** discrepancy whenever $b/\epsilon^{1/5}\to\lambda$ and $\epsilon$ is sufficiently small depending on the limiting ratio. For each of these ratios there is also a real agreement point to the left of $p+0.9$ in the limiting coordinate.

### 5.1 Curvature tests

Write $\xi=x+i v$ in this section only, with $x$ the real part of the scaled argument. Multiply the limit in (Cr2) by $280s_0/(36ic_0^2)$ and denote it by $G(x,v,\lambda)$. By (Se2), with $\mathcal C=280s_0 C_* /(36c_0^2)>0$,
$$
 G= 2h(\xi)^2-h'(\xi)J(\xi)+\tfrac{85}{2}\xi
          +35\big(h(\xi)h(\bar\xi)-h'(\xi)J(\bar\xi)\big)
                        +\lambda\mathcal C\,\mathcal H(\xi,0).
$$
This is real analytic in the real variables, with $G(x,-v,\lambda)=\overline{G(x,v,\lambda)}$. Its restriction to the axis is $F(x)+\lambda\mathcal C H_0(x)$, with $F=F_0$ of (Ax3). Set $D=(h')^2-h h''$ on the axis. Since
$\partial_{\bar\xi}G=35(h(\xi)h'(\bar\xi)-h'(\xi)h(\bar\xi))$,
on $v=0$ we have
$$
     G_v=iG_x,\qquad G_{xv}=iG_{xx},\qquad G_{vv}=140 D-G_{xx}.
                                                                    \tag{Ed13}
$$
For the last identity differentiate in $v$, using $\partial_{\bar\xi}=(\partial_x+i\partial_v)/2$.

At any critical point of $Q$ on $(p+0.9,x_*)$, take $\lambda=Q(x)$ so that $G=G_x=0$. Then
$$
   G_{xx}=F''+(-F)\frac{H_0''}{H_0}
       \ge F''+(-F)\max\left\{-12h,\left(\frac{F'}{-F}\right)^2\right\}.
$$
Indeed $H_0''\ge12\Omega H_0$ as above, and $H_0''H_0\ge(H_0')^2$ by Cauchy–Schwarz in the positive Laplace representation (Ed8). Also $H_0'/H_0=F'/F$ at a critical point. The following interval inequalities on $p+0.9\le x\le p+2.344$ are sufficient. Put $B_F=(F')^2-F F''$. Then
$$
      \max\{B_F,F''+12h F\}>0,\qquad
                  B_F+140 F D>0 .                                 \tag{Ed14}
$$
They give $G_{xx}>0$, $G_{vv}<0$ by $F<0$, (Ed13) and the displayed bound. In particular $Q''(x)=-G_{xx}/(\mathcal C H_0)<0$. Since $Q'$ is positive at $p+0.9$ and negative at $x_*$, this proves existence and uniqueness of $x_R$.

For verification, the final test of [check_real.py](check_real.py) encloses (Ed14) on consecutive intervals of width $1/1000$ in $t=x-p$. Use $h''=x-6h^2$, $h'''=1-12hh'$ and
$$
                F''=38(h')^2+2h h''-36 h''' J.
$$
From $0.9$ to $1.3$ the script evaluates the same scaled Laurent sums as for (Ax4), multiplying by the powers of $1/t$ enclosed by taking reciprocals at the endpoints. From $1.3$ to $2.344$ it uses the Taylor inclusions in §3 of [real.md](real.md) with the full interval $[0,1/1000]$ in place of the step to enclose values throughout each step, then the original point step for the update. The right end is beyond $x_*$ by the positive sign test at step 1043. Run the same script as for (Ax1).

### 5.2 Local form of the zeros

Put $r_v=v^2$. By symmetry there are real analytic functions $U_1,U_2$ near $(x_R,0,\lambda_R)$ such that
$$
      G(x,v,\lambda)=U_1(x,r_v,\lambda)+i v U_2(x,r_v,\lambda).
$$
They extend to signed $r_v$ by the even power series. At $r_v=0$ we have $U_1=G(x,0,\lambda)$ and $U_2=G_x(x,0,\lambda)$ by (Ed13). Both vanish at the critical triple, with derivatives there
$$
       (U_1)_x=0,\qquad (U_1)_{r_v}=G_{vv}/2<0,\qquad
       (U_1)_\lambda=\mathcal C H_0>0,\qquad (U_2)_x=G_{xx}>0 .
$$
Thus the simultaneous equations $U_1=U_2=0$ determine unique analytic $x(\lambda),r_v(\lambda)$ locally, with $r_v'(\lambda_R)=-2\mathcal C H_0/G_{vv}>0$. Off the axis, these are exactly the two equations to be solved. They give a conjugate pair for $\lambda>\lambda_R$ and no off-axis solution for $\lambda<\lambda_R$ nearby. On the axis the nondegenerate maximum of $Q$ gives the opposite count of two and zero. All these zeros for the strict inequalities are simple as two-dimensional zeros. For the pair off the axis the determinant is $2v^2$ times the nonzero determinant of the $(U_1,U_2)$ system in $(x,r_v)$. On the axis use (Ed13). Since $\lambda_R>Q(p+0.9)$, the additional real sign change on the left follows from (Ed11) for both ranges of nearby ratios.

For the transfer to the true discrepancy use the real $C^1$ convergence of (Cr2) on a small closed disc about $x_R$. Choose the disc within the local representations above and the ratios sufficiently close to $\lambda_R$ that the two limiting zeros lie strictly inside, with no others there or on the boundary. For each fixed limiting ratio take small disjoint closed discs about the two simple zeros. The compact remainder has a positive minimum modulus. Near a simple zero let $J_*$ be the corresponding invertible real derivative. For the normalized true discrepancy $G_\epsilon$ the map $u\mapsto u-J_*^{-1}G_\epsilon(u)$ on such a small disc has derivative norm at most $1/2$ and moves its center by less than half the radius for small $\epsilon$. It therefore has a unique fixed point there converging to the limiting zero. Reflection gives either two points on the axis or a symmetric off-axis pair. The sign-changing zero on the left transfers separately by §4.

In physical coordinates a limiting zero $\xi=x+i v$ gives a point at
$$
    x_{\rm phys}=-\frac{\epsilon^{4/5}}{\kappa_b}\big(v+o(1)\big),
    \qquad t=t_{*,b}-\frac{\epsilon^{4/5}}{\kappa_b s_b}\big(x+o(1)\big).
$$
In the off-axis case the points have exactly the same time and opposite nonzero spatial coordinates by reflection. These assertions compare the two fixed sides of the limiting ratio. They give no finite-$\epsilon$ bifurcation threshold at the critical ratio itself.
