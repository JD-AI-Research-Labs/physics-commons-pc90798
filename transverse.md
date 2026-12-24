# The opposite label at second order

Consider the cubic family of [the four-fifths estimate](sharp.md). Use physical units, $d=\delta^2=\epsilon^{4/5}$, $\rho=t_0-t=\delta T$, $Z=(Y(t)-ix)/d$, $y=Z+rL^2T^2/2$, and the constants of (Cm1). We work with the exact Madelung labels $p^\epsilon,m^\epsilon$ and the dispersionless labels $p,m$. Write $m_b=m(-iY,t)$, $E=-\mathsf t_m$, $\alpha=1/(2sr)$, $\chi=E_{mm}(0,0)/2$ and $m_2=-\chi\mu^2/(3\alpha)$, so $\mu^2=2/\alpha=4sr$.

For a sufficiently large fixed $R_1$, locally uniformly on $T>0$, $\operatorname{Re}Z>R_1$,
$$
\begin{split}
 m^\epsilon-m_b&=\delta^{3/2}N_1+\delta^2 N_2+o(\delta^2),\\
 N_1&=-\frac{r Z}{\mu\sqrt T},\qquad
 N_2=-\frac{m_2+r/2}{2s}Z+\frac{\beta}{2s}f''(y),
       \qquad f=-6c\Omega(\kappa\,\cdot).
\end{split}                                                        \tag{Tr1}
$$
With $Z$ in a fixed compact subset of that half-plane and $A_1$ sufficiently large depending on the compact set, for $A_1\delta\le T\le T_b$,
$$
 \left|m^\epsilon-m_b-\delta^{3/2}N_1\right|
       \le C\delta^2(1+\sqrt\delta\,T^{-3/2}).                      \tag{Tr2}
$$
Both estimates hold with any fixed number of $Z$ derivatives on smaller compact sets. They do not assert uniform second-order convergence down to $T=0$.

## 1. The dispersionless part

At the edge $p=0$, $E_b=\alpha m_b+\chi m_b^2+O(m_b^3)$ and $d\rho/dm_b=E_b$. Consequently
$$
  m_b=\mu\sqrt\rho+m_2\rho+O(\rho^{3/2}),\qquad
  E_b=\alpha\mu\sqrt\rho-2\alpha m_2\rho+O(\rho^{3/2}).
$$
For $T$ in a compact subinterval of $(0,\infty)$ integrate from the lower endpoint to $x=-iY+i dZ$. On this segment $p=O(\delta)$, $m-m_b=O(\delta^{3/2})$ by (Cm2)–(Cm3), and $E_p=\Gamma(D+E)=O(\sqrt\delta)$ by (O3). Thus $E=E_b+O(\delta^{3/2})$, $S=s-(p+m)/4=s-\mu\sqrt\rho/4+O(\delta)$. The exact inverse derivative gives
$$
 \partial_Z m=-\frac{d}{2S E}
    =d\left[-\frac{r}{\mu\sqrt\rho}
                -\frac{m_2+r/2}{2s}+O(\sqrt\delta)\right].
$$
This proves the first term of each coefficient in (Tr1). For (Tr2) apply (Cm3) at $h=O(\delta)$ on the lower half. Since $\rho=\delta T$ the bound there is $C(\delta^2+\delta^4\rho^{-3/2})$. The exact dispersive error from [(Lin7)](linear.md) costs $C(\delta^2+\delta^3/T^2)$, admissible since $T\ge A_1\delta$. Taking $A_1$ large keeps the observation points strictly on this half of the strip.

## 2. Integrating the pressure

At fixed positive $T$ the endpoint on the real axis in the proof of (Lin7) contributes only $O(\delta^3/T^2)=o(d)$. Use that same path, with elapsed backward time $u$ from the observation point and crossing time $u_*$. The background minus velocity is $b_-=-is+iL m-i(1-L)p$. The exact minus equation gives the following source along its forward characteristics for the difference $m^\epsilon-m$,
$$
    (b_--b_-^\epsilon)m^\epsilon_x+
          \frac{i\epsilon^2}{8}\partial_x
             \left(\frac{(p^\epsilon+m^\epsilon)_{xx}}
                              {s-(p^\epsilon+m^\epsilon)/4}\right).
                                                                    \tag{Tr3}
$$
The value at the observation is the crossing value plus the integral of (Tr3) over $0\le u\le u_*$. As in (Lin7), the modulus of this source is bounded by $C\epsilon^2(d+u)^{-5/2}$. The estimate uses the positive deficit along the path and the uniform earlier-time bounds on discs of radius comparable to that deficit. The nearest edge up to the crossing is the lower edge.

Put $u=d v$. On bounded $v$ intervals the moving coordinates of the path tend to $T,Z+2sv$. In fact $Y'=-s+O(\sqrt\delta)$ and $b_-=-is+O(\sqrt\delta)$ there, while $u_*\asymp\rho\gg d$. By the leading incoming limit and (Lin6), uniformly on these compact segments,
$$
   p^\epsilon/\delta\to f(y+2s v)-rLT,\qquad
   m^\epsilon-m_b(t-u)=O(\delta^{3/2})
$$
with fixed positive $Z$ derivatives as well, using the boundary value at the time on the path. Here and in taking the spatial derivatives the moving coordinate is evaluated at that same earlier time. In the first product of (Tr3) the speed difference is $O(\delta)$, while the derivative is $O(\delta^{-1/2})$. In the second term $\partial_x=-i d^{-1}\partial_Z$, $\epsilon^2\delta=d^3$ and the denominator tends to $s$. Thus the source tends to $-\beta f'''(y+2sv)$. The integral divided by $d$ is dominated in $v$ by $C(1+v)^{-5/2}$. Integration gives
$$
       \lim_{\delta\to0}\frac{m^\epsilon-m}{d}
          =-\beta\int_0^\infty f'''(y+2sv)\,dv
          =\frac{\beta}{2s}f''(y),
$$
using the decay in [orders.md](orders.md). The majorant and compact convergence are uniform on the stated compact sets. Spatial holomorphy gives the derivative assertions by Cauchy's formula.
