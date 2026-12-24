# The linear correction up to both vertical directions

Use the constants and fields of [linear.md](linear.md) with the focusing laws and data of [general.md](general.md). In particular $f(z)=-6c\Omega(\kappa z)$ and $U$ is the analytic solution of (Lin2) supplied by (Lin10), including the factor $\mu\beta\mathfrak R$. We need asymptotic estimates uniform on vertical lines as well as for large incoming times. The expansion on an interior sector at $T=0$ alone would leave out part of each boundary used in the strip estimates.

Set
$$
   a_*=L\sqrt{r/2},\qquad \zeta=Z+a_*^2T^2,\qquad
   w=\sqrt\zeta,\qquad W=(T^2+|Z|)^{1/2}.
$$
Fix $a>p_{\rm pole}/\kappa$. We show that on $\operatorname{Re}Z\ge a$, $T\ge0$, for $W$ sufficiently large and all fixed $N,k\ge0$,
$$
 \left|\partial_Z^k\partial_T^l
         \left(U-\sum_{j=1}^N U_j\right)\right|
      \le C_{a,N,k} W^{3/2-5(N+1)-2k-l},\qquad l=0,1 .             \tag{Ve1}
$$
The coefficients $U_j(Z,T)$ of degree $3/2-5j$ under $(Z,T)\mapsto(\lambda^2Z,\lambda T)$ are given below and have bounds $C_{j,k} W^{3/2-5j-2k-l}$ for the indicated derivatives. They are defined on $\zeta\notin(-\infty,0]$, with these estimates also valid on any region
$$
     |\arg\zeta|\le\pi-\theta,\qquad T\le C|w|                    \tag{Ve2}
$$
for fixed $\theta>0,C<\infty$, including arbitrarily small nonzero $|w|$. There $W\asymp|w|$. The large-$W$ region of (Ve1) lies in one such sector. On the bounded part of the half-plane the **full** $U$ and its indicated derivatives are bounded by (Lin10), interior Cauchy estimates and the equation. Time derivatives at zero are right derivatives. All fields here have real reflection symmetry.

## 1. Homogeneous integrals

Let $b_j$ be the constants of (M1), $b_0=1$, and put
$$
 F_j(Z,T)=b_j(2r\zeta)^{(1-5j)/2}-{\bf1}_{j=0}rLT,\qquad
 P(Z,T)=f(\zeta)-rLT .
$$
Thus the expansion of $P$ starts at $F_0$ and proceeds in these $F_j$. Write $U_0=0$ in this calculation. For $j\ge1$ put
$$
 \begin{split}
 D_j={}&\mu\beta\mathfrak R\sqrt T\,\partial_Z^3 F_{j-1}
         -\beta\,\partial_Z^3 U_{j-1}
         -L\sum_{m=1}^{j-1}\partial_Z(F_m U_{j-m}),\\
 U_j(Z,T)={}&-\frac1w\int_T^\infty w_v D_j(Z_v,v)\,dv,\\
 w_v={}&w+a_*(v-T),\qquad Z_v=w_v^2-a_*^2 v^2 .
 \end{split}                                                       \tag{Ve3}
$$
These characteristics obey $Z_v'=L F_0(Z_v,v)$ and $w_v'/w_v=L(\partial_Z F_0)(Z_v,v)$. In (Ve2) one has $|w_v|\asymp |w|+v-T$ and $(Z_v,v)$ stays in a sector of the same kind, increasing $C$ if needed. Since the assertion is made for all fixed sectors, one may use slightly larger ones at each prior step. Inductively $D_j$ has size $O(|w|^{1/2-5j})$, with the $Z$ derivative cost $|w|^{-2}$ by Cauchy's formula. Thus the integral converges locally uniformly, defining a holomorphic function of $Z$ of the asserted size. Scaling the integral gives the degree. Spatial derivatives follow again by Cauchy's formula, and differentiation along the ray gives
$$
          (U_j)_T+L(F_0 U_j)_Z=D_j .                              \tag{Ve4}
$$
This gives the time derivative estimates as well. In particular all derivatives used in (Ve1) are continuous at $T=0$ wherever (Ve2) holds.

Write $E_N=U-\sum_{j=1}^N U_j$. On the region of (Ve1),
$$
 (E_N)_T+L(P E_N)_Z+\beta (E_N)_{ZZZ}=\mathcal R_N,\qquad
       |\partial_Z^k\mathcal R_N|
                          \lesssim_{N,k} W^{1/2-5(N+1)-2k} .       \tag{Ve5}
