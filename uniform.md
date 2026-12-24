# The Madelung hierarchy on the entire incoming strip

Use the pulse of [datum.md](datum.md), the strip of [strip.md](strip.md) and the coefficients defined by [wave.md](wave.md). Keep $p,m$ and the physical inverse variables of [outer.md](outer.md). As in [orders.md](orders.md), $P_j,N_j$ are the coefficients of $\epsilon^{2j}$ in
$$
   2\big(Q(u_0)-Q(u^\epsilon)\big)\pm i v^\epsilon,\qquad
             Q(u)=\arctan\sqrt u,
$$
with $P_0=p,\ N_0=m$. Here only the **coefficients** are continued to complex space. We use $X=x/M$, $\tau=\lambda t/M$ and set
$$
 \xi=\operatorname{Re}X,\qquad \upsilon=\operatorname{Im}X,\qquad
 \rho=\tau_*-\tau,\qquad
 h=\sqrt{\rho^2+y(\tau)-|\upsilon|+|\xi|},\qquad
 l=\sqrt{\rho+|\xi|}.
$$
The local scale $h$ in this proof is distinct from a strip width.

**Estimate.** For all fixed integers $j\ge1$ and $k\ge0$, uniformly on $0\le\tau<\tau_*$, $|\upsilon|\le y(\tau)$,
$$
          |\partial_X^k P_j|+|\partial_X^k N_j|
                       \le C_{j,k}h^{1-5j-2k}.                      \tag{U1}
$$
This holds also for $j=0$ and $k\ge1$. Near the terminal point $|p|+|m|\asymp l$. In particular the zeroth-order labels themselves need not be $O(h)$ right on the incoming curves. In the tails the left side of (U1) decreases exponentially. Constants may depend on the fixed pulse. The proof does not require the labels throughout the strip to belong to the sectors of (M4).

## 1. Analytic coefficients and the two inverse derivatives

The construction in §1 of [outer.md](outer.md) works through any fixed number of steps of (W5), giving joint analytic germs at the two boundaries as well as inside, up to each fixed earlier time. For the background, $\sqrt u=\tan(\lambda R)$ and $Q(u)=\lambda R$ with the branch from real $X$. This square root has no zeros at finite points of the strip. Indeed the bounded parts of the auxiliary strip away from the endpoint use the labels with $|\operatorname{Re}\alpha|,|\operatorname{Re}\beta|<\pi/2$ in §2 of [strip.md](strip.md), preserved on compact sets by the deformation. Hence $R=(\cos\alpha+\cos\beta)/2$ has positive real part there. Near the endpoint it stays near $R_*>0$, and the tails have leading term $2e^{\mp X}$. We may take the common upper bound on $\lambda$ small enough to exclude any other zero or pole of the tangent. Thus the label hierarchy and the transport equations from (O3)–(O5), (M6) make sense by continuation wherever the inverse chart is used. Away from the chart we use the transport equations in $(X,\tau)$ directly.

Near $X=0$, $\rho=0$, write $D=-\mathsf t_p,\ E=-\mathsf t_m$ and use the constants $a,s$ and the analytic functions $K,\Gamma$ of (O3)–(O4). We claim
$$
 \begin{array}{c|cc}
     & |D| & |E|\\ \hline
  \upsilon\le0 & \asymp h & \asymp l\\
  \upsilon\ge0 & \asymp l & \asymp h .
 \end{array}                                                       \tag{U2}
$$
In this neighborhood $h\lesssim l\lesssim\sqrt h$ since $y\asymp\rho$.

We verify the first row. Use the auxiliary coordinate $Y$ and (S7)–(S9), denoting the square root there by $\mu=\sqrt{\rho+gY^2}$ to distinguish it from the label $m$. Let $B,k_*,J$ be the constants $B,k,J$ in (D6), (S3). Then
$$
 \begin{split}
      \operatorname{Re}\mu &\gtrsim \sqrt\rho+|Y|\asymp l,\\
      p,m &=2\lambda\sinh B\left(\sqrt{2/k_*}\,\mu\mp iY/J\right)
                    +O(l^2),
 \end{split}                                                       \tag{U3}
$$
where $p$ takes the minus sign. Indeed the square-root argument has real part at least a constant times $\rho+|\operatorname{Re}Y|^2$ and $|\operatorname{Im}Y|\lesssim\sqrt\rho$. To see the comparability with $l$, use $X=\gamma Y\mu+O(Y(\sqrt\rho+|Y|)^2)$ from (S9). When $|Y|\gg\sqrt\rho$, $|\operatorname{Re}X|\asymp |Y|^2$ because $Y$ is nearly real. Otherwise both scales are comparable to $\sqrt\rho$. These local formulas cover all sufficiently small $X,\rho$. For example, on any fixed small positive or negative real part of $Y$ the real part of $X$ stays separated from zero as $\rho\to0$, by this expansion, and is increasing along every horizontal line. The second line of (U3) follows by expanding $R,W$ in the two labels of (D3).

