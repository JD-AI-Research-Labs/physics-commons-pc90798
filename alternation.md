# Alternating derivatives of the second universal profile

Use the dimensionless normalization of (Lin13) in [linear.md](linear.md).
Let $\mathcal D$ solve
$$
 \mathcal D_\tau-12(\Omega\mathcal D)_y+\mathcal D_{yyy}
      =\sqrt\tau\,\mathcal H_{yyy}+12\mathcal H\mathcal H_y,
       \qquad \operatorname{Re}(y-6\tau^2)>p_{\rm pole},\quad \tau\ge0 .
                                                                    \tag{Al1}
$$
This is the equation of [normal.md](normal.md). We establish existence, uniqueness with the stated decay below, and the following strict inequalities. For both $F=\mathcal H$ and $F=\mathcal D$, each $\tau\ge0$, real $x>p_{\rm pole}+6\tau^2$ and $k=0,1,\ldots$,
$$
 \begin{split}
   (-1)^k\partial_x^k F(x,\tau)&>0,\\
        |\partial_y^k F(x+it,\tau)|&<|\partial_x^k F(x,\tau)|
                         \qquad(t\in\mathbb R\setminus\{0\}).
 \end{split}                                                       \tag{Al2}
$$

## 1. The source and line norms

Use the right half-plane coordinate $Z=y-6\tau^2$ and the coefficient $B$ of [(Pos4)](positive.md). For clarity denote the two translated profiles by $H(Z,\tau)$ and $D(Z,\tau)$ in this note. With $G$ the translated right side of (Al1),
$$
 D_\tau+(BD)_Z+D_{ZZZ}=G,
             \qquad G=\sqrt\tau\, H_{ZZZ}+12H H_Z .
$$
For each $a>p_{\rm pole}$, (Ve1) of [vertical.md](vertical.md) at $N=0$ gives, on $\operatorname{Re}Z\ge a$,
$$
 \left|\partial_Z^k H(Z,\tau)\right|
        \le C_{a,k}(1+\tau^2+|Z|)^{-7/4-k}.
$$
To apply that estimate to the universal function use any fixed saturable datum with $\mathfrak R\ne0$ in (Lin13). Thus $|G|\le C_a(1+\tau^2+|Z|)^{-9/2}$ and on the line $\operatorname{Re}Z=R>a$,
$$
               \|G(R+i\,\cdot,\tau)\|_2
                   \le C_a(1+\tau^2+|R|)^{-4}.                    \tag{Al3}
$$

Replace $B$ by the bounded coefficients $B_n$ in §2 of [positive.md](positive.md) and solve for $D_n$ with the unchanged source $G$ and terminal zero data at $\tau=n$. Use (Lin10) with unit coefficients and $B_n$ in place of $P_n$. The proof of (Pos6) and (Al3) give
$$
   \sup_{R>a}\|D_n(R+i\,\cdot,\tau)\|_2
       \le C_a\int_\tau^n\frac{1+v}{1+\tau}(1+v)^{-8}\,dv
       \le C'_a(1+\tau)^{-7}.
$$
On sufficiently far right lines the sharper ratio in the proof following (Pos6) gives
$$
 \|D_n(R+i\,\cdot,\tau)\|_2
   \le C_a\int_\tau^\infty \frac{\sqrt R+v}{\sqrt R+\tau}
                           (R+v^2)^{-4}\,dv
   \le C'_a (R+\tau^2)^{-7/2}.                                    \tag{Al4}
$$
As there, Cauchy estimates and the equation give local compactness with every fixed number of spatial derivatives through $\tau=0$. Each limit solves the asserted equation with (Al4) by line exhaustion. Its right time derivative at zero follows by integrating the equation down to zero, since all terms on the right are continuous there. The homogeneous uniqueness proof for (Lin13) applies since (Al4) is stronger than its required bound. Thus the limits agree as $a$ decreases and give the unique $\mathcal D$ with (Al4), continuous at zero. The same proof as for (Se10) in [second.md](second.md) gives uniqueness even with only $O_{T_1}(\tau^{-2})$ on all sufficiently far right lines for every $\tau\ge T_1>0$.

