# An analytic strip following the incoming characteristic

Use the pulse and scaled variables of [datum.md](datum.md), including the scaled time $0\le\tau<\tau_*$, and further decrease the allowed upper bound on $\lambda>0$ if necessary. Write
$$
      A_s=\frac{\tan(\lambda R)}{\lambda},\qquad
      B_s=\frac{A_s}{(1+\lambda^2 A_s^2)^2},\qquad
      C=\frac{A_s}{1+\lambda^2 A_s^2}.
$$
These are analytic functions of complex $R$ on every fixed bounded set for small enough $\lambda$. At $\lambda=0$ all three equal $R$.

**Strip estimate.** There is a smooth $y(\tau)>0$ with $y(\tau)\sim C_*(\tau_*-\tau)$ at the first catastrophe. The solution extends holomorphically to a neighborhood of the closed strip $|\operatorname{Im} X|\le y(\tau)$. On each $[0,\tau_1]$ with $\tau_1<\tau_*$ the fields $R,W$ and their derivatives of every fixed order are uniformly bounded there and decay exponentially as $|\operatorname{Re} X|\to\infty$. At each time and for **every** $0\le h\le y(\tau)$,
$$
 \begin{split}
 \sup_{|\operatorname{Im} X|\le h} |F(X,\tau)|&=F(ih,\tau)
                \qquad (F=A_s,B_s,C),\\
 \sup_{|\operatorname{Im} X|\le h}|\operatorname{Im} W(X,\tau)|
                         &=-\operatorname{Im}W(ih,\tau),\\
 y'(\tau)&=\operatorname{Im} W(iy(\tau),\tau)-C(iy(\tau),\tau).
 \end{split}                                                       \tag{S1}
$$
In particular at the upper imaginary point the three $F$ values are positive and $\sqrt{A_s B_s}=C$. For any sufficiently small $\delta>0$ on $[0,\tau_1]$ one may take $h(\tau)=y(\tau)-\delta(1+\tau)>0$, giving
$$
 h'(\tau)+\sup|\operatorname{Im} W|
        +\sqrt{\sup|A_s|\,\sup|B_s|}\le-\delta,                    \tag{S2}
$$
where the suprema are on the smaller closed strip. This follows by inclusion in the larger strip, using (S1) there. In physical coordinates the height is multiplied by $M$ and the speed by $\lambda$.

## 1. The curve and a change of position

Keep $X,T,a,b,B$ as in (D3)–(D6). The desired upper characteristic has $\beta=a+ib=iB$ fixed. Parameterize it by
$$
 a=iD,\quad b=B-D,\quad 0\le D\le B,\qquad
 \tau=T(iD,B-D),\qquad y(\tau)=\operatorname{Im} X(iD,B-D).
$$
Here $T$ and $R$ are real, $X$ and $W$ imaginary. Use the auxiliary position
$$
 Y=X-WT,\qquad d(\tau)=\operatorname{Im}Y(iD,B-D).
$$
At $\lambda=0$,
$$
 \tau=\frac{\sinh b}{\cosh^2 b}\operatorname{sech}^2D,\qquad
             d=\arctan(\sinh D).
$$
Thus $d$ increases strictly with $D$ with positive derivative. Time decreases with negative derivative for $0<D\le B$. These assertions persist for small $\lambda$, by compactness, (D6) and
$$
       \tau=\tau_*-kD^2+O(D^3),\qquad
       d=J D+O(D^2),\qquad J=Y_a(0,B)=2\tau_*\sinh B>0 .           \tag{S3}
$$
In the parameter $D$ all Taylor bounds here and below hold uniformly for small $\lambda$. Since $X_\alpha=(W-iC)T_\alpha$, the last identity of (S1) holds along this parameterized curve. There $\operatorname{Im}W=-2\sinh D\sinh b\le0$, and $C>0$. Hence $y$ is positive before the terminal point $X=0$, with the stated leading asymptotic.

