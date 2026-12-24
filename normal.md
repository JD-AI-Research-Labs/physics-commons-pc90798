# A universal quadratic correction for the analytic laws

We reduce the second profile in [(Li1)](limit.md) to explicit Painlevé expressions and **one** further universal function. Its multiplier is proportional to the square of the constant $\mathfrak R$ of (Gm3), including for laws with $\mathfrak R=0$. No forced linear problem depending on the pulse has to be solved once the universal functions are available.

Use physical variables and the notation and hypotheses of [limit.md](limit.md), with
$$
      y=Z+\tfrac12 rL^2 T^2,\qquad f=f(y),\qquad b_*=rL .
$$
Primes denote differentiation in $y$, and a dot means differentiation in $T$ **holding $y$ fixed**. Thus a field such as $U$ is composed with $Z=y-rL^2T^2/2$ before applying the dot. Set
$$
 \nu_*=\beta\kappa^3,\quad \tau=\nu_* T,\quad X=\kappa y,\qquad
 g=\mu\mathfrak R,\quad a=\frac{K\mu}{2s},\quad
 h=\mu L_m,\quad e=\frac{\mu\beta_m}{\beta}.
$$
In this note $a,h,e$ are constants, and $X$ denotes the complex argument of the normalized profiles. In particular
$$
 g=2a+h/L-e,\qquad
 U(Z,T)=-\frac{6cg}{\sqrt{\nu_*}}\,\mathcal H(X,\tau)
$$
by [(Lin9)–(Lin13)](linear.md). Here $\mathcal H$ is the universal first correction, even when the particular coefficient multiplying it vanishes.

## 1. Formula at the observation

The universal second correction $\mathcal D(X,\tau)$ solves
$$
 \begin{split}
 \mathcal D_\tau+\mathcal D_{XXX}-12(\Omega\mathcal D)_X
       &=\sqrt\tau\,\mathcal H_{XXX}
                                +12\mathcal H\mathcal H_X,\\
 \sup_{R\ge R_*}
       \|\mathcal D(R+6\tau^2+i\,\cdot,\tau)\|_2
       &\le C(1+\tau)^{-2}.
 \end{split}                                                       \tag{No1}
$$
In the second line $R_*$ is sufficiently large. The function is continuous for $\tau\ge0$, holomorphic on $\operatorname{Re} X>p_{\rm pole}+6\tau^2$ and has real reflection symmetry. The equation holds for $\tau>0$. These conditions determine it uniquely. Existence and uniqueness will follow from (Li11)–(Li14) and the transformation below.

Here are constants for the explicit part. Take $m_2,\chi,L_2,\beta_2,\theta_*$ as in §§1–2 of [limit.md](limit.md) and $\Gamma_0=L/(2s)$, $\alpha=1/(2sr)$. Define
$$
 \begin{split}
 \lambda_*&=-\tfrac25\left(\chi/\alpha-\tfrac12\Gamma_0+S_m/s\right),\\
 \gamma&=K(m_2-2rS_m)/(2s)-rL_m,\\
 A_y&=\tfrac12a^2-\gamma-rL_m,\\
 A_\beta&=3a^2-a(3g-2h/L)-\tfrac43(h/L-a)g
               +(L_2-b_*L_m)/L+(b_*\beta_m-\beta_2)/\beta,\\
 \omega&=(A_\beta-2A_y)/5,\qquad
 c_1=K/(2s)+\omega/(rL),\\
 c_2&=(5-4L)/(2s)+L_m/L-2\omega/(rL).
 \end{split}                                                       \tag{No2}
