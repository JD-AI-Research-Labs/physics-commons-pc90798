# An upper bound of order three fifths through the catastrophe

For the saturable family considered in [rate.md](rate.md) we prove the complementary upper bound on the half-plane of [the first result](extension.md). With $p_{\rm pole}$ the rightmost pole of [pole.md](pole.md), the error there satisfies
$$
      \sup_{\xi_\epsilon\in K}|\mathcal D^\epsilon|
                 =O_K(\epsilon^{3/5})
           \qquad(K\Subset\{\operatorname{Re}\xi>p_{\rm pole}\}). \tag{C1}
$$
In view of (F1) this power is sharp as a general compact-set estimate for this family. We do not claim a matching lower bound at every point.

We use the exact solution and strips already obtained in [extension.md](extension.md). Our comparison will use two slightly earlier values of the background. This avoids evaluating any dispersionless field beyond its strip. Subtracting the same combination of earlier square roots keeps the spatially extended part of the error small enough in square integral.

## 1. Coordinates and comparison

Use the physical variables of [hybrid.md](hybrid.md), with $\rho=t_0-t$, $\delta=\epsilon^{2/5}$, $d=\delta^2$. Choose the parameters of (X1) for the desired compact set, with $R_1$ sufficiently large and $A_1$ sufficiently large depending on $R_1$. We first consider the strip $|\operatorname{Im}x|\le H(t)$ of (X1), on
$$
            A_1d\le\rho\le T_b\delta .
$$
Here $H=Y(t)+a(T)d$, $T=\rho/\delta$, and $\max a(T)=a<-p_{\rm pole}/\kappa$. We prove residual estimates on its two boundary lines. On the lower line put
$$
    v=|\operatorname{Re}x|,\qquad h=(d+v)^{1/2},\qquad
              g=(\rho+v)^{1/2}.
$$
Near the terminal point $h\lesssim g\lesssim\sqrt h$. In what follows a pointwise bound on a function includes its first $k$ derivatives at cost $h^{-2}$ per spatial derivative for any fixed $k$ needed. These are bounds on derivatives of functions, not derivatives of the weights. We use $|\cdot|_4$ for the sum of the two scaled Sobolev norms $\|\langle dD_x\rangle^4\cdot\|_2$. We use $\lesssim$ with constants allowed to depend on all fixed parameters.

Take $l_1=1,l_2=2$ and $t_i=t-l_i Bd$ for a fixed sufficiently large $B>0$. Use the linear operation
$$
                 \langle U_i\rangle=2U_1-U_2 .
$$
In particular $\langle1\rangle=1$ and $\langle t_i-t\rangle=0$. Let $p_i,m_i$ denote the **background** labels at $x,t_i$ in this note, and $Q_i^\pm$ the functions $F_0^\pm$ from (J3) at $x,t_i$, including the subtraction $-rL(t_0-t_i)$. Thus $Q_i^\pm$ denote shifted square roots here. Choose $B$ so $Y(t_i)-H(t)\gtrsim d$ throughout. Then the two weights $h_\pm$ of (J1) at either earlier time are comparable to $h,g$ respectively on the lower line. In fact $\rho^2=O(d)$, $Y(t_i)-Y(t)\asymp Bd$ and $Y(t_i)+H(t)\asymp\rho$. These facts hold also between the two earlier times. Where needed one can increase $A_1$ after fixing $B$.

Write $\mathcal F_\pm$ for (J3) at the **current** time, defined even in the enlarged strip by the half-plane hypothesis. Set
$$
   H_\pm=\mathcal F_\pm-\langle Q_i^\pm\rangle,\qquad
   \chi(x)=e^{-x^2}.
$$
Use the labels and functions in (J2), (J5) and let
$$
 \begin{split}
 C_\pm&=\frac{\beta\epsilon^2}{2s}\chi\,\partial_x^2\mathcal F_\pm,\\
 P_c&=\langle p_i\rangle+\chi H_++C_-,\qquad
 M_c=\langle m_i\rangle+\chi H_-+C_+,\\
 b_c&=\epsilon\sigma(a_c)\partial_x(P_c-M_c).
 \end{split}                                                       \tag{C2}
$$
As in (J5), $a_c,w_c$ are the exact inverse for the two labels, and $\sigma$ is the linear Taylor polynomial there. The function $\chi$ gives decay in the far tails. We shall prove
$$
     \int_{t_0-T_b\delta}^{t_0-A_1d}
            |\mathcal R[U_c]|_4\,dt\ \lesssim\ \delta^{5/2},
     \qquad |U^\epsilon-U_c|_4(t_0-T_b\delta)\lesssim\delta^{5/2}, \tag{C3}
