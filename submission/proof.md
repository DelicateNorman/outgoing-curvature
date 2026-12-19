# Outgoing bounds without bounded curvature

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Review addendum for PC-7051

The new scope paragraph in [#2525, revised proof](https://github.com/bochencs/pc7051-hyperbolic-trapping-spectral-gap-counterexample/blob/4db5676d7ad5d7d449008f6ef2bba8cd6a4d2478/PROOF.md) proposes alternative restrictions on the ends. We recommend deleting “or equivalently”. Here is a separation for the usual outgoing norm bounds.

**Theorem.** There is a smooth complete nontrapping plane metric $g$ of unbounded Gaussian curvature at infinity with the following properties. Put $P=-h^2\Delta_g$. For absolute $c,C,h_0>0$, $R\ge1$, $0<h<h_0$, every cutoff $|\chi|\le1$ supported in $|x|\le R$ has
$$
               \|\chi(P-z)^{-1}\chi\|_{L^2_g\to L^2_g}
                         \le C R/h,\qquad
    1\le\Re z\le2,\quad |\Im z|\le c h/R , \tag{1}
$$
by holomorphic continuation from above. We give a differential realization by radial distortion. In particular every fixed compact cutoff has a nontrapping estimate in a strip of width proportional to $h$; the strip constant here depends on the support. On the real axis the outgoing kernel also satisfies
$$
  \|\langle x\rangle^{-a}(P-E-i0)^{-1}\langle x\rangle^{-a}\|
                   \le C_a/h,\qquad a>1,\quad 1\le E\le2 . \tag{2}
$$
Thus even a nontrapping model for an end with these estimates need not have bounded curvature. This comparison is not a counterexample to a resonance gap. There is no trapped core in our example.

# The metric

On the plane with polar coordinates $r,\varphi$, use
$$
 \begin{aligned}
 g&=m(dx_1^2+dx_2^2),\\
 m&=1+\sum_{n=20}^{\infty}
       e^{-r-n^2/r}\cos(k_n\varphi),\qquad
 k_n=\lceil e^{3n/2}\rceil.
 \end{aligned} \tag{3}
$$
Set $m(0)=1$. On any compact annulus all derivatives converge by the Gaussian in $n$. At zero each fixed derivative of $m-1$ tends to zero faster than every power: the terms for $0<r\le1$ are bounded by a fixed polynomial in $n,r^{-1}$ times $C e^{C n-n^2/r}$. This also works for Cartesian derivatives by the polar formulas.

For complex radial argument $\rho=r(1+w)$, $|w|\le1/10$, keep the angle real. The absolute exponential factor is at most
$$
          e^{-0.9(r+n^2/r)}\le e^{-1.8n}.
$$
Indeed $\Re(1+w)^{-1}\ge 1/1.1$. This gives holomorphy in $w$ with values in bounded functions and uniform convergence of one angular derivative as well. The perturbation tends uniformly to zero at infinity by dominated convergence. For $|w|\le1/20$ the series bound and Cauchy's estimate yield
$$
  |m(\rho,\varphi)-1|+
  |\partial_w m(r(1+w),\varphi)|<10^{-6}. \tag{4}
$$
In particular $m$ is positive on real space and the metric is complete. In two dimensions the resolvent equation in Euclidean measure uses only
$$
                 -h^2\Delta-zm .
$$
No angular differentiation of $m$ is needed in the distorted equation.

# Curvature and escape

The Gaussian curvature is
$$
                     K=-\frac1{2m}\Delta\log m.
$$
At $\varphi=0$ the first angular derivative vanishes. All second angular derivatives of the summands have the same negative sign there. At $r=n$ the $n$-th alone contributes at least
$$
                 k_n^2e^{-2n}\ge e^n
$$
to $-m_{\varphi\varphi}$. The radial part of $\Delta\log m$ is bounded by $C/r^2$ by the radial Cauchy estimates on p. 2, also at these points. Hence $K(n,0)\to+\infty$. This violates even the curvature part of bounded geometry.

For $p=|\xi|^2/m$ and $G=x\cdot\xi$ the Hamilton derivative satisfies
$$
                H_pG=p(2+r\partial_r m/m)>p
$$
on positive levels, by (4). The flow there is complete by completeness of $g$, and $|\xi|$ is uniformly bounded on each level. Linear growth of $G$ in forward time and linear decrease backwards imply escape in both directions. At a tangency to a large circle, $H_pr=2G/(rm)$, so the tangency is strictly convex towards infinity.

This illustrates why angular regularity matters for interpreting a geometric restriction: the dilation estimate tests a first radial derivative. In contrast the curvature sees a second angular derivative with a factor $r^{-2}$, too small a penalty to compensate for $k_n^2$. A purely radial series with holomorphy and uniform bounds on the same relative disks at infinity would have bounded curvature there by Cauchy's estimate.

# Radial distortion

Fix a smooth nondecreasing $\eta_0$ on $[0,\infty)$ equal to zero up to 1 and one from 2 on; put $\eta=\eta_0(r/R)$. Use the map
$$
       F_t(x)=(1+t\eta)x,\qquad |t|<t_0 .
$$
For small real $t$ this is a diffeomorphism with tangential and radial derivatives $a=1+t\eta$ and $b=1+t(\eta+r\eta')$. Use the unitary transform on Euclidean $L^2$ given by composing with $F_t$ and multiplying by $J^{1/2}$, $J=ab$. Conjugating $-h^2\Delta-zm$ and continuing the coefficients in $t$ gives
$$
 L_t(z)=-h^2\operatorname{div}(G_t\nabla)
                +h^2 V_t-z m_t ,
$$
where $G_t$ has eigenvalues $a^{-2}, b^{-2}$ in the indicated order, $m_t=m(r(1+t\eta),\varphi)$, and
$$
   V_t=-J^{-1/2}\operatorname{div}(JG_t\nabla J^{-1/2}).
$$
Indeed the unexpanded differential part applies $-J^{-1/2}\operatorname{div}(JG_t\nabla)$ to $J^{-1/2}u$. The square roots are chosen at one.

Take $t_0$ sufficiently small, independent of $R$. Then
$$
 \begin{aligned}
 |G_t-I|+R|\nabla G_t|+R^2|V_t|&\le C |t|,\\
 |m_t-m|&\le 10^{-6}|t|\eta .
 \end{aligned} \tag{5}
$$
The coefficient derivatives in the first line are supported in the transition annulus; there all scaled derivatives are bounded by the fixed profile. In particular this is a holomorphic family $H^2\to L^2$ at fixed $h$ even though the angular curvature grows.

# Inversion and continuation

Write $\|u\|_j=\|u\|_{H_h^j}$ using Fourier weights $\langle h\xi\rangle^j$, and $\|\cdot\|$ for Euclidean $L^2$. For $|z|\le4$ and $0<h\le1$,
$$
 \begin{aligned}
  \|(L_t(z)-L_0(z))u\|&\le C|t|\,\|u\|_2,\\
  \|u\|_2&\le C\left(\|L_t(z)u\|+\|u\|\right).
 \end{aligned} \tag{6}
$$
The first follows from (5), the second by perturbing $-h^2\Delta+1$ and absorbing the first bound. The adjoint has domain $H^2$ and equals $L_{\bar t}(\bar z)$: indeed the differential part plus one, and its formal adjoint, are both invertible $H^2\to L^2$ by this small perturbation, and the remaining multiplication is bounded.

We will prove an estimate with $t=is$, $s>0$, for $1\le E=\Re z\le2$:
$$
     \|u\|_1\le (C/s)\|L_{is}(z)u\|,\qquad
       0<s\le\alpha h/R,\quad |\Im z|\le\beta s . \tag{7}
$$
The same estimate for the adjoint follows by complex conjugation. Together with (6) this gives closed and dense range, hence an inverse. Equality of this inverse inside $r\le R$ with the outgoing continuation, with the source factor $m$ restored, is checked on p. 9.

Constants in these estimates can depend on the profiles but not on $R,h,s$. Select $\beta\le1$ and $\alpha\le1$ sufficiently small below.

# Exterior absorption

Let $X=\|u\|_1$, $Y=\|L_{is}(z)u\|$, $v=\Im z$ and set
$$
       K_1=\int\eta |h\nabla u|^2,\qquad M_1=\int\eta |u|^2 .
$$
For $d=\eta$ or $\eta+r\eta'$,
$$
  -\Im(1+isd)^{-2}=\frac{2sd}{(1+s^2d^2)^2}\ge s\eta
$$
after decreasing $t_0$. Thus the negative imaginary part of the pairing with $u$ gives
$$
 s K_1\le XY+3\cdot10^{-6}s M_1+
       C s h^2 R^{-2}X^2+2|v|X^2. \tag{8}
$$
Here the actual energy multiplication in the negative imaginary part is $+\Im(zm_{is})$, so $v\ge0$ can only help through $v\Re m_{is}$. No sign of the small radial change of $m$ was presumed.

For mass, take the real part after pairing with $\eta u$. The gradient term with derivative on $\eta$ costs $ChX^2/R$, the real principal form is bounded above by $2K_1$, and $\Re(zm_{is})\ge1/2$. This gives
$$
            M_1\le4K_1+2XY+C(h/R)X^2 .
$$
Divide (8) by $s$ and absorb using this inequality:
$$
  K_1+M_1\le C_1\left(s^{-1}XY+
                       (\beta+h/R)X^2\right). \tag{9}
$$
All integrations by parts can first be taken on smooth compact data and then passed by $H^2$ density. The mass estimate uses the same weight as the gradient estimate on the entire transition annulus; no lower bound on $\eta$ there is needed.

# The real multiplier in the core

Take a smooth radial $0\le\zeta\le1$, equal to one for $r\le2R$ and zero for $r\ge3R$, scaled from a fixed profile. Put
$$
         a_*=\zeta x,\qquad
 b_*=\tfrac12(\operatorname{div}a_*-\zeta),\qquad
                   M=a_*\cdot\nabla+b_* .
$$
Then $\|Mu\|\le C R X/h$. For $L_0(E)=-h^2\Delta-Em$, integration by parts gives
$$
 \begin{aligned}
 2\Re\int (L_0(E)u)\overline{Mu}
   ={}&\int h^2(2D a_*-\zeta I)
                       \nabla u\cdot\overline{\nabla u}\\
    &+\int \big[E(\zeta m+a_*\cdot\nabla m)
                              -h^2\Delta b_*\big] |u|^2 .
 \end{aligned} \tag{10}
$$
Here $D a_*$ is symmetric. For the Laplacian, differentiation of the vector field gives $2D a_*$, the transport of $|\nabla u|^2$ gives $-\operatorname{div}a_*$, and the scalar contributes $2b_*$ and $-\Delta b_*$. For the potential the transport contributes $E\operatorname{div}(m a_*)$ before the scalar subtraction.

Inside $2R$ the gradient matrix is the identity, $b_*=1/2$ and $m+r m_r\ge1/2$. In the transition all coefficients in (10) are bounded uniformly by scaling and (4). Because $\eta=1$ for $r\ge2R$, (10) yields
$$
           X^2\le C_2\left((R/h)X\|L_0(E)u\|+K_1+M_1\right).
$$
The energy multiplier uses only the radial derivative of $m$, including in the transition.

# The two scales

By (6), $|v|\le\beta s$ and boundedness of $m$,
$$
            \|L_0(E)u\|\le C_3(Y+sX).
$$
Combine pp. 6 and 7. There is a fixed $C_4$ independent of $\alpha,\beta\le1$, $R\ge1$ and the small parameters such that
$$
 X^2\le C_4\left((R/h+s^{-1})XY+
             (sR/h+\beta+h/R)X^2\right).
$$
Take $\alpha,\beta,h_0$ with $C_4(\alpha+\beta+h_0)<1/2$ and $\alpha h_0<t_0$. Absorption gives (7) because $sR/h\le\alpha\le1$. In particular we can use the distortion $s=\alpha h/R$.

### Why the two estimates fit

The exterior imaginary part controls only $s$ times a weighted energy. We therefore needed the term arising from the imaginary part of the distorted index to be small even **after** division by $s$, including where $\eta$ first becomes positive. This is the reason for the factor $\eta$ in (5). In the core estimate the distortion error, after multiplying by $R/h$, is small precisely with our choice of scale. A fixed distortion angle in that particular estimate would not work as $h$ decreases.

The same proof rules out inferring a curvature bound merely from the outgoing cutoff estimate: the high angular frequencies enter neither estimate once (4) is known. The bounds concern the outgoing resolvent itself; they do not assert general propagation-of-singularities statements for metrics with uncontrolled derivatives at infinity.

# Which inverse is being estimated?

For $t=is$, $0<s<t_0$, write $H=-h^2\Delta$, $d=(1+is)^{-2}$. We may decrease $t_0$ uniformly. On $\Re z>0,\ \Im z>-s\Re z$ the multiplier $dH-z$ is invertible since its ray is strictly below this region. Write
$$
           L_{is}(z)=dH-z+B_s-z(m_{is}-1),
$$
where $B_s$ is a differential operator of order at most two supported in $r\le2R$, of $H_h^2\to L^2$ norm at most $C s$. Right-multiply by $(dH-z)^{-1}$. The result differs from
$$
                      I+B_s(dH+1)^{-1}
$$
by a compact operator for each fixed $h$. Indeed the difference in the two free inverses gains four derivatives by the resolvent identity, and the index perturbation $m_{is}-1$ vanishes at infinity. Use local Rellich compactness in both cases. The displayed operator is invertible by smallness. Thus the family has index zero and is holomorphic Fredholm.

At $z$ near $3/2+i$, for all sufficiently small complex $t$, invertibility follows by Neumann perturbation of $L_0(z)$ via (6): the physical selfadjoint bound controls $\|u\|$, then (6) controls $\|u\|_2$. For real $t$ the change of variables is the identity on the cutoff, so
$$
              \chi(P-z)^{-1}\chi=\chi L_t(z)^{-1}m\chi .
$$
Analyticity in $t$ gives this at $is$ there. The analytic Fredholm theorem and uniqueness continue the cutoff identity in $z$, starting in the upper half-plane. Now (7) at $s=\alpha h/R$ proves (1) with $c=\alpha\beta$ (take $\beta<1/2$); the volume norms are equivalent. We do not need an assertion about visibility of possible poles elsewhere.

# The real-axis estimate

For fixed $h$ and real $E$ the continued cutoffs agree on overlaps by the identity on the physical half-plane. Partition into the unit ball and shells $2^{j-1}<|x|\le 2^j$ for $j\ge1$. Let $Q_j$ be the corresponding projections, counting the ball as $j=0$. Use (1) with cutoff the larger ball on each block to obtain
$$
          \|Q_j(P-E-i0)^{-1}Q_k\|\le C2^{\max(j,k)}/h.
$$
The characteristic functions may also be inserted on the two sides of a smooth cutoff with twice this radius. Therefore the outgoing kernel on compactly supported inputs and outputs extends with weights as in (2), since
$$
   \sum_{j,k\ge0}2^{-a(j+k)}2^{\max(j,k)}
     \le 2\sum_{j\ge0}2^{-(a-1)j}
                           \sum_{k=0}^j 2^{-ak}<\infty.
$$
In fact this is a norm limit from above. At height $v>0$ above $E$, in a block of radius $R$ use (1) if $v\le ch/R$ and the physical bound $1/v$ otherwise. This gives the same summable majorant, while each fixed block converges in norm.

### Quantifiers

This proves a global weighted outgoing norm estimate and a proportional-width holomorphic bound for each fixed cutoff. It does not give a common strip constant independent of the cutoff radius by (1). We make no assertion of optimality at weight exponent one. The estimates apply to one explicit model with no trapping, as appropriate when testing an assumption about an end in isolation.

# Attaching the end to a trapped core

For context the same end can occur with a nonempty hyperbolic trapped set. This observation does **not** transfer (1) to the full trapped operator.

On $\mathbb R_y\times S^1$ start with $dy^2+f(y)^2d\varphi^2$, $f$ even, equal to $\sqrt{1+y^2}$ for $0\le y\le4$ and $y$ for $y\ge8$. Interpolate by
$$
          y+\lambda(y)(\sqrt{1+y^2}-y)
$$
on the positive transition, with smooth cutoff from one to zero of derivative bounded by one in absolute value. The derivative of $f$ is positive there: the loss is at most $1/(2y)$ from the cutoff derivative, against a convex combination of $1$ and $y/\sqrt{1+y^2}$.

On the positive Euclidean end multiply the metric by $1+\nu(y)(m(y,\varphi)-1)$, where $\nu$ rises smoothly from zero to one between 9 and 11, $|\nu'|\le2$. By (4), $H_pG>p$ still holds there. On the negative Euclidean end use the free metric. The excursions outside $|y|\le9$ cannot belong to a both-time trapped orbit: an outward or tangent ray escapes forwards, an inward one backwards by the dilation inequality with outward radius.

In the remaining rotationally symmetric part, at energy $E>0$ the conserved angular momentum $\ell$ gives $\xi_y^2=E-\ell^2/f^2$. On either side $\dot\xi_y=2\ell^2 f'/f^3$ points outward for $\ell\ne0$, so off the waist one time direction escapes (also for $\ell=0$). The two waist orbits at $\ell=\pm\sqrt E$ exhaust trapping. On the energy tangent space $\delta\ell=0$ there, and $\delta\ddot y=4E\,\delta y$ with constant angular variation. Thus the transverse exponents are $\pm2\sqrt E$.

# Continuation on the attached surface

Use the rotational metric $g_0$ before multiplication as background and denote the positive multiplier on p. 11 by $m_*$. Conformality gives the equation $(-h^2\Delta_{g_0}-z m_*)u=m_* f_{\rm in}$. Use p. 4 separately on both Euclidean ends, starting beyond $R>12$ containing the desired cutoff support, and the identity in between. On the negative end the multiplier is one. The interior interpolation is never evaluated at complex points.

For clarity let $H_0=-h^2\Delta_{g_0}$, and $H_s$ be its differential distortion with $t=is$. We take domain $H^2$ for this smooth metric with exact Euclidean ends. At fixed $h$, $H_s+1$ is invertible for small $s$ by perturbation; the needed uniform $H_h^2$ bound on the ends for $(H_0+1)^{-1}$ follows by a Euclidean cutoff, the energy estimate and the free Fourier estimate. The same argument gives inversion near $3/2+i$ as on p. 9.

For $d=(1+is)^{-2}$ we have $H_s=dH_0$ outside a compact set. Right-multiply $H_s-z(m_*)_{is}$ by $(H_s+1)^{-1}$. The result differs by a compact operator from
$$
                  I-(z+1)(dH_0+1)^{-1}.
$$
Indeed the multiplier difference from one decays, and the resolvent difference factors through the compactly supported differential term $H_s-dH_0$ of order two between the inverses. The left inverse applied to sources restricted to a compact set is compact by adjoint local elliptic regularity and Rellich. The displayed operator is invertible off the rotated ray by the spectral theorem. This supplies the same Fredholm argument and meromorphic cutoff continuation as on p. 9. No resonance distribution on the attached surface follows from this step.

# Reading the scope correction

In [Bo Chen's #2525](https://github.com/OpenRSI-Foundation/physics-commons/issues/2525), the high radial potential plateaux on the second end result from unbounded curvature and support escaping quasimodes. Our [review #2531](https://github.com/OpenRSI-Foundation/physics-commons/issues/2531) addressed the original proof. The new scope qualification makes an additional comparison between geometric regularity and resolvent estimates.

**Suggested distinction.** Either formulate a geometric restriction and investigate what estimates it implies, or prescribe exactly the analytic end estimate needed. For a model obtained by completing an end without trapping, the real outgoing bound (2), even together with (1) for each fixed cutoff, does not imply a bound on curvature. We do not address the converse implication or identify an optimal condition for [PC-7051](https://openrsi.foundation/openrsi-physics/#commons/p/PC-007051).

Related tools and conventions:

- [Zworski](https://arxiv.org/abs/1609.03550v3), §§2.6 and 3.1–3.2. Differential realizations of meromorphic continuation, operator (3.20) and Conjecture 3. Our model is not Euclidean off a compact set.
- [Nonnenmacher and Zworski](https://arxiv.org/abs/1302.4483), §8, in particular (8.3) and (8.5)–(8.7). They distinguish classical convexity, a weighted norm bound, a microlocal outgoing condition and continuation estimates. We have not claimed all those assumptions, in particular not (8.6) or a support-independent strip constant in (8.7).
- [Graham, Pembery and Spence](https://arxiv.org/abs/1801.08095v5), §4, on related Morawetz identities in heterogeneous media. We give the required multiplier explicitly and do not apply a compact perturbation theorem to the oscillatory tail.

We use standard Fourier estimates, the spectral theorem, elliptic regularity, Rellich compactness and analytic Fredholm theory. No numerical search for poles or claim of a new spectral gap for trapped scattering is involved.
