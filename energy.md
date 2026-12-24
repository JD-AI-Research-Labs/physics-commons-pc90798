# Stability of the truncated series for every fixed exponent below 4/5

This step uses the coefficient bounds [in (B1)](amplitude.md) as input. We keep the variables of [wave.md](wave.md), put $\rho=\tau_*-\tau$ and take
$$
      0<\alpha<4/5,\qquad \Delta=c_1\epsilon^\alpha,\qquad
      0\le\tau\le\tau_*-\Delta,\qquad L=(\rho^2+\Delta)^{1/2},
$$
where $c_1>0$ is fixed. Here $L$ is a length parameter and $H$ continues to denote the matrix in (W2). For any fixed integer $s\ge0$ and $B>0$, for all sufficiently large **fixed** $N$, the exact wave on this interval admits a reconstruction by (W2) with
$$
      \sup_\tau\|U-V_N(\nu)\|_{H^s(\mathbb R)}=O_{s,B,N}(\epsilon^B),
     \qquad V_N(z)=\sum_{n=0}^N z^n U_n,\qquad
          \nu=\epsilon/(\lambda M).                               \tag{E1}
$$
This is an existence assertion for the phase and amplitude. It suffices for the unique physical observables. The last section gives the corresponding error after any prescribed, possibly much lower, order of truncation.

## 1. Input bounds and choice of width

Choose a small fixed $c>0$ and consider heights $h=y-d$ with $c\Delta\le d\le2c\Delta$, where $y$ is given by [the strip estimate](strip.md). Then $h\gtrsim\rho$ for sufficiently small $c$. The hypotheses we use on these closed strips are
$$
 \begin{split}
 |\partial_X^k U_{2j}|&\lesssim_{j,k} L^{1-5j-2k} \qquad(j\ge1),\\
 |\partial_X^k U_{2j+1}|&\lesssim_{j,k} L^{-1-5j-2k} \qquad(j\ge0)
 \end{split}                                                       \tag{E2}
$$
and uniform exponential decay in the two spatial tails at each fixed order. The background $U_0$ is bounded with $|\partial_X^k U_0|\lesssim_k L^{1-2k}$ for $k\ge1$ by [window.md, (P2)](window.md), whose proof uses only a lower bound $c\Delta$ on the deficit. Recall $L^2\ge\Delta$.

Write $V=V_N(\nu)$ and
$$
       \zeta=|\nu|/L+\nu^2/L^4,\qquad
       \eta=|\nu|\Delta^{-5/4}=o(1).
$$
Successive terms of either parity in the bounds (E2) after multiplication by the corresponding powers of $\nu$ gain a factor $\nu^2/L^5\le\eta^2$. Thus
$$
 \|\partial_X^k(V-U_0)\|_\infty\le C_{N,k}\zeta L^{-2k},\qquad
 \int_0^{\tau_*-\Delta}\zeta\,d\tau
     \lesssim |\nu|\log(1/\Delta)+\nu^2\Delta^{-3/2}=o(\Delta).
                                                                    \tag{E3}
$$
Two more useful facts are $\sup_\tau\zeta=o(1)$ and
$$
         \sup_\tau\rho\zeta/L^2
             \lesssim |\nu|\Delta^{-1}+\nu^2\Delta^{-5/2}=o(1).
                                                                    \tag{E4}
$$
The strict upper bound on $\alpha$ enters here and in the small parameter $\eta$.

Keep the metric $S$ of (W3) chosen at $iy$. For $K=SH(V)S^{-1}$ the Hermitian matrix $A=(K-K^*)/(2i)$ satisfies
$$
                  \|A\|\le -y'+C_N\zeta
$$
pointwise by (W3) and (E3), since the denominator remains uniformly invertible. This holds for every allowed height. Take
$$
        d(0)=c\Delta,\qquad
        d'=C_N\zeta+c_2\Delta,\qquad c_2=c/(2+2\tau_*).
$$
Equation (E3) ensures that $d$ stays in the indicated interval for small enough $\epsilon$ at fixed $N$. Also $|h'|$ is bounded independently of $N$ once $\epsilon$ is sufficiently small depending on $N$.

For any fixed finite number of derivatives, we have
$$
 \|V\|_\infty+\|K\|_\infty\lesssim1,\qquad
 \Delta^{k-1}\big(\|\partial_X^k V\|_\infty+
                  \|\partial_X^k K\|_\infty\big)\le C_k/\rho,
                          \qquad k\ge1.                            \tag{E5}
$$
Indeed, the second left side for $V$ is bounded by $C_k/L+C_{N,k}\zeta/L^2$. Use (E4) before applying the chain rule, which costs only fixed constants since $\Delta/\rho\le1$. The same bounds hold for smooth analytic coefficient functions evaluated on $V$ on a common regular neighborhood. In particular the constants $C_k$ in (E5) can be taken **independent of truncation order** at the expense of decreasing the allowed $\epsilon$ for each fixed $N$. The metric and its inverse are uniformly bounded, with time derivative $O(\rho^{-1/2})$ by (S3).

