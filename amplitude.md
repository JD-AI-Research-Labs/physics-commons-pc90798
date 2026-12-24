# Returning from density and velocity to the complex amplitude

Use $\rho=\tau_*-\tau$ and the strip of [strip.md](strip.md). In this file let
$$
     \ell=(\rho^2+y(\tau)-|\operatorname{Im}X|+|\operatorname{Re}X|)^{1/2}
$$
near the terminal point. The letter $X$ denotes the complex scaled position. The coefficients $U_n$ use powers of $\nu=\epsilon/(\lambda M)$ as in [wave.md](wave.md). For any fixed nonnegative integer $k$ we have, near that point in the whole closed strip at $\tau<\tau_*$,
$$
 \begin{split}
 |\partial_X^k U_{2j}|&\le C_{j,k}\ell^{1-5j-2k} \qquad (j\ge1),\\
 |\partial_X^k U_{2j+1}|&\le C_{j,k}\ell^{-1-5j-2k}\qquad (j\ge0).
 \end{split}                                                       \tag{B1}
$$
Outside that neighborhood the bounds are uniform, with exponential decay in the two tails. In particular at heights at most $y-c\Delta$ one may use $(\rho^2+\Delta)^{1/2}$ in place of $\ell$ on the right, with constants depending on $c>0$. The indices in this estimate refer to the complex amplitude equations, which have a first-order imaginary amplitude even though the observables have only even powers.

## 1. Regular regions

We give the uniform estimate away from the terminal point first. For each fixed earlier time interval all the coefficients in (W5) are analytic through the closed strip by the argument of [outer.md, §1](outer.md). Their initial values after degree zero vanish. The principal matrix in the hierarchy has eigenvalues $W,W+iC,W-iC$. Its two by two block on velocity and real amplitude becomes
$$
       \begin{pmatrix}W&-C\\ C&W\end{pmatrix}
$$
by diagonal conjugation with entries $1,2/(1+\lambda^2 A_s^2)$. This matrix is diagonalized by a constant change of basis and neither change is singular at small amplitude. Apply them to each linear system and include the derivatives of the changes as order-zero terms.

By (S1) the three complex transport velocities have imaginary parts of absolute value at most $-y'$. Thus every backward characteristic stays in the closed strip. This follows by the inward inequality on the two boundary lines in reversed time, or by integrating the bound up to the first possible exit and using a local Lipschitz comparison at contact. The velocities are uniformly bounded. Coefficients and their derivatives are bounded on every regular part by [the strip construction](strip.md), including in the limit $\tau\uparrow\tau_*$ off the origin. On any window away from the origin in real part at late times take a backward time interval so short that the entire expanding region of dependence misses a smaller neighborhood of the origin. Specifically enlarge the real-part interval on both sides at a speed exceeding the velocity bound, and take this interval back to a **fixed** earlier time. In the tails the same enlargement over the full time interval stays within the tails for all sufficiently large initial distances from the center.

Integrate each diagonalized equation on its characteristics. Include derivatives through order $k$ by differentiating the equations, which adds only couplings of order at most $k$ to that system. The forcing from lower expansion orders is bounded by induction using all fixed derivative orders. Taking the maximum over the backward region and applying Gronwall gives the regular bounds. In the tails use the same proof starting from zero data for positive orders, with the background and forcing $O(e^{-|\operatorname{Re}X|})$. The weight changes by at most a constant along every path in the expanding region. This proves the claimed tail bounds at every fixed order. These arguments also supply uniform regular data for the local calculation in [uniform.md](uniform.md), independently of any estimates at the singular point.

## 2. A phase difference with transverse transport

Near the terminal point the background scaled density stays away from zero. Work with formal series in $\nu$, writing $n=u^\epsilon/\lambda^2$, $c_f=v^\epsilon/\lambda$, $w$ for the velocity from (W2) and
$$
   a+ib=\sqrt n \,\exp(i\zeta/\nu),\qquad \zeta=\sum_{j\ge1}\nu^{2j}\zeta_j .
$$
Use the analytic square root equal to $A_s$ at degree zero. The definition of $\zeta$ uses the formal logarithm at one, with zero constant term before multiplication by $\nu$. The product $(a+ib)(a-ib)=n$ and parity give the even series for $\zeta$. These are identities for the coefficients of the hierarchy and do not require a zero-free complex extension of the actual wave.

