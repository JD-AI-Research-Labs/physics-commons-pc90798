# Resolving the two agreement points at fixed small dispersion

We use [the varying law](crossover.md) with $b=\lambda\epsilon^{1/5}$ near the positive ratio $\lambda_R$ of [edge-law.md, §5](edge-law.md). The change from two axial agreement points to a pair off the axis is a property of the actual observable at small dispersion. A conservation law forces the two degeneracies to occur together.

Use $x_{\rm phys}$ for physical space, $\xi=x+i v$ for the scaled observation, and $d=\epsilon^{4/5}$. Define
$$
     G_\epsilon(x,v,\lambda)=
            \frac{280s_0}{36i c_0^2 d}\, D_b^\epsilon(x+i v),\qquad
                  U=\operatorname{Re}G_\epsilon,\quad
                  W=\operatorname{Im}G_\epsilon .
$$
Here $s_0,c_0$ are the unit cubic constants and $D_b^\epsilon$ always uses the **current** medium's center and constants. In the limit this is precisely $G$ of (Ed13).

**Local classification.** There is a fixed small rectangle about $(x_R,0)$ and a fixed open interval about $\lambda_R$ such that for every sufficiently small $\epsilon>0$ the following holds throughout that interval. Let $a_\epsilon(\lambda)$ be the minimizer of $U(x,0,\lambda)$ on the axial segment in this rectangle. It is unique and interior. Put $m_\epsilon(\lambda)=U(a_\epsilon(\lambda),0,\lambda)$.

| Sign | Exact zeros of $G_\epsilon$ in the rectangle |
|---|---|
| $m_\epsilon<0$ | Two simple points on the axis |
| $m_\epsilon=0$ | A single point on the axis, with zero differential |
| $m_\epsilon>0$ | Two simple points with equal real parts and opposite nonzero imaginary parts |

For every sufficiently small dispersion at least one ratio in this interval gives the middle case. Every choice of such ratios converges to $\lambda_R$ as the dispersion decreases. We do not need uniqueness in the parameter for fixed dispersion. The statement counts points **only in this rectangle**. There is also an axial sign change to its left as in [edge-law.md](edge-law.md).

## 1. Exact identity and derivative bounds

In the chosen observation variables,
$$
                        W_v=U_x                                     \tag{Sp1}
$$
exactly. Indeed the observable divided by $i$ has real part $q_b(u^\epsilon-u_{*,b})$ and imaginary part $-j^\epsilon/u_{*,b}$. Since $\partial_x=-d\,\partial_t/(\kappa_b s_b)$, $\partial_v=-d\,\partial_{x_{\rm phys}}/\kappa_b$ and $q_b/s_b=1/u_{*,b}$, (Sp1) follows from $\partial_t u^\epsilon+\partial_{x_{\rm phys}}j^\epsilon=0$. The subtracted prediction is holomorphic so it preserves this identity. Reflection makes $U$ even and $W$ odd in $v$.

We record why (Cr2) here holds in real $C^3$ in the observation variables, uniformly for $\lambda$ on compact intervals. By (Re8) and §1 of [crossover.md](crossover.md) the divided remainders have uniform bounds with any fixed number of $v$ derivatives on slightly larger windows. The first correction divided by $d$ including its prefactor also has those bounds because $\mathfrak R_b=O(\epsilon^{1/5})$. Convergence in value implies convergence with any fixed number of these derivatives by repeated difference quotients. The assertion is uniform since every sequence of bounded ratios has a convergent subsequence.

For time derivatives set $\delta=\epsilon^{2/5}$ and use the real two-vector of real and imaginary parts of the exact observable divided by $i\delta$, denoted by $Y$. It satisfies
$$
   Y_x=\begin{pmatrix}0&1\\-1&0\end{pmatrix}Y_v+
                \delta\,\mathcal A_b(Y,Y_v,Y_{vv},Y_{vvv},\delta).
$$
Indeed the first row is (Sp1) before subtraction. In the second use the local momentum equation
$$
  j_t=-\partial_{x_{\rm phys}}(j^2/u)+u V_b'(u)u_{x_{\rm phys}}
      +\tfrac12\epsilon^2 u\,\partial_{x_{\rm phys}}
                 \left(\frac{(\sqrt u)_{x_{\rm phys}x_{\rm phys}}}{\sqrt u}\right).