## 2. A linear estimate with growth independent of truncation order

Let $E$ be supported in a finite Fourier band with cutoff projection $\Pi$ and solve
$$
       E_\tau+\Pi\mathcal B'(V)E=\nu J E_{XX}+\Pi G ,
                \qquad\mathcal B(U)=H(U)U_X .
$$
For integer $s\ge3$ use the scaled strip norms $|\cdot|_s$ of [window.md](window.md), defined by the multiplier $\langle\Delta D\rangle^s$ on both lines $X+i\sigma h$, $\sigma=\pm1$. Take
$$
 f_{\sigma,k}=\binom{s}{k}^{1/2}\Delta^k\partial_X^k S E_\sigma,
 \quad 0\le k\le s,\qquad
 \mathcal E=\sum_{\sigma,k}\|f_{\sigma,k}\|_2^2,\quad
 \mathcal D=\sum_{\sigma,k}\||D|^{1/2}f_{\sigma,k}\|_2^2 .
$$
Then $|E|_s^2\asymp\mathcal E$, $|E|_{s+1/2}^2\asymp\mathcal E+\Delta\mathcal D$, and we claim
$$
 \tfrac12\mathcal E'
    \le -c_2\Delta\mathcal D+C_s\rho^{-1}\mathcal E
                         + C_s |E|_{s+1/2}|G|_{s-1/2}.             \tag{E6}
$$
The constant $C_s$ is independent of $N$, $\epsilon$ and the cutoff under the convention in (E5).

The projection drops in the pairing, $J$ is still skew, and the forcing estimate follows by the binomial identity and Cauchy–Schwarz. Commuting $k$ derivatives with transport costs at most $C_s\mathcal E/\rho$ by (E5), since a term with $l\ge1$ derivatives on $K$ needs only $\Delta^{l-1}\|\partial_X^l K\|_\infty$. The zero-order term $H'(V)[E]V_X$ costs the same by Leibniz's rule. We give the remaining half-derivative estimate explicitly to avoid any growth of the constants with $N$.

For $f=f_{\sigma,k}$ split $K_\sigma$ into its Hermitian part and $i A_\sigma$, where $A_\sigma$ denotes the numerical Hermitian imaginary part on that line. The Hermitian part in $-K_\sigma f_X$ costs at most $C\mathcal E/\rho$ by integration by parts. In the other part and the moving-line term replace $f_X$ by $-i\sigma |D| f$ as in (W4), at cost $C\mathcal E/h$ after summation. The leading pairing is now with $h'|D| f-\sigma A_\sigma|D| f$.

For a Hermitian matrix function $A$,
$$
  |\operatorname{Re}\langle f,A |D| f\rangle|
 \le \|A\|_\infty\||D|^{1/2} f\|_2^2+
                 \tfrac12\||D| A\|_\infty\|f\|_2^2.                \tag{E7}
$$
Indeed the real pairing equals
$$
 \frac1{4\pi}\iint
 \frac{(f(x)-f(y))^*(A(x)+A(y))(f(x)-f(y))}{(x-y)^2}\,dx\,dy
     +\frac12\int f^*((|D| A)f)\,dx .
$$
This follows by symmetrizing the principal-value formula for $|D|$ with kernel $(f(x)-f(y))/(\pi(x-y)^2)$, equivalently by the Fourier identity $\int_{\mathbb R}(1-\cos t)t^{-2}dt=\pi$. Apply it first on smooth tests and then by density. The first term has exactly the required constant one.

On our lines $\||D| A_\sigma\|_\infty\lesssim1/\rho$. It suffices to check this for $K_\sigma$ since $|D|$ commutes with adjoints. The difference $|D|K_\sigma-i\sigma\partial_X K_\sigma$ is obtained from the real-axis $K$ by the multiplier $2|\xi|\mathbf1_{\sigma\xi>0} e^{-h|\xi|}$. Its convolution kernel is $1/(\pi(h-i\sigma x)^2)$, of $L^1$ norm $1/h$. Use (E5) and $h\gtrsim\rho$. Thus (E7) and the metric estimate bound the leading coefficient by $h'-y'+C_N\zeta=-c_2\Delta$. This proves (E6).

## 3. Residual and nonlinear closure

The residual $R_N=\partial_\tau V+\mathcal B(V)-\nu J V_{XX}$ satisfies
$$
                      |R_N|_s\le C_{s,N}\Delta^{-2}\eta^{N+1}.
                                                                    \tag{E8}