$$
where $U^\epsilon$ denotes the physical Grenier fields and $\mathcal R$ is the physical first-order system residual. The [energy estimate](coverage.md) then propagates the initial bound.

## 2. Square-root estimates

Below, estimates refer first to the lower line near the origin. For a quantity with one of the two signs write $k_+=h,\ k_-=g$, and $k_\pm=l$ in a bound for one sign. In particular
$$
 \begin{split}
 |\mathcal F_\pm|+|Q_i^\pm|&\lesssim l,\qquad
 |\partial_x^j\mathcal F_\pm|+|\partial_x^jQ_i^\pm|
                         \lesssim_j l^{1-2j}\quad(j\ge1),\\
 |\partial_x^j(\mathcal F_\pm-Q_i^\pm)|
                         &\lesssim_j d l^{-1-2j},\\
 |\partial_x^jH_\pm| &\lesssim_j
         d^2\left(l^{-3-2j}+\rho^{-1/2} l^{-1-2j}\right)
                                       \qquad(j\ge0).             \tag{C4}
 \end{split}
$$
To check the first two bounds, use the fixed distance from the pole line in the scaled argument, and the large-argument estimates in sectors as in (J4). For $l^2\le C d$ with $C$ fixed the scaled arguments remain bounded, and $l\asymp\delta$ gives all the assertions directly. For $l^2\gg d$ with sufficiently large fixed separation, the current argument before scaling and its shifts have magnitude comparable to $l^2$ and remain in a closed subsector of $|\arg z|<4\pi/5$. The difference of $\mathcal F_\pm$ from the current dispersionless root then costs $C\epsilon^2 l^{-4-2j}\lesssim d^2 l^{-3-2j}$. A single shift costs $C d l^{-1-2j}$. The linear combination cancels the first-order shift, and the second time derivatives of the roots cost $C(l^{-3-2j}+\rho^{-1/2}l^{-1-2j})$. Here $Y''=O(\rho^{-1/2})$ and $Y'''=O(\rho^{-3/2})$ by the analytic parameter in (S3) and (S1). This proves (C4). In particular $C_\pm$ costs $O(\epsilon^2 l^{-3})$.

Use $B_{i,\pm}=B_\pm(p_i,m_i)$, $B_{c,\pm}=B_\pm(P_c,M_c)$, $B_{e,\pm}=\mp iY'(t)$ and $B_{e,i,\pm}=\mp iY'(t_i)$. The background equations at the shifted times are exact. Equations (A3)–(A5) of [match.md](match.md) give
$$
 \begin{split}
 p_i-Q_i^+&=O(gh),\quad (p_i-Q_i^+)_x=O(g/h),\\
 m_i-Q_i^-&=O(g^2),\quad (m_i-Q_i^-)_x=O(1),\\
 |p_1-p_2|&\lesssim d/h,\qquad |m_1-m_2|\lesssim d/g,\\
 |(p_1-Q_1^+)-(p_2-Q_2^+)|&\lesssim d g/h .
 \end{split}                                                       \tag{C5}
$$
For the last two lines integrate time derivatives between the shifted times. The label velocities are bounded. The speed for $Q_i^+$ is $B_{e,i,+}-iLQ_i^+$, which differs from $B_{i,+}$ by $O(g)$ even using only bounded first derivatives of the speed functions and deviations of both labels by $O(g)$. This gives the last bound. All differentiated estimates here and below follow with the stated costs by the same products and the derivative bounds in (A3)–(A5). In particular each scaled positive derivative of the labels is $O(\delta)$ with scaling $d\partial_x$, and
$$
       P_c-\mathcal F_+=O(gh),\quad
       M_c-\mathcal F_-=O(g^2),\quad
       (P_c-\mathcal F_+)_x=O(g/h),\quad
       (M_c-\mathcal F_-)_x=O(1).                                 \tag{C6}
$$
Indeed $|x|\lesssim \rho+v=g^2$, so $\chi-1=O(g^4)$ with the indicated derivative convention. The actual first derivatives of $\chi$ are $O(g^2)$. The crossed terms have first derivative at most $C\epsilon^2 h^{-5}=O(1)$ and size at most $C h^2$. We get also $P_c=O(h), M_c=O(g)$ and $b_c=O(\epsilon/h)$.

## 3. Integrable errors

In the rest of the residual proof call a quantity admissible if it costs $O(\delta^{5/2})$ after taking $|\cdot|_4$ and integrating in time. We check the lower line near $v=0$, then use reflection, and discuss the tails separately. All bounds below include scaled derivatives. The following list of admissible majorants is useful.
$$
 \begin{array}{lll}
 d,\quad d/h,\quad d g/h^2,\quad d/g^2,\\
 d^2/(g h^3),\quad d^2/(\sqrt\rho\, h^3),\quad
 d^2/(\rho^{3/2} h),\\
 \epsilon/h^2,\qquad \epsilon^2 g/h^5,\qquad \epsilon^2/(g h^4).
 \end{array}                                                       \tag{C7}
$$
Indeed $h^{-1}$ costs $O(\sqrt{1+|\log d|})$ in the spatial $L^2$ norm and $h^{-j}$ for $j>1$ costs $O_j(\delta^{1-j})$. Use $g\lesssim\sqrt\rho+h$ in the numerator and $g\ge\sqrt\rho$ in denominators, except for $\|g^{-2}\|_2=O(\rho^{-1/2})$. Integrating $\rho^{-1/2}$ costs $O(\sqrt\delta)$ and integrating $\rho^{-3/2}$ costs $O(\delta^{-1})$. The list follows, with extra powers absorbing any logarithms. We will not discard $d/(\sqrt\rho\,h)$ by this method. The construction avoids that borderline term.

The following speed estimates will be used. By (C4)–(C6),
$$
 \begin{split}
 |P_c-p_i|&\lesssim d/h,\qquad |M_c-m_i|\lesssim d/g,\\
 B_{c,+}-B_{e,+}+iL\mathcal F_+&=O(gh+h^2/g),\qquad
 |B_{c,-}-B_{e,-}|\lesssim g .
 \end{split}                                                       \tag{C8}
$$
Indeed $M_c-m_b(t)=O(h^2/g)$ by (A3) at the shifted times and $m_b(t_i)-m_b(t)=O(d/\sqrt\rho)=O(h^2/g)$, using $m_b$ analytic in $\sqrt\rho$ at zero. For $C_+$ in the first line use $\epsilon^2 h^{-3}\lesssim d/g$, since $g\lesssim\sqrt h$ and $h\ge\delta$. Now expand the speed at the background edge as in (J9).

Two differences require cancellation of a first variation. First, for the plus sign,
$$
 \left|\left\langle(B_{e,+}-B_{e,i,+})\partial_x Q_i^+
                                      \right\rangle\right|
   \lesssim \frac{d^2}{\rho^{3/2}h}+\frac{d^2}{\sqrt\rho\,h^3}.
                                                                    \tag{C9}
$$
Subtract the same factor $\partial_x Q_1^+$ in both summands. The difference of the two gradients is $O(d/h^3)$, while the mean speed difference gains a second power of $d$ by the bound on $Y'''$.

