# The full coefficient of order four fifths for the cubic equation

We determine the holomorphic freedom left in [(Op5)](optimum.md). Work with the globally cubic family of [(Q1)](sharp.md), in the physical units of that result. Write
$$
 \delta=\epsilon^{2/5},\quad d=\delta^2,\quad
 z=\xi_\epsilon/\kappa=sA-iX,\quad w=\bar z,\qquad
 A=(t_0-t)/d,\quad X=x/d .
$$
Here $q=1/s$, $L=3/4$, $K=1/4$, $\beta=1/(8s)$ and $f=-6c\Omega(\kappa\,\cdot)$. Define a normalized primitive
$$
       I(z)=z f(z)-\frac{f(z)^3}{6r}
                       -\frac{\beta f'(z)^2}{2rL},\qquad I'=f .
$$
This follows by $\beta f''+L f^2/2=rLz$. The differentiated sector estimates in [orders.md](orders.md) give
$$
 f(z)=\sqrt{2rz}+O(|z|^{-2}),\qquad
 I(z)=\tfrac23\sqrt{2r}\,z^{3/2}+O(|z|^{-1})
 \quad (|z|\longrightarrow\infty,\ |\arg z|\le\pi/2).
$$

The additional datum parameter uses the inverse of [matching.md](matching.md). Write $D=-\mathsf t_p$, $E=-\mathsf t_m$, $\alpha=1/(2sr)$ and
$$
   \chi=\tfrac12 E_{mm}(0,0)=\tfrac12 D_{pp}(0,0),\qquad
   m_2=-\frac{\chi\mu^2}{3\alpha},\qquad
   \mu=2\sqrt{sr},\qquad \lambda_*=\frac{3m_2}{10sr}+\frac7{40s}.
$$
Here $m_2$ denotes the constant in [(Tr1)](transverse.md). Introduce
$$
 W=\frac1s\left(\frac{13}{80}f^2+\frac3{40}f'I-\frac38 r z\right),
 \qquad B=\frac{-2 f^2+f'I+15r z}{7}.
$$
Then, uniformly on each compact subset of $\operatorname{Re}\xi_\epsilon>p_{\rm pole}$,
$$
 \begin{split}
 \frac{j^\epsilon}{u_0}+iq(u^\epsilon-u_0)
    &=-i\delta f(z)+\delta^2 \mathcal E(z,w)+o(\delta^2),\\
 \mathcal E(z,w)&= -i\big(W(z)+\lambda_* B(z)\big)
        +\frac{i rL z}{2s}+\frac{5i f(z)^2}{16s}
        +\frac{i}{8s}\big(f(z)f(w)-f'(z)I(w)\big).
 \end{split}                                                       \tag{Se1}
$$
In particular for the fixed [sech pulses](cubic.md) at every amplitude and width,
$$
  \mathcal E(z,w)=\frac{i}{280s}
    \left[2 f(z)^2-f'(z)I(z)+510 r z
                         +35\big(f(z)f(w)-f'(z)I(w)\big)\right].   \tag{Se2}
$$
For these pulses the coefficient is strictly positive imaginary at every $z=w\ge0$, including the catastrophe. Thus the power $4/5$ is sharp even pointwise there. Section 6 proves these specializations.

## 1. The next incoming equation

Let $p^\epsilon,m^\epsilon$ be the exact Madelung labels and $p,m$ their dispersionless counterparts. Use the incoming variables
$$
 \rho=t_0-t=\delta T,\quad Z=(Y(t)-ix)/d,\quad
 y=Z+\tfrac12 rL^2T^2,\quad b_*=rL .
$$
On $\operatorname{Re} Z>R_1$ with $R_1$ fixed sufficiently large, put
$$
 \begin{split}
 P&=f(y)-b_*T,\qquad V=v f'(y)+w_1,\\
 v&=-d_1\sqrt T\,y+C_3 T^{5/2},\qquad w_1=C_2 T^{3/2},\\
 d_1&=r/(2\mu),\qquad C_2=2b_* d_1/3,\qquad
 C_3=-b_*^2 d_1/(6r).
 \end{split}
$$
The wave of (In2) is $\delta P+\delta^{3/2} V$. Subscript $0$ on these profiles means replacing $f$ by $f_0(y)=\sqrt{2r y}$ and setting the dispersion multiplier $\beta$ to zero in the differential identities and in $I$. All constants $s,r,L,d_1,C_2,C_3,m_2$ stay fixed. Define
$$
 H_\delta=p^\epsilon/\delta,\qquad
 R_\delta=(H_\delta-P-\sqrt\delta V)/\delta,\qquad
 R_\delta^0=(p/\delta-P_0-\sqrt\delta V_0)/\delta .                \tag{Se3}
$$

Both remainders are locally bounded, including any fixed number of $Z$ derivatives, for $T>0$. For the dispersionless one this follows immediately from (Cm2). For $R_\delta$ at $T\ge T_b>0$ on compact sets, use [(In1)–(In4)](ingress.md) with the estimate obtained in the proof of (In1) up to its ending time. The difference of the exact and trial Grenier fields is $O(\delta^2)$ in supremum on the inner strips there. Each term $\epsilon^{2j}(p_j-A_j^+)$ in (In4) is $O(\delta^2)$ by (Cm2) at $h\asymp\delta$, and the crossed term has the same bound. The conversion from Grenier to Madelung costs $O(\delta^2)$ since $b_c=O(\epsilon/h)$, $\partial_x b_c=O(\epsilon/h^3)$ and $\epsilon/d=\sqrt\delta$ in (W7). Section 4 gives a quantitative vertical version of these facts.

For $A_1\delta\le T\le T_b$ on any fixed compact set of $Z$ as above, choose $A_1$ sufficiently large to keep the observations on the lower half of the strip. One can increase $R_1$ by a fixed margin throughout to lie inside the strips of both estimates. The lengths $h$ in (Q2) and (Cm2) are then both comparable to $\delta$. Equations (Q4), (Q7), (Q8) give $P_c=\delta P+\delta^{3/2}V+O(\delta^2)$, with the same bound as before on $b_c$. The final error estimate (Fi3) transfers these bounds and (W7) again gives (Se3) with $R_\delta=O(1)$. In both ranges we use the exact square root near the positive critical amplitude. Holomorphy on slightly larger compact sets supplies all fixed spatial derivatives by Cauchy's formula.

Write $m_b=m(-iY,t)$, $a^\epsilon=s-(p^\epsilon+m^\epsilon)/4$. The exact equation [(Cm10)](matching.md) is
$$
 (H_\delta)_T+
     \big[L H_\delta-K(m^\epsilon-m_b)/\delta\big]\,(H_\delta)_Z
       +\partial_Z\left(\frac{(H_\delta+m^\epsilon/\delta)_{ZZ}}
                                       {8a^\epsilon}\right)=0.      \tag{Se4}
$$
For fixed positive $T$, [(Tr1)](transverse.md) gives
$$
 N_1=-r Z/(\mu\sqrt T),\quad
 N_2=-(m_2+r/2)Z/(2s)+\beta f''(y)/(2s),\quad
 \frac{m^\epsilon-m_b}{\delta}=\sqrt\delta N_1+\delta N_2+o(\delta).
$$
Since $m_b=\mu\sqrt\rho+m_2\rho+O(\rho^{3/2})$ and $\mu^2=4sr$,
$$
 \frac1{8a^\epsilon}=
       \beta+2d_1\beta\sqrt{\delta T}
          +\delta\frac{\beta}{4s}\big(P+(m_2+r)T\big)+o(\delta).
$$
The two expansions are locally uniform for $T>0$ with spatial derivatives. Insert them in (Se4) and use (Cm7) and the equation for $P$ at orders $\sqrt\delta$ and one. Since $(N_1)_{ZZ}=0$, the limiting equation for $R_\delta$ is
$$
 \begin{split}
 R_T+L(PR)_Z+\beta R_{ZZZ}
  ={}& K N_2 P'+ K N_1 V'-LV V'-2d_1\beta\sqrt T V'''\\
     &-\partial_Z\left[
        \frac{\beta}{4s}\big(P+(m_2+r)T\big) P''
                     +\frac{\beta^2}{2s}P''''\right] .             \tag{Se5}
 \end{split}
$$
Here $T$ derivatives on the left hold $Z$ fixed and primes mean $\partial_Z=\partial_y$. Before passing to a limit this identity holds for $R_\delta$ with an extra locally uniform $o(1)$ on the right. It bounds the time derivatives. Thus every sequence has a subsequence converging locally uniformly for $T>0$ to a solution of (Se5), with all fixed spatial derivatives. The dispersionless remainders have the analogous property with the subscript-$0$ replacements, by §1 of [transverse.md](transverse.md).

We will also need, on a fixed compact set of $Z$ and for $A_1\delta\le T\le T_b$,
$$
          |(R_\delta)_T|\le C(1+\sqrt\delta\,T^{-3/2}).             \tag{Se6}
$$
Use (Tr2) instead of (Tr1). The coefficient after $\sqrt\delta N_1$ in the transverse expansion is now bounded by the right side of (Se6), including its derivatives. Multiplied by $\delta$ it is bounded throughout this interval. In the reciprocal expansion it suffices to retain the first two terms with error $O(\delta)$, since $m^\epsilon-m_b=O(\delta)$ there. On dividing (Se4) by $\delta$ after the two cancellations, the remaining terms involving $N_1$ multiply $V'=O(\sqrt T)$ or $\sqrt\delta R_\delta'=O(\sqrt\delta)$. The transverse pressure differentiates $N_1$ twice and kills it. These estimates give (Se6), with $C$ independent of any later increase of the lower cutoff $A_1\delta$.

## 2. Solving the forced equation

Define the constants
$$
 \gamma=\frac{m_2+r/2}{8s},\qquad \zeta_*=\tfrac12 d_1^2-\gamma,
 \qquad \varphi=\tfrac12\gamma rL^2-\tfrac52 d_1 C_3 .
$$
We claim the desired solution of (Se5) is
$$
 \begin{split}
 \mathscr S={}&B-rLT(2f+y f')+\tfrac52r^2L^2T^2
                                    -\tfrac56r^2L^3T^3 f',\\
 R_f={}&\tfrac12 v^2 f''
     +\zeta_*\left(T y f'-\tfrac12rLT^2\right)
     +\tfrac13\left(\varphi+\tfrac12\zeta_*rL^2\right)T^3 f'\\
   &+\frac{3r}{80s}T(2y f'-f)+W+\lambda_* \mathscr S .
 \end{split}                                                       \tag{Se7}
$$
All unmarked profile arguments in this section are $y$. We first check the equation, then fix its homogeneous part by matching and uniqueness.

In coordinates $(y,T)$ the left side becomes $\partial_T+\mathcal A$ with $\mathcal A U=L(fU)'+\beta U'''$. Now $v_T+Lw_1=K N_1$ at fixed $y$, $v'=-d_1\sqrt T$, $\mathcal A f'=0$ and $\mathcal A f''=-2L f'f''$. Hence the terms containing $V$ on the right of (Se5), less $(\partial_T+\mathcal A)(v^2 f''/2)$, equal
$$
                  v' v_T f'+3\beta(v')^2 f''' .
$$
Indeed the terms in $v v'$ cancel by $L((f')^2+ff'')+\beta f^{(4)}=0$. Use also $\beta f^{(5)}=-L(f f'''+3f'f'')$. The full right side after subtracting that same contribution is therefore
$$
   (\zeta_* y+\varphi T^2) f'
     +\left(2\zeta_*+\frac{3r}{16s}\right)\beta T f'''
     +\frac{\beta}{s}\left(\frac18 f f'''+f'f''\right).           \tag{Se8}
$$

For verification, differentiation of the Painlevé equation gives
$$
 \begin{array}{ll}
 \mathcal A 1=L f', & \mathcal A(y f')=rL+2\beta f''',\\
 \mathcal A f=2rL-\beta f''',&
          2y f'-f=\dfrac{\beta}{rL}(2f'f''-f f'''),\\
 \mathcal A(f^2)=3rL f-\beta f f'''+6\beta f'f'',&
 \mathcal A(f'I)=rL f+2\beta f f'''+4\beta f'f'',\\
 \mathcal A(ry)=\tfrac32 rL f+\beta f'f''-\tfrac12\beta f f''' .
 \end{array}
$$
In particular $\mathcal A B=rL(2f+y f')$, $\mathcal A(2f+y f')=5rL$, so $(\partial_T+\mathcal A)\mathscr S=0$. Moreover
$$
 \mathcal A W=\frac{\beta}{s}\left(\tfrac7{40}f f'''+\tfrac9{10}f'f''\right).
$$
Adding the image of the term with $3r/(80s)$ changes the last two coefficients to $1/8,1$ and adds $(3r/(16s))\beta T f'''$. The remaining polynomial terms give exactly the rest of (Se8). This verifies (Se7). The identities apply with $f_0,\beta=0$ as well, giving $W_0=0$ and $B_0=5ry/3$.

## 3. What the datum fixes

We show that $R_\delta^0$ converges to $R_{f_0}$. Take any of its limits at $T>0$. The small-$T$ trace of this limit follows from refining (Cm6) by one coefficient. Use $\Gamma_0=3/(8s)$ and set
$$
             C=\chi/\alpha-\Gamma_0/2-1/(4s).
$$
At fixed $0<T\le1$ and $Z$ in a compact subset of $\operatorname{Re} Z>R_1$, take the segment from the edge to $-iY+i d Z$. Here $p=O(\delta)$, $m-m_b=O_T(\delta^{3/2})$, $m_b=O(\sqrt\rho)$, by (Cm2)–(Cm3). In independent label coordinates $\rho=t_0-\mathsf t(p,m)$, so
$$
       \partial_m(D-\Gamma_0\rho)
               =\Gamma D+(\Gamma-\Gamma_0)E=O(\delta)
$$
also on replacing $m$ by any point between its value and $m_b$ at fixed $p$. This uses the Taylor expansion $D=\alpha p+O((|p|+|m|)^2)$. Replacing $m$ by $m_b$ in that difference thus costs $O_T(\delta^{5/2})$. Expanding now in $p$ and using $\rho(0,m_b)=\rho(p,m)$ on the constant-time path gives
$$
 D=D_b+D_p(0,m_b)p+\chi p^2
                -\Gamma_0(D_b p+\tfrac12\alpha p^2)+O_T(\delta^{5/2}).
$$
The term $\chi p^2$ uses the symmetry of the inverse. Multiplication by $2r S$ with $S=s-(p+m)/4$ and the edge expansions of [matching.md, §1](matching.md) yield
$$
   2r S D=p+b_*\rho+d_1\sqrt\rho\,p+d_2\rho^{3/2}
                  + C p^2+O(\rho|p|+\rho^2)+O_T(\delta^{5/2}),
       \qquad d_2=b_* d_1/3 .
$$
Here constants without subscript $T$ are uniform for $0<T\le1$. In particular the other second-order terms can be discarded when taking the trace after the fixed-$T$ limit.

Integrate as in (Cm6). The bound $\int|p_x|\,|dx|\le C\delta$ is uniform for $0<T\le1$ by integration of $C(\rho^2+d\,u\operatorname{Re}Z)^{-1/2}$ against $d|Z|\,du$, $0\le u\le1$. Thus
$$
 r d Z=\tfrac12(1+d_1\sqrt\rho)p^2+(b_*\rho+d_2\rho^{3/2})p
                     + C p^3/3+O(\delta^3 T)+o_T(\delta^3).
$$
Substitute $p=\delta P_0+\delta^{3/2}V_0+\delta^2 R_\delta^0$. The first two powers cancel by (Cm1) and the quadratic equation there. At degree three the terms with $V_0$ cost $O(T)$ after division by $\delta^3$, since $V_0=O(\sqrt T)$. Consequently every limiting solution $R^0$ satisfies
$$
      f_0(y) R^0+C P_0^3/3=O(T),\qquad
      R^0(Z,0)=-\tfrac23 r C Z=\lambda_*\,\tfrac53 r Z.            \tag{Se9}
$$
The trace is locally uniform. The last identity uses $m_2=-4sr\chi/(3\alpha)$. It is precisely the trace of $R_{f_0}$ in (Se7).

The difference solves the homogeneous transport equation with speed $L P_0$ and zeroth-order coefficient $L(P_0)_Z$. For real $a>\sqrt{2rR_1}$ the curve $Z=a^2/(2r)+LTa$ stays in the domain and has $P_0=a$. Integrate from its zero trace at $T=0$, with bounded zeroth-order coefficient on every finite interval. This gives equality along all those curves and hence everywhere by holomorphy at each fixed $T$. Uniqueness of the limit proves convergence of the dispersionless remainder.

## 4. The incoming condition and uniqueness

Let $R$ be any subsequential limit from §1. We show, for any fixed $T_1>0$, all $T\ge T_1$ and all $a$ sufficiently large depending on $T_1$, that
$$
 \|(R-R_{f_0})(a+i\,\cdot,T)\|_2
                    \le C_{T_1} T^{-2}.                           \tag{Se10}
$$
This step uses the gain in the incoming energy estimate on entire lines. A local supremum bound alone would leave open a homogeneous solution.

Apply the proof of (In1) ending at $\rho=T_1\delta$. At any earlier time with $\rho=\delta T$ its energy bound after (In11) controls the difference of the exact Grenier fields and their trial in $L^2(dx_{\rm real})$, including four derivatives weighted by $\ell^2=\rho^2+R_{\rm strip}d$, by
$$
               C_{T_1}\rho^3(\epsilon\rho^{-5/2})^n,\qquad
                   n=2N+2\ge4 .
$$
Here $R_{\rm strip}$ is the fixed large parameter of (In11). This holds on every line inside the estimated strip by the two Fourier weights. For each fixed $a$ large enough and $T\ge T_1$, the line $Z=a+i\tau$ lies inside for all sufficiently small $\delta$. Its physical position is $x=-d\tau-iY+i d a$. On each finite segment $|\tau|\le M$, it lies on the lower half near the catastrophe. After division by $\delta^2$ and the measure change, the displayed estimate is $C_{T_1}T^{3-5n/2}$ in $L^2(d\tau)$. It applies to the change in the Madelung label from the trial to the true fields as well. Indeed the conversion is smooth in $(w,a_{\rm amp},b)$ and their first derivatives multiplied by $\epsilon$, near $a_{\rm amp}=s$ and $b=0$, with $\epsilon/\ell^2$ bounded. On any such finite segment the variables and the scaled derivatives stay in the same fixed bounded neighborhood for small enough $\delta$ by the trial bounds and the scaled embedding. These constants do not grow with $a,T,M$.

For the comparison of the trial with the dispersionless remainder we have
$$
 h^2=\delta^2(T^2+a+|\tau|),\qquad \eta_h=\epsilon h^{-5/2}
$$
in the notation of (In7). Since (In4) already contains the full corrected wave minus its truncation, subtracting $p$ and the difference of the two waves leaves only
$$
       \sum_{j=1}^N \epsilon^{2j}(p_j-A_j^+)
              +\frac{\beta\epsilon^2}{2s}\partial_x^2J_- .
$$
The $p_j$ here are the Grenier coefficients of (Cm2). Each summand is bounded by $C h^2\eta_h^{2j}$ and the crossed term by $C h^2\eta_h^n$ by (In3) and its differentiated tail bounds. Conversion of the trial plus label to the Madelung one costs at most $C\epsilon^2 h^{-3}$, since $b_c=O(\epsilon h^{-1})$, $(b_c)_x=O(\epsilon h^{-3})$, $(a_c)_x=O(h^{-1})$ in (W7). After division by $\delta^2$ these bounds are all at most
$$
                        C(T^2+a+|\tau|)^{-3/2}.
$$
Their line norm is bounded by $C(T^2+a)^{-1}$. These comparisons prove (Se10) on each finite segment by taking the limit and using §3. The bound is independent of $M$, so it holds on the full line.

On the same domain $R_f-R_{f_0}=O(|y|^{-3/2})$ by (Se7). Indeed $T\lesssim\sqrt{|y|}$, $v=O(|y|^{5/4})$, $f-f_0=O(|y|^{-2})$ with differentiated bounds, and $I-I_0=O(|y|^{-1})$. It follows that $U=R-R_f$ obeys the bound (Se10) and solves
$$
                U_T+L(PU)_Z+\beta U_{ZZZ}=0 .
$$
We record the slight change in the argument of [uniqueness.md](uniqueness.md) since (Se10) need not give decay as $a$ increases at fixed $T$.

Choose $a_*$ large enough that on $a=\operatorname{Re}Z\ge a_*$ the estimates (K6) hold with $P$ in place of its coefficient $A$ for $T\ge T_1$, and the Cauchy circles of radius $a/2$ lie in the region of (Se10). Thus
$$
   \|\partial_Z^k U(a+i\,\cdot,T)\|_2\le C_{k,T_1} a^{-k} T^{-2}.
$$
This follows by integrating the circle formula in the line norm. Use (K7) with $P,U$ and the same cutoff $\chi_j(\tau)$ supported in $|\tau|\le2j$, integrating only up to $a=j$. On any fixed time interval $[T_1,T_2]$ one has $|P|\le C\sqrt j$ on this rectangle. Consequently the right boundary term has modulus $O(j^{-1/2})$, and the term with $\chi_j'$ is bounded by
$$
                   C j^{-1/2}\int_{a_*}^j a^{-1}\,da=o(1).
$$
The remaining double integral has nonpositive real part by $\operatorname{Re}P\ge0$. For dispersion, the same computation with $P$ replaced by one and $U$ by $U_Z$ gives (K8) after integration by parts on the vertical line. All line-norm limits here at fixed time are dominated on the compact time interval by the derivative bounds above. For $E_j=\int\chi_j|U(a_*+i\tau,T)|^2\,d\tau$ we thus have
$$
 \tfrac12 E_j'\ \ge\
   -\big[T^{-1}+C(T^2+a_*)^{-3/2}\big]E_j
      -o(1)-\beta\operatorname{Re}\int\chi_j\overline U U_{ZZZ}\,d\tau,
$$
where the last integral has nonpositive limit. As in (K8), multiply by
$G(T)=T^2\exp(2C\int_{T_1}^T(v^2+a_*)^{-3/2}\,dv)$, integrate, and pass to $j\to\infty$ at fixed $T_2$. The full line energy times $G$ at $T_1$ is at most that at $T_2$, which is $O(T_2^{-2})$ by (Se10). Letting $T_2$ tend to infinity proves $U=0$ on this line and then throughout the half-plane by holomorphic uniqueness. Since $T_1$ was arbitrary, we have proved
$$
 R_\delta\ \longrightarrow\ R_f
      \quad\text{locally uniformly for }T>0,\quad\operatorname{Re}Z>R_1.
                                                                    \tag{Se11}
$$

## 5. From the incoming coefficient to the observations

Use the physical variables $A,X,z,w$ from the beginning. On real observations put
$$
        Q_\delta=\frac{p^\epsilon-\delta f(z)}{\delta^2}.
$$
From [(Op3)–(Op4)](optimum.md) the functions are locally bounded and equicontinuous, and every locally uniform subsequential limit has the form
$$
       Q=G_0(z)-\frac{L}{4s} f(w)^2+\frac{K}{2s} f'(z)I(w)           \tag{Se12}
$$
for some holomorphic $G_0$ on $\operatorname{Re} z>p_{\rm pole}/\kappa$. Indeed, $2s\partial_{\bar z}Q=K f(w) f'(z)-L f(w) f'(w)$ in distributions. Take any such limit.

For each fixed sufficiently large real $A$, (Se12) also gives the subsequential limit at **complex** $X$ in $|\operatorname{Im}X|<sA-R_1$, with $w=sA+iX$ there. To see this, one may take the ending constant in (Q4) to be $A$ itself. As in [sharp.md, §6](sharp.md), (Q4), (Fi3) and (W7) give $p^\epsilon=\delta f(z)+O_A(\delta^2)$ locally uniformly on this connected strip after a fixed increase of $R_1$ if necessary. Alternatively the same estimates apply at any earlier fixed slice $A\ge A_1$ in the interval of (Q4). Local boundedness gives holomorphic subsequential limits in $X$, and the identity on the real axis fixes them all by (Se12). We use this extension separately at each fixed $A$.

Fix a real $z>R_1$ and evaluate at $X=i(z-sA)$, $w=2sA-z$ for arbitrarily large fixed $A$. Here $T=\delta A$, and $Y'=-s-Km_b$ gives
$$
       Z=z+\tfrac23 K\mu\delta A^{3/2}+O_A(\delta^2).
$$
Integrate (Se6) from $\delta A$ to any sufficiently small fixed $T'>0$, at this constant $Z$. The cost is at most $C_z(T'+A^{-1/2})$. The constant is independent of $A$ by taking a fixed compact neighborhood of $z$ and keeping the cutoff of (Se6) fixed. Use (Se11) at $T'$, then let $T'\downarrow0$, to obtain
$$
     \limsup_{\delta\to0}\big|R_\delta(Z,\delta A)
                         -W(z)-\lambda_* B(z)\big|
                         \le C_z A^{-1/2}.
$$
Inserting $P,V$ from (Se3) now yields, for the limit in (Se12),
$$
 Q = W(z)+\lambda_* B(z)-rLA
      +\left(\tfrac23 K\mu A^{3/2}-d_1\sqrt A\,z\right) f'(z)
      +O_z(A^{-1/2}).
$$
On the other hand, using the normalized large-$w$ asymptotic in (Se12) gives
$$
 Q = G_0(z)-rLA+\frac{rL z}{2s}
      +\left(\tfrac23 K\mu A^{3/2}-d_1\sqrt A\,z\right) f'(z)
      +O_z(A^{-1/2}).
$$
The equality of the $\sqrt A$ coefficients uses $K\mu/(2s)=d_1$. Taking $A\to\infty$ identifies $G_0=W+\lambda_* B-rL z/(2s)$ first for every such real $z$ and then on the full half-plane by holomorphy. Every subsequential limit agrees. The expansion after (Op4) converts the label to the observable, giving (Se1) with local uniform convergence. The order of limits avoids assuming that (Tr1) extends to $T=0$.

## 6. Specialization to the sech pulse

Write $\lambda,M$ for the physical amplitude and width. On the diagonal $p=m$ one has $u=(s-p/2)^2$. Formula (D5) gives $t=M\sqrt{u-\lambda^2}/u$ and $s^2=2\lambda^2$. Expanding about $p=0$ gives
$$
        \rho/t_0=\tfrac12(p/s)^2+\tfrac34(p/s)^3+O(p^4).
$$
On the other hand $D_m=\Gamma(D+E)$ and symmetry give
$$
        \rho(p,p)=\alpha p^2+(2\chi/3+\Gamma_0\alpha)p^3+O(p^4).
$$
In fact each of the mixed cubic monomials in the two labels has coefficient $\Gamma_0\alpha/2$. Thus $\chi/\alpha=27/(16s)$, $m_2=-9r/4$, $\lambda_*=-1/(2s)$. Substitution gives (Se2).

For $z=w\ge0$, (Se2) reduces to
$$
      \frac{i}{280s}\big(37 f^2-36 f'I+510r z\big).               \tag{Se13}
$$
By [(Pos2)](positive.md), $f'>0$, $f''<0$, $f'''>0$ there. Thus $f^2>2rz$ by the Painlevé equation, and $f$ is positive by continuity from large positive $z$. The definition of $I$ gives $I<z f$, while $ff'<r$ by the differentiated equation. Hence (Se13) has strictly positive imaginary part. By continuity this gives two-sided bounds by positive constants times $\epsilon^{4/5}$ on every compact subinterval of the nonnegative real axis for the discrepancy after the leading term.

The same sign does not hold on the entire real pole-free interval. Near $z_p=p_{\rm pole}/\kappa$ from the right, $f\sim -b_p/(z-z_p)^2$ with $b_p=12\beta/L>0$ by the leading Laurent balance. Then $I\sim b_p/(z-z_p)$ and $f'I\sim2 f^2$. Formula (Se13) has negative imaginary part there and must vanish somewhere between $z_p$ and zero. These are statements about fixed arguments of the limiting coefficient.