## 2. Fourier signs and strictness

On every inner line $Z=R+i v$ the Fourier transform in $v$ of $H$ is nonnegative, supported on frequencies $\omega\le0$, at **each** $\tau\ge0$. Indeed the proof of (Pos7) gives this for the bounded-coefficient approximations for every such $\tau$ when $n>\tau$. By (Pos6) and local uniform convergence these line functions converge weakly in $L^2$. The cone is weakly closed. The line-shift identity before (Lin10), starting at any intermediate line, gives absolute integrability of the transform with each polynomial weight.

The derivative $\partial_Z$ has multiplier $\omega$. Thus the Fourier transform of $G$ is nonpositive on the same frequencies and zero elsewhere. For its second term use $12H H_Z=6\partial_Z(H^2)$ and the convolution of the two nonnegative integrable transforms. For $D_n$ the transformed equation is exactly (Pos7) with its last term replaced by $-\widehat G(-s,\tau)/(2\pi)\ge0$ on this line. The proof on $0<s<S$ applies with this forcing, which is continuous in the line $L^2$ norm by (Al3), the preceding pointwise bound and dominated convergence on bounded time intervals. It proves nonnegativity of the transform, preserved in the limit by the same weak convergence argument. Consequently both profiles and every signed derivative in (Al2) are nonnegative on the real axis of their time slice.

If a signed derivative at a fixed time vanishes at one real point, it vanishes on the ray to its right by the next derivative inequality. Holomorphy then makes the profile a polynomial or identically zero at that time. The line bounds leave only the zero case. For $H$ this is impossible at $\tau=0$ by (Pos1). At any positive time a zero slice of $H$ would imply
$$
          H_\tau(R,\tau)=\sqrt\tau\,\Omega'''(R+6\tau^2)<0
$$
by (Pos2), contradicting nonnegativity at the same $R$ immediately afterwards. This proves strictness for $H$ at all times. A zero slice of $D$ would now imply $D_\tau(R,\tau)=G(R,\tau)<0$ even at time zero by $H>0$, $H_Z<0$, $H_{ZZZ}<0$ on real $R$. This gives the first line of (Al2) in full. Finally a nonnegative integrable Fourier density of positive total mass cannot be supported on a level set of $e^{it\omega}$ for $t\ne0$, even after weighting by $|\omega|^k$. Strictness of the triangle inequality gives the second line.

## 3. Exact leading coefficient at infinity

As $|\xi|\to\infty$ in any fixed sector $|\arg \xi|\le \pi/2-\theta$, $\theta>0$,
$$
     \mathcal D(\xi,0)=
        \left(\frac{7\pi^2}{16384}-\frac1{576}\right)\xi^{-4}
                          +O_\theta(|\xi|^{-13/2}).                 \tag{Al5}
$$
The first profile has leading power $-7/4$ by [(P2)](profile.md).

Put $A=\sqrt6$, $K=3/(8A)$, $w=\sqrt\xi$, $w_v=w+A v$ and $y_v=w_v^2$. The leading term for $\mathcal H$ in (Ve1) becomes
$$
 \mathcal H_0(y_v,v)=K\,w_v^{-1}J_4(v,w),\qquad
                  J_n(v,w)=\int_v^\infty u^{1/2}(w+A u)^{-n}\,du .
$$
Indeed this is (Ve3) in the normalization of (Lin13), using $\Omega_0(y)=-\sqrt{y/6}$ and $\Omega_0'''=-K y^{-5/2}$. Write $b=|w|$, $W=b+v$. Along these rays $\operatorname{Re}(y_v-6v^2)\gtrsim bW$ and $|w_v|\asymp W$. By (Ve1) at $N=1$ the error $\mathcal H-\mathcal H_0$ is $O(W^{-17/2})$ with cost $W^{-2}$ per spatial derivative. Thus $G$ can be replaced there by $G_0=\sqrt v\,(\mathcal H_0)_{yyy}+12\mathcal H_0(\mathcal H_0)_y$ with error $O(W^{-14})$.

