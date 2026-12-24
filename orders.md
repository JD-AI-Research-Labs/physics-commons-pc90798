# Matching the leading singularities to every order

Use the pulse of [datum.md](datum.md) and the notation of [outer.md](outer.md). This extends the matching in §5 there to **every fixed order**. The first coefficient has a further saturation-dependent term given separately in (O10).

Let $Y_j$ be the coefficient of $\epsilon^{2j}$ in
$$
     \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0).
$$
It exists by [wave.md](wave.md). Set $z=s(t_0-t)-ix$, $v_*=\sqrt{2rz}$ on the principal branch, and define real numbers
$$
 b_0=1,\qquad
 b_j=-\frac12\sum_{l=1}^{j-1}b_l b_{j-l}
       -\frac{qr^2}{2\Lambda}(5j-6)(5j-4)b_{j-1},\qquad j\ge1.      \tag{M1}
$$
Then as $(x,t)\to(0,t_0)$ from $t<t_0$,
$$
  Y_j=-i b_j v_*^{1-5j}+O_j(|v_*|^{3/2-5j}) .                    \tag{M2}
$$
The estimate is uniform over this real precritical region. In particular $b_1=qr^2/(2\Lambda)$. All the $b_j$ for $j\ge1$ are nonzero with sign $(-1)^{j+1}$, by induction.

For every fixed integer $n\ge1$ there is an $\alpha_n>0$ such that if $\eta=\epsilon^\alpha$, $0<\alpha<\alpha_n$, then for the **actual wave** at $x=\eta X,\ t=t_0-\eta T$,
$$
 \frac{\eta^{(5n-1)/2}}{\epsilon^{2n}}
 \left[\frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)
                    -\sum_{j=0}^{n-1}\epsilon^{2j}Y_j\right]
    \ \longrightarrow\ -i b_n\big(2r(sT-iX)\big)^{(1-5n)/2} .       \tag{M3}
$$
Here $X,T$ range in compact subsets of $T>0$. Indeed take $k=1,l=n$ in [window.md, (P1)](window.md), with $\Delta=\lambda\eta\min T/M$ and $\alpha N<1$. The scaled error tends to zero by Sobolev embedding. One must subtract the earlier **full** coefficient functions, including regular and less singular parts. This result gives no convergence assertion on the scale of bounded $\xi_\epsilon$.

## 1. The target recurrence

For comparison set $B=-6c\epsilon^{2/5}\Omega(\kappa\epsilon^{-4/5}z)$. The stated Painlevé I equation in [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) gives exactly
$$
           B^2=2rz-\epsilon^2(q/\Lambda)\partial_z^2 B .
$$
The leading behavior on $|\arg z|\le\pi/2$ at large scaled argument is $v_*$. Since $\partial_z^2 v_*^a=r^2 a(a-2)v_*^{a-4}$, coefficient comparison for $\sum b_j\epsilon^{2j}v_*^{1-5j}$ gives (M1). This is indeed the asymptotic expansion at infinity to any fixed order. One can first set $\epsilon=1$ by rescaling. At each step differentiate the preceding little-oh remainder twice by Cauchy's estimate on a slightly smaller sector, divide the equation for the difference of squares by $B$ plus the current truncated sum, asymptotic to $2v_*$, and obtain the next coefficient with a little-oh remainder. There is room for any finite number of intermediate closed sectors inside $|\arg z|<4\pi/5$. No information about the large-order remainder is used.

## 2. Analytic domains near both axes

Let $P_j,N_j$ denote the coefficients of order $\epsilon^{2j}$ of the labels $p,m$ in (O3), with $P_0=p$, $N_0=m$. For $j>0$ write $Z_j=DP_j/K$ and $H_j=-EN_j/K$. All coefficients exist locally on the physical precritical set since $u_d>0$ there. They are jointly analytic near the incoming segments away from their meeting point by §1 of [outer.md](outer.md), whose induction works to any finite order. In the label plane this gives analytic data on neighborhoods of every closed portion of the small nonnegative real square avoiding the corner, by §3 there.

