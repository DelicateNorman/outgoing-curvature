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
