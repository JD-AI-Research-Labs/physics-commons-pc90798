# The first correction as a forced linear evolution

For the fixed saturable pulses use the physical constants of [outer.md](outer.md), the convention (I1) of [inner.md](inner.md) and
$$
 \delta=\epsilon^{2/5},\quad d=\delta^2,\quad \rho=t_0-t=\delta T,\quad
 Z=(Y(t)-ix)/d,\qquad z=Z+\tfrac12 rL^2T^2 .
$$
Here $L=L(u_0)$, $s=S(u_0)$, $\beta=1/(8s)$ and
$$
 f(z)=-6c\,\Omega(\kappa z),\quad f_0(z)=\sqrt{2rz},\quad
 P(Z,T)=f(z)-rLT,\quad P_0(Z,T)=f_0(z)-rLT .
$$
Only $f_0,P_0$ require restriction to a right half-plane with positive real part. Use the physical label $p^\epsilon=2(\arctan\sqrt{u_0}-\arctan\sqrt{u^\epsilon})+iv^\epsilon$ and its opposite $m^\epsilon$ as in (I2). Write
$$
 \mu=2\sqrt{sr},\qquad S_m=(1-2L)/2,\qquad
 L_m=\left.\partial_m L(u(p,m))\right|_{p=m=0},\qquad
 \mathfrak R=\frac{3-4L}{2s}+\frac{L_m}{L}
             =\sqrt{u_0}\,\frac{4+u_0}{3+u_0}.
$$
The last coefficient is $R_*^{\rm out}$ of (O10).

**Result.** Let $R_1$ be sufficiently large. The function $U$ specified below has an explicit convergent integral construction in §5 using only $f$ and the pulse constants. For any sufficiently large fixed $A_1$, for $A\ge A_1$ and complex $X_r$ with $|\operatorname{Im} X_r|<sA-R_1$,
$$
 \frac{p^\epsilon(dX_r,t_0-dA)}{\delta}
    = f(sA-iX_r)+\sqrt\delta\,U(sA-iX_r,0)+o(\sqrt\delta) .          \tag{Lin1}
$$
This holds locally uniformly, including at the initial choice of $A=A_1$. Thus the correction in the **unscaled observable** on this incoming real slice is $\delta^{3/2}\Psi(\xi_\epsilon)$ with
$$
                   \Psi(\xi)=-iU(\xi/\kappa,0).