Second,
$$
 \left\langle(B_{c,+}-B_{i,+})(p_i)_x\right\rangle
       =-iL\left\langle(\mathcal F_+-Q_i^+)\partial_x Q_i^+
                                          \right\rangle
                   +\text{admissible error}.                       \tag{C10}
$$
To check this, replacing the gradients by $\partial_x Q_i^+$ costs $O(dg/h^2)$. In the speed difference freeze the two first derivatives at the terminal state at a cost $O(gd/h)$ before multiplication by the gradient. This uses the segment joining the two label pairs. By (C5), the discrepancy of $P_c-p_i$ from $\mathcal F_+-Q_i^+$ is at most
$$
          C(dg/h+g^4 d/h+\epsilon^2 g^{-3}) .
$$
Here the last term is from $C_-$, bounded also by $Cdg/h$ since $\epsilon^2/d=\delta^3\le h^3$. After multiplication these costs fit (C7). The remaining frozen term has a constant multiple of $M_c-m_i$ instead of the plus-label increment. Its mean part against the gradient costs
$$
 \frac C h\left(d^2 g^{-3}+d^2\rho^{-1/2}g^{-1}
                         +\epsilon^2 h^{-3}\right)
              \lesssim \frac{C d^2}{\rho^{3/2}h}
                              + C\epsilon^2 h^{-4}.
$$
For the centered part subtract the common gradient $\partial_x Q_1^+$, giving the cost $C d^2/(g h^3)$. This proves (C10).

