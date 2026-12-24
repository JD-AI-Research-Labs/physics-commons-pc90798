# Alternating signs and exact Gevrey order of the correction coefficients

Use the expansion and recursion in [profile.md, (P2)–(P4)](profile.md). We prove that there exist $0<A<B<\infty$ such that
$$
      A^j (j!)^2 \le (-1)^j d_j \le B^j (j!)^2
                                      \qquad(j\ge1).               \tag{Gv1}
$$
In particular all coefficients, including $d_0>0$, are nonzero. After factoring out $\xi^{-7/4}$, the **formal power series** in $\xi^{-5/2}$ has exact Gevrey order two, with the convention that order $s$ means a coefficient bound $C K^j(j!)^s$. The bounds here do not assert summability or estimate an optimally truncated remainder.

## 1. Signs and sizes of the input coefficients

Write $\Omega_j(y)=a_j y^{\alpha_j}$, $\alpha_j=(1-5j)/2$. The equation $\Omega^2=y/6+\Omega''/6$ gives
$$
 a_0=-1/\sqrt6,\quad a_1=-1/48,\qquad
 2a_0a_j=\frac{\alpha_{j-1}(\alpha_{j-1}-1)}6 a_{j-1}
                       -\sum_{k=1}^{j-1} a_k a_{j-k}.
$$
For $j\ge2$ the two terms on the right have the same sign $(-1)^{j-1}$ by induction. Hence $(-1)^j a_j>0$ for $j\ge1$. With $a_j^+=|a_j|$, the exact recurrence gives
$$
    c j^2 a_{j-1}^+ \le a_j^+
      \le C j^2 a_{j-1}^+ + C\sum_{k=1}^{j-1}a_k^+a_{j-k}^+
                                               \quad(j\ge2).
$$
Thus $A_0^j(j!)^2\le a_j^+\le B_0^j(j!)^2$ for some positive constants and all $j\ge1$. For the upper bound apply induction, dividing by $B_0^j(j!)^2$. The first term costs $C/B_0$ and the sum costs at most $C(j-1)/j^2$ since $\binom{j}{k}\ge j$ at interior indices. Choose the starting index large, then increase $B_0$ to include all earlier terms.

## 2. Positive kernels on the real characteristic

For $w>0$ and $\tau\ge0$, let $F_j(w,\tau)=(-1)^j H_j(w^2,\tau)$, where only the homogeneous integrals defining the coefficients are used. They make sense also when $w-\sqrt6\,\tau$ is nonpositive, as the following construction shows. Define
$$
        \mathcal L=-\frac1{2w}\partial_w=-\partial_y,\qquad
        A_j'=|\alpha_j(\alpha_j-1)(\alpha_j-2)a_j|.
$$
For a function $J$ of $w,\tau$ write
$$
    (\mathcal I J)(w,\tau)=
         \int_0^\infty \left(1+\frac{\sqrt6\,u}{w}\right)
                 J(w+\sqrt6\,u,\tau+u)\,du.
$$
This is (P4) with $u=v-\tau$. Keeping the signs from §1, the coefficient recursion becomes
$$
 F_j=\mathcal I\left[
 A_j'\sqrt\tau\,w^{-5-5j}
 +\mathbf 1_{\{j\ge1\}}\mathcal L^3 F_{j-1}
 +12\sum_{k=1}^j a_k^+\mathcal L(w^{1-5k}F_{j-k})
                 \right].                                          \tag{Gv2}
