# Exactly two turning points of the real transition curve

Use the positive ratios in [(Cr2)](crossover.md), $p=p_{\rm pole}$, $x_*=\xi_*(0)$ and the level curve $Q$ of [(Ed10)](edge-law.md), a function of the real scaled argument $x\in(p,x_*)$. Let $x_R,\lambda_R$ be as in §5 there. Then $Q$ has just **one** further critical point $x_L$, which is a nondegenerate local minimum with
$$
     p<x_L<p+13/20,\qquad 0<\lambda_L=Q(x_L)<\lambda_R.           \tag{Le1}
$$
In particular the number of real zeros on the whole interval $(p,\infty)$ of the **limiting** discrepancy in (Cr2) is given by the table.

| Positive ratio | Number of distinct real zeros |
|---|---|
| $0<\lambda<\lambda_L$ or $\lambda>\lambda_R$ | One |
| $\lambda=\lambda_L$ or $\lambda=\lambda_R$ | Two, one of them double |
| $\lambda_L<\lambda<\lambda_R$ | Three |

For each fixed positive ratio other than the two critical values these counts also hold for the actual discrepancy on any fixed compact real interval in $(p,\infty)$ containing all limiting zeros in its interior, for all sufficiently small dispersions along $b/\epsilon^{1/5}\to\lambda$. This uses the transfer of simple crossings in §4 of [edge-law.md](edge-law.md). The table at equality refers only to the limit.

## 1. Two bounds by comparison in time