For the minus sign we need only
$$
             \left\langle(B_{c,-}-B_{i,-})(m_i)_x\right\rangle
                              =\text{admissible error}.             \tag{C11}
$$
As in (C10), freezing first derivatives costs $O(d/h)$ after multiplication by the gradient $O(1/g)$. The minus increment costs $O(d/g^2)$. For the plus increment its mean part costs
$$
  C \big(d^2 h^{-3}+d^2\rho^{-1/2}h^{-1}
                                  +\epsilon^2 g^{-3}\big)/g .
$$
These are bounded by (C7) up to constants. The centered part costs $C d^2/(g h^3)$ since the difference of the two minus gradients is $O(d/(gh^2))$ by (C5). This proves (C11).

## 4. Transport and dispersion

On the plus equation first omit $C_-$ from the transported field only, retaining the actual comparison speed $B_{c,+}$. By the background equations we obtain
$$
  \left\langle(B_{c,+}-B_{i,+})(p_i)_x\right\rangle+
                     (\partial_t+B_{c,+}\partial_x)(\chi H_+).
$$
Replace $B_{c,+}$ on $H_+$ by $B_{e,+}-iL\mathcal F_+$. The cost is admissible by (C4), (C8), since
$$
 (gh+h^2/g)d^2(h^{-5}+\rho^{-1/2} h^{-3})
$$
is bounded by a constant times the sum in (C7). Here $d^2g/h^4\le dg/h^2$ and $g\lesssim\sqrt h$. Also the derivative on $\chi$ costs $O(d/h)$. The exact transport identities of (J11) for $\mathcal F_+$ and their zero-dispersion versions for $Q_i^+$ give
$$
 \begin{split}
 (\partial_t+(B_{e,+}-iL\mathcal F_+)\partial_x)H_+
      ={}&-i\beta\epsilon^2\partial_x^3\mathcal F_+
            +iL\left\langle(\mathcal F_+-Q_i^+)\partial_x Q_i^+
                                         \right\rangle\\
        &-\left\langle(B_{e,+}-B_{e,i,+})\partial_x Q_i^+
                                         \right\rangle .
 \end{split}                                                       \tag{C12}
$$
The second term cancels (C10) up to $(1-\chi)O(d/h^2)$, admissible by (C7). The third is (C9). For the minus equation the reflected identity has the opposite signs for the terms with $i$. The speed-difference sum uses the reflected cancellation of (C9), with bound $C d^2/(\rho^{3/2}g)+C d^2/(\sqrt\rho\,g^3)$ and no borderline term. The nonlinear sum costs only $O(d/g^2)$. Changing the transport speed on $H_-$ costs at most $Cg\cdot d g^{-3}$, by (C4) and (C8).

Restoring the crossed terms in the transported fields gives
$$
 \begin{split}
 (\partial_t+B_{c,+}\partial_x)C_-&=
                      i\beta\epsilon^2\chi\partial_x^3\mathcal F_- ,\\
 (\partial_t+B_{c,-}\partial_x)C_+&=
                     -i\beta\epsilon^2\chi\partial_x^3\mathcal F_+
 \end{split}
$$
up to admissible errors. Indeed the derivative moving with the corresponding edge speed costs $C\epsilon^2 h^{-4}$ by (J3) and (C4), including the derivative of $\chi$. The difference of speeds is $\pm2is+O(g)$ and the error costs $O(\epsilon^2 g/h^5)$. Thus **both** transported labels have common leading term
$$
            -i\beta\epsilon^2\chi
                 \partial_x^3(\mathcal F_+-\mathcal F_-).          \tag{C13}
$$
This agrees with $\epsilon D_{a_c}(b_c)_{xx}$ to an admissible error. Indeed freeze $D_{a_c},\sigma(a_c)$ at $\sqrt{u_0}$ and use (C6) twice differentiated on its first-derivative form. The cost is $O(\epsilon^2 g/h^5)$, including a change from $1$ to $\chi$ in (C13). Terms where derivatives hit $\sigma$ are admissible since $(a_c)_x=O(1/h)$ and $(a_c)_{xx}=O(h^{-3})$. The differentiated pressure difference costs $O(\epsilon^2 h^{-4})$. This proves the first two bounds for the residuals (J2).

## 5. The third equation and initial comparison