$$
Write $I$ as in (Li1) and form
$$
 \begin{split}
 B(y)&=(-2 f^2+f'I+15r y)/7,\\
 \mathcal W(y)&=(c_2/4-5c_1/14)f^2+(3c_1/7) f'I
                                      +(-c_2/2+3c_1/7) r y .
 \end{split}
$$
Then the only unknown in the expression for $\mathcal E$ of (Li1) is given by
$$
      R(z,0)=\mathcal W(z)+\lambda_* B(z)
                         -\frac{6c g^2}{\nu_*}\mathcal D(\kappa z,0).
                                                                    \tag{No3}
$$
Here $z=\xi_\epsilon/\kappa$ is the complex observation coordinate of (Li1). In the cubic case $c_1=7/(40s)$, $c_2=9/(10s)$ and $g=0$, so $\mathcal W$ is $W$ of (Se1).

## 2. Removing the terms linear in the first profile

Set
$$
  \mathcal A F=L(f F)'+\beta F''',\qquad
  \mathscr L F=\dot F+\mathcal A F.
$$
This is the operator on the left of (Li6) after the change to fixed $y$. In particular
$$
       \mathscr L U=g\beta\sqrt T f''',\qquad
       \mathscr L\dot U=\tfrac12 g\beta T^{-1/2} f''' .
$$
For $T>0$ the second identity follows by differentiation of the first, using holomorphy on slightly larger spatial compact sets. Also $\dot U$ remains bounded on compact sets through $T=0$ by (Lin2) and is $O(l^{-9/2})$ for large $l=(T^2+|Z|)^{1/2}$ in fixed closed right half-planes of (Ve1). Indeed the change of time derivative adds $-rL^2 T\partial_Z$, which obeys this bound by (Ve1).

Use $P=f-b_* T$, $W=V+U$ of (Li2), with
$$
 \begin{gathered}
    V=v f'+w,\qquad v=-a\sqrt T\, y+C_3 T^{5/2},\qquad w=C_2 T^{3/2},\\
    C_2=\tfrac23(b_* a-rh),\quad C_3=\tfrac23 b_* h-b_*^2 a/(6r),\\
    \dot v+Lw=K N_1+h b_*T^{3/2},\qquad v'=-a\sqrt T.
 \end{gathered}
$$
These are the constants of (Fo1), with $w$ a time function in this calculation. The terms of $\mathcal G$ in (Li6) involving $W$ are
$$
       (K N_1-LW-h\sqrt T\,P) W'
                      -h\sqrt T\, W f'-e\beta\sqrt T\, W''' .      \tag{No4}
$$
First insert $W=V$ and subtract $\mathscr L(v^2 f''/2)$. The result is
$$
 v'\dot v f'+3\beta(v')^2 f'''
              +(2a-e)\beta\sqrt T\,V'''-h\sqrt T\,(fV)'.
$$
Indeed $K N_1-LV-h\sqrt T P=\dot v-Lv f'-h\sqrt T f$, and the terms with $v v'$ cancel as in §2 of [second.md](second.md). By $ff'=r-\beta f'''/L$ this last display is
$$
 \begin{split}
   v'\dot v f'+3\beta(v')^2 f'''
   &+g\beta\sqrt T\,v f^{(4)}
      +(3g-2h/L)\beta\sqrt T\,v' f'''\\
   &-h\sqrt T\,(r v'+w f').
 \end{split}                                                       \tag{No5}
$$
In (No4) the part linear in $U$ is
$$
       \dot v\,U'-L(v f'U)'-h\sqrt T(f U)'-e\beta\sqrt T\,U''' .
$$
Subtract
$$
   \mathscr L(v U')=\dot v U'+v\big(g\beta\sqrt T f^{(4)}
                       -L(f'U)'\big)+v'(L f U'+3\beta U''').
$$
The term with $f^{(4)}$ cancels its counterpart in (No5). The remaining linear terms are
$$
 \begin{split}
 -(h-La)\sqrt T(f U)' +(3a-e)\beta\sqrt T\,U'''
   &=(h/L-a)\big(\sqrt T\,\dot U-g\beta T f'''\big)
                                 +g\beta\sqrt T\, U'''\\
   &=\tfrac23(h/L-a)\mathscr L(T^{3/2}\dot U)
      -\tfrac43(h/L-a)g\beta T f'''
                                 +g\beta\sqrt T\, U''' .
 \end{split}
$$
Thus after subtracting the indicated images, all dependence of the remaining forcing on $U$ is
$$
             g\beta\sqrt T\,U'''-L U U'.                           \tag{No6}
$$
Both terms are quadratic in the mismatch $g$.

## 3. Solving the remaining explicit forcing

Write
$$
 \begin{split}
 A_t&=\gamma rL^2/2-\tfrac52 a C_3-h C_2
                         +b_* L_2-\tfrac12 b_*^2 L_m,\\
 A_r&=ah+b_* L_m-L_2,\qquad d_*=\tfrac r2(A_r-L A_y).
 \end{split}
$$
After subtracting (No6) and
$\mathscr L(v^2 f''/2+vU'+\tfrac23(h/L-a)T^{3/2}\dot U)$ from $\mathcal G$, the result is
$$
 (A_y y+A_t T^2)f'+r A_r T +A_\beta\beta T f'''
   +\beta\left[
      \frac K{2s} f f'''
       +\left(\frac{5-4L}{2s}+\frac{L_m}{L}\right) f'f''\right].
                                                   \tag{No7}
$$
We give details for this reduction. The terms of $\mathcal G$ independent of $W$ are
$$
 \left[-\gamma Z+\frac{K\beta}{2s} f''
          -\tfrac12 L_m P^2-L_2 T P\right]f'
 -
 \partial_y\left[\frac{\beta^2}{2s} f^{(4)}
        +(\beta_m P+\beta_2 T) f''+\theta_* (f')^2\right].
$$
Use $Z=y-rL^2 T^2/2$, $P=f-b_* T$, $rL y=L f^2/2+\beta f''$, $ff'=r-\beta f'''/L$ and $\beta f^{(5)}=-L(f f'''+3f'f'')$. In particular the $P^2 f'$ term contributes $-rL_m y f'+(\beta L_m/L) f'f''$ at degree zero in $T$. Together with (No5) after cancellation and the additional term $-\tfrac43(h/L-a)g\beta T f'''$, these give the first four terms of (No7). Before simplification the two coefficients in square brackets are
$$
 \frac L{2s}-\frac{\beta_m}{\beta},\qquad
 \frac{K+3L}{2s}-\frac{\beta_m}{\beta}
                            -\frac{2\theta_*}{\beta}+\frac{L_m}L .
$$
Use $\beta_m/\beta=(2L-1)/(2s)$ and $2\theta_*/\beta=(4L-3)/(2s)$ to obtain (No7).

An explicit preimage of (No7) under $\mathscr L$ is
$$
     A_y T y f'+d_* T^2+\tfrac13(A_t-Ld_*)T^3 f'
                   +\omega T(2y f'-f)+\mathcal W(y).
$$
Indeed the identities after (Se8) hold with any positive constants satisfying the stated Painlevé equation. In particular
$$
 \begin{split}
   \mathcal A(y f')&=rL+2\beta f''',\qquad
   \mathcal A(2y f'-f)=5\beta f''',\\
   2y f'-f&=\frac{\beta}{rL}(2f'f''-f f'''),\qquad
   \mathcal A\mathcal W=\beta(c_1 f f'''+c_2 f'f'').
 \end{split}
$$
Also $\mathscr S=B-b_* T(2f+y f')+\tfrac52 b_*^2T^2-\tfrac56 b_*^2 L T^3 f'$ is homogeneous in the sense $\mathscr L\mathscr S=0$. Define
$$
 \begin{split}
 R_{\rm exp}={}&\tfrac12 v^2 f''+vU'
                      +\tfrac23(h/L-a)T^{3/2}\dot U\\
    &+A_y T y f'+d_* T^2+\tfrac13(A_t-Ld_*)T^3 f'
                   +\omega T(2y f'-f)+\mathcal W(y)+\lambda_*\mathscr S .
 \end{split}                                                       \tag{No8}
$$
We have shown that $\mathscr L(R-R_{\rm exp})$ equals (No6).

## 4. Matching and normalization

Replace $f$ by $f_0=\sqrt{2r y}$, $I$ by $I_0=\tfrac23\sqrt{2r}\,y^{3/2}$ and $U$ by zero in (No8), keeping its constants fixed. This expression satisfies the transport equation (Li9). Indeed $\mathcal W_0=0$, $B_0=5r y/3$ and $2y f_0'-f_0=0$. In the preceding operator identities the terms coming from dispersion all have an explicit factor $\beta$, once the ratios in (No2) are regarded as constants. Removing them leaves exactly the computation with $f_0 f_0'=r$ and the transport part of (Li6).

Its trace at zero agrees with (Li8). In fact the coefficient $e_0$ of $p^2$ in the germ $\Phi$ there is
$$
                 e_0=\chi/\alpha-\Gamma_0/2+S_m/s
$$
by expanding at $H=0$ and using $D(p,0)=\alpha p+\chi p^2+O(p^3)$. Therefore $\lambda_* B_0=-2r e_0 y/3$ at $T=0$. The real characteristics at the end of §3 of [second.md](second.md) give equality with $R_0$ on the incoming half-plane.

On this half-plane as $l=(T^2+|Z|)^{1/2}$ tends to infinity, the difference $R_{\rm exp}-R_0$ is $O(l^{-3})$. To check the terms involving $U$, use $v=O(l^{5/2})$, $U'=O(l^{-11/2})$, $\dot U=O(l^{-9/2})$ from (Ve1). For the other terms use $f-f_0=O(l^{-4})$ with cost $l^{-2}$ per spatial derivative and $I-I_0=O(l^{-2})$. Hence (Li13) gives the bound $C_{T_1}T^{-2}$ on the vertical norms of $R-R_{\rm exp}$ for $T\ge T_1>0$, uniformly on far right lines. For bounded $T$ including zero these norms are bounded there by (Li11)–(Li12) and the decay of $R^\flat-R_0$ in [limit.md](limit.md).

If $g\ne0$, define $\mathcal D$ by
$$
      R-R_{\rm exp}=-\frac{6c g^2}{\nu_*}\mathcal D(X,\tau).
$$
This defines a function on the stated half-plane since $\kappa y=\kappa Z+6\tau^2$ by $c=2\beta\kappa^2/L$, $r=3c^2\kappa$. Substitution of (Lin13) in (No6) gives precisely (No1). In particular $6Lc\kappa/\nu_*=12$, accounting for the quadratic term. The vertical estimate follows from the preceding paragraph. For existence one may use any one of the saturable pulses, which have $g\ne0$. For uniqueness transform a difference back with that same pulse. The homogeneous comparison after (Se10), as applied in (Li13), gives zero first on a far right half-plane and then everywhere by holomorphic uniqueness. Uniqueness implies reflection and independence of the pulse. If $g=0$, the same argument gives $R=R_{\rm exp}$ directly. Setting $T=0$ in (No8) now proves (No3), since $U'$ and $\dot U$ are bounded locally through zero.
