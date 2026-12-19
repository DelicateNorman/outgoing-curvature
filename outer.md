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