We shall construct the fields in the auxiliary coordinates by inverting $(a,b)\mapsto(Y,T)$ on bounded regions and using the direct tail solution elsewhere. The target region is
$$
           0\le\tau<\tau_*,\qquad |\operatorname{Im}Y|\le d(\tau).
                                                                    \tag{S4}
$$
We write $X=X(Y,\tau)$, with the other fields in these same coordinates until §5. Set $P=-W/\tau$, with the removable value at zero, so $X=Y-\tau^2 P$. We prove
$$
 \begin{split}
 &\operatorname{Re} X_Y>0,\\
 &|F(r+iv,\tau)|\le F(iv,\tau),\qquad
       |\operatorname{Im}P(r+iv,\tau)|\le\operatorname{Im}P(iv,\tau)
 \end{split}                                                       \tag{S5}
$$
for real $r$, $0\le v\le d(\tau)$ and the three $F$ of (S1). The right sides in the inequalities will be nonnegative and increasing with $v$. All three $F$ are even in $Y$ and $P$ is odd, with real values for real arguments.

## 2. Inverting in the auxiliary coordinates

For $\lambda=0$, (D5) gives
$$
 \sin a=\tanh Y,\quad \cos a=\operatorname{sech}Y,\qquad
 p=\sinh b,\quad \frac{p}{1+p^2}=\tau\operatorname{sech}^2Y,\qquad
 W=-2p\tanh Y .                                                    \tag{S6}
$$
Take the small root $p=p(z)$ of $p=z(1+p^2)$, analytic with nonnegative series coefficients for $|z|<1/2$. On (S4) one has $\tau\sec^2d<1/2$ by §1. The formulas extend also to the limiting real line $\tau=1/2$ away from $Y=0$.

For use of the holomorphic construction in [datum.md](datum.md) we check the labels. If $a=u+iw$ then $\cos u=\cos v\,|\operatorname{sech}Y|$ for $Y=r+iv$, by (S6) on the branch $|u|<\pi/2$. Indeed $\tan u=\sinh r/\cos v$ there. Thus $|z|\le\tfrac12\cos^2u$ and $|p|\le\cos^2u$ by the series or the quadratic formula. Since $|\operatorname{Im}\operatorname{arsinh}p|\le\arcsin|p|$, we have $|\operatorname{Im} b|<\pi/2-|u|$ when $u\ne0$, and $b$ is real at $u=0$. Hence both labels have real parts in $(-\pi/2,\pi/2)$. The Jacobian of $(Y,T)$ in $(a,b)$ is $\sec a\, T_b$ in the cubic case and does not vanish here because $p^2\ne1$.

It follows that on every bounded closed part of the limiting region away from $(Y,\tau)=(0,1/2)$ the inverse deforms holomorphically with $\lambda^2$, on a neighborhood of that part. This is the implicit function theorem with the explicit inverse as reference. Local branches agree on overlaps by uniqueness near that reference. This suffices on compact regular parts of the moving regions by continuity of the parameterized boundaries in §1. In the tails the solution of (D2) from §2 of [datum.md](datum.md) gives the same construction directly. There $Y=X+O(\tau^2 e^{-2|\operatorname{Re}X|})$, so it can be inverted analytically, for example in $e^{\mp X}$ at the two ends. All fields and $P$ with each fixed derivative decay exponentially there. These germs agree with the bounded construction in the overlaps by uniqueness at the initial line and analytic continuation. The real branch is the one in [datum.md](datum.md).

It remains to invert near the terminal point. Since $Y_a(0,B)=J>0$, use $(Y,b)$ as coordinates. In these coordinates the time is even in $Y$ and has a nondegenerate maximum in $b$ at $(0,B)$. Write it as
$$
 T=\tau_*+gY^2+O(Y^4)-(b-\widehat b(Y))^2 L(Y,b),
 \qquad g=k/(2J^2)>0,\quad L(0,B)=k/2,
                                                                    \tag{S7}
