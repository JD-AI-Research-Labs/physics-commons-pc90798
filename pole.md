# The rightmost tritronquée pole

In [extension.md](extension.md) and [cubic.md](cubic.md) one can take the **entire half-plane to the right of the first real pole**. Write $p$ for that pole in the convention of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820). We prove that $\Omega$ is holomorphic on $\operatorname{Re}z>p$, with
$$
     x_0=-\frac{770766}{323285},\qquad |p-x_0|\le4.1\cdot10^{-6}.
$$
This includes every compact subset of $|z|<37/20$. The rightmost-pole assertion requires control away from the real axis. We obtain it by extending a local Laurent expansion.

## 1. Data at the pole

Take $y=-\Omega$. Then $y''+6y^2=z$, with the normalization of [Adali and Tanveer, (1)–(2), Theorem 2.3](https://arxiv.org/pdf/1412.3782v2). Indeed the leading asymptotic in the problem gives $y=\sqrt{z/6}+O(z^{-2})$ on the positive ray by Cauchy differentiation on a sector followed by the equation. We use only their local conclusion and the estimate (15) on the circle about $x_0$ of radius $r_0=7/10$. There is just one pole $p$ in this circle, at the indicated distance from $x_0$. It is real by conjugation symmetry and uniqueness in this disc. On the circle one has
$$
   \left|y(z)+(z-x_0)^{-2}-(z-x_0)^2P(z-x_0)\right|
                 \le 2.35\cdot10^{-5} .
$$
At the junction of their domains this circle estimate follows by continuity. Their polynomial $P$ in (8)–(9) has coefficient $19949/321055$ at degree two and all coefficients bounded in modulus by one. The latter follows from the first four values and the recursion below, since $6(n-3)\le(n+5)(n-2)$ for $n\ge4$.

Put $w=z-p$. The local expansion is
$$
 y(z)=-w^{-2}+w^2\sum_{n\ge0}a_n w^n,\qquad
 a_0=-p/10,\quad a_1=-1/6,\quad a_3=0,\qquad
 a_n=\frac{-6}{(n+5)(n-2)}\sum_{j=0}^{n-4}a_j a_{n-4-j}\quad(n\ge4),
$$
by substitution. To bound $a_2$, integrate $y(z)/(z-p)^5$ around the circle and divide by $2\pi i$. The principal part at $x_0$ of the approximation contributes zero, since all its poles after division are inside the circle and it decays faster than $1/z$ at infinity. The polynomial contribution is the fourth Taylor coefficient of $(z-x_0)^2P(z-x_0)$ about $p$. With $h=4.1\cdot10^{-6}$ we obtain
$$
 |a_2|\le\frac{19949}{321055}+
      \big((1-h)^{-5}-1\big)
        +\frac{r_0\,2.35\cdot10^{-5}}{(r_0-h)^5}<0.064 .
$$
Here the middle term sums the upper bounds $\binom{j}{4}h^{j-4}$ for $j\ge5$.

## 2. A disc large enough for the half-plane

Set $R=7/4$ and $b_n=R^n|a_n|$. For $n\ge4$,
$$
   b_n\le \frac{6R^4}{(n+5)(n-2)}
                    \sum_{j=0}^{n-4} b_j b_{n-4-j}.
$$
Successive upper bounds for $n=0,\ldots,9$, substituting each bound in the next inequalities, are
$$
  0.24,\quad 0.292,\quad 0.20,\quad 0,\quad
  0.19,\quad 0.27,\quad 0.25,\quad 0.12,\quad 0.10,\quad 0.15 .
$$
Thereafter $b_n\le0.30$ follows by induction, since
$6R^4(0.30)(n-3)<(n+5)(n-2)$ for all $n\ge10$. Thus the Laurent expansion gives holomorphy on $0<|z-p|<7/4$.

By [Costin, Huang and Tanveer, Theorem 1](https://arxiv.org/pdf/1209.1009v2) in the normalization of [uniqueness.md](uniqueness.md), only the points outside the stated sector and disc need checking. Write $b=-p\in(2.38,2.39)$. A point $z=-u+iv$ with $\operatorname{Re}z>p$ outside both has
$$
   1.48<(37/20)\cos(\pi/5)\le u<b,\qquad
                      |v|\le u\tan(\pi/5)<0.73u.
$$
Hence $|z-p|^2\le(b-u)^2+(0.73u)^2$. The quadratic is convex in $u$ and at both endpoints $1.48,b$ it is strictly below $(7/4)^2$. This places every remaining point inside the punctured disc and proves the assertion. The pole itself precludes a larger right half-plane of holomorphy.
