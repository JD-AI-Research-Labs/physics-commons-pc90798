# Uniform control away from the core of each edge

Set $d=\delta^2$, and use $Y,T$ in physical units as in [inner.md](inner.md). Write $U^\nu$ for the three Grenier fields of (W2) evaluated at the corresponding scaled variables, $U_0$ for the background. Fix any finite $T_b>0$. Choose $R_1$ sufficiently large and $A_1$ sufficiently large depending on $R_1$. We will use the estimates on
$$
   A_1 d\le t_0-t\le 2T_b\delta,\qquad
   |\operatorname{Im}x|\le Y(t)-R_1d .                            \tag{C1}
$$
Call this region the core. We allow a fixed margin in all choices of constants. In particular (I2), (I9) and the estimates below can use smaller constants than the displayed $R_1,A_1$. Fix $A_1$ large enough that $Y/d>2R_1+10$ throughout (C1). The fields $U^\nu$ here can be taken from [edge.md](edge.md).

On (C1) the triplet satisfies
$$
       \|U^\nu-U_0\|_\infty\le C\delta,\qquad
       \|\partial_x^j U^\nu\|_\infty\le C_j\delta d^{-j}
                                   \quad(1\le j\le 3),             \tag{C2}
$$
and, uniformly on (C1) with $t_0-t\le T_b\delta$,
$$
 \begin{split}
           b^\nu/\delta&\longrightarrow0,\\
      (U^\nu-U_0)/\delta&\longrightarrow0
                    \quad\text{if }|\operatorname{Re}x|/d\to\infty .
 \end{split}                                                       \tag{C3}
$$
These are assertions along arbitrary sequences with $\delta\to0$. The distinction is important. At fixed $R_1$ the bounds from truncating the series do not by themselves imply the vanishing in (C3).

## 1. Compatibility of the estimates

The reconstructed smooth wave is unique on the real slice. For two phase and amplitude constructions from time zero for that wave, the real velocities $w$ both solve a forced Burgers equation with the same right side $\partial_X F(|\Psi|^2)$ and the same initial value. Subtract the equations and use ordinary real characteristics, with bounded derivatives on each fixed interval of existence, to obtain equality. The integrated phases and then the amplitudes coincide. Hence all analytic continuations of $U^\nu$ are consistent on overlaps, including ones started later from these same values.

The estimates (C2) follow from (T1), (T3), (P2) and (B1) with margin for derivatives. Moreover at points with $Y-|\operatorname{Im}x|\ge R d$ and $t_0-t\ge A_0 R d$, for arbitrarily large **fixed** $R$, we have
$$
          \limsup_{\delta\to0}|U^\nu-U_0|/\delta\le C R^{-2}.       \tag{C4}
$$
Use the proof of (I2) before conversion to observables. The extra odd leading term divided by $\delta$ is $O(\sqrt\delta)$ for each fixed $R$ and the high-order remainder obeys the even bound. This holds on the whole indicated strip by (T1) and (B1). Constants here and below absorb the fixed conversions $\lambda,M$.

For $b^\nu$ integrate backwards along the $W$ velocity of the background, using scaled variables. Its imaginary part has a fixed speed margin from both boundaries by (S1). For backward duration $B d$ with $B$ a large fixed constant the path stays in (C1), starting within its shorter time range, and gains at least $c B d$ in deficit. By (W2) and (C2),
$$
 |(\partial_\tau+W\partial_X)b^\nu|
       \le C\delta\cdot\delta/d+C\nu\delta/d^2
       \le C(1+\delta^{-1/2}) .
$$
Thus the change is $o_B(\delta)$. Taking $B$ sufficiently large for (C4) at the earlier endpoint for any prescribed $R$, and then sending $R\to\infty$, proves the first assertion in (C3).

## 2. Speed margin on translated windows

Write $u'=|\operatorname{Re}x|$, $g=\min(1,\sqrt{u'})$. On sequences in (C1) with $u'/d\to\infty$ the physical velocities obey
$$
        -Y'(t)-|\operatorname{Im} b_\pm|\ \ge\ c g.               \tag{C5}
$$
Here $b_\pm$ are the dispersionless speeds, unrelated to the imaginary amplitude $b^\nu$. Off a neighborhood of the origin this follows from strict maximality of the limiting amplitude at zero, continuity on regular pieces and decay in the tails. In fact (S6) at the terminal time gives a strict decrease in $|Y_{\rm aux}|>0$ of $\operatorname{sech}Y_{\rm aux}\sqrt{1+p_{\rm aux}^2}$ in the cubic model, using the auxiliary variables of that formula. This strict gap persists off a fixed small neighborhood by compactness, smallness of $\lambda$ and the tail bound. The local argument below works on a fixed neighborhood for each sufficiently small $\lambda$. Equivalently one can use the strict inequalities on regular pieces in [strip.md](strip.md) at the limiting real line.