$$
where $\widehat b(Y)=B+O(Y^2)$ is the critical $b$ at fixed $Y$. This follows by solving $T_b|_Y=0$ and factoring by Taylor's formula. All functions are analytic and even in $Y$. Put
$$
        e=\sqrt{\tau_*-\tau},\qquad m=\sqrt{e^2+gY^2}.
$$
By (S3), $d=e/\sqrt{2g}+O(e^2)$. On (S4) near this point the real part of $e^2+gY^2$ is at least $c(e^2+r^2)$ for some $c>0$, also with the $O(Y^4)$ correction in (S7). Take square roots with positive real part. Solve
$$
       (\widehat b(Y)-b)\sqrt{L(Y,b)}
                     =\sqrt{e^2+gY^2+O(Y^4)}
$$
by the analytic inverse on the left. The sign gives the increasing-time branch on the real centerline. This agrees with (S6) at $\lambda=0$ by continuation from that line, hence with the regular inverse in the overlaps for small $\lambda$. It gives the parameterized curve of §1 at $Y=i d$, since $b=B-D$ there with $\widehat b(i d)-b=D+O(D^2)>0$ near the endpoint, and the rest of that curve is covered by the regular inverse.

## 3. Strict inequalities on regular parts

We first verify that $\operatorname{Re} X_Y$ is positive at the upper imaginary endpoint in the cubic case. Write $\mathcal T(D,b)=T(iD,b)$ and let subscripts on $\mathcal T$ denote partial derivatives. At $b=B_0-D$,
$$
 \mathcal T_b+\mathcal T_D
   =\mathcal T\big(\coth b-2\tanh b-2\tanh D\big)>0
                         \qquad (0<D<B_0).
$$
Indeed $q(b)=\coth b-2\tanh b$ vanishes at $B_0$ and $q'(b)<-2$ for $0<b<B_0$ by differentiation. Also $\mathcal T_b-\mathcal T_D>0$. At $D=B_0$ both sums with either sign are positive by the initial data. The quotient of Jacobians
$$
        X_Y\big|_\tau
          =\frac{C(T_b^2+T_a^2)}{Y_a T_b-Y_b T_a}                 \tag{S8}
$$
therefore is positive, since the denominator is $\sec a\, T_b$ and $T_a=-i\mathcal T_D$.

For the rest of the cubic strip we use positivity of Fourier transforms. In (S6),
$$
 R=\operatorname{sech}Y\,(1-z p(z))^{-1/2},\qquad
 P=2p(z)\tanh Y/\tau,\qquad z=\tau\operatorname{sech}^2Y .
$$
Thus $R$ is a sum of powers $\operatorname{sech}^nY$ with nonnegative coefficients, including the first power with coefficient one. Also $P$ is minus the $Y$-derivative of such a sum, including $\operatorname{sech}^2Y$ with coefficient one. This follows from $(\operatorname{sech}^nY)'=-n\operatorname{sech}^nY\tanh Y$. The series and all fixed derivatives converge locally for $|z|<1/2$.

For $n>0$ the real-axis Fourier transform of $\operatorname{sech}^n$ is
$$
      2^{n-1}|\Gamma((n+i\xi)/2)|^2/\Gamma(n)>0,
$$
by the beta integral with variable $\exp(2Y)$. Fourier inversion at height $|v|<\pi/2$ follows by contour translation to any slightly larger height in the strip. Consequently
$$
 \operatorname{Re}P'(r+iv)\le P'(iv)\le P'(i d),\qquad
 |\operatorname{Im}P(r+iv)|\le \operatorname{Im}P(iv)
                     \qquad (0\le v\le d).
$$
For each summand the first integrand uses $\xi^2\cos(r\xi)\cosh(v\xi)$ against the positive transform and the second uses $\xi\cos(r\xi)\sinh(v\xi)$. In particular $P'(iv)>0$. Together with (S8) at $i d$ this gives $\operatorname{Re}X_Y>0$ throughout. Likewise $|R(r+iv)|\le R(iv)$ by the series and $|\operatorname{sech}(r+iv)|\le\sec v$.

