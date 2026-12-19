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