Use $d=|p|+|m|^2$, $e=|m|+|p|^2$, $w=\min(d,e)$ and $\sigma=|p|+|m|$. We will control both coefficients on a slightly thickened sector about the two positive axes. This detail allows Cauchy estimates even when one label is much smaller than the square of the other.

At an induction step choose $\pi/4<\theta<\pi/3$, a small $b>0$, and require $|p|,|m|\le b$ with
$$
 |p|\cos\vartheta(|p|)-\operatorname{Re}p < \delta (|m|-2|p|)_+^2,\qquad
 |m|\cos\vartheta(|m|)-\operatorname{Re}m < \delta (|p|-2|m|)_+^2.            \tag{M4}
$$
Here $\vartheta$ is positive, continuous and nonincreasing, equal to $\theta$ near zero and taking values at most $\theta$. Choose the near-zero interval, the angle farther out and $\delta>0$ sufficiently small that the data $Z_j(p,b),H_j(b,m)$ are bounded and analytic on the needed sets. This is possible since the intervals including their zero endpoints have open neighborhoods for each fixed $b$. We use interior holomorphy with continuous data up to the base segments. Bounds on earlier coefficients are needed only on smaller sets than their own domains.

On (M4), $|D|\asymp d$ and $|E|\asymp e$. Indeed take a slightly larger angle still below $\pi/3$. When both arguments lie in this sector use (O6). If $p$ lies outside, then $|p|\le C\delta|m|^2$, so the pure $m^2$ term dominates in $D$ and the $m$ term dominates in $E$. Use the exchanged argument for $m$ outside. Also $\sigma\lesssim\sqrt w$. At fixed $p$ the path in $m$ from $b$ down the real axis to $|m|$ and then along the short arc to $m$ stays in the domain, since the modulus never drops below the target modulus and the angle on the arc never increases beyond the target absolute angle. The analogous statement holds at fixed $m$. Each nonempty fiber used for integration is simply connected. Indeed the condition from the other coordinate gives only a lower radius cutoff, and at each radius the allowed angles form an arc about zero or the whole circle. In the latter case the disk down to zero is present, because an unrestricted angle in the $m$ fiber requires $|m|<|p|/2$, forcing the other coordinate to be strictly inside its own angular sector. The permitted angular range only increases as the radius decreases. Thus the integrals of holomorphic functions along these paths are holomorphic in both variables, using locally fixed paths with a short varying endpoint segment.

At each successive step shrink $\theta$ and $\delta$ strictly and choose $b$ much smaller, so the preceding aperture is constant throughout the new bidisk and a neighborhood of it. One may do this for arbitrarily many fixed steps. The new domain then has room for a polydisk of radii $c w$ in the preceding domain, for some $c>0$. Indeed the gains in the two inequalities of (M4) are bounded below by constants times $|p|+(|m|-2|p|)_+^2$ and $|m|+(|p|-2|m|)_+^2$ respectively, comparable to $d,e$. Both defining functions on the preceding small bidisk are Lipschitz. Shrinking $c$ keeps $d,e,w$ comparable on these polydisks. Thus on passing to a new domain each label derivative costs at most $C/w$ in weighted estimates, and $\partial_x$ at most $C/w^2$ by (O3). For up to three successive derivatives take equally spaced nested radii inside the polydisk. The same estimates hold on the positive-real base segments by taking the new radius strictly smaller.

## 3. Induction and the scalar coefficient

We prove on such domains, with $c_j=1-5j$ and $A_j=b_j a^{-c_j}$ where $a=1/(2sr)$ from (O4),
$$
 P_j=A_j D^{c_j}+O(w^{c_j+1/2}),\qquad
 N_j=A_j E^{c_j}+O(w^{c_j+1/2}),\qquad j\ge1.                     \tag{M5}
