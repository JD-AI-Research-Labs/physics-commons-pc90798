# Remainders at a large fixed multiple of the transition scale

Use [the coefficient bounds (B1)](amplitude.md) and the notation of [the energy estimate](energy.md). Set
$$
      \Delta=R\epsilon^{4/5},\qquad \rho=\tau_*-\tau\ge\Delta,
      \qquad L=\sqrt{\rho^2+\Delta},\qquad
      \eta=\eta(\tau)=\nu L^{-5/2},\qquad
      \eta_{\max}=\nu\Delta^{-5/4}=\frac1{\lambda M R^{5/4}} .
$$
Here $R$ denotes a positive constant, distinct from the background variable of (D2). We consider $0\le\tau\le\tau_*-\Delta$.

**Estimate.** Fix an integer $s\ge3$. For every sufficiently large fixed $N$ depending on $s$, and all sufficiently large $R$ depending on $s,N$, the exact wave has a reconstruction as in (W2) satisfying
$$
 \begin{split}
 \sup_{|\operatorname{Im}X|\le h(\tau)}
 \left|\partial_X^k\left(U-\sum_{n=0}^{2N+1}\nu^n U_n\right)\right|
 &\le C_{s,N} L^{1-2k}\eta^{2N+2},\qquad 0\le k<s,\\
 h(\tau)&=y(\tau)-d(\tau),\qquad c\Delta\le d(\tau)\le2c\Delta
 \end{split}                                                       \tag{T1}
$$
for a fixed sufficiently small $c>0$. We also obtain on every horizontal line in this closed strip
$$
 \left\|\partial_X^k\left(U-\sum_{n=0}^{2N+1}\nu^n U_n\right)\right\|_{L^2(d\operatorname{Re} X)}
    \le C_{s,N} L^{2-2k}\eta^{2N+2},\qquad 0\le k\le s.          \tag{T1a}
$$
The constants can be taken uniformly when $\Delta$ is small and $R$ exceeds the stated threshold. For the physical observables $O^\epsilon=(u^\epsilon,j^\epsilon)$ with coefficients $O_j$ from (W7), this gives on the real axis and for their polynomial continuations to this strip
$$
 \left|\partial_X^k\left(O^\epsilon-\sum_{j=0}^N\epsilon^{2j}O_j\right)\right|
      \le C_{s,N} L^{1-2k}\eta^{2N+2},\qquad 0\le k\le s-2 .         \tag{T2}
$$
It is important that $R$ can depend on the requested order. We do not assert convergence of the series for fixed $R$.

## 1. Localization and coefficient norms

In place of the fixed weight of (E6) use $r=L^2$ and the norm
$$
       |f|_a^2=\sum_{\sigma=\pm1}
          \|\langle rD\rangle^a f(\cdot+i\sigma h)\|_2^2.
$$
This symbol will denote a norm at the current time. Constants in preliminary coefficient estimates can depend on $s,N$ unless otherwise stated. The scaled product estimate costs $C_a/L$ at $a>1/2$. For integer $a$ one can also multiply by any function with bounded scaled derivatives $(r\partial_X)^j$ through order $a$, with the cost bounded by the maximum of those suprema times $C_a$, directly by Leibniz's rule.

Write $p=2N+2$, $V=V_{p-1}(\nu)$ and
$$
          Q=L\eta^2+L^{3/2}\eta=\nu^2/L^4+\nu/L .
$$
Use for now any height with the deficits in (T1). The local length $\ell$ in (B1) satisfies $\ell^2\gtrsim L^2+|\operatorname{Re} X|$ on both lines near the terminal point. For every $a>1$,
$$
  \left(\int_{\mathbb R}
        \left(\frac{L}{\sqrt{L^2+|x|}}\right)^{2a}\,dx\right)^{1/2}
                      \le C_a L .
$$
This gains a full factor $L$ in the second of the following estimates for each fixed $j$.
$$
 \begin{split}
 \|(r\partial_X)^j(V-U_0)\|_\infty &\le C_{N,j} Q \qquad(j\ge0),\\
 \|(r\partial_X)^j(V-U_0)_\sigma\|_2 &\le C_{N,j} L Q\qquad(j\ge1).
 \end{split}                                                       \tag{T3}
$$
The first bound holds throughout the strip. Indeed the terms of positive even degree $2i$ are bounded locally by
$$
       C_{i,j} L\eta^{2i}(L/\ell)^{5i+2j-1},
$$
and those of odd degree $2i+1$ by $C_{i,j} L^{3/2}\eta^{2i+1}(L/\ell)^{5i+2j+1}$. For $j\ge1$ all exponents of $L/\ell$ exceed one. The regular region and the exponential tails give the same estimates by (B1). We never need the second inequality of (T3) for the undifferentiated first odd term.