$$
The function $U$ solves
$$
 U_T+L(PU)_Z+\beta U_{ZZZ}
        =\mu\beta\mathfrak R\sqrt T\, f'''(Z+\tfrac12rL^2T^2),
 \qquad
 \|U(R+i\,\cdot,T)\|_2\le C(T^2+R)^{-5/4}                           \tag{Lin2}
$$
for $T\ge0$, with the norm condition for all sufficiently large $R$. These conditions determine $U$ uniquely among solutions continuous in $Z,T$ and holomorphic in $Z$ on a common right half-plane, with the equation imposed for $T>0$. The construction below defines $U$ throughout every open right half-plane of holomorphy of $f$. In particular it applies for $\operatorname{Re} Z>p_{\rm pole}/\kappa$ with the [rightmost pole](pole.md) of the leading profile. The identification with the physical wave in (Lin1) itself needs only large positive real parts.

## 1. Estimates in a recessed region

Write
$$
 P^\delta=p^\epsilon/\delta,\quad P_0^\delta=p/\delta,\qquad
 W^\delta=(P^\delta-P)/\sqrt\delta,\quad
 W_0^\delta=(P_0^\delta-P_0)/\sqrt\delta,
 \qquad x=-iY+i d Z .
$$
Here $p,m$ denote the background labels. For each fixed upper bound on $T$ we first work on bounded sets of $Z$ subject to
$$
 T\ge A_1\delta,\qquad
 \operatorname{Re}Z\ge R_1,\qquad
 2Y/d-\operatorname{Re} Z\ge R_1.                                  \tag{Lin3}
$$
All fixed thresholds can be taken with margin, so slightly enlarged discs with a smaller threshold may be used. The identities $F_0^+=\delta P_0$ and $\mathcal F_+=\delta P$ use the notation of [hybrid.md](hybrid.md). In this region $h_+\asymp\delta$ with bounded-set constants and $g\lesssim\sqrt{\delta(T+\delta)}$ in (A3) of [match.md](match.md). Hence $W_0^\delta=O(\sqrt{T+\delta})$.

We have local boundedness of $W^\delta$ in the same region. Moreover any locally uniform limits for $T>0$ satisfy
$$
 \|(W-W_0)(R+i\,\cdot,T)\|_2\le C(T^2+R)^{-5/4}
                       \quad(R\ge R_1,\ T>0),                     \tag{Lin4}
$$
with a constant independent of $R,T$. We give the details to justify the uniformity at large $T$ and on entire vertical lines.

Use [stability.md, (R2)](stability.md) in physical units at sufficiently large fixed order, with $n=2N+2$. In (Lin3) use a fixed clearance parameter in (J1) below the available margin and take $A_1$ sufficiently large. For (Lin4) at each fixed $T>0,\ \operatorname{Re} Z=R\ge R_1$ use the clearance parameter **$R$ itself** in physical units, increasing $R_1$ if necessary and choosing $2c_*<1$. Then $\rho\ge Rd$ for all sufficiently small $\delta$, the line in physical space lies in the lower half and
$$
 \ell=\delta\sqrt{T^2+R},\qquad \eta=\epsilon\ell^{-5/2},\qquad
 h^2=\delta^2(T^2+R+|\operatorname{Im} Z|).
$$
The relevant continuations are consistent for different parameters by [tails.md, §1](tails.md). In a fixed neighborhood of the terminal point, using (J5),
$$
 \delta^{3/2}(W^\delta-W_0^\delta)
  =\sum_{j=1}^N\epsilon^{2j}(p_j-F_j^+)
        +\frac{\beta\epsilon^2}{2s}\partial_x^2J_-+E_s+E_b .        \tag{Lin5}
$$
Here $E_s$ is the difference of the exact and trial Grenier plus labels, and $E_b$ is the exact physical label minus the exact Grenier label. In particular $E_s$ is bounded by $C_N\ell^{3/2}\eta^n$ pointwise and by $C_N\ell^{5/2}\eta^n$ in physical $L^2$, by (R2) and the bounded differential of the analytic change of labels. The imaginary amplitude costs $O(\ell^{3/2}\eta)$ and its first derivative $O(\ell^{-1/2}\eta)$ by (B1), (J4)–(J5) and (R2). The real amplitude is close to $\sqrt{u_0}$ locally and its derivative is $O(\ell^{-1})$. Thus (W7) gives $E_b=O(\ell^2\eta^2)$, from the square of the imaginary amplitude and the differentiated velocity correction. The crossed term in (Lin5) costs $O(h^2\eta_h^n)$ by (J4). After division by $\delta^{3/2}$ these last two contributions tend to zero on bounded segments at fixed $R,T$.

By (A1) the divided terms of the sum in (Lin5) are bounded by
$$
                 C_j(T^2+R+|\operatorname{Im}Z|)^{3/4-5j/2}.
$$
Their vertical $L^2$ norms on any fixed segment cost at most $C_j(T^2+R)^{5/4-5j/2}$. The change of measure and amplitude costs $\delta^{-5/2}$ for $E_s$, so its divided vertical norm is at most $C_N(T^2+R)^{5/4-5n/4}$. Passing to the limit on each fixed segment, then exhausting the vertical line, proves (Lin4). For the local boundedness throughout (Lin3) all these pointwise estimates apply simply with $h\asymp\ell\asymp\delta$ on the bounded windows, including windows meeting the upper half. Holomorphy gives the local spatial derivative bounds on smaller discs.

## 2. The opposite characteristic at the next order

In (Lin3) the lower endpoint has labels $0,m_b$ with
$$
      m_b=\mu\sqrt{\delta T}+O(\delta T),\qquad
                    b_+(0,m_b)=-iY' .
$$
We will use, including any fixed number of $Z$ derivatives locally,
$$
 \begin{split}
    |m^\epsilon-m_b|+|m-m_b|&\le C\delta^{3/2}/\sqrt T,\\
    \frac{m^\epsilon-m_b}{\delta^{3/2}},\
    \frac{m-m_b}{\delta^{3/2}}
           &\longrightarrow N(Z,T)=-\frac{rZ}{\mu\sqrt T}
                                  \quad(T>0).
 \end{split}                                                       \tag{Lin6}
$$
The limit is locally uniform in the open region. The bound also applies at $T$ of order $\delta$.

In the lower half use $m-m_b=O(h^2/g)$ from (A3). For $T$ bounded away from zero the derivative $m_x=-K/E$ on the segment from the endpoint satisfies $E=\alpha m_b(1+o(1))$, $\alpha=1/(2sr)$, by (O4), (A3). Integration from $-iY$ to $-iY+idZ$ gives the asserted limit for the background since $-iK_0/\alpha=-r$.

For the exact error in the lower half we claim
$$
               |m^\epsilon-m|\lesssim\delta^2+\delta^3/T^2.         \tag{Lin7}
$$
Follow the background minus velocity backwards up to the real line. Near the terminal point its imaginary part approaches $-s$, so this takes time $O(\rho)$, and the path stays near the terminal point. At backward duration $t'$ its deficit $D_c=Y+\operatorname{Im}x$ from the lower boundary satisfies $D_c\gtrsim R_1d+t'$ by the strictly inward speed. At each point use the uniform version of (I2) from (T1), (T1a) with a gap parameter equal to a small fixed multiple of $D_c$. Indeed $D_c\lesssim \rho+t'$ and the multiple can be chosen to keep the required time margin and leave discs of radius $c D_c$ in space. Its ratio to $d$ is sufficiently large by the choice of $R_1$. The constants of (T1), (T1a) are uniform for all such ratios. The proof of (I2) then gives
$$
 |p^\epsilon-p|+|m^\epsilon-m|\lesssim\epsilon^2 D_c^{-2}
$$
on the smaller discs, as the squared length parameter there is bounded below by a constant times $D_c$. Both exact labels have derivatives of order $k=1,2,3$ of size $O(D_c^{1/2-k})$ by (U1), Cauchy estimates and $\epsilon^2\lesssim D_c^{5/2}$. The density stays away from zero. Along the path the forcing for $m^\epsilon-m$ is therefore $O(\epsilon^2 D_c^{-5/2})$, both for the quantum pressure and for the change of speed times $m_x^\epsilon$. The integral is at most $C\epsilon^2d^{-3/2}=C\delta^2$. At the earlier endpoint on the real line $D_c\gtrsim\rho$, giving $C\epsilon^2\rho^{-2}=C\delta^3/T^2$ there. This proves (Lin7). It is $o(\delta^{3/2})$ for fixed positive $T$ and is bounded by $C\delta^{3/2}/\sqrt T$ for $A_1\delta\le T\le T_b$ with $T_b$ fixed.

If the point is in the upper half, bounded $Z$ implies $Y\lesssim d$ and hence $T=O(\delta)$. The background labels and $m_b$ are $O(\delta)$ by (A4), and the exact label differences are $O(\delta)$ by (I2). This suffices for the bound in (Lin6). Spatial derivatives follow by Cauchy estimates with the available margin.

## 3. Limiting linear equations

Moving the pressure term in (I5) and multiplying by $-1$ gives
$$
 P^\delta_T+i\delta^{-1}
   (b_+(p^\epsilon,m^\epsilon)-b_+(0,m_b))P^\delta_Z
                             +i\epsilon^2 G[u^\epsilon]=0 .
$$
At $T>0$ on compact subsets, (Lin6) and $b_{+,p}=-iL(u)$ give
$$
 i\delta^{-1}(b_+-b_+(0,m_b))
  = L P^\delta+\sqrt\delta
       \big(L_m\mu\sqrt T\,P^\delta-(1-L)N\big)+o(\sqrt\delta).
$$
For the pressure, each positive $Z$ derivative of the density costs $O(\delta)$ on these sets. Using $\partial_x=-i d^{-1}\partial_Z$ and $u_p=u_m=-1/(2q(u))$, we obtain
$$
 \begin{split}
 i\epsilon^2 G[u^\epsilon]
    &=-\frac{u^\epsilon_{ZZZ}}{4\delta u^\epsilon}+O(\delta)\\
    &=\frac{1}{8S(u^\epsilon)}
                 \big(P^\delta_{ZZZ}+\delta^{-1}m^\epsilon_{ZZZ}\big)
                               +O(\delta)\\
    &=\beta P^\delta_{ZZZ}
         +\sqrt\delta\,\beta_m\mu\sqrt T\,P^\delta_{ZZZ}
                               +o(\sqrt\delta),\qquad
       \beta_m=-\beta S_m/s .
 \end{split}
$$
Here $N_{ZZZ}=0$. These computations for the background use $P_0^\delta,m$ and omit the pressure.

Throughout (Lin3), subtracting just the first terms of the two expansions leaves errors at most $C\sqrt\delta(1+T^{-1/2})$ by (Lin6). Indeed $m_b=O(\sqrt\delta)$, $m^\epsilon-m_b=O(\delta^{3/2}/\sqrt T)=O(\delta)$ and the same latter estimate holds for positive $Z$ derivatives. Subtract the equations for $P$ and $P_0$ and use the local bounds on the divided differences from §1. We get
$$
          |W^\delta_T|+|(W_0^\delta)_T|\le C(1+T^{-1/2}).           \tag{Lin8}
$$
This bound is integrable down to zero. Consequently from any sequence tending to zero we can extract limits $W,W_0$ locally uniformly on $T>0,\ \operatorname{Re}Z>R_1$, using compact exhaustion and holomorphy. These limits extend continuously to $T=0$, with $W_0(Z,0)=0$ by §1. The convergence holds also along sequences in (Lin3) with $T\to0$, on compact sets with a fixed margin. For this last assertion increase $T$ to a small fixed positive value at fixed $Z$. Both deficits in (Lin3) remain admissible since $Y$ increases in backward time. Then use (Lin8) and let the fixed positive value tend to zero.

For $T>0$ the equations for these limits follow by subtracting the leading equations, dividing by $\sqrt\delta$ and integrating in time on compact intervals. In particular
$$
 \begin{split}
 W_T+L(PW)_Z+\beta W_{ZZZ}
   &=-\mu\sqrt T\,\big(L_m P P_Z+\beta_m P_{ZZZ}\big)
                              +(1-L)N P_Z .                         \tag{Lin9}
 \end{split}
$$
For $W_0$ replace $P$ by $P_0$ and set $\beta=\beta_m=0$.

## 4. Subtracting the nondecaying part

Set $b_*=rL$, $\alpha_1=(1-L)/\mu^2$ and $\alpha_2=2(L_m+rL\alpha_1)/3$. Define
$$
 \begin{split}
 C_1&=-2r\mu\alpha_1,\qquad
 C_2=\mu r(2\alpha_1 b_*-\alpha_2),\qquad
 C_3=\mu(\alpha_2 b_*-\alpha_1 b_*^2),\\
 \mathcal V[F](Z,T)&=C_1\sqrt T\, z F'(z)+C_2 T^{3/2}
                                     +C_3 T^{5/2}F'(z).
 \end{split}
$$
Then $W_0=\mathcal V[f_0]$. For example, on the real characteristic $Z=y^2/(2r)+LT y$, $P_0=y$ is constant. The background equation following (Lin9) and the zero initial value give
$$
       W_0=-\mu\sqrt T(\alpha_1 y^2+\alpha_2 T y)
                                   (y/r+LT)^{-1}.
$$
Indeed $(y/r+LT)^{-1}=(P_0)_Z$, and multiplication of the equation along that characteristic by $y/r+LT$ gives the derivative of the numerator. The result equals $\mathcal V[f_0]$ using $f_0f_0'=r$ and $f_0^2=2rz$. For sufficiently large real $y$ the entire characteristic from $T=0$ lies in the prescribed half-plane. The identity theorem extends the equality for every fixed $T$.

Now put
$$
                      U=W-\mathcal V[f].
$$
At fixed $z$ the operator on the left of (Lin9) becomes $\partial_T+\mathcal A$ with
$\mathcal A v=L(fv)' +\beta v'''$. From $L f f'+\beta f'''=rL$,
$$
      \mathcal A f'=0,\qquad \mathcal A 1=L f',\qquad
      \mathcal A(zf')=rL+2\beta f''' .
$$
Thus the operator applied to $\mathcal V[f]$ gives
$$
 \tfrac12 C_1T^{-1/2}z f'
 +\sqrt T\,[C_1(rL+2\beta f''')+\tfrac32 C_2]
 +T^{3/2}(LC_2+\tfrac52 C_3) f'.
$$
In (Lin9) replace $Z$ by $z-rL^2T^2/2$ and $f f'$ by $r-(\beta/L)f'''$. Subtracting the last display cancels all terms other than
$$
   \mu\beta\left(4r\alpha_1+\frac{L_m}{L}
                    +\frac{S_m}{s}\right)\sqrt T\,f'''
                        =\mu\beta\mathfrak R\sqrt T\, f''' .
$$
In the original variables this gives (Lin2). For the norm condition, $f'-f_0'=O(|z|^{-3})$ by the large-argument estimate in [uniqueness.md](uniqueness.md) and Cauchy estimates in slightly larger closed subsectors. Thus for large $R$
$$
 \|\mathcal V[f]-\mathcal V[f_0]\|_{L^2(d\operatorname{Im} Z)}
 \lesssim \sqrt T\,(T^2+R)^{-3/2}
                  +T^{5/2}(T^2+R)^{-5/2}
 \lesssim (T^2+R)^{-5/4}
$$
on the line $\operatorname{Re}Z=R$. Apply (Lin4).

Uniqueness now follows by the backward estimate (K6)–(K8) of [uniqueness.md](uniqueness.md), with coefficient $P$ in place of the average and difference $D$ of two solutions of (Lin2). More explicitly, on sufficiently far right lines
$$
 \operatorname{Re}P\ge0,\qquad
 L|P_Z|\le T^{-1}+C(T^2+\operatorname{Re} Z)^{-3}.
$$
For each fixed $T_1>0$, Cauchy's formula as in (K5) bounds the vertical $L^2$ norms of $D$ and its first three derivatives by $C(T^2+R)^{-5/4}$ for $T\ge T_1$. This weaker exponent is still sufficient in the proof of (K7). For a cutoff of width $n$ on the imaginary axis the error there is bounded by
$$
     \frac Cn \int_R^\infty
         \big(\sqrt{T^2+x'}+\sqrt n\big)(T^2+x')^{-5/2}\,dx'
           =O(n^{-1/2}).
$$
The dispersive pairing has nonpositive limit by (K8). The same integrating factor argument therefore bounds $\|D(R+i\,\cdot,T_1)\|_2^2$ by $C_{T_1,R}T_2^2(T_2^2+R)^{-5/2}$ at every $T_2>T_1$. Letting $T_2\to\infty$ proves uniqueness, and continuity determines the trace.

All subsequential limits agree. At $t=t_0-dA$, $x=dX_r$, we have $T=\delta A$, $Z=sA-iX_r+O(\delta)$ on the indicated compact sets by the expansion of $Y$. By (Lin8) and $\mathcal V[f](Z,0)=0$ the limit of $W^\delta$ there is $U(sA-iX_r,0)$. Replacing $P$ by $f(sA-iX_r)$ costs $O(\delta)$ in the divided label, proving (Lin1). At real $X_r$ the two exact labels are conjugate and $O(\delta)$, so the polynomial observable differs from $-ip^\epsilon$ by $O(\delta^2)$. This proves the claimed sign and normalization. In particular [rate.md, (F2)](rate.md) shows that the incoming correction is nonzero for the saturable pulses.

## 5. Formula on the full half-plane of holomorphy

This construction requires only $f$ and explicit kernels. In particular it gives the values of $U(Z,0)$ without solving the original small-dispersion equation. Fix $a$ so that $f$ is holomorphic on a slightly larger right half-plane than $\operatorname{Re} Z>a$. Write
$$
      G(Z,T)=\mu\beta\mathfrak R\sqrt T\,f'''(Z+\tfrac12 rL^2T^2).
$$
Use the space of holomorphic functions on $\operatorname{Re} Z>a$ whose vertical $L^2$ norms are uniformly bounded, with the supremum of those norms. On the line $Z=R+iy$ take the Fourier transform with kernel $e^{-iy\omega}$. Each transform is supported on $\omega\le0$, and on moving the line by $u>0$ the transform is multiplied by $e^{u\omega}$. Indeed $\partial_R=-i\partial_y$ by holomorphy, so the Fourier relation follows first on bounded frequency intervals by differentiation in distributions. Uniform boundedness as $R\to\infty$ then excludes positive frequencies. These relations also give $L^2$ bounds for all fixed derivatives on inner lines. The space is complete by local Cauchy estimates and completeness of $L^2$ on the lines.

Define $\mathcal K_v$ on each line by the multiplier $e^{\beta v\omega^3}$ on $\omega\le0$, $v\ge0$. This preserves the space, since the transforms on different lines retain the stated relation, with exponential high-frequency decay on inner lines. It is contractive, and $\|\partial_Z\mathcal K_v\|\le C v^{-1/3}$ for $v>0$. For a sufficiently large integer $n$ put $P_n=P/(1+P/n)$. On $0\le T\le n$ use
$$
 \begin{split}
 V_{n,0}(T)&=-\int_T^n \mathcal K_{s'-T}G(\cdot,s')\,ds',\\
 V_{n,j+1}(T)&=L\int_T^n\partial_Z\mathcal K_{s'-T}
                            (P_n(\cdot,s')V_{n,j}(s'))\,ds',\\
 U(Z,T)&=\lim_{n\to\infty}\sum_{j=0}^\infty V_{n,j}(Z,T).
 \end{split}                                                       \tag{Lin10}
$$
In this section $n$ is a terminal time index unrelated to the earlier truncation. We prove that the series converges in the vertical norm for each such $n$, and the outer limit is locally uniform in space and time, including $T=0$.

First, the leading square root of $f$ and its differentiated remainder imply for $\operatorname{Re} Z\ge a$,
$$
 \begin{split}
 \operatorname{Re}P&\ge-C_a/(1+T),\\
 L|P_Z|&\le(1+T)^{-1}+C_a(1+T)^{-2},\\
 \|G(R+i\,\cdot,T)\|_2&\le C_a\sqrt T\,(1+T)^{-4}\qquad(R>a).
 \end{split}                                                       \tag{Lin11}
$$
For large $T$ use $\operatorname{Re}z\ge a+rL^2T^2/2$, $\operatorname{Re}\sqrt{2rz}\ge\sqrt{2r\operatorname{Re}z}$ there, and $L|f_0'|\le (T^2+2a/(rL^2))^{-1/2}$. The error $f-f_0$ is $O(|z|^{-2})$ with differentiated bounds at infinity in these regions. For bounded $T$ use regularity on compact subsets and the same sectorial asymptotic for large $|Z|$. The third line follows by integrating the square of $O(|z|^{-5/2})$ away from a compact set.

Consequently $P_n$ is bounded by $3n$ for $n>2C_a$. The first two bounds of (Lin11) hold for $P_n$ with larger constants independent of $n$. Indeed the real part before division by $|1+P/n|^2$ is $\operatorname{Re}P+|P|^2/n$, and the derivative is $P_Z/(1+P/n)^2$. In particular the coefficient one of $(1+T)^{-1}$ in the second bound is preserved.

The series of (Lin10) for fixed $n$ converges by iterating the kernel bound $C_n v^{-1/3}$. Its $j$-fold integral over the ordered simplex is bounded by
$$
          \frac{(C_n\Gamma(2/3)n^{2/3})^j}{\Gamma(1+2j/3)}
$$
by successive beta integrals. The sum $V_n$ is continuous in time on inner lines and solves
$$
       (V_n)_T+L(P_n V_n)_Z+\beta (V_n)_{ZZZ}=G,\qquad V_n(n)=0.
$$
Indeed on every inner line one may take any fixed number of spatial derivatives using a slightly larger half-plane within $\operatorname{Re}Z>a$. The integral formula gives continuity there by dominated convergence and then differentiation in $T$ gives the equation. For example, the Fourier relation gives exponential damping on that line from the spare width, including for the product input. This also justifies the energy calculation on inner lines.

For uniform bounds put $V=V_n$, $B=P_n$, and write $\|\cdot\|_R$ for the vertical $L^2$ norm. For any constant $b\ge0$ at the given time with $\operatorname{Re}(B+b)\ge0$ to the right of that line, we have
$$
 \operatorname{Re}\int \overline V (B+b)V_Z\,dy
     =-2\int_R^\infty\!\int
                         \operatorname{Re}(B+b)|V_Z|^2\,dy\,dx'
       \le0 .
$$
The line on the right is $Z=x'+iy$. This is (K7) with a bounded coefficient, also seen directly by pairing $V$ and $(B+b)V_Z$ via the Fourier relation. On shifting both factors by $u>0$ the product of their transforms in the pairing acquires $e^{2u\omega}$, and differentiating the first factor contributes $\omega$. Integration in $u$ gives $-1/2$ at $\omega<0$. Interchange of integrals follows by Cauchy–Schwarz on the initial line with $\int_0^\infty|\omega|e^{2u\omega}\,du=1/2$.

Thus a lower bound for the energy derivative is
$$
 \frac12\partial_T\|V\|_R^2
 \ \ge\ -\|G\|_R\|V\|_R-L\|B_Z\|_{\infty,R}\|V\|_R^2
       +\int_{-\infty}^0(\beta|\omega|^3-Lb|\omega|)
                             |\widehat V|^2\frac{d\omega}{2\pi}.
$$
The expression in parentheses is at least $-C b^{3/2}$. With $b=C'_a/(1+T)$, integration backwards from zero terminal data therefore gives
$$
  \|V_n(T)\|_R\le C_a\int_T^n
                    \frac{1+s'}{1+T}\,\|G(s')\|_R\,ds' .
$$
Indeed the growth exponent for the norm is at most $(1+T)^{-1}+C_a(1+T)^{-3/2}$ by (Lin11). The norm inequality follows also at zeros by first regularizing the square root. In particular these norms are bounded independently of $n$ on the whole half-plane.

On a sufficiently far right line $R\ge R_1$ one has $\operatorname{Re}P\ge0$ on its right and hence $b=0$ suffices. Here the sharper bounds are
$$
 L\|(P_n)_Z\|_{\infty,R}\le
      (T^2+2R/(rL^2))^{-1/2}+C(T^2+R)^{-3},\qquad
 \|G(T)\|_R\le C\sqrt T\,(T^2+R)^{-2}.
$$
They follow as in (Lin11) using $|1+P/n|\ge1$. Integrate the first term using the inverse hyperbolic sine. We obtain
$$
 \|V_n(T)\|_R\le C\int_T^\infty
      \frac{\sqrt R+s'}{\sqrt R+T}\frac{\sqrt{s'}}{(R+(s')^2)^2}\,ds'
                  \le C'(R+T^2)^{-5/4}.                            \tag{Lin12}
$$
For the last bound use $R+(s')^2\asymp(\sqrt R+s')^2$.

The uniform norms give local bounds with all fixed spatial derivatives. The equation gives local time equicontinuity since $P_n\to P$ with its derivatives on compact sets. Every subsequential limit solves (Lin2) and has its stated vertical estimate by (Lin12) and exhaustion of each line. By uniqueness on the far right and holomorphic uniqueness throughout, all such limits agree with the function obtained in §4 wherever both are defined. This proves (Lin10), including compatibility as $a$ decreases towards the boundary of holomorphy.

## 6. A parameter-free equation

Put $\tau=\beta\kappa^3T$, $y=\kappa z=\kappa Z+6\tau^2$. The numerical factor follows from $c=2\beta\kappa^2/L$ and $r=3c^2\kappa$. Using the change to fixed $z$ of §4, define $\mathcal H$ by
$$
 U(Z,T)=-\frac{6c\mu\mathfrak R}{\sqrt{\beta\kappa^3}}\,
                                      \mathcal H(y,\tau).
$$
Here $\mathfrak R>0$ for the saturable pulses. Direct substitution yields
$$
 \begin{split}
 \mathcal H_\tau+\mathcal H_{yyy}-12(\Omega\mathcal H)_y
                                      &=\sqrt\tau\,\Omega'''(y),\\
 \|\mathcal H(R+6\tau^2+i\,\cdot,\tau)\|_2
                                      &\le C(R+\tau^2)^{-5/4},\\
 \Psi(\xi)&=\frac{6ic\mu\mathfrak R}{\sqrt{\beta\kappa^3}}\,
                                         \mathcal H(\xi,0).
 \end{split}                                                       \tag{Lin13}
$$
The norm condition is imposed for sufficiently large $R$, uniformly over $\tau\ge0$. This characterizes a **single** solution continuous through $\tau=0$ and holomorphic for $\operatorname{Re}y>p_{\rm pole}+6\tau^2$. Existence follows from (Lin10). For uniqueness undo the change of variables using any one fixed pulse and apply §4. In particular the normalized function is independent of the pulse parameters. The half-plane in (Lin13) describes the analytic correction function. Its identification on the extended observation region uses the separate propagation of the error estimate.