The imaginary parts of $Y$ and $X$ have the same sign by $\operatorname{Re}X_Y>0$ and reality on the real axis. Thus in the lower half $\operatorname{Re}m\gtrsim l$, giving $|E|\asymp l$ and $|D|\lesssim l$ by (O4). Both inverse derivatives are nonzero before the endpoint. Indeed the inverse $(Y,\tau)$ chart is regular by (S7), $\operatorname{Re}X_Y>0$, and the change to $p,m$ has nonzero Jacobian near the critical state. The determinant of the physical map in (O3) is a nonzero factor times $DE$.

To find the smaller derivative, observe from (O3) that
$$
     \partial_X(D^2)=2M K\big(D_p-(D/E)D_m\big)
                       =-iMa/s+O(l).
$$
Here $D_m=O(l)$, and $D_p=a+O(l)$. At $X=-iy(\tau)$ one has $p=0$, $m>0$ of size $\sqrt\rho$ by the incoming parameterization, so $D_-=D(-iy,\tau)$ is positive and comparable to $\rho$ by (O4). Integrate first vertically from $-iy$ to $i \upsilon$ and then horizontally to $X$. Along this path $l$ does not exceed its final value. We obtain
$$
  D^2=D_-^2+(Ma/s)(y+\upsilon-i\xi)+O\big(l(y+\upsilon+|\xi|)\big).
$$
The real contributions in the main term have the same sign, proving $|D|\asymp h$. Conjugation interchanges the two labels and gives the second row of (U2).

## 2. Backward propagation

Set $B_\pm=b_\pm/\lambda=W\pm iC$ for the scaled speeds. From $(S1)$ one has
$$
               |\operatorname{Im}B_\pm|\le -y'(\tau)
$$
on the entire strip. A backward characteristic from any point stays in the corresponding moving strip. Indeed with backward elapsed time $t'$ its position has derivative $-B_\pm$, while the two edges move outwards with speed $-y'$. This gives the inward or tangent condition at each edge, and the fields are locally Lipschitz across the edges on every earlier compact time interval. Equivalently one can apply Gronwall to the positive part of the excess over either edge. Along the path the distance $y-|\upsilon|$ to the nearer boundary is nondecreasing. All times in this argument are strictly before $\tau_*$.

Near the terminal point the derivative bounds for the basic labels follow from $\partial_X=M K(D^{-1}\partial_p-E^{-1}\partial_m)$ and (U2). Each label derivative of order $n$ on an inverse factor $D^{-1}$ or $E^{-1}$ costs at most an additional $C_n h^{-n}$ by regularity of $D,E$ in the labels. Hence $\partial_X^k p,\partial_X^k m=O(h^{1-2k})$ for $k\ge1$ by the product rule starting with the first derivative. In particular $|\partial_X B_\pm|\lesssim h^{-1}$. On the imaginary axis the speeds are purely imaginary, so horizontal integration using $h^{-1}\le |\xi|^{-1/2}$ gives
$$
                     |\operatorname{Re}B_\pm|\lesssim\sqrt{|\xi|}.
$$
It follows that $\sqrt{|\xi|}$ is Lipschitz along either backward characteristic with a common constant $C_0$. This also follows by first regularizing the square root at zero. Work on
$$
      0<\rho\le\rho_0,\qquad \sqrt{|\xi|}\le r_0+C_0\rho,\qquad
                               |\upsilon|\le y(\tau)
$$
with $r_0,\rho_0>0$ small enough for (U2). Both backward paths stay in this region until the fixed initial slice $\rho=\rho_0$.