The two transported derivatives in (C13) before subtracting the dispersion are bounded by a constant, including scaled derivatives. Indeed all majorants used above are bounded pointwise since $h,g\ge\delta$ and $\rho\ge d$, and $\epsilon^2 h^{-5}\lesssim1$. Applying $\partial_x$ gives $O(h^{-2})$. Consequently
$$
 \begin{split}
 (\partial_t+w_c\partial_x)(P_c)_x
           &=-i S_{a_c}(P_c)_{xx}+O(h^{-2}),\\
 (\partial_t+w_c\partial_x)(M_c)_x
           &= i S_{a_c}(M_c)_{xx}+O(h^{-2}).
 \end{split}
$$
This uses $(B_{c,\pm})_x=O(h^{-1})$. A material derivative of $a_c$ costs $O(h^{-1})$. Hence in the last equation of (J2) the leading second-derivative coefficient multiplying $\epsilon(P_c+M_c)_{xx}$ is
$$
          -i S_{a_c}\sigma(a_c)+1/(8D_{a_c})=O(g^2)=O(h).
$$
All terms together therefore cost $O(\epsilon h^{-2})$, admissible by (C7). The bounded inverse differential preserves the estimates. This proves the residual bound near the origin. On any remaining compact part the shifts and the differences $\mathcal F_\pm-Q_i^\pm$ cost $O(d)$, including fixed spatial derivatives. In the first two equations one can use the identities (C9)–(C12) or directly bound the mean speed change in (C12) by $O(d^2\rho^{-3/2})$, keeping the velocity differences between the trial and the shifted **backgrounds** at $O(d)$. These are admissible with spatial weight one on such a part. In the tails the same estimates have integrable decay by the regular background bounds, the Gaussian cutoff and the polynomial sector estimates. The differentiated odd equation there costs $O(\epsilon)$ with integrable decay. This gives the first assertion of (C3).

For the initial comparison we work at $\rho=T_b\delta$ on the two lines strictly inside the original strip, with deficit $R_1d$. The [earlier comparison](hybrid.md) applies there with (R2) of [stability.md](stability.md), choosing the earlier $\Delta$ a sufficiently small fixed multiple of $R_1d$ and then taking $R_1$ sufficiently large. The corresponding $\ell\asymp\delta$. Thus the true triplet differs from (J5) by $O(\delta^{5/2})$ in the scaled $L^2$ norm through any required fixed number of derivatives, choosing the order $N$ accordingly. We compare (C2) to (J5) in the same norm.

In both sets of labels the crossed terms cost $O(\epsilon^2 h^{-3})$ on the two lines, of scaled norm $O(\epsilon^2\delta^{-2})=O(\delta^3)$. The positive WKB coefficients in (J5) after subtracting their corresponding singular powers cost
$$
                C_j\epsilon^{2j} h^{3/2-5j}\qquad(j\ge1)
$$
by (A1), of norm $O_j(\delta^{5/2})$. It remains in the first label to compare
$$
       \langle p_i-Q_i^+\rangle
       \quad\text{with}\quad p-F_0^+
$$
at the current time, and similarly for the second. Near the origin the time second derivative of either background difference on the whole intervening interval is bounded by
$$
                  C\left(g h^{-3}+\rho^{-1/2}h^{-1}\right).
$$
Indeed in each differentiated transport equation the principal second spatial derivative is multiplied by the squared speed. Its difference costs $O(g h^{-3})$ by (A3) and the speed difference $O(g)$. First derivatives of background speeds cost $O(h^{-1})$, and time differentiation of the edge speed can cost $O(\rho^{-1/2})$. The resulting $O(h^{-2})$ terms are also within the bound. Here the weights are uniformly comparable over this short interval. Taylor's estimate gives an extra factor $d^2$ by the choice of combination. The resulting scaled norm is $O(\delta^{5/2})$ since $g\lesssim\sqrt\delta+h$ at this time. The term from $1-\chi$ in the comparison is bounded by $C g^4 d^2(h^{-3}+\rho^{-1/2}h^{-1})$, smaller in the same estimate. On the regular pieces and in the tails compare the actual labels directly, before splitting off individual square roots. The second difference of the backgrounds costs $O(d^2)$ with exponential decay, the terms with $\chi$ cost $O(d^2(1+\rho^{-1/2}))$ with integrable decay by (C4), and the corrections in (J5) decay as in its §6.

For the imaginary amplitude, on the initial lines (A2) and (J5) give
$$
    b_{\rm old}=-\frac{i\epsilon}{8sD_*}
            \partial_x(\mathcal F_+-\mathcal F_-)
                                      +O(\epsilon h^{-1/2})