By [uniform.md](uniform.md), the coefficients $n_j,c_{f,j}$ of $\nu^{2j}$ for $j\ge1$ and their $k$th spatial derivatives are bounded by $C_{j,k}\ell^{1-5j-2k}$. Indeed the analytic inverse from the two labels has bounded derivatives, a product of $l$ positive-order terms with total order $j$ costs $\ell^{l-5j}$, and the conversion from $\epsilon$ to $\nu$ contributes fixed constants. The background values are bounded and their positive derivatives cost $\ell^{1-2k}$ as in (P2) of [window.md](window.md). The proof there applies with the deficit $y-|\operatorname{Im}X|$ at the point, even when zero. For $U_0$ it also gives $|W_X|\le C/\ell$.

Subtracting the phase equations, or substituting the polar series directly into (W2), gives
$$
 \begin{split}
       c_f&=w+\zeta_X,\\
 (\partial_\tau+W\partial_X)\zeta
       &=\frac{\nu^2}{2}\frac{(\sqrt n)_{XX}}{\sqrt n}
          -(c_f-W)\zeta_X+\tfrac12\zeta_X^2 .                      \tag{B2}
 \end{split}
$$
In fact the total phase has velocity $c_f$ and its time derivative is $F(n)-c_f^2/2+\nu^2(\sqrt n)_{XX}/(2\sqrt n)$, whereas the phase of (W2) has time derivative $F(n)-w^2/2$. This gives the indicated signs without a time-dependent undetermined constant. One may carry out the formal substitution on the real slice and continue the coefficient identities analytically.

We claim
$$
                 |\partial_X^k\zeta_j|\le C_{j,k}\ell^{4-5j-2k}.    \tag{B3}
$$
The essential point is that the velocity $W$ misses both incoming characteristic speeds by a fixed amount in imaginary part. For a terminal point of weight $\ell_0$ and a backward time displacement $r\ge0$, along the $W$ characteristic in this neighborhood we have
$$
                   \ell(r)^2\ge c(\ell_0^2+r).                      \tag{B4}
$$
Indeed the deficit $y-|\operatorname{Im}X|$ increases at rate at least $C(iy,\tau)$ by (S1), bounded below by a positive constant here. This holds almost everywhere, including at imaginary-part sign changes by absolute continuity. The real part changes by at most a constant times $r$, and $\rho$ increases. Combining the bound by $c r$ with the initial bound minus a constant times $r$ proves (B4).

Prove (B3) inductively first in $j$, then in $k$. The differentiated forcing in (B2) has size at most $C\ell^{2-5j-2k}$. For the term at order $j-1$ with two derivatives on the square root this follows from $1-5(j-1)-4=2-5j$, also at $j=1$ by the background bound. A factor from the reciprocal costs at most the corresponding negative power for its order. In the other two products the exponents before $k$ differentiations are at least $3-5j$ and $4-5j$. Commuting $k$ derivatives with transport adds a term $-kW_X\partial_X^k\zeta_j$, whose coefficient is integrable uniformly by (B4). Terms with two or more derivatives on $W$ have exponent at least $3-5j-2k$ by induction on $k$. Integrate back until hitting a fixed earlier time or the regular spatial boundary of the neighborhood, where the data are bounded by §1. The source integral is bounded by
$$
             C\int_0^{O(1)}(\ell_0^2+r)^{(2-5j-2k)/2}\,dr
                       \le C'\ell_0^{4-5j-2k}.
$$
This proves (B3).

## 3. Accounting for the powers

The term $\zeta_{j,X}$ in the even velocity coefficient costs $\ell^{2-5j}$, which suffices by (B2). For the amplitude, a product of $l$ phase factors $\nu^{2i-1}\zeta_i$ in the exponential, has exponent in $\ell$ equal to $4l-5\sum i$. At total power $n_*$ of $\nu$ in this product the exponent is $(3l-5n_*)/2$. Thus at an odd power $2j+1$ it is at least $-1-5j$, and at an even power $2j$ with $l>0$ at least $3-5j$. Multiplication by the square root series preserves the required bounds, including the term with no phase factors, and each spatial derivative costs at most $\ell^{-2}$. This proves (B1).
