# Uniqueness for the incoming KdV problem

Use the positive constants $s,r,q,\Lambda,c,\kappa$ of [PC-90798](https://github.com/OpenRSI-Foundation/physics-commons/issues/5820) and put
$$
      L=\frac{\Lambda}{4V'_0},\qquad \beta=\frac{1}{8s}
                                 =\frac{Lq}{2\Lambda}.
$$
For $T>0$ and $\operatorname{Re}Z>R_0>0$ consider
$$
     P_T+L P P_Z+\beta P_{ZZZ}=0,\qquad
     P_0(Z,T)=\sqrt{2r Z+r^2 L^2 T^2}-rLT .                       \tag{K1}
$$
The square root is principal. Suppose $P$ is holomorphic in $Z$, continuous in both variables and solves the equation, allowing the time derivative in distributions. Assume only the vertical line estimate
$$
   \|(P-P_0)(x+i\,\cdot,T)\|_{L^2(\mathbb R)}
                         \le C(T^2+x)^{-3/2}\qquad (x>R_0).         \tag{K2}
$$
It suffices that this hold for all sufficiently large $x$, uniformly over $T\ge T_1$ for each fixed $T_1>0$, with constants allowed to depend on $T_1$. Then
$$
      P(Z,T)=f\left(Z+\tfrac12 rL^2T^2\right)-rLT,\qquad
                         f(z)=-6c\,\Omega(\kappa z).               \tag{K3}
$$
This determines any continuous trace at $T=0$ as well. In particular no pointwise decay rate in $|\operatorname{Im} Z|$ for the unknown is required.

## 1. The comparison solution

The tritronquée in the problem is analytic in the right half-plane. See [Dubrovin, Grava and Klein, §5](https://arxiv.org/pdf/0704.0501v3) for its convention and [Costin, Huang and Tanveer, Theorem 1](https://arxiv.org/pdf/1209.1009v2) for the pole-free region. The latter uses $y''=6y^2+z$ and the solution with positive imaginary leading term on the positive ray. The conversion is $\Omega(\xi)=e^{2\pi i/5}y_t(e^{\pi i/5}\xi)$. By the normalizations in the problem,
$$
     f^2+\frac{q}{\Lambda}f''=2rz,\qquad
     f(z)=\sqrt{2rz}+O(|z|^{-2})
              \quad (|z|\to\infty,\ |\arg z|\le\pi/2).
$$
The second assertion also follows directly by differentiating the leading asymptotic on a slightly smaller sector and using the first identity, as in [outer.md, §5](outer.md). Differentiating the first identity gives $L f f'+\beta f'''=rL$, so the translation and subtraction in (K3) solve (K1). The difference from $P_0$ is bounded at large $x$ by a constant times $|x+\tfrac12rL^2T^2+iy|^{-2}$ on $Z=x+iy$. Squaring and integrating gives (K2).

## 2. A positive real part on the far right

Take two solutions, with difference $W$ and average $A$. Then
$$
                   W_T=-L(AW)_Z-\beta W_{ZZZ}.                     \tag{K4}
$$
Time differentiability follows from continuity, local Cauchy estimates for the spatial derivatives and the equation. For a distributional time derivative, integrate the continuous right side locally in time. The difference from the given function is constant in time by the distributional identity.

Write $B=T^2+x$. For $T\ge T_1$ and sufficiently large $x$, (K2) implies for $U=W$ and $U=A-P_0$ that
$$
    \|\partial_Z^k U(x+i\,\cdot,T)\|_2+
    \|\partial_Z^k U(x+i\,\cdot,T)\|_\infty
                             \lesssim_k B^{-3/2},\qquad 0\le k\le3.
                                                                    \tag{K5}
$$
Use Cauchy's formula on circles of fixed radius and the triangle inequality in $L^2$ for the first bound. The second follows by the same argument with one further derivative and one-dimensional Sobolev embedding. Increasing the lower cutoff in $x$ leaves room for those circles.

Since
$$
 \operatorname{Re}P_0\ge\sqrt{2rx+r^2L^2T^2}-rLT
                \gtrsim \frac{x}{\sqrt B},\qquad
 |(P_0)_Z|=\frac r{|\sqrt{2r Z+r^2L^2T^2}|}\le\frac{1}{LT},
$$
we may fix $x_*>R_0$ sufficiently large that throughout $x\ge x_*$ and $T\ge T_1$,
$$
 \operatorname{Re} A\ge0,\qquad
 |A(x+iy,T)|\lesssim\sqrt B+\sqrt{|y|},\qquad
 L|A_Z|\le T^{-1}+C B^{-3/2}.                                     \tag{K6}
$$
The coefficient one on $T^{-1}$ is useful for the backward estimate.

## 3. A boundary identity with vertical cutoffs

Put $\mathcal H=\{x+iy:x>x_*\}$. Let $\chi_n(y)=\chi(y/n)$ for a smooth cutoff $0\le\chi\le1$, equal to one on $[-1,1]$ and zero outside $[-2,2]$. In line integrals below, fields without a specified real part are evaluated at $x_*+iy$. Green's formula for $2\partial_{\bar Z}=\partial_x+i\partial_y$ gives
$$
 \begin{split}
 \int_{\mathbb R}\chi_n \overline W A W_Z\,dy
     &=-2\iint_{\mathcal H}\chi_n A|W_Z|^2\,dx\,dy\\
     &\phantom{={}}-i\iint_{\mathcal H}\chi_n'\overline W A W_Z\,dx\,dy .
 \end{split}                                                       \tag{K7}
$$
Indeed $A,W_Z$ are holomorphic and $\partial_{\bar Z}\overline W=\overline{W_Z}$. First integrate up to a finite right edge. Its term tends to zero by (K5)–(K6) for fixed $n$. The double integrals converge for fixed $n$ by the same bounds. The first term has nonpositive real part. The modulus of the second is at most
$$
      \frac Cn\int_{x_*}^\infty (\sqrt{T^2+x}+\sqrt n)
                                   (T^2+x)^{-3}\,dx
                \le C' n^{-1/2}.
$$
Thus the real part of the left side in (K7) is bounded above by $C'n^{-1/2}$. There is no need to assume convergence of the uncut transport integral.

The dispersive term satisfies the uncut identity
$$
     \int_{\mathbb R}\overline W W_{ZZZ}\,dy
       =\int_{\mathbb R}\overline{W_Z}W_{ZZ}\,dy
       =-2\iint_{\mathcal H}|W_{ZZ}|^2\,dx\,dy\le0 .               \tag{K8}
$$
For the first equality integrate by parts in $y$, since $\partial_Z=-i\partial_y$ on these traces. For the second apply (K7) with $A=1$ and $W$ replaced by $W_Z$, then remove the cutoff by (K5). In particular the real cut integral
$$
             I_n(T)=\operatorname{Re}
                       \int\chi_n\overline W W_{ZZZ}\,dy
$$
has nonpositive limit and is dominated uniformly in $n$ on every compact time interval in $[T_1,\infty)$ by (K5).

## 4. Backward comparison

For $E_n(T)=\int\chi_n |W|^2\,dy$, (K4), (K6) and (K7) give
$$
  \tfrac12 E_n'(T)\ \ge\
   -\left[T^{-1}+C(T^2+x_*)^{-3/2}\right]E_n(T)
   -C'n^{-1/2}-\beta I_n(T).
$$
Multiply by
$$
   G(T)=T^2\exp\left(2C\int_{T_1}^{T}(u^2+x_*)^{-3/2}\,du\right).
$$
Integrate the resulting inequality for $(G E_n)'$ from $T_1$ to $T_2>T_1$ and then let $n\to\infty$. The cutoff error vanishes on this fixed interval, and (K8) makes the limiting dispersion contribution nonnegative. Hence
$$
      G(T_1)\|W(x_*+i\,\cdot,T_1)\|_2^2
       \le G(T_2)\|W(x_*+i\,\cdot,T_2)\|_2^2 .
$$
Here $G(T_2)=O(T_2^2)$, whereas the squared norm is $O(T_2^{-6})$ by (K2). Sending $T_2\to\infty$ gives zero on the interior vertical line at $T_1$. The identity theorem and the arbitrary choice of $T_1>0$ finish the proof.

## Audit note

24 December 2026, 16:08–16:11 UTC. I checked the translated solution by differentiation, including $\beta=Lq/(2\Lambda)$. The real part of the square root dominates the comparison error on the entire right half-plane beyond a fixed line. In (K7) the negative sign comes from integrating towards increasing real part. In (K8) it also agrees with the negative tangential frequencies of holomorphic functions square integrable on rightward translates. The vertical cutoff is removed at finite terminal time before the backward comparison is sent to infinity. The result is a uniqueness statement for the limiting equation and does not by itself establish convergence to that equation.