$$
Its linear pressure at the critical state gives $-Y_{1,v}$ because $s_b^2=u_{*,b}V_b'(u_{*,b})$. Quadratic terms after division are $O(\delta)$ with analytic coefficients in the rescaled variables. The quantum pressure has $\epsilon^2/d^2=\delta$ after rescaling. All coefficient derivatives needed here are bounded on compact jet ranges since the critical density stays positive. The leading prediction for $Y$ solves the displayed constant-coefficient equation with zero source by holomorphy. Substituting it plus $(36 c_0^2/(280s_0))\delta(U,W)$ and dividing out this last scalar gives an equation for $(U,W)$ with no negative powers of $\delta$. Hence convergence with spatial derivatives gives convergence with one $x$ derivative and all fixed spatial derivatives. Iterate twice more by the chain rule. This proves the claimed regularity without differentiating in $\lambda$.

## 2. A single scalar decides both configurations

At the limiting point $(x_R,0,\lambda_R)$, $U$ in the limit has $U=U_x=0$, $U_{xx}>0$, $U_{vv}<0$ by (Ed13)–(Ed14). In a small closed rectangle, after restricting $\lambda$ and $\epsilon$, the two strict derivative inequalities persist with uniform margins. Choose first the horizontal interval with $U_x<0$ and $U_x>0$ at the left and right ends and with $U$ positive there on the axis. Choose the height small enough for both derivative signs at the ends to persist. On the axis strict convexity gives $a_\epsilon$ and the three possible counts of axial zeros. The differential there is multiplication by $U_x$ by (Sp1) and reflection.

For $v>0$ solve
$$
      0=W(x,v,\lambda)/v
           =\int_0^1 U_x(x,tv,\lambda)\,dt=:P(x,v).
$$
The equality is (Sp1). The right side defines an even function through zero and is strictly increasing in $x$ with opposite signs at the endpoints. Hence it determines a unique $x=b_\epsilon(v)$, with $b_\epsilon(0)=a_\epsilon$. Here $\lambda$ is suppressed in the notation. Since $U_{xv}=0$ at $v=0$ and $U_{xvv}$ is bounded uniformly,
$$
      |P_v|\le C v,\qquad |b_\epsilon'(v)|\le C v,\qquad
                |U_x(b_\epsilon(v),v,\lambda)|\le C v^2 .
$$
The last inequality follows by subtracting the integral defining $P$. Consequently
$$
    \frac{d}{dv}U(b_\epsilon(v),v,\lambda)
         =U_v+U_x b_\epsilon'(v)\le -c v+C v^3\le -c v/2
$$
for sufficiently small fixed height. At the top this function is strictly negative, by first fixing the height and then shrinking the parameter interval and dispersion bound until $|m_\epsilon|$ is sufficiently small. Hence it has one zero at positive height precisely when $m_\epsilon>0$. This crossing is transverse, since $P_x>0$ and the last derivative is strictly negative there. Reflection supplies the negative height. This proves the classification, including simplicity off the axis.

The minimum is continuous in $\lambda$ at each fixed $\epsilon$ by the continuity argument of (Cr3) and compactness. It converges uniformly to the corresponding minimum for $G$. On a sufficiently small fixed interval about $\lambda_R$ the latter is strictly increasing, since the partial derivative on the axis in $\lambda$ is $\mathcal C H_0>0$ uniformly on the rectangle's axial segment. It vanishes at $\lambda_R$. The intermediate value theorem and uniform convergence prove the existence and limiting location of the middle case.

In fact the displacement in the splitting direction has a square-root law in the **measured minimum**. Along any sequence with $\lambda\to\lambda_R$ and $\epsilon\downarrow0$, for $m_\epsilon<0$ the two real zeros satisfy
$$
        x-a_\epsilon=
          \pm\sqrt{\frac{-2 m_\epsilon}{G_{xx}(x_R,0,\lambda_R)}}(1+o(1)).
$$
For $m_\epsilon>0$ the opposite heights satisfy
$$
        v=\pm\sqrt{\frac{-2 m_\epsilon}{G_{vv}(x_R,0,\lambda_R)}}(1+o(1)),
        \qquad x-a_\epsilon=O(m_\epsilon).
$$
Taylor expansion on the axis gives the first formula. For the second use $b_\epsilon(v)-a_\epsilon=O(v^2)$, reflection, and the same uniform derivative convergence. The argument allows arbitrarily small nonzero values of $m_\epsilon$.
