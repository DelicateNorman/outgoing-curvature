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