$$
Indeed expand (Lin2) up to degree $1/2-5N$ by the large-argument estimate of [orders.md](orders.md), with derivatives by Cauchy estimates on slightly larger closed subsectors of $|\arg\zeta|<4\pi/5$. Here the large-$W$ arguments have angle at most $\pi/2+o(1)$. At each included homogeneous degree the equation subtracted is (Ve4). The estimates just proved for the finite sum bound the omitted products. Differentiating a full $F_0$ three times in $Z$ removes the subtraction $-rLT$.

## 2. Arbitrary decay in real part or time

Put $\|E\|_R=\|E(R+i\,\cdot)\|_2$. We first prove
$$
        \|E_N(T)\|_R \lesssim_{a,N}
                     (1+T+\sqrt{|R|})^{5/2-5(N+1)}                \tag{Ve6}
$$
for $R\ge a$ if $R$ or $T$ is sufficiently large. This bound will not yet control the imaginary direction. In using interior estimates we always take the input half-plane with a slightly smaller $a$, still to the right of the pole.

We use the bounded-coefficient approximations $V_n,P_n$ of (Lin10) on the larger half-plane. Write $B_N=\sum_{j=1}^N U_j$ and take $n$ larger than the fixed lower time and large enough that $|1+P/n|\ge1/2$. For a given $(R,T)$ as in (Ve6) the estimates in (Ve5) hold throughout $\operatorname{Re}Z\ge R,\ v\ge T$. The difference $V_n-B_N$ has terminal value $-B_N(n)$ and satisfies the equation of (Ve5) with $P_n$ in place of $P$ and right side
$$
           \mathcal R_N+L\partial_Z((P-P_n)B_N).
$$
On the truncated interval the solution difference, the forcing and their needed spatial derivatives have bounded vertical $L^2$ norms on the indicated half-plane. The coefficient $P_n$ is bounded for fixed $n$. For $B_N$ this follows from (Ve2)–(Ve4) and $W^2\asymp v^2+|R|+|\operatorname{Im}Z|$ on the initial line. Thus the energy calculation after (Lin11) applies directly on that line by taking the larger half-plane with spare margin. The same calculation allows general terminal data. With $b=1+\sqrt{|R|}$ its bound is
$$
 \begin{split}
 \|V_n(T)-B_N(T)\|_R\ \lesssim
 &\frac{b+n}{b+T}\|B_N(n)\|_R\\
 &+\int_T^n\frac{b+v}{b+T}
    \left(\|\mathcal R_N(v)\|_R+
      L\|\partial_Z((P-P_n)B_N)(v)\|_R\right)dv .
 \end{split}
$$
For large $R$ this is the ratio in (Lin12), and on bounded $R$ it is comparable to the ratio preceding (Lin12). Both constants are independent of $n$.

The terminal term tends to zero since $\|B_N(n)\|_R\lesssim (b+n)^{-5/2}$. The term involving $P-P_n$ vanishes by dominated convergence. Indeed $|P_n|\le2|P|$, $|\partial_ZP_n|\le4|\partial_ZP|$, and (Ve2)–(Ve4) give the derivative of that product bounded by $C W^{-9/2}$ at time $v$, of line norm $O((b+v)^{-7/2})$. Local uniform convergence in (Lin10) and exhaustion of the line now bound $\|E_N(T)\|_R$ by the remaining integral to infinity. Its source norm is $O((b+v)^{3/2-5(N+1)})$ by (Ve5). This proves (Ve6).

## 3. Imaginary part much larger than the other scales

For any prescribed $m>0$ we show that for sufficiently large $J=J(m)$
$$
                       |E_J(Z,T)|\lesssim_m W^{-m}                 \tag{Ve7}
$$
throughout the region of (Ve1). If $|\operatorname{Im} Z|\le C_0(1+T^2+|\operatorname{Re}Z|)$ with a fixed large $C_0$, the mean inequality on a disc of fixed radius and (Ve6) already give this. Otherwise put $b=|\operatorname{Im}Z|^{1/2}\asymp W$. The real part of $\sqrt{Z+a_*^2T^2}-a_*T$ is at least $c b>0$ for large enough $C_0$ and $b$. This is uniform on a disc of a fixed small radius $r_0$ around $Z$ inside the larger half-plane.

For an initial spatial coordinate $Z'$ in that disc take the short characteristic
$$
 X(q)=Z'+2a_*\big(\sqrt{Z'+a_*^2T^2}-a_*T\big)q,
                     \qquad 0\le q\le q_*=b^{-1/2}.
