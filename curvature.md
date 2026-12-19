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