Here are details of the local estimate when $u'\to0$. Work first on the lower half of the strip. Put $D_+=Y+\operatorname{Im}x$, $D_-=Y-\operatorname{Im}x$ and $l=\sqrt{t_0-t+u'}$. By (U2)–(U3), (O4) and the formula for $D^2$ in [uniform.md, §1](uniform.md),
$$
 \begin{split}
  p&=\sqrt{2r(D_+-i\operatorname{Re}x)}+o(\sqrt{D_++u'}),\\
  m&=\sqrt{2r(D_-+i\operatorname{Re}x)}+O(l^2),\qquad
  m_b=\sqrt{4rY}+O(t_0-t).                                        \tag{C6}
 \end{split}
$$
For the first line, $D_-^{\,2}$ in the notation of that section (there the endpoint value of the inverse derivative squared) is $O((t_0-t)^2)=o(u')$. The principal root is selected by continuation from the positive value at the imaginary axis, since the main term including that endpoint value stays in the closed right half-plane and the error is small relative to its modulus. The difference $D/a-p=O(l^2)$ is $o(\sqrt{u'})$. For the second line add and subtract the first two equations of (O4) and use $Y=s(t_0-t)+O((t_0-t)^{3/2})$ and $\operatorname{Re}m\gtrsim l$ from (U3). These arguments are uniform along the sequences in question.

For $z\ge0$ one has $\sqrt{|v|/2}\le\operatorname{Re}\sqrt{z+iv}\le\sqrt z+\sqrt{|v|/2}$ by the formula for the real part. Since $D_\pm\le2Y$, for either label $p_i$ in $\{p,m\}$,
$$
  \operatorname{Re}p_i\ \ge\ (1-o(1))\sqrt{ru'},\qquad
  \operatorname{Re}p_i-m_b\ \le\ (1+o(1))\sqrt{ru'} .
$$
For the upper bound on $p$, the error in its leading root in (C6) is in fact $O(l^2+(t_0-t)^2/\sqrt{u'}+l\sqrt{D_++u'})=o(\sqrt{u'})$ by the same squared-derivative formula. Alternatively use $D_+\le Y$ and the resulting strict slack when $Y\gg u'$. Expanding both speeds gives
$$
 \begin{split}
 -Y'&=s+(1-L)m_b+O(l^2),\\
 \operatorname{Im} b_+&=s-L\operatorname{Re}p+(1-L)\operatorname{Re}m+O(l^2),\\
 -\operatorname{Im} b_-&=s-L\operatorname{Re}m+(1-L)\operatorname{Re}p+O(l^2).
 \end{split}
$$
Because $1/2<L<1$ for these small pulses, the difference is at least $(2L-1-o(1))\sqrt{ru'}$. Reflection gives the other half. This proves (C5).

## 3. Comparing with deeper estimates

Fix $B$ large. Follow either background speed backwards for time $Bd/g$, using the initial $g$. By (S1) the path stays in (C1). The time is $o_B(\delta)$, and $g$ along it stays comparable with its initial value. Indeed near the origin $\sqrt{u'}$ has bounded rate of change by [uniform.md, §2](uniform.md), and $d/g=o(g)$ there. Elsewhere the speeds are bounded. Hence (C5) gains at least $c B d$ in deficit and the earlier endpoint satisfies both conditions for (C4) at any prescribed $R$ if $B$ is large enough.

Near the origin, the exact labels have forcing $\epsilon^2 G=O(1)$ and first derivatives $O(\delta^{-1})$ by (C2), the polynomial observables and Cauchy estimates with the available margin. The speed differences are $O(\delta)$. Thus each label error changes by $o_B(\delta)$ on the corresponding characteristic as in (I4). Apply (I2) at the earlier point and then let $R\to\infty$. The difference of the two velocities, physical and reconstructed, is $O(\nu\delta/d)=o(\delta)$ after converting units. Since $a^\nu$ is near a positive nonzero amplitude here, (W7) and the first assertion in (C3) give the second assertion for all three fields.

For sequences bounded away from zero in real part, use the diagonalization of the linear system at $U_0$ in [amplitude.md, §1](amplitude.md), which remains bounded even in the decaying tails. The diagonalized difference has bounded order-zero coefficients along these paths. The term from the matrix difference times $\partial_X U^\nu$ is $O(\delta^2/d)=O(1)$ and the entire dispersion term costs $O(\delta^{-1/2})$ by (C2). Over duration $O_B(d)$ these change the difference by $o_B(\delta)$. Apply (C4) at each earlier endpoint including the middle velocity, then let $R\to\infty$. This finishes (C3).
