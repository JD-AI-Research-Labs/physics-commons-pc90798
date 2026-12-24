# Other analytic focusing laws and an open family of pulse shapes

This extension addresses part of Beyond 4(c) and 4(e) in [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820). It also includes ordinary fixed sech data for the **saturable** equation. The solutions considered here start with zero phase and are even in space.

## The statement

Let $V$ be any real analytic germ at zero with $V(0)=0$ and $V'(0)=1$. Consider the equation and observables in [the overview](README.md) with this $V$. For example one can take $V(u)=u+b u^2$ for either sign of $b$. There are a fixed sufficiently large $D$ and a fixed sufficiently small $\eta>0$ such that we can use initial amplitudes
$$
     A(x)=a\,G(\operatorname{sech}(x/M)),\qquad
     G(0)=0,\qquad \sup_{|z|<D}|G(z)-z|<\eta ,                     \tag{Gm1}
$$
where $G$ is holomorphic on the disc and real on the real axis. Take $a>0$ sufficiently small depending on $V$ and $M>0$ arbitrary, all data fixed independently of $\epsilon$. For the globally cubic law $V(u)=u$ the restriction on $a$ is unnecessary. The statement only uses $V$ in its given neighborhood until the indicated times. A constant added to $V$ would just change a spatially constant phase.

The first catastrophe, the hodograph chart, the signs there, and the precritical expansion in [the overview](README.md) hold with this law. The local analogue of (H2) has the prescribed common radius when $M$ is sufficiently large, as in [datum.md, §3](datum.md). Define $s,q,\Lambda,r,\kappa,c$ using the actual $V$ and actual critical state as in the overview. The formula on compact subsets of $\operatorname{Re}\xi>p_{\rm pole}$ is
$$
 \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)=6ic\epsilon^{2/5}\Omega(\xi)
   +\epsilon^{3/5}\frac{6ic\mu\mathfrak R}{\sqrt{\beta\kappa^3}}\,
                                      \mathcal H(\xi,0)
   +o(\epsilon^{3/5}),                                              \tag{Gm2}
