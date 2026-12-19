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