We detail the stability of these comparisons off the terminal point.

* At times in a compact subinterval of $[0,1/2)$, the right side for $R$ increases strictly in $v>0$ with positive second derivative at zero. The same holds for all three deformations by compactness and evenness. The right side for $\operatorname{Im}P$ has positive derivative, including at zero. For comparison in $r$, divide $\operatorname{Im}P(r+iv)$ by $v$ and extend at zero by $P'(r)$. The cubic absolute comparisons for this quotient and for $R$ are strict for $r\ne0$. At $r=0$ the positive gaps have strictly positive second derivative in $r$, from the first Fourier summand for the quotient and the first power of $\operatorname{sech}$ for $R$. These statements follow for the latter also by bounding the absolute value of each term separately. Hence the comparisons persist by evenness in $r$, uniform convergence of derivatives and compactness. This proves (S5) and the asserted monotonicity on bounded parts at such times.
* For sequences $\lambda\to0$, $\tau\to1/2$ with $r$ in a compact set away from zero, $d\to0$. The limiting cubic inequalities are strict against the central values $R_*=\sqrt2$, $P'(0)=4$ at the terminal time, with $P'(0)$ understood as the limit of the central derivative. Indeed $R(0,\tau)\to\sqrt2$ and $P'(0,\tau)=2p(\tau)/\tau\to4$. On the real line the strict gaps for $|R(r)|$ and $|P'(r)|$ are bounded below by the gaps for the first summands alone, uniformly up to the limiting time, by the same comparisons. In particular $\operatorname{Re} X_Y$ stays positive there. For the deformed central comparisons, $F(iv)\to\sqrt2$ and $\operatorname{Im}P(iv)/v\to4$ uniformly as $\lambda\to0$, $\tau\to1/2$, by (S9) below and $P=(Y-X)/\tau^2$. Thus these off-center comparisons persist as well.
* Arbitrarily large $|r|$ are covered by exponential decay of the fields and of $P'$, and the positive lower bounds for the central comparisons just given. For the quotient use integration of $\operatorname{Re}P'$ along the vertical segment.

## 4. Bounds at the shrinking end of the strip

We supply the uniform argument at the one excluded point. Let $\ell=e+|Y|$. From (S7),
$$
 \begin{split}
 b&=B-\sqrt{2/k}\,m+O(\ell^2),\qquad a=Y/J+O(Y\ell),\\
 F&=F_* - c_F m+O(\ell^2),\\
 X&=\gamma Y m+O(Y\ell^2),\qquad
 X_Y=\gamma(2m-e^2/m)+O(\ell^2),\\
 c_F&=\frac{dF}{dR}(R_*)\sinh B\sqrt{2/k}>0,\qquad
 \gamma=C_*\sqrt{2k}/J>0 .
 \end{split}                                                       \tag{S9}
$$
Here $F_*=F(R_*)$. For the position formula use oddness in $a$, $X_a(0,B)=0$ and $X_{ab}(0,B)=-C_*k$ from (D3). The derivative estimates are justified by analyticity on discs of radius $c\ell$ about the indicated $Y$ with $c>0$ small, since the positive real part estimate for the square-root argument remains valid there. Thus for $Y=e z$ with $z$ bounded, the remainders for $F$ and $X_Y$ are $O(e^2)$ also with any fixed number of $z$ derivatives.

For each horizontal line in this neighborhood, $|F|$ is maximal at $r=0$ and $\operatorname{Re}X_Y$ minimal there. To see this first take $|r|\le K e$ for fixed large $K$, write $z=Y/e$ and $M_0=\sqrt{1+g z^2}$. The leading quantities to be minimized, after division by their positive coefficients and by $e$, are
$$
       \operatorname{Re}M_0,\qquad
       \operatorname{Re}(2M_0-1/M_0).