Put $H(y,\tau)=\mathcal H(y,\tau)$ in its original coordinates, with
$$
 \mathcal A u=u'''-12(\Omega u)',\qquad
 K=-\Omega''',\qquad C=(2y\Omega'-\Omega)/5 .
$$
Thus $(\partial_\tau+\mathcal A)H=-\sqrt\tau\,K$. The identities
$$
       \mathcal A C=-K,\qquad
       \mathcal A K=-18\big((\Omega')^2\big)''                       \tag{Le2}
$$
follow directly. Indeed $(\partial_y^2-12\Omega)(2y\Omega'-\Omega)=5\Omega''$ by Painlevé I, and $\mathcal A(-\Omega')=0$. Differentiating the latter twice gives the second identity. On any line $\operatorname{Re}y>p$, the Fourier transforms in $\operatorname{Im}y$ of $K$ and $-\mathcal A K$ are nonnegative by (Pos2). In the second one use convolution and the multiplier $s^2$ of the second $y$ derivative on frequency $-s$. We have $K>0$ and $C>0$ on the real interval. In fact with $h=-\Omega$, $5C=h-2yh'$. It is positive for $y\ge0$ by $6h^2>y$, $12hh'<1$, $h>0$ there. Its derivative $-h'-2yh''$ is negative for $y<0$, using the signs from [real.md](real.md).

For $H_0(y)=H(y,0)$ and real $y>p$ we claim
$$
   H_0(y)\ge\frac23\sqrt{\frac{C(y)^3}{K(y)}},\qquad
       0\le H_\tau(y,0)\le\sqrt{C(y)K(y)} .                        \tag{Le3}
$$
Fix $a>0$, $0<l\le1$ and define
$$
 \begin{split}
 R_1(\tau)&=\int_\tau^\infty(\sqrt a-\sqrt v)_+\,dv,\\
 R_2(\tau)&=\int_\tau^\infty
                    \left(\frac1{2\sqrt v}-\frac1{2\sqrt a}\right)_+\,dv,\\
 B_1(y,\tau)&=\sqrt a\, C(y)-R_1(\tau)K(y),\\
 B_2(y,\tau)&=\frac l{2\sqrt a} C(y)+l R_2(\tau)K(y).
 \end{split}
$$
In the comparison argument from [pole-next.md, §1](pole-next.md) use the two differences
$$
        H-B_1,\qquad B_2-H(\cdot,\tau+l)+H(\cdot,\tau).
$$
Their sources under $\partial_\tau+\mathcal A$ have nonpositive Fourier transforms on all the common inner lines. For the first source the formula is
$$
            -(\sqrt\tau-\sqrt a)_+ K+R_1(\tau)\mathcal A K.
$$
For the second it is
$$
   \left[\sqrt{\tau+l}-\sqrt\tau
                 -\max\left(\frac l{2\sqrt a},\frac l{2\sqrt\tau}\right)\right]K
                          +l R_2(\tau)\mathcal A K .
$$
Use (Le2) and concavity of the square root.

For clarity, these differences satisfy the hypotheses for the comparison. Translate to $Z=y-6(\tau+1)^2$, $\operatorname{Re}Z>a_0>p$, as for (Pl3). On these lines the $L^2$ norms of $C,K$ are $O_{a_0}((1+\tau)^{-3})$ and $O_{a_0}((1+\tau)^{-4})$, respectively. Indeed $C=O(|y|^{-2})$ by cancellation of the square root and $K=O(|y|^{-5/2})$ by the differentiated asymptotic. The corresponding bounds on $H$ and its time translate are $O_{a_0}((1+\tau)^{-5/2})$. On any interval $\tau\ge\tau_1>0$ the two sources have line norm $O_{a_0,a,\tau_1}((1+\tau)^{-7/2})$ by the same estimates, as the $R_j$ vanish for $\tau\ge a$ and $\mathcal A K$ has bounded line norm on the remaining time interval by (Le2). Thus the positive comparison used in (Pl3) applies on each such interval, and both differences have nonnegative transforms there. In particular they are nonnegative at real $y>p+6(\tau+1)^2$, as are all their alternating spatial derivatives by Fourier inversion from any intermediate inner line. Pass to $\tau=0$ at fixed $y>p+6$ by continuity, avoiding any issue with $R_2'$ at zero. The same inequalities hold at all real $y>p$, by Taylor expansion towards the left from any such $y>p+6$. Indeed all functions involved are holomorphic in $\operatorname{Re}y>p$ by [(Ed8)](edge-law.md). The Taylor series in the leftward displacement has nonnegative coefficients.

Since $R_1(0)=a^{3/2}/3$ and $R_2(0)=\sqrt a/2$, these comparisons give
$$
    H_0\ge\sqrt a\, C-a^{3/2}K/3,\qquad
    H_\tau(\cdot,0)\le C/(2\sqrt a)+\sqrt a\, K/2 .
$$
For the latter divide the increment by $l$ and pass to zero, using the equation after (Ed8). Nonnegativity of the derivative follows from (Pl3) and its continuation. Setting $a=C(y)/K(y)$ in these pointwise inequalities proves (Le3).

Put $J=yh-2h^3-(h')^2/2$ as in [real.md](real.md) and
$$
          I_C(y)=\int_y^\infty C(v)\,dv=(2yh-3J)/5.
$$
The equality follows by $J'=h$ and the vanishing at infinity by the differentiated asymptotics. From the equation at zero time and decay at infinity we obtain
$$
  0\le H_0''-12\Omega H_0=\int_y^\infty H_\tau(v,0)\,dv
                     \le\sqrt{\Omega''(y)I_C(y)}.                 \tag{Le4}
$$
The last inequality uses (Le3), Cauchy–Schwarz and $\int_y^\infty K=\Omega''(y)$.

## 2. Curvature on the left and slope in the middle

Let $t=x-p$, $F=F_0$ of (Ax3). For $0<t\le13/20$ the following inequality holds, certified in §3 below,
$$
     \frac{F''}{F}+12h>
          \frac32\sqrt{\frac{(-h'') I_C K}{C^3}} .               \tag{Le5}
$$
Here $F<0$ by (Ed12) and strict increase. Combining (Le3)–(Le5) gives $F''/F>H_0''/H_0$. Since $Q$ is a positive constant times $-F/H_0$, every critical point here has $Q''>0$.

For $13/20\le t\le1$ we have $12t^2\Omega(p+t)\ge10$, also certified below. Write $\gamma=27/10$, so $\gamma(\gamma+1)<10$. Compare $H_0$ with
$$
        \phi(t)=t^{-\gamma}+\frac{\gamma}{\gamma+1}t^{\gamma+1}.
$$
By (Le4), $(H_0'\phi-H_0\phi')'\ge0$ on this interval, using $\phi''=\gamma(\gamma+1)\phi/t^2$. The bracket is negative at $t=1$ since $\phi'(1)=0$ and $H_0'<0$. Therefore
$$
 -t H_0'/H_0>
 \frac{\gamma(\gamma+1)(1-t^{2\gamma+1})}{\gamma+1+\gamma t^{2\gamma+1}}
 \ge\frac{\gamma(\gamma+1)(1-t^6)}{\gamma+1+\gamma t^6}.
$$
On $13/20\le t\le9/10$ the last expression exceeds $-tF'/F$ by the slope test below, so $Q'>0$. Since $Q'<0$ near $p$ by (Ed11), this proves (Le1) by the strict curvature at any critical point on the left. The uniqueness and strict maximality of the remaining critical point on $(p+0.9,x_*)$ were proved in §5 of [edge-law.md](edge-law.md). The endpoint limits in (Ed10)–(Ed11) give the table.

## 3. Finite tests

Run `python3.11 -IB -W error check_left.py` in the repository root. This repeats [check_real.py](check_real.py) and uses the same enclosed Laurent sums $H=t^2h,V=t^3h',D=tJ$ as in [real.md, §2](real.md). Here $H$ denotes a Laurent sum only. Set
$$
 \begin{split}
 U&=t^4x-6H^2,\quad W=t^5-12HV,\quad
 C_0=(tH-2xV)/5,\quad P=(2xH-3tD)/5,\\
 F_s&=37H^2-36VD+\tfrac{85}{2}t^4x,\qquad
 E=38V^2+2HU-36WD+12H F_s,\\
 D_1&=38HV-36UD+\tfrac{85}{2}t^5 .
 \end{split}
$$
These are respectively $t^4h''$, $t^5K$, $t^3C$, $t^2 I_C$, $t^4 F$, $t^6(F''+12h F)$ and $t^5F'$. On $[0,13/20]$ the tests are
$$
     F_s<0,\quad E<0,\quad C_0>0,\quad
                4 C_0^3 E^2+9t^2 F_s^2 U P W>0 .
$$
For $t>0$ they give (Le5) after squaring with the indicated signs. For §4 the script also checks $H<0$, $D>0$ on this interval. On $[13/20,1]$ check $-12H\ge10$. On $[13/20,9/10]$ additionally check $F_s<0$ and
$$
        -\gamma(\gamma+1)(1-t^6)F_s-(\gamma+1+\gamma t^6)D_1>0 .
$$
Each interval test uses recursive bisection of closed intervals whenever a bound is inconclusive, with failure if the preset depth is exhausted. The successful run uses 9, 22 and 1 terminal intervals for the ranges $[0,13/20]$, $[13/20,9/10]$, $[9/10,1]$.

## 4. Four nearby agreement points at the left transition

Use the normalized limiting discrepancy $G(x,v,\lambda)$ of (Ed13) with $\xi=x+i v$. At $(x_L,0,\lambda_L)$ it has $G=G_x=0$ and
$$
      G_{xx}<0,\qquad G_{vv}<0.                                    \tag{Le6}
$$
In fact $G_{xx}=-\mathcal C H_0 Q''<0$ by (Le1), with $\mathcal C>0$ from [edge-law.md, §5.1](edge-law.md). For the other sign, $G_{xx}=F''-F H_0''/H_0$ here. Use (Ed13) and the identity
$$
 140\big((h')^2-h h''\big)-(F''+12h F)=-56(8xh+3J).
$$
It follows by substituting $F''=38(h')^2+2h h''-36 h'''J$, $h''=x-6h^2$, $h'''=1-12hh'$ and $(h')^2=2xh-4h^3-2J$. Thus
$$
     G_{vv}=-56(8xh+3J)+F(H_0''/H_0+12h)<0 .
$$
Indeed $x<0$, $h<0$, $J>0$ by (Le1) and §3, and the second term is nonpositive by (Le4).

We give the local classification for the **actual** observable. Write $b=\lambda\epsilon^{1/5}$, $G_\epsilon=U+iW$ exactly as in [splitting.md](splitting.md). There is a fixed small rectangle about $(x_L,0)$ and a fixed open interval about $\lambda_L$ such that throughout this interval, for every sufficiently small $\epsilon>0$, the following holds. The maximum
$$
       M_\epsilon(\lambda)=U(a_\epsilon(\lambda),0,\lambda)
$$
on the axial segment is attained at a unique interior point $a_\epsilon(\lambda)$. The exact zeros in the rectangle are as follows.

| Sign | Exact zeros |
|---|---|
| $M_\epsilon<0$ | None |
| $M_\epsilon=0$ | A single point on the axis with zero differential |
| $M_\epsilon>0$ | Four simple points, two on the axis and two with equal real parts and opposite nonzero imaginary parts |

For every sufficiently small dispersion at least one ratio here gives the middle case, and any such choice converges to $\lambda_L$. For fixed limiting ratios nearby and strictly below or above $\lambda_L$, the top or bottom row respectively applies for sufficiently small dispersion. In each case there is also a simple axial point outside the rectangle on the branch to the right of $x_R$, on a fixed compact interval surrounding that branch near the chosen level. The statement specifies no global count away from the real axis.

For the proof use $W_v=U_x$, reflection and uniform real $C^3$ convergence over compact ratio intervals from [splitting.md, §1](splitting.md). The same proof applies at either positive ratio. By (Le6) take a rectangle with $U_{xx}<-c$, $U_{vv}<-c$ for some $c>0$. On its two vertical sides arrange $U_x>0$ on the left and $U_x<0$ on the right, and $U<0$ at the two ends of the axial segment. These signs follow by first choosing a sufficiently small width at the limiting ratio and then a sufficiently small height, parameter interval and dispersion range. Strict concavity gives the axial counts, with differential there equal to multiplication by $U_x$ as in (Sp1).

For $v>0$ the equation $W=0$ is equivalent to
$$
           P(x,v)=\int_0^1 U_x(x,tv,\lambda)\,dt=0 .
$$
Now $P_x<-c$, so this determines a unique $x=b_\epsilon(v)$ with $b_\epsilon(0)=a_\epsilon$. Here $\lambda$ is suppressed and $b_\epsilon(v)$ denotes a coordinate. As in §2 of [splitting.md](splitting.md), evenness and the third derivative bound give $P_v=O(v)$, $b_\epsilon'=O(v)$ and $U_x(b_\epsilon(v),v,\lambda)=O(v^2)$ uniformly. Thus along this curve the derivative of $U$ is at most $-c v+O(v^3)\le-cv/2$ for the chosen small height. Its value at the top is negative by fixing the height before shrinking the parameter interval and dispersion range to make $|M_\epsilon|$ small. The unique positive-height zero for $M_\epsilon>0$ is transverse by this strict derivative and $P_x<-c$. Reflection gives its companion. For $M_\epsilon\le0$ there is no such zero.

The maximum is continuous in the ratio at fixed dispersion by (Cr3) and its proof. It converges uniformly to the corresponding maximum of $G$ on the axis. The latter vanishes at $\lambda_L$ and is strictly increasing with a uniform lower slope by $\mathcal C H_0>0$ on this axial segment. This proves the ratio assertions by the intermediate value theorem. The simple axial point on the other branch persists by strict monotonicity on a neighborhood of its limit and $C^1$ convergence, since $\lambda_L<\lambda_R$.

Along any sequence with $\lambda\to\lambda_L$, $\epsilon\downarrow0$, $M_\epsilon>0$, the same Taylor argument as at the end of [splitting.md](splitting.md) gives the displacement laws
$$
 \begin{split}
 v=0:&\qquad x-a_\epsilon=\pm\sqrt{-2M_\epsilon/G_{xx}}\,(1+o(1)),\\
 v\ne0:&\qquad v=\pm\sqrt{-2M_\epsilon/G_{vv}}\,(1+o(1)),
                                   \qquad x-a_\epsilon=O(M_\epsilon).
 \end{split}
$$
The limiting derivatives are those of (Le6). In the second line $b_\epsilon(v)-a_\epsilon=O(v^2)$, so the change in $U$ from the horizontal displacement is $O(v^4)$. As in the right transition, these formulas use the measured axial extremum and do not assume uniqueness of a critical ratio for fixed dispersion.
