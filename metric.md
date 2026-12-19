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