Take $R$ large enough at the chosen fixed $N,s$ that $C_{N,j}Q\le L$ for the finitely many derivatives needed below. This is possible since $\eta\le\eta_{\max}$ and $L$ stays bounded. By (P2) and (T3) the scaled derivatives of positive order of $V$ and $K=SH(V)S^{-1}$ are bounded by $C_j L$ with constants independent of $N$. Their undifferentiated norms are bounded uniformly. Here $S$ is the metric of (W3), with $\|S'\|\lesssim \rho^{-1/2}\lesssim L^{-1}$ since $\rho\ge\Delta$. We further have
$$
   \int_{\mathbb R}|\xi|\,|\widehat {K_\sigma}(\xi)|\,d\xi\le C/L
                     \quad\text{independently of }N .             \tag{T4}
$$
For $K_0=SH(U_0)S^{-1}$ this is [the proof of (P4)](window.md) with $s=0$, keeping the bound $L^{-1}$ and using only $d\ge c\Delta$. For $K-K_0$ the two positive orders $j=1,2$ of the second bound of (T3) still hold. Indeed expand the difference as a smooth matrix coefficient times $V-U_0$. With a derivative on the difference use (T3). When all derivatives fall on the coefficient its scaled derivative is $O(L)$, and the undifferentiated difference has $L^2$ norm at most $C_N Q$ by boundedness on compact intervals and the tail estimates. Thus
$$
 \int |\xi|\,|\widehat{(K-K_0)_\sigma}(\xi)|\,d\xi
       \lesssim L^{-1}\|\langle rD\rangle\partial_X(K-K_0)_\sigma\|_2
       \lesssim C_N Q/L^2 .
$$
Enlarge $R$ once more to obtain (T4).

## 2. Boundary estimate without a reciprocal width loss

Let $\Pi$ be a symmetric finite Fourier cutoff as in (E6) and use the projected linearization at $V$,
$$
          E_\tau+\Pi\mathcal B'(V)E=\nu J E_{XX}+\Pi G .
$$
On each boundary let $P_\sigma$ be the Fourier projection on $\sigma\xi<0$. Put
$$
 f_{\sigma,j}=\binom{s}{j}^{1/2}r^j\partial_X^j S E_\sigma,\qquad
 \mathcal E=\sum_{\sigma,j}\|P_\sigma f_{\sigma,j}\|_2^2,\qquad
 \mathcal D=\sum_{\sigma,j}\||D|^{1/2}P_\sigma f_{\sigma,j}\|_2^2 ,