$$
It is (Ve3) at $v=T+q$. Throughout this interval $|X(q)|\asymp b^2$, and the real part increases by at least $c' bq$. In particular the estimate (Ve6) at the terminal disc, converted to a pointwise estimate by the mean inequality on discs of fixed radius, gives
$$
 \sup_{Z'} |E_J(X(q_*),T+q_*)|
             \lesssim_J b^{(5/2-5(J+1))/4}.
$$
Indeed $1+T+q_*+\sqrt{|\operatorname{Re}X(q_*)|}\gtrsim b^{1/4}$. At intermediate points $E_J$ is uniformly bounded by (Lin10) on a slightly larger half-plane and the estimates on $U_j$.

Put $D(Z',q)=E_J(X(q),T+q)$. By (Ve5),
$$
 D_q=\mathcal R_J-L(F_0)_Z E_J
              -L\partial_Z((P-F_0)E_J)-\beta \partial_Z^3 E_J ,
$$
with all terms on the right evaluated along the characteristic. The spatial derivatives there are $(\partial_{Z'}X)^{-1}\partial_{Z'}$ on the pulled back functions. Here $\partial_{Z'}X=1+a_*q/\sqrt{Z'+a_*^2T^2}$ stays uniformly away from zero with bounded derivatives. Also $(F_0)_Z,P-F_0$ and the derivative of the latter are bounded, by the sector estimates.

Take a finite nested sequence of concentric discs shrinking from radius $r_0$ to $r_0/2$, and write $M_i$ for the supremum of $|D|$ over disc $i$ and the whole short time interval. Integrating from $q_*$ and using Cauchy's formula with the fixed gaps between discs gives
$$
 M_{i+1}\lesssim b^{(5/2-5(J+1))/4}
             + b^{-1/2}\big(b^{1/2-5(J+1)}+M_i\big).
$$
All constants here may depend on $J$ and the finite number of discs. Choose $J$ so the first two powers cost at most $b^{-m}$, then iterate more than $2m$ times from the uniform bound. Evaluating at the center at $q=0$ proves (Ve7).

For (Ve1) take $J>N$ sufficiently large in (Ve7), on a slightly larger half-plane. Fixed-radius Cauchy estimates retain arbitrary prescribed decay for each fixed number of derivatives of $E_J$. Adding back $U_{N+1},\ldots,U_J$ with the differentiated bounds from §1 proves (Ve1) for $l=0$. Equation (Ve5) then gives the case $l=1$, since $P=O(W)$ and the spatial derivative cost is $W^{-2}$. This proves the vertical estimates with no exclusion of the two imaginary directions.

## 4. Physical form

Put $z=z_\pm=Y\mp ix$ as in (J3), $\rho=t_0-t$, $\delta=\epsilon^{2/5}$, $d=\delta^2$, and set
$$
   \widehat U_\pm(z,\rho)=\delta^{3/2} U(z/d,\rho/\delta).
$$
On (J1) with $R$ sufficiently large, $|z|+\rho^2\asymp h_\pm^2$. By homogeneity, (Ve1) yields
$$
 \left|\partial_z^k\partial_\rho^l
    \left(\widehat U_\pm-
      \sum_{j=1}^N\epsilon^{2j} U_j(z,\rho)\right)\right|
 \lesssim h_\pm^{3/2-2k-l}
              \big(\epsilon h_\pm^{-5/2}\big)^{2N+2},\qquad l=0,1 . \tag{Ve8}
$$
The $\rho$ derivative holds $z$ fixed. The $N=0$ estimate remains valid on the enlarged strips of [sharp.md](sharp.md) with $h_\pm$ replaced by $(d+|z_\pm|+\rho^2)^{1/2}$ when $\operatorname{Re}(z_\pm/d)$ stays in a fixed closed sub-half-plane as in (Ve1). Indeed for bounded $W$ use regularity of $U$ up to $T=0$ there. Along an integral increasing the real part of $z_\pm$ by $b\ge0$, replace the squared length by $d+|z_\pm|+\rho^2+b$ up to constants, since $\operatorname{Re}z_\pm\ge -C d$. In particular the unweighted primitive in that direction is bounded by $C\epsilon^2(d+|z_\pm|+\rho^2)^{-3/4}$. It has integrable square at spatial infinity.

Finally the PDE for this addition is exact at physical scale. Suppress the sign and use $F=\mathcal F_\pm$ from (J3). Then (Lin2) becomes
$$
     \widehat U_\rho+L(F\widehat U)_z+\beta\epsilon^2\widehat U_{zzz}
                  =\mu\beta\mathfrak R\sqrt\rho\,\epsilon^2 F_{zzz}.
                                                                    \tag{Ve9}
$$
This is also the formal coefficient identity by (Ve3)–(Ve4).