Write $h_0$ for the scale at the target, and $h(t')$ for its value along a backward path. Then
$$
        h(t')\gtrsim h_0+t',\qquad
        h(t')^2\gtrsim h_0^2+t'
          \quad\text{on the upper portion of a plus path}.         \tag{U4}
$$
The first bound uses $\rho(t')=\rho(0)+t'$, the monotonicity of the boundary distance and $\sqrt{|\xi(0)|}\le\sqrt{|\xi(t')|}+C_0t'$. For the second, $\operatorname{Im}B_+$ is bounded below by a positive constant near the endpoint, so $\upsilon$ decreases backwards. Any upper portion is initial, and $y-\upsilon$ increases there at a rate bounded below. For the minus path interchange upper and lower.

On a plus path $p$ is constant and $dm/dt'=M/(\lambda E)$ by (O3). Two useful integral bounds up to the initial slice are
$$
    \int \frac{dt'}{|E|}\lesssim\sqrt{\rho_0},
         \qquad
    \int |D| h^{-n}\,dt'\lesssim_n h_0^{2-n}\quad(n\ge5).           \tag{U5}
$$
On the lower portion use $|E|\gtrsim\sqrt{\rho(0)+t'}$ and integrate $(h_0+t')^{1-n}$ for the second bound. On the upper portion use $|E|\asymp h$, $|D|\lesssim\sqrt h$ and the second estimate of (U4). The integrals there are bounded by constants times $\sqrt{\rho_0}$ and $h_0^{5/2-n}$, respectively. On the minus path interchange $D,E$.

## 3. The differentiated coefficient equations

Use local derivatives $\partial^\beta=\partial_p^{\beta_1}\partial_m^{\beta_2}$ of the analytic germs supplied by §1. Different inverse germs, if used, are continued along the characteristics. For $j\ge1$ set $Z_j=DP_j/K$ and $H_j=-EN_j/K$. We prove
$$
 \begin{split}
 |\partial^\beta Z_j|+|\partial^\beta H_j|
      &\lesssim_{j,\beta} h^{2-5j-|\beta|},\\
 |\partial^\beta P_j|+|\partial^\beta N_j|
      &\lesssim_{j,\beta} h^{1-5j-|\beta|}.
 \end{split}                                                       \tag{U6}
$$
The second bound follows from the first and (U2). The proof is by induction in $j$, using all fixed label orders of the preceding steps. Bounds for any prescribed pair $j,|\beta|$ need only finitely many derivatives.

In (M6) of [orders.md](orders.md) write the plus forcing as $F_j=-DE R_j/K$, and use the exchanged equation for $H_j$. We have
$$
 |\partial^\beta R_j|\lesssim h^{-5j-|\beta|},\qquad
 |\partial^\beta F_j|\lesssim |DE|\,h^{-5j-|\beta|}.               \tag{U7}
$$
Here is the power count. In estimates with an additional $h^{-|\beta|}$ for label derivatives, each $\partial_X$ costs at most two inverse powers by (O3). Any analytic function of the background labels with $k\ge1$ spatial derivatives has bound $O(h^{1-2k})$ by using one exact derivative first. For a positive order $i$ in the formal variable $\epsilon^2$, an analytic function of the perturbed labels has coefficient $O(h^{1-5i})$ by the preceding steps whenever $i<j$. Indeed each product of $r$ positive-order factors has bound $O(h^{r-5i})$. These estimates persist after arbitrary fixed label derivatives by the product rule.

The dispersive source uses order $j-1$ of $G$ from [outer.md](outer.md) with three spatial derivatives and at least one differentiated density factor. Its bound is $O(h^{1-5(j-1)-6})=O(h^{-5j})$, including $j=1$. The transport source has products of a speed correction of order $i$ and a differentiated label of order $j-i$, for $1\le i<j$. Their bounds multiply to $O(h^{-5j})$. The remaining order-$j$ speed coefficient in this source uses only lower labels and therefore has at least two positive-order factors. Multiplying by the first derivative of a background label again gives the required bound. This proves the first inequality of (U7). For the second use $|D|,|E|\gtrsim h$ and bounded label derivatives of $D,E,K,1/K$.

For fixed $j$, prove the first line of (U6) successively in $k=|\beta|$, starting at zero. At each step estimates on any fixed earlier slice are available from the analytic germs. For $k>0$, a derivative of $Z_j$ involving at least one $m$ derivative follows directly by applying $k-1$ derivatives to
$$
           (Z_j)_m=F_j+K b_{+,m}(Z_j-H_j).
$$
The source is bounded by $C|DE|h^{-5j-k+1}\lesssim h^{2-5j-k}$ since $|DE|\lesssim h l\lesssim h$. The homogeneous terms use only lower derivatives. For $H_j$ this treats every derivative involving $p$.

For the remaining $\partial_p^k Z_j$ and $\partial_m^k H_j$, including both undifferentiated unknowns at $k=0$, differentiate the corresponding equations and integrate along their own backward paths. To justify a uniform bound take the supremum $M_k$ of all order-$k$ derivatives of the pair divided by $h^{2-5j-k}$ on the region of §2 truncated to $\rho\ge\rho_{\min}>0$. It is finite by compactness, and the truncation preserves backward invariance. The integral of the differentiated source on the plus path costs
$$
        C\int |D|h^{-5j-k}dt'\lesssim h_0^{2-5j-k}
$$
by (U5), since the path multiplier is $M/(\lambda E)$. The contribution of the undifferentiated homogeneous matrix times order-$k$ unknown derivatives costs
$$
        C M_k\int h^{2-5j-k}|E|^{-1}dt'
           \lesssim_{j,k}\sqrt{\rho_0}\,M_k\, h_0^{2-5j-k}
$$
by (U4)–(U5). Terms differentiated on the matrix instead are controlled by lower orders. The initial data have a bounded contribution. The other path gives the same estimates. We have
$$
                M_k\le C+C_{j,k}\sqrt{\rho_0}\,M_k .
$$
The coefficient of $M_k$ can be made less than $1/2$ by decreasing $\rho_0$ before choosing the truncation. It depends only on the background bounds and the fixed orders. The data constant can depend on that choice. Letting $\rho_{\min}\downarrow0$ proves the assertion. If the starting slice is moved at a later induction step, the omitted earlier times are covered by compactness. This proves (U6) and, by the spatial derivative rule above, (U1) locally.

## 4. Regular positions and tails

On a compact spatial band separated from $\xi=0$, the background and each fixed number of its derivatives are uniformly bounded on the strip through the terminal time. Its density stays separated from zero there for $\rho$ sufficiently small, by compactness, positivity on the limiting real line, and regularity away from the critical point. The physical label transport hierarchy before the changes to $Z_j,H_j$ has bounded analytic coefficients there. To see the uniform estimates, enclose the band in a slightly larger one and use a backward-invariant interval of real parts with edges widening linearly in $\rho$ at a rate greater than $\sup|\operatorname{Re}B_\pm|$. For $\rho_0$ sufficiently small this stays in the enlarged band. The imaginary coordinates stay in the strip by §2. Induct on the order with any fixed number of spatial derivatives. Commuting $k$ derivatives with a transport term produces at most $k$ derivatives of the order-$j$ unknowns, with bounded coefficients. The forcing from preceding orders is bounded by induction. Integration on both families of characteristics and Gronwall on the supremum of derivatives through order $k$ give a uniform bound, starting at $\rho_0$ and again truncating before $\rho=0$. Earlier times pose no problem by compactness.

Finally use $\zeta=e^{\mp X}$ at the two ends of the line. The background $U_0=(W,A_s,0)$ of (W2) is analytic near $\zeta=0$ uniformly through the terminal time, with $W=O(\zeta^2)$ and $A_s=2\zeta+O(\zeta^2)$. Each $U_i$ of (W5), $i\ge1$, is analytic there and $O(\zeta)$ on a possibly smaller disc. To verify this claim inductively, the first-order linear part in these variables has the form
$$
      B_1(\zeta,\tau)\partial_\zeta+B_0(\zeta,\tau),
               \qquad B_1=O(\zeta^2),\quad B_0=O(\zeta).
$$
Indeed $H(U_0)=O(\zeta)$ and $\partial_X=\mp\zeta\partial_\zeta$. The forcing is analytic and $O(\zeta)$ by the preceding steps. Solve the integral equation with zero initial data by iteration on a disc of radius $r$. On the half disc the term with $n$ inserted linear operators is bounded by the supremum of the time-integrated forcing times $(Cnr\tau_*)^n/n!$ for real times, by Cauchy's estimate with $n$ equal radius losses. Here one may take the forcing supremum times $\tau_*$ in place of its integrated supremum. The series converges for small $r$. The same argument works on a slightly longer time disc within the analytic time domain of the background tails, which was chosen to include $|\tau|\le1$ in [datum.md](datum.md). Each term vanishes at $\zeta=0$. The solution agrees with (W5) by local analytic uniqueness at zero time and continuation.

In the notation $(w,a,b)$ of (W2), the coefficients of $a,b,w$ thus vanish to at least first order at either end. Every coefficient of $a b_X-b a_X$ vanishes to at least third order, since the products of the two linear terms cancel. The series $(a^2+b^2)/\zeta^2$ has an invertible constant coefficient near $\zeta=0$. Formula (W7) gives the formal velocity
$$
                 \lambda\left(w+\nu\frac{a b_X-b a_X}{a^2+b^2}\right)
$$
with all coefficients $O(\zeta)$. The same holds for $Q(u^\epsilon)$ using the square root with positive leading real amplitude. Every fixed spatial derivative preserves this decay. This gives the exponential assertion and completes (U1) on the full strip.

## Audit note

24 December 2026, 16:02–16:07 UTC. Checked the normalization between physical and scaled variables, the sign of the edge leading term in $\partial_X(D^2)$, and the invariance of the strip backwards. In particular $E$ is the larger derivative on the lower half, whereas the upper portion of a plus path has the stronger growth of $h^2$ needed to integrate its reciprocal. The differentiated estimates use the local label equations before integration, so no derivatives of characteristic exit times are required. The argument bounds each fixed hierarchy coefficient. It supplies no summability in the order or estimate for the actual dispersive remainder by itself.