$$
In the second formula $E=-\mathsf t_m$ is the inverse derivative. The labels of the dispersive solution will be used as formal series with variable $\epsilon^2$ in the Madelung equations. On fixed earlier real compact sets coefficient comparison is justified exactly as in §2 of [outer.md](outer.md), to any finite order. The leading unknowns at each step obey the same first-order system. Denote the forcing in the equation for $P_j$ by $R_j$, so
$$
 (\partial_t+b_+\partial_x)P_j+
          (b_{+,p}P_j+b_{+,m}N_j)p_x=R_j .
$$
Here $b_+=v+iS$ is the characteristic speed, distinguished by its plus sign from the numbers $b_l$. To compute $R_j$ insert the label series truncated after $j-1$ into $i\epsilon^2G-b_+\partial_x p$ and take the coefficient of order $j$. For $Z_j$ the equation is therefore
$$
         (Z_j)_m=-DE R_j/K+K b_{+,m}(Z_j-H_j),                    \tag{M6}
$$
as in (O5). The other equation follows by conjugation and exchange of $p,m$ (in this operation $K$ changes sign, so $Z_j$ exchanges with $H_j$). All coefficients of the homogeneous system are bounded.

We give the local computation of $R_j$. On the whole domain $R_j=O(w^{-5j})$. In the part $d\le e$ it satisfies the more precise estimate
$$
 R_j=R_j^0 D^{-5j}
      +O\!\left(d^{-5j}(\sqrt d+d/e)\right),
$$
$$
 R_j^0=
 \frac{a^3}{64s^4}\,c_{j-1}(c_{j-1}-2)(c_{j-1}-4) A_{j-1}
       +\Gamma_0 a\sum_{l=1}^{j-1} A_l c_{j-l}A_{j-l}.             \tag{M7}
$$

Here is a verification, including the first induction step.

* Each spatial derivative costs two powers of $w^{-1}$ by §2. For an analytic function of the two background labels, a positive number $k$ of spatial derivatives costs at most $O(w^{1-2k})$, using the exact first derivatives $K/D,-K/E$. In a Taylor coefficient of positive order $l$ of a function of the perturbed labels, a product of $r'$ positive-order coefficients has size $O(w^{r'-5l})$ by induction. Spatial derivatives then cost at most two inverse powers each. Products with more than one undifferentiated expansion factor in the Taylor coefficient of a speed or of $u$ thus gain a power compared to the linear term in that coefficient.
* For $d\le e$ the leading $p$ derivative is $\partial_x p=K_0/D+O(d^{-1/2})$. More generally, for $l<j$ and $1\le k\le3$,
$$
 \partial_x^k P_l =
    A_l(K_0a)^k\prod_{t=0}^{k-1}(c_l-2t) D^{c_l-2k}
           +O(d^{c_l-2k+1/2}).
$$
For $l=0$ start with the exact first derivative, using $A_0=1/a$ only in this differentiated formula. For $l>0$ start with (M5). In either case use $\partial_x D=K_0a/D+O(d^{-1/2})$, since $D_m=O(\sigma)$, $D_p=a+O(\sigma)$ and $\sigma\lesssim\sqrt d$. The same bounds hold on a smaller polydisk at that point even if $d,e$ exchange order, since there $d$ stays comparable to $w$. This justifies differentiating the errors with the costs above.
* An $m$ contribution in place of a leading $p$ contribution gains $O(\sqrt d+d/e)$ in these estimates. For $N_l$ with $l>0$ use (M5), $|E|\asymp e$ and $c_l\le-4$, and for $l=0$ use $m_x=-K/E$. Apply the same polydisks to derivative bounds. Thus in the dispersive forcing the leading part comes entirely from $(i/(4u_0))u_p(0,0)\partial_x^3 P_{j-1}$. In detail, in $G$ every product of two or more differentiated density factors gains at least one power by the first bullet, even for derivatives on the background. Every positive-order factor from a reciprocal of the density gives the same gain when multiplied by a differentiated factor. In differentiating the linear part $u_pP_{j-1}$, derivatives on $u_p$ give that gain too. At $j=1$ start instead with $u_x=u_p p_x+u_m m_x$. With $u_p(0,0)=-1/(2q)$ and $K_0=1/(2is)$ the multiplier of $a^3$ is $-i K_0^3/(8s)=1/(64s^4)$.
* The remaining leading part is $-b_{+,p}(0,0)\sum_{l=1}^{j-1} P_l\partial_x P_{j-l}$. Higher speed products multiplying $p_x$ are also smaller by a power. Since $-b_{+,p}(0,0)K_0=\Gamma_0$, this gives the second term of (M7). These same estimates without separating the $m$ and $p$ terms give the asserted bound on the whole domain.

