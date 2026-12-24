# An analytic pulse with a first elliptic umbilic for the saturable law

For all sufficiently small fixed $\lambda>0$ and all sufficiently large $M$ depending on $\lambda$, the pulse
$$
          A(x)=\tan\!\left(\lambda\,\operatorname{sech}(x/M)\right)
                                                                   \tag{D1}
$$
satisfies (H1)–(H3) of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820). It is positive, even, real analytic and exponentially decreasing together with every derivative. In particular it belongs to $H^\infty$. Neither parameter depends on $\epsilon$.

We use the cubic pulse of [Dubrovin, Grava, Klein and Moro, §6.3, (6.17)–(6.19)](https://arxiv.org/pdf/1311.7166v1) as the base of an analytic deformation. The hodograph method and the test for the umbilic are in their §5.2. For local genericity of the hodograph singularities see also [Shavlukov, Theorem 2](https://arxiv.org/pdf/2610.38370v2). The steps below connect the critical point to the whole initial line and control which branch reaches it. The [complex strip estimate](strip.md) is a separate strengthening.

## 1. Analytic characteristic coordinates

Use
$$
 X=x/M,\qquad \tau=\lambda t/M,\qquad
 R=\lambda^{-1}\arctan\sqrt u,\qquad W=v/\lambda,\qquad
 C(R)=\frac{\sin(2\lambda R)}{2\lambda}.
$$
At $\lambda=0$ use $C(R)=R$ in the scaled equations. Direct substitution gives
$$
 R_\tau+W R_X+\tfrac12 C W_X=0,\qquad
 W_\tau+W W_X-2C R_X=0,\qquad
 R(X,0)=\operatorname{sech}X,\quad W(X,0)=0 .                       \tag{D2}
$$
The invariants $W\pm 2iR$ have velocities $W\pm iC$. Introduce
$$
  R=\cos a\cosh b,\qquad W=-2\sin a\sinh b,\qquad
  \alpha=a-ib,\quad\beta=a+ib.
$$
Then $W+2iR=2i\cos\alpha$ and $W-2iR=-2i\cos\beta$. Seek $X=X(a,b)$ and time $\tau=T(a,b)$ with
$$
 \begin{split}
 X_a&=W T_a+C T_b,\qquad X_b=W T_b-C T_a,\\
 X(a,0)&=\operatorname{arctanh}(\sin a),\qquad T(a,0)=0 .
 \end{split}                                                       \tag{D3}
$$
Indeed $X_\alpha=(W-iC)T_\alpha$ and $X_\beta=(W+iC)T_\beta$. Wherever $(X,T)$ can be inverted this gives (D2) by the chain rule, including where a derivative of a cosine vanishes. The initial parameter $-\pi/2<a<\pi/2$ covers the full initial line. Compatibility is
$$
 C\Delta T+(C'+2)\nabla R\cdot\nabla T=0,\qquad
          T_b(a,0)=\sec a/C(\cos a).                              \tag{D4}
$$
Here $C'=dC/dR$, and derivatives on the left are in $(a,b)$. This uses $W_b=2R_a$ and $W_a=-2R_b$.

For any bounded convex rectangle compactly contained in $|\operatorname{Re} z|<\pi/2$ and containing $0$ in its interior, these equations have a holomorphic solution for $\alpha,\beta$ in that rectangle for all sufficiently small $|\lambda|$, holomorphic also in $\lambda^2$. Indeed $R=(\cos\alpha+\cos\beta)/2$ has uniformly positive real part, so $C$ stays away from zero. For $U=T_\alpha$, $J=T_\beta$, write
$$
 F=-\frac{C'+2}{2C}(R_\alpha J+R_\beta U).
$$
Integrate $U_\beta=J_\alpha=F$ from the diagonal on straight segments, with $U(z,z)=-J(z,z)=i\sec z/(2C(\cos z))$. Iterating the integral equations gives an absolutely convergent series, since the $n$th iterated integral of the data is bounded by $K^{n+1}|\alpha-\beta|^n/n!$ for a uniform $K$. At each integration the separation of the two arguments runs from zero to the preceding separation. This also proves uniqueness. The closed differentials for $T$ and then $X$ integrate on the product of rectangles with the prescribed data. One may enlarge a given compact rectangle slightly to get estimates for all fixed derivatives. For real $\lambda,a,b$ the functions are real. By uniqueness $T$ is even in $a$ and odd in $b$, and $X$ is odd in $a$ and even in $b$.

At $\lambda=0$ put $p=\sinh b$. The explicit solution in these coordinates is
$$
 T=\frac{p}{(1+p^2)\cos^2a},\qquad
 X=\operatorname{arctanh}(\sin a)-\frac{2p^2\sin a}{(1+p^2)\cos^2a}.
                                                                    \tag{D5}
$$
These formulas follow by differentiating to check (D3), with the same initial data.

## 2. First critical time on the whole line

First control the two tails independently. Near $X=+\infty$, write $z=e^{-X}=\eta \xi$, $R=\eta r$, $W=\eta w$, $\theta=\eta\tau$. In (D2) replace $\partial_X$ by $-\xi\partial_\xi$ and $C$ by $\sin(2\lambda\eta r)/(2\lambda\eta)$. The system for $r,w$ in time $\theta$ has analytic coefficients at $\eta=\lambda=0$ and data $2\xi/(1+\eta^2\xi^2),0$. Cauchy–Kovalevskaya, including the parameters as passive variables, gives a common polydisc around zero. Fixing $\eta$ sufficiently small covers $|\tau|\le1$ in a nonempty disc in $z$, uniformly for small $\lambda$. The constant terms stay zero and the linear terms stay $2z,0$ in $R,W$, since all nonlinear terms have order at least two in $z$. Thus $R>0$ on the real right tail, with $R=2z+O(z^2)$ and $W=O(\tau z^2)$. The other tail follows by reflection with $W$ odd. These estimates work also in the complex tails.

Choose a fixed $a_1<\pi/2$ sufficiently near $\pi/2$. On $|a|\le a_1$ the first maximum in $b\ge0$ of the cubic $T$ is at
$$
                 b=B_0=\operatorname{arsinh}1,\qquad
                 T(a,B_0)=\tfrac12\sec^2a .
$$
Here $T_{bb}=-\sec^2a$, and $T_b>0$ on $0\le b<B_0$. Thus for small $\lambda$ the first maximum is at an analytic even $b=B(a)$ near $B_0$, with $T_b>0$ before it. This follows by the implicit function theorem, uniform strict concavity near $B_0$ and compactness away from that neighborhood. The maximum value $T(a,B(a))$ retains strictly positive second derivative on the whole compact interval. Its minimum is uniquely at $a=0$. Set
$$
        B=B(0),\qquad \tau_*=T(0,B),\qquad R_*=\cosh B,\qquad
        C_*=C(R_*),\qquad k=T_{aa}(0,B)=-T_{bb}(0,B)>0 .           \tag{D6}
$$
The equality follows from (D4). In particular $\tau_*\to1/2$, $B\to B_0$, $k\to1$ as $\lambda\to0$.

For every $0\le\tau<\tau_*$ there is a unique $b$ on this increasing branch with $T(a,b)=\tau$. Along the branch the derivative of position is
$$
              \frac{dX}{da}\bigg|_\tau
                    = C\,\frac{T_a^2+T_b^2}{T_b}>0 .               \tag{D7}
$$
The endpoint positions cover a fixed overlap with the tails, by taking $a_1$ close enough to $\pi/2$ before reducing $\lambda$. Indeed in (D5) for $a=a_1$ and $0\le\tau\le1/2$ the increasing root has $p=O(\cos^2a_1)$, so $X$ at that endpoint tends uniformly to $+\infty$. There the root is regular past $1/2$ and remains so for small $\lambda$. This proves the claimed overlap on both sides. On each fixed overlap the local analytic solutions agree at first by Cauchy uniqueness and then by analytic continuation in time. This gives (H1) with
$$
 t_0=M\tau_*/\lambda,\qquad u_d=\tan^2(\lambda R),\qquad v_d=\lambda W .
$$
The local inverses extend across each point of the initial line. They have $R>0$ on the real precritical region, and $\lambda$ is small enough that $\lambda R<\pi/2$ throughout.

At $\tau=\tau_*$ the increasing root extends continuously, by compactness and uniqueness including the maximum. Position is still strictly increasing, since (D7) holds except at $a=0$ and position is continuous there. Thus approaching $(X,\tau)=(0,\tau_*)$ from below gives $(a,b)\to(0,B)$, and $u_d\to u_0=\tan^2(\lambda R_*)$. On the central ray $a=0$,
$$
        \tau_*-\tau=\tfrac{k}{2}(B-b)^2+O(|B-b|^3)
$$
while $R_b(0,B)=\sinh B>0$. Hence the density loses differentiability there. Every other real position is regular up to this time.

## 3. Hodograph potential and signs

Near $(0,B)$ the variables $(R,W)$ are analytic coordinates since $R_b=\sinh B$ and $W_a=-2\sinh B$ there, with the other two derivatives zero. Use the resulting inverse variables $(u,v)$ and let $\mathsf x=M X$, $\mathsf t=M T/\lambda$ be the physical position and time functions of $(u,v)$. Equations (D3) imply
$$
  X_R=W T_R+2C T_W,\qquad X_W=W T_W-\tfrac12 C T_R .
$$
Using $dR/du=C/(2u)$ and $\lambda^2 C^2=u V'(u)$ yields
$$
 \mathsf x_u=v\mathsf t_u+V'(u)\mathsf t_v,\qquad
 \mathsf x_v=v\mathsf t_v-u\mathsf t_u .
$$
Thus the differential
$$
             df=(\mathsf x-v\mathsf t)\,du-u\mathsf t\,dv
$$
is closed on a small disc about $(u_0,0)$. Its primitive vanishing at the center is odd in $v$ by the symmetries in $a$, solves $f_{uu}+(V'(u)/u) f_{vv}=0$, and gives the required hodograph equations. At the center $\nabla\mathsf t=0$ and
$$
 f_{uu}=0,\qquad f_{uv}=-t_0,\qquad
 f_{vvv}=-u_0\mathsf t_{vv}
         =-\frac{u_0 M k}{4\lambda^3\sinh^2 B}<0.
$$
This verifies (H3).

Finally the radius of the state disc can be fixed at some $\rho>0$ independently of $M$, since $M$ just multiplies both inverse functions and their primitive. The continuous convergence to the critical state proved in §2 places the whole solution in that disc and in the local hodograph chart when $|X|$ and $\tau_*-\tau>0$ are sufficiently small. Choose $M$ large enough that $|x|<\rho$, $0<t_0-t<\rho$ imply these two restrictions and $t_0>\rho$. This gives the common radius in (H2).
