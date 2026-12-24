# The correction is nonzero on the whole real observation interval

Let $p=p_{\rm pole}$ be the [rightmost pole](pole.md) of $\Omega$ and let $\mathcal H$ be the universal function of [(Lin13)](linear.md). For every real $x>p$,
$$
            (-1)^k\partial_x^k\mathcal H(x,0)>0
                       \qquad(k=0,1,\ldots).                       \tag{Pos1}
$$
In particular for the saturable pulses the coefficient in [(P1)](profile.md) is positive imaginary for **every** such argument, including $\xi=0$. On compact subintervals of $(p,\infty)$ the absolute discrepancy has uniform two-sided bounds by positive constants times $\epsilon^{3/5}$. For the other laws in [general.md](general.md) with $\mathfrak R\ne0$ the sign of the imaginary discrepancy is that of $\mathfrak R$ for small enough $\epsilon$.

We prove positivity directly for the limiting evolution. Alternating signs of its asymptotic coefficients alone would not give (Pos1).

## 1. A strictly positive inverse Laplace density

Put $C=1/(2\sqrt{6\pi})$ and $h(z)=\Omega(z)+\sqrt{z/6}$ on $\operatorname{Re}z>0$. We first show
$$
      -\Omega'(z)=\int_0^\infty v\,\rho(v)e^{-zv}\,dv,
      \qquad \rho(v)>0\quad(v>0),\qquad \operatorname{Re} z>p.      \tag{Pos2}
$$
For $a>0$ define
$$
 q(v)=\frac{1}{2\pi}\int_{\mathbb R}
                         e^{(a+iy)v}h(a+iy)\,dy .
$$
Here $q$ is a local integration function, unrelated to the critical constant. By [orders.md, §1](orders.md), $h=-z^{-2}/48+O(|z|^{-9/2})$ uniformly at infinity in the closed right quadrant sectors $|\arg z|\le\pi/2$. Thus contour displacement proves independence of $a$, and sending $a$ to infinity gives zero for $v\le0$. The function is real and continuous by reflection and the integral. The inverse of $z^{-2}$ is $v$ for $v>0$ and zero otherwise. Subtracting that term in the estimate just given shows that $q$ is $C^1$ from the right at zero and on the positive half-line, with $q(v)=O(v)$ at zero and $|q(v)|+|q'(v)|\le C_a e^{av}$ there for each $a>0$. Indeed the differentiated remainder is absolutely integrable on each vertical line after multiplication by the frequency. Fourier inversion gives $h(z)=\int_0^\infty q(v)e^{-zv}\,dv$ for $\operatorname{Re}z>0$, using a smaller $a$ for absolute convergence.

Set $\rho(v)=C v^{-3/2}+q(v)$ for $v>0$. This gives the identity in (Pos2) for $\operatorname{Re}z>0$ by differentiation, and $\rho>0$ near zero. We establish the exact equation
$$
  v^2\rho(v)=6\lim_{\eta\downarrow0}
   \left(\int_{\eta}^{v-\eta}\rho(s)\rho(v-s)\,ds
                        -4C\rho(v)\eta^{-1/2}\right)
                                  \qquad(v>0).                     \tag{Pos3}
$$
To see this without an inverse transform of a growing function, write
$$
  \Omega''=6h^2-12\sqrt{z/6}\,h .
$$
The left side is the Laplace transform of $v^2\rho(v)$, and $h^2$ is the transform of $q*q$. Also $\sqrt z\,h$ is the transform of
$$
       \frac1{\sqrt\pi}\int_0^v s^{-1/2}q'(v-s)\,ds
   =-\frac1{2\sqrt\pi}\lim_{\eta\downarrow0}
      \left(\int_\eta^v s^{-3/2}q(v-s)\,ds-2q(v)\eta^{-1/2}\right).
$$
The first identity for the transform uses $q(0)=0$ and the gamma integral. The displayed equality follows by integration by parts. All transforms here are ordinary absolutely convergent integrals on each positive real line, and inversion is unique by Fourier uniqueness. All functions being inverted are continuous for $v>0$. In the product of the two singular terms,
$$
 \int_\eta^{v-\eta}\frac{ds}{[s(v-s)]^{3/2}}
   =\frac{4(v-2\eta)}{v^2\sqrt{\eta(v-\eta)}}
   =4v^{-3/2}\eta^{-1/2}+O_v(\sqrt\eta).
$$
Combining these identities and using $12C=6/\sqrt{6\pi}$ proves (Pos3).