$$
with $0\le j\le s$. On each frequency the retained line has the larger exponential weight. Consequently $|E|_s^2\asymp\mathcal E$ and $|E|_{s+1/2}^2\asymp\mathcal E+r\mathcal D$. For $G=G_0+G_1$ we get
$$
 \begin{split}
 \tfrac12\mathcal E'
    &\le (-d'+C_N Q)\mathcal D+C_s L^{-1}\mathcal E\\
    &\quad + C_s\mathcal E^{1/2}|G_0|_s
                  + C_s |E|_{s+1/2}|G_1|_{s-1/2}.
 \end{split}                                                       \tag{T5}
$$
In this formula $C_s$ is independent of $N$ and the cutoff. The band projection drops in the pairing, $J$ is skew and $r'\le0$ makes the derivative of each weight $r^j$ nonpositive in the energy. The integer derivative commutators and zero-order terms cost $C_s\mathcal E/L$ exactly as in (E6), now using $r^{j-1}\|\partial_X^j K\|_\infty\lesssim_j1/L$ for $j\ge1$ and likewise for $V$ and the other analytic coefficients. The forcing bounds follow from the binomial identity and Cauchy–Schwarz.

For the principal term with $f=f_{\sigma,j}$ the contribution from $(1-P_\sigma) f$ is controlled by
$$
  \|P_\sigma K_\sigma\partial_X(1-P_\sigma) f\|_2\lesssim L^{-1}\|f\|_2.
$$
In the convolution, the outgoing and incoming frequencies $\xi,\xi'$ have opposite signs, so $|\xi'|\le|\xi-\xi'|$. Use (T4). On $P_\sigma f$ the identity $\partial_X=-i\sigma|D|$ is exact. Moving half the derivative past $K_\sigma$ costs $C\mathcal E/L$ by (T4) and the Fourier inequality in (W4). The pointwise Hermitian imaginary part of $K_\sigma$ has norm at most $-y'+C_N Q$ by (W3) and (T3). The moving-line term contributes $h'\mathcal D$ exactly. This proves (T5). In particular there is no term of size $\mathcal E/h$ when $h$ is much smaller than $L$.

## 3. Residual and bootstrap

For the residual of $V$ we have
$$
                    |R_{p-1}|_s\le C_{s,N} L\eta^p.              \tag{T6}
$$
Here is the power count including the last dispersive term. At the given time set
$$
    W(z)=V_{p-1}(zL^{5/2})-U_0 .
$$
On a small fixed disc $|z|\le b_{s,N}$ the proof of (T3) gives bounds $C_{s,N} |z|L$ for all needed scaled supremum norms, and $C_{s,N}|z|L^2$ for the positive scaled derivatives in $L^2$. Take the disc small enough to preserve the denominator. The expression
$$
 \mathcal B(U_0+W)-\mathcal B(U_0)-\mathcal B'(U_0)W
$$
has $|\cdot|_s$ norm at most $C_{s,N}L$. Indeed the first matrix difference, of scaled supremum size $O_{s,N}(L)$, multiplies $W_X$ of norm $O_{s,N}(1)$. The quadratic matrix remainder of size $O_{s,N}(L^2)$ multiplies $(U_0)_X$ of norm $O_s(1/L)$, by (P2) and the tails. Cauchy's estimate bounds the part of this analytic series at degrees $\ge p$ evaluated at $z=\eta$ by $C_{s,N} L\eta^p$ when $\eta_{\max}<b_{s,N}/2$. All lower degrees of the full residual cancel by (W5), and the linear transport and time derivative polynomials have degree below $p$. Here the scaling of the expansion variable is made **after** taking time derivatives at fixed dispersion parameter. The only omitted dispersive monomial is $\nu J\partial_X^2(\nu^{2N+1} U_{2N+1})$ up to sign. Its norm is bounded by
$$
                 C_{s,N}\nu L^{-4}\,L\, L^{3/2}\eta^{2N+1}
                    = C_{s,N} L\eta^p,
$$
using the localized odd-term bound for the positive scaled derivatives. This proves (T6).

Use the projected error equation from zero with $G_0=-R_{p-1}$ and $G_1$ the two nonlinear terms of (E9) around $V$. Put $B=L^2\eta^p$. Under a bootstrap $|E|_s\le A B$, the nonlinear estimate as in (E9) gives
$$
            |G_1|_{s-1/2}\le C_s L^{-3}|E|_s |E|_{s+1/2}.
$$
Indeed the algebra constant is $O_s(1/L)$, a derivative costs $1/r$ between adjacent indices, and $V_X$ costs $O_s(1/L)$ as a multiplier at index $s$. Inverting the rational denominator is justified since $|E|_s/L\le A L\eta_{\max}^p$ can be made small by enlarging $R$ after $A$ is chosen. The last term of (T5) now costs at most
$$
                 C_s A \eta^p(\mathcal E/L+L\mathcal D).
$$
Choose the deficit using sufficiently large constants in
$$
 d(0)=c\Delta,\qquad
 d'=C_N Q+C_s A L\eta^p+c_2\Delta,\qquad c_2=c/(2+2\tau_*).
$$
It is admissible. In fact
$$
 \int Q\,d\tau\lesssim \nu\log(1/\Delta)+\nu^2\Delta^{-3/2}
      \lesssim \Delta\big(\eta_{\max}\Delta^{1/4}\log(1/\Delta)+\eta_{\max}^2\big),
 \qquad
 \int L\eta^p\,d\tau\lesssim_p\Delta\eta_{\max}^p .
$$
For the second integral use $\rho=\sqrt\Delta\,v$ and $5p/2>2$. Thus the first two terms of $d'$ together cost at most $c\Delta/2$ for large $R$. These estimates are uniform over all deficit functions in the allowed range.

Taking $A\eta_{\max}^p$ sufficiently small leaves
$$
              (\sqrt{\mathcal E})'
                 \le C_s L^{-1}\sqrt{\mathcal E}+C_{s,N} L\eta^p
$$
in the usual integrated sense, regularizing the square root at zero. From an earlier gap $u\ge\rho$ to the present gap $\rho$ the Gronwall factor is at most $(2L(u)/L(\rho))^{C_s}$, since $\int du/L(u)=\operatorname{arsinh}(u/\sqrt\Delta)$. Fix $N$ so large that $5p/2>C_s+2$. Then
$$
 \int_{\rho}^{\tau_*}
       (2L(u)/L(\rho))^{C_s} L(u)\big(\nu L(u)^{-5/2}\big)^p du
            \lesssim_{s,p} L(\rho)^2\eta(\rho)^p .
$$
Indeed $L(u)\asymp u+\sqrt\Delta$. We have proved $|E|_s\le C_{s,N}B$ with a constant independent of $A$ and $R$ under the stated smallness conditions. Choose $A$ greater than twice that constant, then choose $R$ sufficiently large. This strictly improves the bootstrap. Passage to the exact solution at fixed $\epsilon,R$ follows as in §3 of [wave.md](wave.md). Each Fourier weight on an intermediate line is bounded by the larger boundary weight, so Plancherel gives (T1a). Fourier inversion with Cauchy–Schwarz costs at most $C_s L^{-1-2k}$ for $k<s$ in the scaled norm, also on the boundary, proving (T1).

Finally apply (W7). Each scaled derivative through order $s-2$ costs a bounded factor on $V$ and $U$, and $\nu/r=L^{1/2}\eta$ in the differentiated current term. Thus replacing $U$ by $V$ costs at most $C_{s,N}L\eta^p$ for every such scaled derivative. Terms of order $\nu^{2j}$ in the polynomial observable on $V$, $j\ge1$, have scaled size $O_{s,N}(L\eta^{2j})$ including the powers of $\nu$, by the same parity count as in (E11). Dropping terms of degree at least $p$ gives (T2).