$$
For $j=0$ the term containing $F_{-1}$ is omitted. In particular $-\Omega_0'''$ gives a positive source even though $a_0<0$.

For each fixed $\tau$, $F_j$ is a positive superposition of products
$$
             \prod_i(w+c_i)^{-m_i},\qquad c_i\ge0,\quad
             m_i\ge0,\quad\sum_i m_i\le7j+5 .                       \tag{Gv3}
$$
Here a superposition allows sums and integrals with nonnegative weights independent of $w$. In fact $\mathcal L$ preserves this class while raising the maximal total exponent by at most two. The shift in $\mathcal I$ increases the $c_i$, and its prefactor raises the total exponent by at most one. For the source term one can combine the numerator $w+\sqrt6\,u$ with its denominator to get total exponent $5+5j$. In the second term the total increases by at most seven from order $j-1$. In the last term the increase from order $j-k$ is at most $5k-1+2+1\le7k$.

For a product of total exponent at most $p$, its $\mathcal L$ derivative is bounded above by itself times $p/(2w^2)$. The same estimate for $\mathcal L^3$ has factor $p(p+2)(p+4)/(8w^6)$. Thus fixed derivatives pass under the positive integrals whenever they converge for all $w>0$, by domination on each compact interval using an argument strictly smaller than its left endpoint. Convergence is verified inductively in §3, using these derivative estimates only for preceding orders. In particular each $F_j$ is completely monotone in $w$ at fixed $\tau$ since each product has this property. Its strict positivity follows from the source term alone.

## 3. Upper and lower bounds

Let $M_j$ be the smallest constant in
$$
     F_j(w,\tau)\le M_j w^{-7/2-5j}(1+\sqrt{\tau/w}).
$$
Suppose the bounds are known at all preceding orders. For $w'=w+\sqrt6\,u$ and $\tau'=\tau+u$ one has $1+\sqrt{\tau'/w'}\lesssim1+\sqrt{\tau/w}$. The integrand inside the brackets in (Gv2), evaluated at $w',\tau'$, is bounded by
$$
 C\left((j+1)^3a_j^++\mathbf1_{\{j\ge1\}}j^3 M_{j-1}
            +(j+1)\sum_{k=1}^j a_k^+ M_{j-k}\right)
              (w')^{-9/2-5j}(1+\sqrt{\tau/w}) .
$$
Indeed $A'_j\lesssim (j+1)^3a_j^+$. In the second term use (Gv3) and the third derivative bound. In the last term first multiply by the power $w^{1-5k}$ and then use the first derivative bound for that product. All constants here are independent of $j$. Since
$$
      \int_0^\infty \frac{w'}{w}(w')^{-9/2-5j}\,du
                 =\frac{w^{-7/2-5j}}{\sqrt6(5j+5/2)},
$$
all integrals converge, including at the base step $j=0$. For $j\ge1$ this gives
$$
 M_j\le C\left((j+1)^2a_j^++j^2 M_{j-1}
                         +\sum_{k=1}^j a_k^+ M_{j-k}\right).
$$
Take $D\ge \max(1,M_0)$ and prove $M_j\le D B_1^j (j!)^2$ by induction. After division by the proposed bound the right side is at most
$$
 C\left((j+1)^2(B_0/B_1)^j+B_1^{-1}
                              +\sum_{k=1}^j (B_0/B_1)^k\right),
$$
which is less than one uniformly for $j\ge1$ when $B_1$ is sufficiently large. This proves the upper bound of (Gv1), increasing the exponential constant to absorb $D$.

Finally at $w=1,\tau=0$ the source term alone gives
$$
 (-1)^j d_j=F_j(1,0)\ge
       A_j'\int_0^\infty \frac{\sqrt u\,du}{(1+\sqrt6\,u)^{4+5j}}
                    \gtrsim j^{3/2} a_j^+\qquad(j\ge1).
$$
Use $0\le u\le1/j$ and $A_j'\gtrsim j^3 a_j^+$. The lower bound in §1 proves (Gv1).

One consequence is that the series $\sum_j d_j z^j/(j!)^2$ has a finite positive convergence radius $R$ and a singularity at $-R$. To see the latter, replace $z$ by $-z$ so that all coefficients are positive. If the function were analytic at $R$, its Taylor coefficients there would equal the termwise sums by monotone convergence from the left. Summing that Taylor series at $R+\eta$ for a sufficiently small $\eta>0$ and interchanging the nonnegative sums by the binomial formula would give convergence of the original positive-coefficient series at $R+\eta$, a contradiction.