If $\rho$ had a first zero $v_0>0$, the subtraction there would vanish. The ordinary integral over $(0,v_0)$ would converge, since $\rho(v_0-s)=O(s)$ at the first endpoint and the other endpoint is symmetric. Its integrand would be strictly positive throughout. This contradicts (Pos3). Thus $\rho>0$ everywhere on $(0,\infty)$.

Finally take $a>0$ and expand $-\Omega'(a-u)$ in powers of $u$. Its Taylor coefficients are the nonnegative moments of $v\rho(v)e^{-av}$ divided by the factorials. The disc of radius $a-p$ about $a$ is free of poles. For $0\le u<a-p$, monotone convergence of the Taylor series under the integral proves (Pos2) on the real interval. Absolute convergence and holomorphic uniqueness then give the full half-plane, including convergence after any fixed number of derivatives on smaller half-planes.

## 2. Bounded approximations that preserve the sign

Use the translated coordinate $Z=y-6\tau^2$ of (Lin13) in dimensionless units. With $D(Z,\tau)=\mathcal H(Z+6\tau^2,\tau)$ the equation is
$$
 D_\tau+(B D)_Z+D_{ZZZ}=G,\qquad
 B(Z,\tau)=-12(\Omega(Z+6\tau^2)+\tau),\qquad
 G(Z,\tau)=\sqrt\tau\,\Omega'''(Z+6\tau^2).                        \tag{Pos4}
$$
In this coordinate the uniqueness condition is the second line of (Lin13) on $\operatorname{Re}Z=R$. Fix $a>p$. Integrating (Pos2) gives on $\operatorname{Re} Z\ge a$
$$
 \begin{split}
 B(Z,\tau)&=B(a,\tau)+
       \int_0^\infty k(v,\tau)(1-e^{-(Z-a)v})\,dv,\qquad
          k(v,\tau)=12\rho(v)e^{-(a+6\tau^2)v},\\
 G(Z,\tau)&=-\sqrt\tau\int_0^\infty
                      v^3\rho(v)e^{-(Z+6\tau^2)v}\,dv.
 \end{split}                                                       \tag{Pos5}
$$
The difference in the first integral is essential at $v=0$. For a positive integer $n$ restrict that first integral to $v\ge1/n$, keeping $B(a,\tau)$ unchanged, and denote the result by $B_n$. It is bounded on this half-plane uniformly in $\tau$ for fixed $n$, and converges to $B$ locally uniformly with all spatial derivatives by (Pos5). For $\operatorname{Re}Z\ge a$ we have
$$
       \operatorname{Re}B_n(Z,\tau)\ge B(a,\tau),\qquad
       |(B_n)_Z(Z,\tau)|\le B_Z(a,\tau).
$$
The right sides obey
$$
 B(a,\tau)\ge-\frac{C_a}{1+\tau},\quad
 0<B_Z(a,\tau)\le\frac1{1+\tau}+\frac{C_a}{(1+\tau)^2},\qquad
      \sup_{R>a}\|G(R+i\,\cdot,\tau)\|_2
                     \le C_a\sqrt\tau(1+\tau)^{-4}.
$$
These follow as in (Lin11). In particular $B(a,\tau)$ is bounded since its large-time leading term is $2\sqrt6\sqrt{a+6\tau^2}-12\tau$.

Solve (Pos4) with coefficient $B_n$ and terminal value zero at $\tau=n$ by the construction of (Lin10), now with unit coefficients in front of transport and dispersion. Write the solution as $D_n$. Here the operator on each vertical line has multiplier $e^{v\omega^3}$ on negative frequencies, with $v\ge0$. The fixed-$n$ convergence and the backward estimate following (Lin11) apply with the three bounds just proved. In particular
$$
 \sup_{R>a}\|D_n(R+i\,\cdot,\tau)\|_2
          \le C_a\int_\tau^n
            \frac{1+t'}{1+\tau}\sqrt{t'}(1+t')^{-4}\,dt'
          \le C'_a(1+\tau)^{-5/2}.                                 \tag{Pos6}
$$
To retain the sharper decay in $R$ needed for uniqueness, use on each sufficiently far right line
$$
   |(B_n)_Z(R+iy,\tau)|\le B_Z(R,\tau)
    \le (\tau^2+R/6)^{-1/2}+C(\tau^2+R)^{-3}.
$$
The first inequality follows from the positive density in (Pos5), now evaluated at $R$, and the second from the differentiated asymptotic of $\Omega$. We still use the lower bound $-C_a/(1+\tau)$ on the real part of $B_n$. It costs $O_a((1+\tau)^{-3/2})$ in the growth exponent by the cubic absorption in §5 of [linear.md](linear.md), hence only a constant factor after integration. The forcing norm is at most $C\sqrt\tau(\tau^2+R)^{-2}$. The proof of (Lin12) now gives
$$
             \|D_n(R+i\,\cdot,\tau)\|_2
                         \le C_a(R+\tau^2)^{-5/4}
$$
uniformly in $n$. As in that proof we have local compactness up to $\tau=0$ by (Pos6), Cauchy estimates and the equation. Every limit satisfies (Pos4) and the uniqueness condition by exhaustion of vertical lines. Thus $D_n\to D$ locally uniformly on $\operatorname{Re} Z>a$, $\tau\ge0$. This proof of convergence uses a cutoff on the density in place of the rational regularization in (Lin10).

## 3. Positivity on the Fourier side

Fix $R>a$ and take $Z=R+iy$. Use the transform with kernel $e^{-iy\omega}$ as in (Lin10), and write
$$
    d_n(s,\tau)=\widehat {D_n}(R,-s,\tau)/(2\pi)
                      \qquad(s\ge0),
$$
extending it by zero to $s<0$. These are the only frequencies present by holomorphy and the vertical bounds. Multiplication by $e^{-(Z-a)v}$ shifts $s$ to $s-v$ in the input and supplies $e^{-(R-a)v}$. The derivative $\partial_Z$ acts by $-s$. Put
$$
   b_n(\tau)=B(a,\tau)+\int_{1/n}^\infty k(v,\tau)\,dv .
$$
With backward duration $u=n-\tau$, the transformed equation is
$$
 \begin{split}
 \partial_u d_n(s,n-u)={}&
       -(s^3+s\,b_n(\tau))d_n(s,\tau)\\
    &+s\int_{1/n}^\infty k(v,\tau)e^{-(R-a)v}d_n(s-v,\tau)\,dv\\
    &+\sqrt\tau\,s^3\rho(s)e^{-(R+6\tau^2)s}.
 \end{split}                                                       \tag{Pos7}
$$
In particular the forcing and integral kernel have positive sign.

For a rigorous positivity argument restrict (Pos7) to any finite frequency interval $0<s<S$. It is a closed equation there since the input $s-v$ never exceeds $s$ and negative arguments vanish. It holds in $L^2(0,S)$ by the equation on the inner line, including time differentiability there. The kernel is integrable after the cutoff, the diagonal multiplier is bounded for fixed $n,S$ and the forcing is square integrable even at $s=0$ since $\rho(s)=O(s^{-3/2})$. Variation of constants for the diagonal term gives strictly positive scalar factors. Iterating the time integral from zero initial data preserves the nonnegative cone. The iterates converge in $L^2$ uniformly on the fixed time interval by the bounded-operator exponential series estimate. Since $S$ is arbitrary this proves $d_n\ge0$ almost everywhere.

For real $R>a$, Fourier inversion thus gives $(-1)^j\partial_R^j D_n(R,\tau)\ge0$ for every $j\ge0$. These integrals converge absolutely by the exponential damping from any intermediate vertical line between $a$ and $R$. Pass to the locally uniform limit with derivatives and then allow $a$ to approach $p$. At $\tau=0$ all these inequalities are strict. Otherwise a nonnegative, nonincreasing signed derivative would vanish on a ray. Analyticity would make $\mathcal H(\cdot,0)$ a polynomial or identically zero, contradicting [(P2)](profile.md). This proves (Pos1).

## 4. Where the error is largest at a given scaled time

For real $R>p$ and $t\ne0$ we also have
$$
     |\mathcal H(R+it,0)|<\mathcal H(R,0).                          \tag{Pos8}
$$
In fact the line functions at $\tau=0$ converge weakly in $L^2$ to the limiting line function by (Pos6) and local uniform convergence. The Fourier image of the nonnegative cone in the preceding inverse representation retains its sign by weak closedness. More explicitly the transform of $\mathcal H(R+i\,\cdot,0)$ is nonnegative almost everywhere on the negative frequencies and zero on the positive ones. It is integrable by moving the line right from any intermediate $a'<R$ with $a'>p$, using the Fourier relation in §5 of [linear.md](linear.md). Its integral is nonzero by (Pos1). Equality in the triangle inequality at $t\ne0$ would require a constant phase $e^{it\omega}$ on a set of frequencies of positive Lebesgue measure, which is impossible.

Thus on a fixed vertical segment of observation arguments containing the real point and with $\mathfrak R\ne0$, the limiting modulus of the error divided by $\epsilon^{3/5}$ is uniquely maximized at the center $x=0$. Uniform convergence implies convergence of the maxima and of the maximizing scaled positions to their limiting values. The maximum assertion is for compact segments, with no claim on the unbounded tails of the physical wave.