$$
For the first one use $F_*-|F|$ in (S9). Both minima are strict at $\operatorname{Re} z=0$. Indeed $\operatorname{Re}M_0\ge\sqrt{1-g(\operatorname{Im}z)^2+g(\operatorname{Re}z)^2}$ and $\operatorname{Re}(1/M_0)\le1/\operatorname{Re}M_0$. These bounds give a uniform positive quadratic gap on bounded sets, since $|\operatorname{Im}z|\le1/\sqrt{2g}+O(e)$. The errors after division are $O(e)$ in two real derivatives and even in $\operatorname{Re}z$, so the comparisons persist. On the imaginary axis both displayed leading quantities have strictly negative second derivative in $\operatorname{Im}z$, uniformly on this range, by differentiating $\sqrt{1-g(\operatorname{Im}z)^2}$ and its negative reciprocal. Thus $F(iv)$ increases and $X_Y(iv)$ decreases for $v>0$ by the same estimates and evenness. For $|r|>K e$ still in the neighborhood, $\operatorname{Re}m\ge c|r|$ and $\operatorname{Re}(2m-e^2/m)\ge c'|r|$ with fixed positive constants for large $K$. Their values at $r=0$ are $O(e)$. Taking $K$ large first and then the neighborhood small proves the same horizontal comparisons by (S9).

It remains essential to check strict positivity at the minimum $Y=i d$, where the leading derivative in (S9) can vanish. Use (S8) on the curve of §1. The numerator is $C(\mathcal T_b-\mathcal T_D)(\mathcal T_b+\mathcal T_D)$. By (D6) the first factor after $C$ is $2kD+O(D^2)$ and the second has vanishing constant and linear terms for **every** small $\lambda$. Its quadratic coefficient at $\lambda=0$ is $3\sqrt2/4$, by expanding $\mathcal T(q(B_0-D)-2\tanh D)$ from §3. Hence it stays strictly positive for small $\lambda$. The denominator is $JkD+O(D^2)$ by (S3) and $Y_b(0,B)=0$. This gives $X_Y(i d)\asymp D^2>0$. It proves $\operatorname{Re}X_Y>0$ throughout the neighborhood. There also $\operatorname{Re}X_Y<1$ by (S9). Now
$$
 \operatorname{Im}P(r+iv)
                =\tau^{-2}\int_0^v(1-\operatorname{Re}X_Y(r+is))\,ds
$$
is nonnegative and largest at $r=0$ by the horizontal comparison. Its central value increases with $v$. This finishes the estimates at the shrinking end. Together with §3 it proves (S5) throughout (S4) for all sufficiently small $\lambda>0$.

## 5. Return to the physical position

For fixed $\tau$, positive real part of $X_Y$ implies injectivity on the convex strip in $Y$, by integrating the derivative on each straight segment. Each narrower strip $|\operatorname{Im} Y|\le v\le d$ maps to a domain containing the horizontal strip of height $\operatorname{Im}X(iv)$ on both sides of the real line. Indeed on the upper boundary
$$
    \operatorname{Im}X(r+iv)=v-\tau^2\operatorname{Im}P(r+iv)
                       \ge v-\tau^2\operatorname{Im}P(iv),
$$
and the lower boundary is its reflection. More explicitly, on each horizontal line $\operatorname{Re}X$ is strictly increasing from $-\infty$ to $+\infty$ by the tail estimates. At fixed $\operatorname{Re}X$ the imaginary part increases with derivative $|X_Y|^2/\operatorname{Re}X_Y$ in the vertical parameter. The central heights $\operatorname{Im}X(iv)$ increase continuously from zero to $y(\tau)$. Inverting therefore gives (S1) from (S5), including attainment at the central boundary points. The inverses are analytic also across the boundaries since the Jacobian never vanishes there before $\tau_*$. On fixed earlier time intervals the derivative bounds follow by compactness on bounded regions and the holomorphic tail construction elsewhere.