$$
where $\mu=2\sqrt{sr}$, $\beta=1/(8s)$ and $\mathcal H$ is the **same function** as in [(Lin13)](linear.md) and [(P2)](profile.md). The coefficient distinguishing the laws is
$$
             \mathfrak R=-\frac{u_0(4 V''(u_0)+u_0 V'''(u_0))}
                                      {2s\Lambda}.                  \tag{Gm3}
$$
Consequently the $O(\epsilon^{4/5})$ error fails for every such law other than the cubic germ at sufficiently small amplitude, even for $G(z)=z$. For the cubic germ the result gives a little-$o(\epsilon^{3/5})$ error. It leaves the next order open in that case.

## 1. Normalization of the Cauchy curve

Here are the changes in the proof, with the uniform hypotheses of each stage verified. Use the odd analytic function and positive scaling
$$
 Q_A(b)=\int_0^b\sqrt{V'(w^2)}\,dw,\qquad
 \lambda=Q_A(aG(1)).
$$
The square root equals one at zero. Put $X=x/M$, $\tau=\lambda t/M$ and set
$$
 \begin{split}
 R=Q_A(\sqrt u)/\lambda,\quad W=v/\lambda,\quad
 F(n)=V(\lambda^2 n)/\lambda^2,\quad A_s(R)=Q_A^{-1}(\lambda R)/\lambda,\\
 B_s=A_s F'(A_s^2),\qquad C=A_s\sqrt{F'(A_s^2)},\qquad
 H(z)=Q_A(aG(z))/\lambda .
 \end{split}
$$
These are analytic on any required fixed bounded discs after first choosing $D$ large enough for $G$, then $\eta$ small and finally $a$ small. The inverse uses its germ at zero. With these choices $A_s,B_s,C,H$ can be made arbitrarily close to the identity with every prescribed finite number of derivatives on the smaller discs, and $F(n)$ arbitrarily close to $n$. This follows from $Q_A(b)=b+O(b^3)$, Cauchy estimates and $\lambda/a=G(1)+O(a^2)$. In the cubic case these bounds use only the smallness of $\eta$, since $Q_A(b)=b$. We have $H(0)=0,H(1)=1$, and $G'(z)>0$ on $[0,1]$. Thus the datum is positive and has exponential tails with all derivatives.

Equation (D2) of [datum.md](datum.md) holds with this $C$ and initial $R=H(\operatorname{sech}X)$. Indeed $R_u=C/(2u)$ and $\lambda^2 C^2=u V'(u)$. The cosine coordinates for $R,W$ are unchanged. In (D3) let $X(a',0)=X_0(a')$ where $a'$ is the angle called $a$ in that proof. This function is determined by
$$
            \operatorname{sech} X_0(a')=H^{-1}(\cos a'),\qquad
                    X_0(0)=0,\quad X_0'(0)>0.
$$
It is analytic and odd on every fixed closed rectangle used there inside $|\operatorname{Re}a'|<\pi/2$, and close to $\operatorname{arctanh}(\sin a')$ with all needed derivatives. To see this, take a slightly larger such rectangle and a disc containing the range of its cosine with margin. The inverse $J=H^{-1}$ exists on that disc with $J(0)=0,J(1)=1$ by closeness to the identity on a larger disc (use Rouché's theorem and $H'$ close to one). On the rectangle put
$$
 D_0(a')=\sin a'\sqrt{\frac{1-J(\cos a')^2}{1-\cos^2 a'}},
                  \qquad X_0'=\frac{D_0'}{1-D_0^2}.
$$
The removable quotient is uniformly close to one by $J(1)=1$ and the derivative bound, since $-1$ is outside the cosine image. The denominator in $X_0'$ stays away from zero. The primitive from zero is odd and has $\tanh X_0=D_0$ by integration or analytic continuation, giving the desired branch. This verifies the initial inversion at the maximum too.

Replace $\sec a'$ in the Cauchy derivative of (D4) by $X_0'(a')$. The integral construction there has the same factorial majorant on fixed rectangles and gives convergence to the cubic base in every fixed derivative order on the smaller rectangles as the deformations tend to zero. This uses uniform convergence of each iterate and then the uniform series bound. No assumption of analytic dependence on an infinite-dimensional parameter is needed.

## 2. First catastrophe and strip estimates

In the tails the same rescaling $z=e^{\mp X}=\sigma \xi$ replaces the data for $R/\sigma$ by $H(2\sigma\xi/(1+\sigma^2\xi^2))/\sigma$ and the coefficient $C$ by $C(\sigma r)/\sigma$. These expressions are analytic at $\sigma=0$ with uniform bounds on a fixed polydisc. Cauchy–Kovalevskaya in the small time $\sigma\tau$ gives the same uniform tail charts. Uniformity here follows from the power-series majorant with coefficients bounded by the common Cauchy bounds. Equivalently, if uniformity failed on a sequence of laws and shapes converging to the base on the discs, the same analytic majorant would work for the whole sequence. The tail coefficient of $R$ is now $2H'(0)>0$, and $W=O(\tau z^2)$ as before.

This also makes the choice of finite discs in §1 unambiguous. First use the tail proof with common bounds on small fixed discs about zero. Choose the bounded spatial region to overlap those tails, and use the explicit cubic inverse there, (D5) and (S6), to choose the finitely many rectangles with margins from [datum.md](datum.md) and [strip.md](strip.md). The labels have real parts strictly inside $(-\pi/2,\pi/2)$ on the requisite compact sets, including the terminal chart. Now enlarge $D$ to include all required cosine values with room for inversion. These choices precede the smallness choices for the deformations.

In the notation of (D3)–(D6), evenness of $T$ in the first angle and oddness in the second, and the opposite parities for $X$, still follow by uniqueness. The compact maximum argument of §2 there thus gives the same first critical point $(0,B)$ with $T_{bb}=-k<0$. The Hessian at that point has $T_{a'a'}=k$ and $T_{a'b}=0$ by (D4) and symmetry. The real map before the maximum remains increasing along time slices by the same Jacobian formula, with the tails already controlled. The hodograph construction of §3 now uses $dR/du=C/(2u)$ as above. It gives the same sign of $f_{vvv}$ and hence $r>0$. Its small state disc is independent of $M$, so the common-radius argument is unchanged.

We give details on which strip comparisons are stable, since mere analytic continuation on fixed smaller strips would be insufficient.

* Equations (S3), (S7) and the expansions for $T,X,Y$ in (S9) follow from the same first and second derivatives in (D3)–(D4), with $J=2\tau_*\sinh B$ in the notation of (S3). In particular $C_*>0$. The entire reference curve $a'=iD', b=B-D'$ uses the fixed incoming label $a'+ib=iB$ and reaches the initial curve at $b=0$. Strict monotonicities along the regular part persist by uniform convergence. At the endpoint the time has the quadratic change in (S3), by the Hessian just computed. The Jacobian quotient (S8) at the moving endpoint has the same signs. In the factor $\mathcal T_b+\mathcal T_{D'}$ the constant and linear terms vanish by that Hessian for every deformation. The quadratic coefficient stays positive by continuity from $3\sqrt 2/4$ at the cubic base.
* Away from the terminal point the compact inverse and the strict comparisons of §§2–3 of [strip.md](strip.md) use the explicit cubic solution only as a reference. The inverse above gives precisely the needed convergence with derivatives, including for $P=-W/\tau$ at time zero since $W$ vanishes there. The strict quadratic gaps persist by the same real and imaginary symmetries. The tails retain exponential decay and a nonzero leading term, which also rules out zeros of the background amplitude there. On bounded parts use the positive real part of $R$ at the base and $A_s(R)/R$ close to one.
* At the shrinking end the three functions $A_s,B_s,C$ are real on the imaginary axis of the spatial variable and have strictly positive derivatives **as functions of $R$ at $R_*$**. Thus each coefficient $c_F$ in (S9) is positive. Its uniform analytic remainders follow from the inverse on the same relative discs as in (S7). The two minima and the endpoint positivity of §4 therefore apply without any further change. The injectivity and inclusion argument in §5 proves (S1) for the new functions. In particular the maxima are exact, even arbitrarily close to the terminal time.

## 3. Analytic coefficients and physical labels

In the wave construction (W2) use the new $F$. All the matrices are uniformly regular on fixed neighborhoods of the required bounded scaled fields. Indeed the background stays in a fixed bounded set, the perturbations in the estimates are small in supremum, and on any required larger fixed disc $F$ can be taken as close to the identity as needed. For the cubic case it is already the identity. The geometric expansions for rational coefficients in the analytic Sobolev estimates can be replaced by convergent Taylor expansions at the background. Explicitly, on a fixed smaller neighborhood the coefficients of order $j$ in increments are bounded by $C^{j+1}$, also after any fixed number of derivatives in the background variables, by Cauchy's estimate with a spare margin. Subtract the constant at spatial infinity before taking the Sobolev norm of a coefficient. At fixed earlier times the chain rule, exponential decay and the Sobolev product bound then give at most $C_k^{j+1}$ in the strip norm. This suffices for the small perturbation sums of [wave.md](wave.md). For the shrinking strips the same derivative bounds apply with the spatial weights of [window.md](window.md) and [energy.md](energy.md), by the chain rule. Their finite Taylor remainders can also be taken in integral form along the small increments. Large but fixed orders require smaller $\epsilon$, with the background and law already fixed.

The metric is still given by $\theta=\sqrt{B_s/A_s}$ at the upper imaginary point since $A_s B_s=C^2$. The pointwise diagonal conjugation on the regular parts in [amplitude.md](amplitude.md) now uses $2\sqrt{F'(A_s^2)}$, analytic and bounded away from zero even in the tails. In [smooth.md](smooth.md) the three functions of the scaled amplitude used in (Sm2) are $b,bF'(b^2),b\sqrt{F'(b^2)}$. In (G6) of [symbol.md](symbol.md) the crucial common sign of the imaginary parts of $A_s$ and $B_s$ follows by integrating the derivative of $bF'(b^2)$ on vertical segments. Its real part as a derivative is strictly positive on the common bounded disc by closeness to the identity. The strict gap away from the imaginary point follows from §2. Thus the frequency metric, the cancellation of the skew rotation and the estimates in (G7)–(G10) and (L1)–(L4) all apply.

For the fixed scaled product norms in the shrinking-strip estimates the Taylor coefficient bounds are uniform as well. On lines with horizontal derivative $l^2\partial_X$ in the norm, the background has bounded scaled derivatives to each fixed order. Here $l^2$ denotes the relevant spatial scale of the estimate in use. Coefficient derivatives in this scale are bounded by $C_k b_0^{-j}$ for some fixed $b_0>0$, by the same Cauchy argument and the product rule. Multiplication through order $k$ therefore has this bound. The increment series converge for sufficiently small norm after including the algebra factor $O(1/l)$ in the norm of the increments. For the finite hierarchy evaluated at a point with its local derivative scale, the parameter-circle argument of [hybrid.md](hybrid.md) applies directly.

For the physical labels replace $\arctan b$ by $Q_A(b)$, and in (J2) take
$$
     D_b=\sqrt{V'(b^2)},\quad S_b=bD_b,\quad
     L(u)=\frac{3V'(u)+uV''(u)}{4V'(u)},\quad q(u)=\sqrt{V'(u)/u}.
$$
Here $b$ as a subscript is the amplitude argument, so in (J2) the quantities are $D_a,S_a$ with $a$ the real amplitude field of that equation. We have $a_P=a_M=-1/(4D_a)$, $u_p=u_m=-1/(2q(u))$, $b_{+,p}=-iL(u)$ and $S_m=(1-2L(u))/2$ with $S(u)=\sqrt{uV'(u)}$. These follow by differentiation. Equations (O3)–(O5) and the inverse-derivative expansions consequently hold with $\Gamma=L/(2S)$. The label changes are uniformly analytic on the required amplitude ranges, also near zero when written in amplitude variables. When using density coordinates and reciprocals near the critical state the density is separated from zero for each fixed datum. The tail coefficient of the amplitude is nonzero, so the cancellation of the order-two term in the differentiated quotient in [uniform.md](uniform.md) is unchanged.

At small amplitude $L$ at the critical state is close to $3/4$, in particular $1/2<L<1$. This gives the strict speed gain needed in [tails.md](tails.md). In the cubic case $L=3/4$ at every amplitude. Since $4sL=\Lambda/q$ and $\beta=Lq/(2\Lambda)$, the recurrence in (M1), the limit equation (K1) and its uniqueness proof apply verbatim with the new constants. The global coefficient estimates of [uniform.md](uniform.md) and [amplitude.md](amplitude.md) use the inverse identities above and the same two incoming paths. Thus the fixed-multiple comparison in [edge.md](edge.md), the inner identification and the continuation of [extension.md](extension.md) give the leading limit on the same half-plane. The complex amplitude stays bounded in scaled variables throughout, by the precritical estimates and the bounds relative to the filtered reference.

For a law specified only as a germ this argument constructs the wave on the times under consideration. For instance extend $V$ smoothly with a cutoff outside a sufficiently small fixed neighborhood of zero, using it unchanged in the analytic range of the scaled construction. The extended wave nonlinearity is Lipschitz on the complex plane, so the integral equation with the free unitary group gives uniqueness in $L^2$. The reconstructed waves have $|\psi|\le C\lambda$ and hence solve the original equation for all sufficiently small $a$. The germ which is exactly cubic can be taken globally cubic for the arbitrary-amplitude statement, with uniqueness as in [cubic.md](cubic.md). Arbitrary amplitudes for that statement presume that the law really is cubic throughout the needed range.

## 4. The next profile

In [match.md](match.md) the shifted roots depend on $D/\alpha,E/\alpha$ through (O3) and (O4). Their estimates, the order-$2j$ source calculation (A7), and the transverse odd equation after (A10) use only the identities above. The leading third-derivative coefficient is $-iK_0^3/(8s)$ in (A7) as before. In (J2) the two pressure differences are still quadratic in the odd amplitude. The linear Taylor polynomial of $-i/(8S_aD_a)$ in (J5) is taken with the new law. The cancellation in (J12) and in §5 of [composite.md](composite.md) is the identity $(-iS_a)(-i/(8S_aD_a))=-1/(8D_a)$. The remainder estimates use only bounded derivatives and the same factors $g^2\lesssim h$. This transfers (A1)–(A10), (J1)–(J12), the [stability estimate](stability.md), and (C1)–(C14), without needing the refined saturable coefficient (O10).

Finally the endpoint value of the opposite label and the limit in (Lin6) depend only on $s,r$ by (O4). In (Lin9) the derivative of the pressure coefficient uses $S_m$ above. The subtraction in §4 of [linear.md](linear.md) therefore yields
$$
 \mathfrak R=\frac{3-4L}{2s}+\frac{L_m}{L},\qquad
                   L_m=-L'(u_0)/(2q).
$$
Writing $A_0(u)=uV''(u)/V'(u)$ gives $4L=3+A_0$ and
$$
 \mathfrak R=-\frac{A_0(3+A_0)+u_0 A_0'}{2s(3+A_0)}
             =-\frac{u_0(4V''+u_0 V''')}{2s\Lambda}
$$
at $u_0$. This proves (Gm3), including its sign. For the saturable law this is $\sqrt{u_0}(4+u_0)/(3+u_0)$. For nonzero $\mathfrak R$ the unique solution of (Lin2) is the indicated multiple of the universal solution by (Lin13). For zero $\mathfrak R$, uniqueness in (Lin2) directly gives $U=0$. Propagation by [profile.md, §1](profile.md) proves (Gm2) in either case.

If the first nonlinear coefficient of $V$ is $b u^m$ with $m\ge2$ and $b\ne0$, then
$$
             4V''(u)+uV'''(u)
            =b m(m-1)(m+2) u^{m-2}+O(u^{m-1}).
$$
The critical density $u_0=\lambda^2 A_s(R_*)^2$ is positive and tends to zero with $a$. Thus (Gm3) is nonzero for all sufficiently small $a$. Equation (P2) shows that the next profile is then nonzero on every sufficiently large fixed positive argument. This proves the claimed failure of the stronger error bound.