Define $Z_j^*=(A_j/K_0)D^{2-5j}$ and $H_j^*=-(A_j/K_0)E^{2-5j}$. From (M1),
$$
                 (2-5j)\Gamma_0 A_j=-R_j^0 .                       \tag{M8}
$$
Indeed in the convolution of (M7) the weighted sum is $(2-5j)/2$ times the unweighted one by symmetry, and $1/(64s^4\Gamma_0 a^2)=qr^2/(2\Lambda)$. Using $D_m=\Gamma(D+E)$, the difference between $-DE R_j/K$ and $(Z_j^*)_m$ is bounded by
$$
 \begin{cases}
    C e d^{1-5j}(\sqrt d+d/e),&d\le e,\\
    C d e^{1-5j},&e\le d .
 \end{cases}                                                       \tag{M9}
$$
The second bound includes the derivative of the trial term by $d^{2-5j}\le d e^{1-5j}$ in that region.

Integrate in $m$ along the paths of §2. All bounds below use absolute arclength. Set $x_1=|p|$, $x_2=|m|$ at the endpoint, $d_t=x_1+t^2$, $e_t=t+x_1^2$ at intermediate modulus $t$. As in (O8), integrals of $d_t^{-k}$ and $e_t^{-k}$ for $k>1$ are at most constants times $d^{1/2-k}$ and $e^{1-k}$, respectively. Using $e_t\lesssim\sqrt{d_t}$ and $d_t\lesssim\sqrt{e_t}$, the first case of (M9) integrates to $O(d^{5/2-5j})$ and the second to $O(e^{5/2-5j})$. The homogeneous terms evaluated on $Z_j^*,H_j^*$ have integrals bounded by the same combined estimate. Base values of the differences are bounded since on $m=b$ one has $d\ge b^2$, and the other equation uses $p=b$.

The integral system for the differences is therefore a contraction for small $b$ with supremum norm divided pointwise by $w^{5/2-5j}$. In fact the path length is $O(b)$ and $w$ is never smaller along a path than at its endpoint. The inhomogeneous bound can depend on $b$ while the contraction constant uses only the bounded homogeneous coefficients. Successive approximations are holomorphic by the fiber argument. They converge uniformly on compact interior sets and on the corresponding regular base segments. As in §4 of [outer.md](outer.md), uniqueness on positive real rectangles identifies the solution with the analytic data from the true hierarchy. Continuation from the diagonal then gives the coefficients at real physical points near the catastrophe. Dividing by $D/K,-E/K$ proves (M5).

Finally on the physical slice $m=\bar p$ and $D=a v_*+O(|v_*|^2)$, with $w\asymp |v_*|$. In the observable the linear term at the critical state is exactly $-iP_j$ for $j>0$, since $j^\epsilon=u^\epsilon v^\epsilon$ and the central velocity is zero. Freezing the coefficients and dropping higher Taylor products costs $O(|v_*|^{2-5j})$ there. Thus (M5) gives (M2). Order zero is already in (O1).