With $h(y)=\Omega(y)+\sqrt{y/6}$, integration as in [(P4)](profile.md) gives
$$
 \mathcal D(\xi,0)=
    \frac1w\int_0^\infty w_v
       \left[\mathcal D_{yyy}-12(h\mathcal D)_y
                         -G(y_v-6v^2,v)\right]\,dv ,
$$
where terms with $\mathcal D$ are evaluated at $(y_v,v)$. In fact (Al4) on discs of radius $c_\theta bW$ gives $|\partial_y^j\mathcal D|\lesssim_j (bW)^{-1/2-j}W^{-7}$, so $w_v\mathcal D$ vanishes at infinity. Since $|h|\lesssim W^{-4}$ with derivative $O(W^{-6})$, both terms with $\mathcal D$ and the error in replacing $G$ contribute $O(b^{-13})$ after integration. The remaining integral of $-w_v G_0/w$ is holomorphic and homogeneous of degree $-8$ in $w$, using degree one for $v$ and degree two for $y_v$. Its coefficient can therefore be evaluated at $w=1$.

Here are details of that evaluation. Differentiation at fixed $v$ acts by $(2w_v)^{-1}\partial_w$, and $\partial_wJ_n=-nJ_{n+1}$. The linear source term gives at $w=1$
$$
    \frac K8\int_0^\infty \sqrt v
      \left(120 w_v^{-3}J_7+120 w_v^{-4}J_6
                     +60 w_v^{-5}J_5+15 w_v^{-6}J_4\right)\,dv .
$$
The quadratic source term gives
$$
 -3K^2\left.\partial_w\int_0^\infty w_v^{-2}J_4^2\,dv\right|_{w=1}
                =18K^2\int_0^\infty (1+A v)^{-2}J_4(v,1)^2\,dv
$$
by homogeneity. Differentiation under these convergent integrals follows also from $|J_n|\lesssim W^{3/2-n}$ for $w$ in a neighborhood of one.

For $n,m\ge3$ define
$$
 T_{nm}=\int_{0<q<t<\pi/2} b_n(q)b_m(t)\,dq\,dt,\qquad
              b_n(t)=2\sin^2 t\cos^{2n-4} t .
$$
Then $\int_0^\infty\sqrt v (1+A v)^{-n}J_m(v,1)\,dv=A^{-3}T_{nm}$ by $A v=\tan^2 q$, $A u=\tan^2 t$. Integrating by parts in the quadratic integral, using $\partial_v J_4=-\sqrt v\,w_v^{-4}$ and $J_4(0,1)=A^{-3/2}\pi/16$, gives the two contributions
$$
 \frac{K}{8A^3}(120T_{37}+120T_{46}+60T_{55}+15T_{64}),
 \qquad
 \frac{18K^2}{A^4}\left(\frac{\pi^2}{256}-2T_{54}\right).
$$
For verification $T_{33}=\pi^2/128$. Differentiating $\sin^3 t\cos^{2n-3}t$ gives $n b_{n+1}-(2n-3)b_n/2$, so
$$
 \begin{split}
 T_{n+1,m}&=\frac{2n-3}{2n}T_{nm}
                     +\frac{\mathrm B(3,n+m-3)}n ,\\
 T_{n,m+1}&=\frac{2m-3}{2m}T_{nm}
                     -\frac{\mathrm B(3,n+m-3)}m .
 \end{split}
$$
Here $\mathrm B(3,j)=2/[j(j+1)(j+2)]$. The resulting contributions are $215\pi^2/524288-271/161280$ and $9\pi^2/524288-1/17920$, whose sum proves (Al5).