$$
locally. Indeed $\eta_h$ is bounded, $g\lesssim\sqrt h$, and each term of (A2) gains a factor $\sqrt h$ relative to $\epsilon h^{-1}$ after inserting its power of $\epsilon$. The same expression follows from (C2) and (C6) for the new imaginary amplitude. The scaled norm of the error is $O(\epsilon)=O(\delta^{5/2})$ since $h^{-1/2}$ has uniformly bounded local square integral. Outside this neighborhood both actual trial amplitudes have $O(\epsilon)$ bounds with integrable decay, by (B1), the cutoffs and the polynomial bounds in (J4). This proves the second assertion of (C3).

All the spatial regularity assumptions for [the energy estimate](coverage.md) follow from (C4)–(C6), the earlier-time background estimates and reflection. In particular at the lower line each shifted background is within $O(\delta)$ of $U_0$ at the lower edge with the same real part. To see it, first move along the edge in time over distance $O(d)$, then through a vertical distance $O(d)$. The time derivative along the lower edge is bounded by $C/\rho$ using (U2) for the first derivatives and the transport equations, giving $O(d/\rho)$, which alone is insufficient near the final time. Instead use the edge speed cancellation. On that edge,
$$
  |(\partial_t+B_{e,+}\partial_x)p|\lesssim 1,\qquad
  |(\partial_t+B_{e,+}\partial_x)m|\lesssim g^{-1}.
$$
The first bound follows by (A3), $|p|\lesssim\rho+\sqrt v$, $|m-m_b|\lesssim(\rho^2+v)/g$ and $|p_x|\lesssim(\rho^2+v)^{-1/2}$ there. The second follows from (U2). Thus the displacement in time costs at most $C d/\sqrt\rho\lesssim\delta$. The vertical derivative bound integrates to $O(\delta)$ as in (Sm1). The changes in (C2) are $O(\delta)$ and the corresponding facts hold on the upper edge by reflection. Hence (C3) implies
$$
                |U^\epsilon-U_c|_4\lesssim\delta^{5/2}
$$
on the entire time interval. The corresponding supremum bound is $O(\delta^{3/2})$, including the first three scaled derivatives by Sobolev embedding.

## 6. Return to the observation points

Use $x=dX_r$, $\rho=d A$ with bounded $X_r,A$, first at $A=A_1$ with $X_r$ complex in a compact subset of $|\operatorname{Im}X_r|<sA_1+a$. Then
$$
     p^\epsilon(x,t)=\delta f(sA_1-iX_r)+O(\delta^{3/2}),\qquad
                  f(z)=-6c\Omega(\kappa z).                        \tag{C14}
$$
In fact (C2) has $P_c=\mathcal F_++O(\delta^2)$ here. Apply (A3) at both shifted times with both weights of order $\delta$, then (C4) on the bounded scaled window, where $C_-=O(\delta^2)$ and $\chi-1=O(d^2)$. The argument in (J3) differs from its final value by $O(\delta)$, with the subtraction $rL\rho=O(\delta^2)$. These local estimates use the same earlier-time distances and holomorphy as in §2, now inside the strip. The difference of Grenier labels is bounded by the supremum estimate of §5. The true $b$ and its first scaled derivative are $O(\delta^{3/2})$ by (C2) and that estimate, so conversion to the Madelung label costs $O(\delta^2)$ as in (F4). The same proof applies for real $X_r$ and bounded $A\ge A_1$.

On the final time interval of [extension.md, §5](extension.md) the **exact** scaled label $P_f^\delta=p^\epsilon/\delta$ already satisfies uniform bounds on every interior compact set, including bounded first spatial derivative, with $b_+=is+O(\delta)$ and $\epsilon^2 G=O(1)$. Thus
$$
             (\partial_A-is\partial_{X_r})P_f^\delta=O(\delta).
$$
Integrate along the same straight characteristic as in (X9) from $A_1$ with initial estimate (C14). Each compact set in the stated observation region can be covered with a fixed positive margin by choosing $a'<a$ in §5 there appropriately. The error of $P_f^\delta$ relative to $f(sA-iX_r)$ is therefore $O(\sqrt\delta)$ all the way through that interval. Multiplying back by $\delta$ and using the Taylor expansion of (I10) proves (C1). The argument on the last interval also shows that a locally uniform analytic limit of the first correction at $A_1$ transports unchanged along these characteristics.