$$
To see this consider complex $z$ on $|z|\le\Delta^{5/4}$. By (E2), $V_N(z)-U_0$ there is $O_N(\sqrt\Delta)$, also after each fixed scaled derivative $(\Delta\partial_X)^k$. For example, the positive even terms are bounded by $C_{N,k}\Delta^{5j/2} L^{1-5j}\le C_{N,k}\sqrt\Delta$, and the odd terms by $C_{N,k}\Delta^{3/4}$. The denominator remains invertible. The uniform tail bounds thus give $\mathcal B(V_N(z))-zJ\partial_X^2 V_N(z)$ norm at most $C_{s,N}\Delta^{-2}$ in $|\cdot|_s$. In the residual all coefficients through $N$ cancel by (W5), and the time derivative is a polynomial of degree at most $N$. Cauchy's estimate for the remaining series therefore proves (E8).

Use the projected equation above with zero initial error and
$$
 G=-R_N-(H(V+E)-H(V))E_X
             -(H(V+E)-H(V)-H'(V)[E])V_X .
$$
While $|E|_s\le\Delta^2$ we have
$$
 |G|_{s-1/2}\le |R_N|_s+C_s\Delta^{-3/2}|E|_s |E|_{s+1/2}.          \tag{E9}
$$
Indeed in the scaled $s$ norm the first matrix difference is bounded by $C_s |E|_s$, the second by $C_s\Delta^{-1/2}|E|_s^2$. Use the rational expansion around $V$, with its coefficient functions bounded multipliers by (E5) and the scaled algebra constant $C_s\Delta^{-1/2}$. The smallness also ensures analytic invertibility on the inner lines. Multiplication by $V_X$ costs $C_s/\rho$ at index $s$ by (E5) through $s+1$. For the transport term use the scaled product estimate at $s-1/2$ and $|E_X|_{s-1/2}\le\Delta^{-1}|E|_{s+1/2}$. These facts give (E9).

In (E6) the nonlinear contribution now costs at most $C_s\sqrt\Delta(\mathcal E+\Delta\mathcal D)$. Absorb the derivative term and use Young's inequality for the residual to get
$$
          \mathcal E'\le C_s\rho^{-1}\mathcal E+
                    C_{s,N}\Delta^{-4}\eta^{2N+2}.
$$
Hence for some $a_s$ **independent of $N$**,
$$
              \sup_\tau |E|_s\le C_{s,N}\Delta^{-a_s}\eta^{N+1}
                                                                    \tag{E10}
$$
by integration of $\rho^{-1}$. Since $\eta$ is a fixed multiple of $\epsilon^{1-5\alpha/4}$, we can take $N$ large enough to improve the bootstrap strictly and achieve any prescribed power even after the $\Delta^{-s}$ loss to the ordinary real-axis $H^s$ norm. For smaller target indices use $s\ge3$. At fixed $\epsilon$ the band equations, continuation, passage to a subsequence and exact reconstruction are justified exactly as in §3 of [wave.md](wave.md), with positive minimum width. This gives (E1).

## 4. Consequence for the observables

Write $O^\epsilon=(u^\epsilon,j^\epsilon)$, with coefficients $O_j$ of $\epsilon^{2j}$ from (W7). For fixed integers $l,k\ge0$ the conclusion above implies
$$
 \sup_{\substack{0\le\tau\le\tau_*-\Delta\\X\in\mathbb R}}
 \left|\partial_X^k\left(O^\epsilon-\sum_{j=0}^{l}\epsilon^{2j}O_j\right)\right|
           \le C_{l,k}\epsilon^{2l+2}
                         \Delta^{(1-5(l+1))/2-k}.                   \tag{E11}
$$
Here $X$ denotes the scaled real position. In fact (E1) permits using (W7) on $V_N$ with arbitrarily small error in the required derivatives, by Sobolev embedding with extra indices, since the finite polynomial factors grow at most as fixed powers of $\Delta^{-1}$ for those derivatives. Choose $N\ge2l+2$ sufficiently large. Coefficients through order $2l$ agree by construction. The remaining even terms of order $2j$ in that polynomial, after $k$ derivatives, have coefficients bounded by $C_{N,k}\Delta^{(1-5j)/2-k}$. Each positive even factor gives $\Delta^{(1-5i)/2}$ at degree $2i$ before differentiation. Each odd factor gives $\Delta^{(-1-5i)/2}$ at degree $2i+1$. Thus two odd factors improve the exponent by one relative to a single even factor at the same total degree. One odd factor with the explicit $\nu$ and the extra derivative in (W7) improves it by one half. Background factors are bounded and each derivative costs at most $\Delta^{-1}$. This proves the coefficient bound, and summing the finitely many terms with ratio parameter $\eta^2$ proves (E11).

Under (B1) one can also replace $\Delta$ by the actual gap $\rho$ on the right of (E11) for a bound at each time. Indeed on the real axis the length $\ell$ of (B1) is at least a constant times $\sqrt\rho$ near the terminal point, since $y\gtrsim\rho$. Thus the same coefficient estimate holds with $\rho$ there and elsewhere by regularity. Derivatives of the background on the real axis cost at most $C_k\rho^{-k}$ by Cauchy's estimate on the strip. Take the reconstruction error smaller than $\epsilon^{2l+2}$ before applying the same finite sum argument. No estimate here includes the time $\tau_*$ itself.
